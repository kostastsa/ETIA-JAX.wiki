#!/usr/bin/env python3
"""Tool for the ETIA-JAX wiki.

Run it from any folder. It works on the wiki clone that contains this file.

    python3 _tools/wiki.py build              # make Status, Bibliography, _Sidebar and the family tables
    python3 _tools/wiki.py lint               # find broken links, missing fields, missing sections, stale reviews
    python3 _tools/wiki.py check PC --by NAME # mark the entry PC as checked (stores the hash of the body)
    python3 _tools/wiki.py new NAME --family Family-X --kind algorithm --jax "planned (increment 8)" [--group G]

An entry is a page with a status table directly under its title. The table
has the fields of FIELDS. The body is the text after the table. The review
hash is the hash of the body, so a change to the status table does not make
a review stale, but a change to the text does.
"""
import argparse
import datetime
import hashlib
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["Family", "Group", "Kind", "In ETIA-JAX", "Entry", "Review"]
REQUIRED = ["Family", "Kind", "In ETIA-JAX", "Entry", "Review"]
KINDS = {"algorithm", "CI test", "score", "concept", "procedure"}
ENTRY = {"stub", "draft", "complete"}
JAX = re.compile(r"^(done|in progress|planned) \(increment \d+(, `[^`]+`)?\)$|^(no|n/a)( \(`[^`]+`\))?$")
REVIEW = re.compile(r"^unchecked$|^checked by (.+), (\d{4}-\d{2}-\d{2}), body ([0-9a-f]{8})$")
SECTIONS = ["Summary", "Assumptions", "Description", "Pseudo-code", "Properties",
            "In ETIA-JAX", "References", "See also"]
MDLINK = re.compile(r"\]\(([A-Za-z0-9_.-]+)(?:#[^)]*)?\)")
LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
GENERATED = {"Status", "Bibliography", "_Sidebar"}
JAX_ORDER = ["done", "in progress", "planned", "no", "n/a"]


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


class Page:
    def __init__(self, path):
        self.path = path
        self.name = path.stem
        self.text = path.read_text()
        self.prose = blank_code(self.text)
        m = re.search(r"^# (.+)$", self.text, re.M)
        self.title = m.group(1).strip() if m else self.name
        self.fields, self.table_end = self._status_table()

    def _status_table(self):
        lines = self.prose.split("\n")
        fields, start, end = {}, None, None
        for i, line in enumerate(lines):
            if start is None and re.match(r"\|\s*Field\s*\|\s*Value\s*\|\s*$", line):
                start = i
            elif start is not None:
                if not line.startswith("|"):
                    end = i
                    break
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) == 2 and not set(cells[0]) <= {"-", " "}:
                    fields[cells[0]] = cells[1]
        if start is None:
            return {}, None
        return fields, end if end is not None else len(lines)

    @property
    def is_entry(self):
        return "Entry" in self.fields

    def body(self):
        return "\n".join(self.text.split("\n")[self.table_end:]).strip() + "\n"

    def body_hash(self):
        return hashlib.sha256(self.body().encode()).hexdigest()[:8]

    def family(self):
        m = LINK.search(self.fields.get("Family", ""))
        return m.group(1).strip() if m else None

    def jax_state(self):
        v = self.fields.get("In ETIA-JAX", "")
        return next((s for s in JAX_ORDER if v.startswith(s)), "?")

    def review_state(self):
        m = REVIEW.match(self.fields.get("Review", ""))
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
        s = LINK.sub(lambda m: m.group(2) or m.group(1), s).replace("|", "/")
        return s


def pages():
    return {p.stem: Page(p) for p in sorted(ROOT.rglob("*.md")) if ".git" not in p.parts}


def tl(page):
    """A link that is safe in a table cell (no pipe)."""
    return f"[[{page.name}]]" if page.title == page.name else f"[{page.title}]({page.name})"


def short_jax(v):
    return re.sub(r", `[^`]+`", "", v).replace("increment ", "inc. ")


