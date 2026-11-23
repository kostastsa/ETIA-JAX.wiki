#!/usr/bin/env python3
"""Tool for the ETIA-JAX wiki.

Run it from any folder. It works on the wiki clone that contains this file.

    python3 _tools/wiki.py build              # make Status, Bibliography, _Sidebar, the family tables and the status lines
    python3 _tools/wiki.py lint               # find broken links, bad data, missing sections, stale reviews
    python3 _tools/wiki.py check PC --by NAME # mark the entry PC as reviewed (stores the hash of the text)
    python3 _tools/wiki.py new NAME --family Family-X --kind algorithm --jax "planned (increment 8)" [--group G]

An entry is a page in Entries/<folder>/. The folder gives the family page:
Family-<folder> if it exists, else <folder> (for example Foundations).

A page has no "# Title" line, because GitHub shows the page name at the top.
The data of an entry is in an HTML comment at the start of the file. GitHub
does not show the comment:

    <!-- meta
    title: PC
    kind: algorithm
    jax: done (increment 3, `etia_jax.search.pc`)
    text: draft
    review: unchecked
    -->

- kind:   algorithm, CI test, score, procedure, or concept.
- group:  optional subgroup in the family table.
- jax:    only for kinds other than concept: done/in progress (increment N, `module`),
          planned (increment N), or no.
- text:   stub, draft or complete.
- review: unchecked, or "checked by NAME, DATE, body HASH".

`build` writes these visible lines from these data:
- a tags line in small font (<sub>) at the top: kind, family, group, ETIA-JAX status, text.
- REVIEW_LINE under the comment, only when the entry is not reviewed (or the
  text changed after the review).
- STATUS_LINE as the first line of the "## In ETIA-JAX" section, only for
  entries with a jax field.
Under REVIEW_LINE, `build` also writes BOX_LINE (a task-list box). When a
reviewer changes it to "- [x]" and saves, the next `build` writes
"checked by <author of the last commit of the file>, <date>, body <hash>"
and removes both lines. A GitHub Action of the main repository runs `build`
after each wiki edit (.github/workflows/wiki-review.yml).
The review hash covers the text after the comment, without the generated lines.
"""
import argparse
import datetime
import hashlib
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = ["algorithm", "CI test", "score", "procedure", "concept"]
TEXT = ["complete", "draft", "stub"]
JAX = re.compile(r"^(done|in progress) \(increment \d+, `[^`]+`\)$|^planned \(increment \d+\)$|^no$")
JAX_ORDER = ["done", "in progress", "planned", "no"]
REVIEW = re.compile(r"^unchecked$|^checked by (.+), (\d{4}-\d{2}-\d{2}), body ([0-9a-f]{8})$")
SECTIONS = ["Summary", "Assumptions", "Description", "Pseudo-code", "Properties",
            "In ETIA-JAX", "References", "See also"]
META = re.compile(r"\A<!-- meta\n(.*?)\n-->\n", re.S)
TAGS_RE = re.compile(r"^<sub>Tags: [^\n]*</sub>\n\n?", re.M)
REVIEW_LINE = {"unchecked": "❌ **Not reviewed.** A person did not check this entry yet.",
               "stale": "❌ **Not reviewed since the last change.** The text changed after the review."}
REVIEW_LINE_RE = re.compile(r"^❌ \*\*Not reviewed[^\n]*\n\n?", re.M)
BOX_LINE = "- [ ] **Reviewed.** To confirm the review, edit this page, change `[ ]` to `[x]` on this line, and save."
BOX_RE = re.compile(r"^- \[[ xX]\] \*\*Reviewed\.\*\*[^\n]*\n\n?", re.M)
TICKED_RE = re.compile(r"^- \[[xX]\] \*\*Reviewed\.\*\*", re.M)
STATUS_RE = re.compile(r"^\*\*Status:\*\*[^\n]*\n\n?", re.M)
MDLINK = re.compile(r"\]\(([A-Za-z0-9_.-]+)(?:#[^)]*)?\)")
LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
GENERATED = {"Status", "Bibliography", "_Sidebar"}
SECTION_ORDER = ["Foundations", "Family-CI-Tests", "Family-Constraint-Based", "Family-Score-Based",
                 "Family-Hybrid", "Family-Time-Series", "Family-Continuous-Optimization",
                 "Family-Functional-Models", "Family-Feature-Selection", "Family-Tuning-Validation",
                 "Family-Causal-Inference"]


def blank_code(text):
    """The text with each line of a fenced code block made empty (same line numbers)."""
    out, fence = [], None
    for line in text.split("\n"):
        m = re.match(r"\s*(`{3,})", line)
        if m and (fence is None or m.group(1) == fence):
            fence = m.group(1) if fence is None else None
            out.append("")
        else:
            out.append("" if fence else line)
    return "\n".join(out)


def status_line(jax):
    state = next(s for s in JAX_ORDER if jax.startswith(s))
    if state == "no":
        return "**Status:** not in ETIA-JAX and not planned. ETIA does not have this item."
    m = re.match(r"^[a-z ]+\(increment (\d+)(?:, (`[^`]+`))?\)$", jax)
    where = f" Code: {m.group(2)}." if m.group(2) else ""
    return f"**Status:** {state} (increment {m.group(1)}).{where}"


class Page:
    def __init__(self, path):
        self.path = path
        self.name = path.stem
        self.text = path.read_text()
        self.prose = blank_code(self.text)
        self.meta = {}
        mm = META.match(self.text)
        if mm:
            for line in mm.group(1).split("\n"):
                k, _, v = line.partition(":")
                self.meta[k.strip()] = v.strip()
        self.title = self.meta.get("title") or self.name.replace("-", " ")
        self.is_entry = bool(mm) and "Entries" in path.relative_to(ROOT).parts

    def folder(self):
        return self.path.parent.name

    def body(self):
        """The text after the meta comment, without the generated lines."""
        t = META.sub("", self.text, count=1)
        t = TAGS_RE.sub("", t)
        t = REVIEW_LINE_RE.sub("", t)
        t = BOX_RE.sub("", t)
        t = STATUS_RE.sub("", t)
        return t.strip() + "\n"

    def body_hash(self):
        return hashlib.sha256(self.body().encode()).hexdigest()[:8]

    def jax_state(self):
        v = self.meta.get("jax")
        return next((s for s in JAX_ORDER if v.startswith(s)), "?") if v else ""

    def review_state(self):
        m = REVIEW.match(self.meta.get("review", ""))
        if not m:
            return "?"
        if not m.group(1):
            return "unchecked"
        return "checked" if m.group(3) == self.body_hash() else "stale"

    def section(self, title):
        m = re.search(rf"^## {re.escape(title)}\s*\n(.*?)(?=^## |\Z)", self.prose, re.M | re.S)
        return m.group(1).strip() if m else None

    def summary(self):
        s = self.section("Summary") or ""
        s = re.sub(r"\s+", " ", s.split("\n\n")[0]).strip()
        return LINK.sub(lambda m: m.group(2) or m.group(1), s).replace("|", "/")


def pages():
    return {p.stem: Page(p) for p in sorted(ROOT.rglob("*.md")) if ".git" not in p.parts}


def section_page(ps, folder):
    for name in (f"Family-{folder}", folder):
        if name in ps:
            return ps[name]
    return None


def tl(page):
    """A link that is safe in a table cell (no pipe)."""
    return f"[[{page.name}]]" if page.title == page.name else f"[{page.title}]({page.name})"


def short_jax(v):
    return re.sub(r", `[^`]+`", "", v).replace("increment ", "inc. ") if v else ""


def review_cell(e, long=False):
    rs = e.review_state()
    if rs == "checked":
        if not long:
            return ""
        m = REVIEW.match(e.meta["review"])
        return f"{m.group(1)}, {m.group(2)}"
    return "❌" if rs == "unchecked" else "❌ (stale)"