def replace_block(text, tag, new):
    pat = re.compile(rf"(<!-- {tag} -->\n).*?(<!-- /{tag} -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"no <!-- {tag} --> block")
    return pat.sub(lambda m: m.group(1) + new + m.group(2), text)


def write_if_changed(path, text):
    if not path.exists() or path.read_text() != text:
        path.write_text(text)
        print("wrote", path.relative_to(ROOT))


def member_table(entries):
    rows = ["| Entry | Kind | Summary | In ETIA-JAX | Entry | Review |",
            "|---|---|---|---|---|---|"]
    for e in entries:
        rows.append(f"| {tl(e)} | {e.fields['Kind']} | {e.summary()} | "
                    f"{short_jax(e.fields['In ETIA-JAX'])} | {e.fields['Entry']} | {e.review_state()} |")
    return "\n".join(rows)


def by_group(entries):
    groups = defaultdict(list)
    for e in sorted(entries, key=lambda e: e.title.lower()):
        groups[e.fields.get("Group", "")].append(e)
    return groups


def build(ps):
    entries = [p for p in ps.values() if p.is_entry]
    fams = defaultdict(list)
    for e in entries:
        fams[e.family()].append(e)
    families = sorted((p for p in ps.values() if p.name.startswith("Family-")),
                      key=lambda p: FAMILY_ORDER.index(p.name) if p.name in FAMILY_ORDER else 99)

    # family pages: the member tables, one per group
    for f in families:
        parts = []
        groups = by_group(fams.get(f.name, []))
        for g in sorted(groups, key=lambda g: (g == "", g)):
            if g:
                parts.append(f"### {g}\n")
            parts.append(member_table(groups[g]) + "\n")
        new = replace_block(f.text, "members", "\n".join(parts).rstrip() + "\n" if parts else "No entries.\n")
        write_if_changed(f.path, new)

    # Status
    count = lambda key: {s: sum(1 for e in entries if key(e) == s) for s in {key(e) for e in entries}}
    def fmt(c, order):
        return ", ".join(f"{c[s]} {s}" for s in order if s in c)
    lines = ["# Status", "",
             "This page is generated by `python3 _tools/wiki.py build`. Do not edit it.", "",
             f"- **Entries:** {len(entries)}",
             f"- **In ETIA-JAX:** {fmt(count(Page.jax_state), JAX_ORDER)}",
             f"- **Entry text:** {fmt(count(lambda e: e.fields['Entry']), ['complete', 'draft', 'stub'])}",
             f"- **Review:** {fmt(count(Page.review_state), ['checked', 'stale', 'unchecked'])}", ""]
    for f in families:
        es = sorted(fams.get(f.name, []), key=lambda e: (e.fields.get("Group", ""), e.title.lower()))
        if not es:
            continue
        lines += [f"## [[{f.title}|{f.name}]]", "",
                  "| Entry | Group | In ETIA-JAX | Entry | Review |", "|---|---|---|---|---|"]
        lines += [f"| {tl(e)} | {e.fields.get('Group', '')} | {e.fields['In ETIA-JAX']} | "
                  f"{e.fields['Entry']} | {e.review_state()} |" for e in es]
        lines.append("")
    write_if_changed(ROOT / "Meta" / "Status.md", "\n".join(lines))

    # Bibliography: each reference line, with the pages that cite it
    refs = defaultdict(set)
    for p in ps.values():
        sec = p.section("References") if p.name not in GENERATED else None
        for line in (sec or "").split("\n"):
            if line.startswith("- "):
                refs[line[2:].strip()].add(p)
    lines = ["# Bibliography", "",
             "This page is generated by `python3 _tools/wiki.py build` from the References sections. Do not edit it.", ""]
    for r in sorted(refs, key=str.lower):
        cited = ", ".join(f"[[{q.title}|{q.name}]]" for q in sorted(refs[r], key=lambda q: q.title.lower()))
        lines.append(f"- {r} Cited in: {cited}.")
    write_if_changed(ROOT / "Meta" / "Bibliography.md", "\n".join(lines) + "\n")

    # Sidebar
    lines = ["**[[Home]]** · [[Map]] · [[Status]] · [[Guide|Wiki-Guide]]", ""]
    for f in families:
        es = sorted(fams.get(f.name, []), key=lambda e: e.title.lower())
        lines += ["<details>", f"<summary>{f.title.removeprefix('Family: ')} ({len(es)})</summary>", "",
                  f"- [[Overview|{f.name}]]"]
        lines += [f"- [[{e.title}|{e.name}]]" for e in es]
        lines += ["", "</details>", ""]
    write_if_changed(ROOT / "_Sidebar.md", "\n".join(lines))


FAMILY_ORDER = ["Family-Foundations", "Family-CI-Tests", "Family-Constraint-Based", "Family-Score-Based",
                "Family-Hybrid", "Family-Time-Series", "Family-Continuous-Optimization",
                "Family-Functional-Models", "Family-Feature-Selection", "Family-Tuning-Validation",
                "Family-Causal-Inference"]


def lint(ps):
    errors = []
    names = set(ps) | GENERATED
    for p in ps.values():
        rel = p.path.relative_to(ROOT)
        for m in LINK.finditer(re.sub(r"`[^`\n]*`", "", p.prose)):
            target = m.group(2) if m.group(2) else m.group(1)
            target = target.split("#")[0].strip().replace(" ", "-")
            if target not in names:
                errors.append(f"{rel}: broken link [[{m.group(0)[2:-2]}]]")
        for m in MDLINK.finditer(re.sub(r"`[^`\n]*`", "", p.prose)):
            if m.group(1) not in names:
                errors.append(f"{rel}: broken link ({m.group(1)})")
        if not p.is_entry:
            continue
        for f in REQUIRED:
            if f not in p.fields:
                errors.append(f"{rel}: no field '{f}'")
        if p.family() not in names:
            errors.append(f"{rel}: unknown family '{p.fields.get('Family')}'")
        if p.fields.get("Kind") not in KINDS:
            errors.append(f"{rel}: bad Kind '{p.fields.get('Kind')}' (use {sorted(KINDS)})")
        if p.fields.get("Entry") not in ENTRY:
            errors.append(f"{rel}: bad Entry '{p.fields.get('Entry')}' (use {sorted(ENTRY)})")
        if not JAX.match(p.fields.get("In ETIA-JAX", "")):
            errors.append(f"{rel}: bad In ETIA-JAX '{p.fields.get('In ETIA-JAX')}'")
        rs = p.review_state()
        if rs == "?":
            errors.append(f"{rel}: bad Review '{p.fields.get('Review')}'")
        elif rs == "stale":
            errors.append(f"{rel}: review is stale (the body changed after the check)")
        if not p.section("Summary"):
            errors.append(f"{rel}: no Summary")
        if p.fields.get("Entry") in ("draft", "complete"):
            for s in SECTIONS:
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
    new = re.sub(r"^\| Review \|.*\|$", f"| Review | checked by {by}, {today}, body {p.body_hash()} |",
                 p.text, count=1, flags=re.M)
    p.path.write_text(new)
    print(f"{name}: checked by {by}, {today}, body {p.body_hash()}")


STUB = """# {title}

| Field | Value |
|---|---|
| Family | [[{family}]] |
{group}| Kind | {kind} |
| In ETIA-JAX | {jax} |
| Entry | stub |
| Review | unchecked |

## Summary

{summary}

This entry is a stub. The template is in [[Entry-Template]].
"""


def new(ps, a):
    if a.name in ps:
        sys.exit(f"{a.name} exists")
    fam = ps.get(a.family) or sys.exit(f"no family {a.family}")
    folder = ROOT / "Entries" / a.family.removeprefix("Family-")
    folder.mkdir(parents=True, exist_ok=True)
    text = STUB.format(title=a.title or a.name.replace("-", " "), family=fam.name,
                       group=f"| Group | {a.group} |\n" if a.group else "", kind=a.kind,
                       jax=a.jax, summary=a.summary or "No summary yet.")
    (folder / f"{a.name}.md").write_text(text)
    print("wrote", (folder / f"{a.name}.md").relative_to(ROOT))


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
    n.add_argument("--family", required=True)
    n.add_argument("--kind", required=True, choices=sorted(KINDS))
    n.add_argument("--jax", required=True)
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