def replace_block(text, tag, new):
    pat = re.compile(rf"(<!-- {tag} -->\n).*?(<!-- /{tag} -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"no <!-- {tag} --> block")
    return pat.sub(lambda m: m.group(1) + new + m.group(2), text)


def write_if_changed(path, text):
    if not path.exists() or path.read_text() != text:
        path.write_text(text)
        print("wrote", path.relative_to(ROOT))


def tags_line(e, sec):
    tags = [e.meta.get("kind", "")]
    if sec is not None:
        tags.append(f"[{sec.title}]({sec.name})")
    if e.meta.get("group"):
        tags.append(e.meta["group"])
    if e.meta.get("jax"):
        tags.append("ETIA-JAX: " + short_jax(e.meta["jax"]).replace("inc. ", "increment "))
    tags.append(e.meta.get("text", ""))
    return "<sub>Tags: " + " · ".join(t for t in tags if t) + "</sub>"


def sync_entry(e, sec):
    """Write the tags line, the review lines and the status line of an entry from its meta data."""
    t = BOX_RE.sub("", REVIEW_LINE_RE.sub("", TAGS_RE.sub("", e.text)))
    mm = META.match(t)
    rs = e.review_state()
    rest = t[mm.end():].lstrip("\n")
    head = t[:mm.end()] + "\n" + tags_line(e, sec) + "\n\n" + \
        (REVIEW_LINE[rs] + "\n\n" + BOX_LINE + "\n\n" if rs in REVIEW_LINE else "")
    t = head + rest
    jax = e.meta.get("jax")
    t = STATUS_RE.sub("", t)
    if jax:
        line = status_line(jax) + "\n\n"
        m = re.search(r"^## In ETIA-JAX[ \t]*\n\n?", t, re.M)
        if m:
            t = t[:m.start()] + "## In ETIA-JAX\n\n" + line + t[m.end():]
        else:
            m = re.search(r"^## (References|See also)\b", t, re.M)
            block = "## In ETIA-JAX\n\n" + line
            t = t[:m.start()] + block + t[m.start():] if m else t.rstrip("\n") + "\n\n" + block.rstrip("\n") + "\n"
    write_if_changed(e.path, t.rstrip("\n") + "\n")


def member_table(entries):
    rows = ["| Entry | Kind | Summary | In ETIA-JAX | Text | Review |",
            "|---|---|---|---|---|---|"]
    for e in entries:
        rows.append(f"| {tl(e)} | {e.meta['kind']} | {e.summary()} | {short_jax(e.meta.get('jax'))} | "
                    f"{e.meta['text']} | {review_cell(e)} |")
    return "\n".join(rows)


def reviewer_of(path):
    """The author of the last commit of the file (the web editor who ticked the
    box), or the local git user when the file has changes that are not committed."""
    git = ["git", "-C", str(ROOT)]
    dirty = subprocess.run(git + ["status", "--porcelain", "--", str(path)], capture_output=True, text=True).stdout
    cmd = git + (["config", "user.name"] if dirty.strip() else ["log", "-1", "--format=%an", "--", str(path)])
    name = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    return name or "unknown"


def apply_ticks(ps):
    """Change each ticked review box into a review record."""
    for e in [p for p in ps.values() if p.is_entry and TICKED_RE.search(p.text)]:
        if e.review_state() == "checked":
            continue
        check(ps, e.name, reviewer_of(e.path))


def build(ps):
    apply_ticks(ps)
    ps = pages()
    entries = [p for p in ps.values() if p.is_entry]
    for e in entries:
        sync_entry(e, section_page(ps, e.folder()))
    ps = pages()
    entries = [p for p in ps.values() if p.is_entry]
    groups_of = defaultdict(list)
    for e in entries:
        groups_of[e.folder()].append(e)
    secs = [section_page(ps, f) for f in sorted(groups_of)]
    secs = sorted({s.name: s for s in secs if s}.values(),
                  key=lambda p: SECTION_ORDER.index(p.name) if p.name in SECTION_ORDER else 99)
    members = {s.name: groups_of[s.path.stem.removeprefix("Family-")] for s in secs}

    # family pages: the member tables, one per group
    for s in secs:
        groups = defaultdict(list)
        for e in sorted(members[s.name], key=lambda e: e.title.lower()):
            groups[e.meta.get("group", "")].append(e)
        parts = []
        for g in sorted(groups, key=lambda g: (g == "", g)):
            if g:
                parts.append(f"### {g}\n")
            parts.append(member_table(groups[g]) + "\n")
        write_if_changed(s.path, replace_block(s.text, "members", "\n".join(parts).rstrip() + "\n"))

    # Status
    def count(key, order):
        c = defaultdict(int)
        for e in entries:
            c[key(e)] += 1
        return ", ".join(f"{c[s]} {s}" for s in order if c[s])
    with_jax = [e for e in entries if e.meta.get("jax")]
    lines = [
             "This page is generated by `python3 _tools/wiki.py build`. Do not edit it.", "",
             f"- **Entries:** {len(entries)} ({len(with_jax)} with an ETIA-JAX status, "
             f"{len(entries) - len(with_jax)} concepts)",
             f"- **In ETIA-JAX:** {count(Page.jax_state, JAX_ORDER)}",
             f"- **Text:** {count(lambda e: e.meta['text'], TEXT)}",
             f"- **Review:** {count(Page.review_state, ['checked', 'stale', 'unchecked'])}", ""]
    for s in secs:
        es = sorted(members[s.name], key=lambda e: (e.meta.get("group", ""), e.title.lower()))
        lines += [f"## {tl(s)}", "",
                  "| Entry | Group | Kind | In ETIA-JAX | Text | Review |", "|---|---|---|---|---|---|"]
        lines += [f"| {tl(e)} | {e.meta.get('group', '')} | {e.meta['kind']} | {e.meta.get('jax', '')} | "
                  f"{e.meta['text']} | {review_cell(e, long=True)} |" for e in es]
        lines.append("")
    write_if_changed(ROOT / "Meta" / "Status.md", "\n".join(lines))

    # Bibliography: each reference line, with the pages that cite it
    refs = defaultdict(set)
    for p in ps.values():
        sec = p.section("References") if p.name not in GENERATED else None
        for line in (sec or "").split("\n"):
            if line.startswith("- "):
                refs[line[2:].strip()].add(p)
    lines = [
             "This page is generated by `python3 _tools/wiki.py build` from the References sections. Do not edit it.", ""]
    for r in sorted(refs, key=str.lower):
        cited = ", ".join(f"[[{q.title}|{q.name}]]" for q in sorted(refs[r], key=lambda q: q.title.lower()))
        lines.append(f"- {r} Cited in: {cited}.")
    write_if_changed(ROOT / "Meta" / "Bibliography.md", "\n".join(lines) + "\n")

    # Sidebar
    lines = ["**[[Home]]** · [[Map]] · [[Status]] · [[Guide|Wiki-Guide]]", ""]
    for s in secs:
        es = sorted(members[s.name], key=lambda e: e.title.lower())
        lines += ["<details>", f"<summary>{s.title} ({len(es)})</summary>", "",
                  f"- [[Overview|{s.name}]]"]
        lines += [f"- [[{e.title}|{e.name}]]" for e in es]
        lines += ["", "</details>", ""]
    write_if_changed(ROOT / "_Sidebar.md", "\n".join(lines))


def lint(ps):
    errors = []
    names = set(ps) | GENERATED
    for p in ps.values():
        rel = p.path.relative_to(ROOT)
        prose = re.sub(r"`[^`\n]*`", "", p.prose)
        for m in LINK.finditer(prose):
            target = (m.group(2) or m.group(1)).split("#")[0].strip().replace(" ", "-")
            if target not in names:
                errors.append(f"{rel}: broken link [[{m.group(0)[2:-2]}]]")
        for m in MDLINK.finditer(prose):
            if m.group(1) not in names:
                errors.append(f"{rel}: broken link ({m.group(1)})")
        if "Entries" in rel.parts and not p.is_entry:
            errors.append(f"{rel}: no meta comment under the title")
        if not p.is_entry:
            continue
        sec = section_page(ps, p.folder())
        if sec is None:
            errors.append(f"{rel}: no family page for the folder '{p.folder()}'")
        kind = p.meta.get("kind")
        if kind not in KINDS:
            errors.append(f"{rel}: bad kind '{kind}' (use {KINDS})")
        jax = p.meta.get("jax")
        if kind == "concept" and jax:
            errors.append(f"{rel}: a concept has no jax field")
        if kind not in (None, "concept") and not (jax and JAX.match(jax)):
            errors.append(f"{rel}: bad or missing jax '{jax}'")
        if p.meta.get("text") not in TEXT:
            errors.append(f"{rel}: bad text '{p.meta.get('text')}' (use {TEXT})")
        rs = p.review_state()
        if rs == "?":
            errors.append(f"{rel}: bad review '{p.meta.get('review')}'")
        elif rs == "stale":
            errors.append(f"{rel}: review is stale (the text changed after the review)")
        if not p.section("Summary"):
            errors.append(f"{rel}: no Summary")
        if p.meta.get("text") in ("draft", "complete"):
            for s in SECTIONS:
                if s == "In ETIA-JAX" and kind == "concept":
                    continue
                if p.section(s) is None:
                    errors.append(f"{rel}: no section '## {s}'")
    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s) in {len(ps)} pages")
    return 1 if errors else 0


def check(ps, name, by):
    p = ps.get(name) or sys.exit(f"no page {name}")
    if not p.is_entry:
        sys.exit(f"{name} is not an entry")
    today = datetime.date.today().isoformat()
    value = f"checked by {by}, {today}, body {p.body_hash()}"
    p.path.write_text(re.sub(r"^review:.*$", f"review: {value}", p.text, count=1, flags=re.M))
    print(f"{name}: {value}")


def new(ps, a):
    if a.name in ps:
        sys.exit(f"{a.name} exists")
    sec = ps.get(a.family) or sys.exit(f"no family page {a.family}")
    if (a.kind == "concept") != (a.jax is None):
        sys.exit("give --jax for each kind except concept, and no --jax for a concept")
    folder = ROOT / "Entries" / a.family.removeprefix("Family-")
    folder.mkdir(parents=True, exist_ok=True)
    meta = [f"title: {a.title or a.name.replace('-', ' ')}", f"kind: {a.kind}"] + ([f"group: {a.group}"] if a.group else []) + \
           ([f"jax: {a.jax}"] if a.jax else []) + ["text: stub", "review: unchecked"]
    fam = ""
    text = ("<!-- meta\n" + "\n".join(meta) + "\n-->\n\n"
            f"## Summary\n\n{a.summary or 'No summary yet.'}\n\n"
            f"This entry is a stub{fam}. The template is in [[Entry-Template]].\n")
    path = folder / f"{a.name}.md"
    path.write_text(text)
    print("wrote", path.relative_to(ROOT), "(run build to add the generated lines)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build")
    sub.add_parser("lint")
    c = sub.add_parser("check")
    c.add_argument("name")
    c.add_argument("--by", required=True)
    n = sub.add_parser("new")
    n.add_argument("name")
    n.add_argument("--family", required=True, help="Family-X, or Foundations")
    n.add_argument("--kind", required=True, choices=KINDS)
    n.add_argument("--jax", help="not for a concept")
    n.add_argument("--group")
    n.add_argument("--title")
    n.add_argument("--summary")
    a = ap.parse_args()
    ps = pages()
    if a.cmd == "build":
        build(ps)
    elif a.cmd == "lint":
        sys.exit(lint(ps))
    elif a.cmd == "check":
        check(ps, a.name, a.by)
    elif a.cmd == "new":
        new(ps, a)


if __name__ == "__main__":
    main()
