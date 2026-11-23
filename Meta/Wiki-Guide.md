This page tells how the wiki works and how to change it.

## Page types

| Type | Name | Folder |
|---|---|---|
| Entry (algorithm, CI test, score, procedure, concept) | the name of the item, for example `PC` | `Entries/<family>/` |
| Family | `Family-<name>` | `Families/` |
| Foundations (the basic concepts, not a family) | `Foundations` | `Families/` |
| Pages for the full wiki | `Status`, `Bibliography`, `Map`, `Wiki-Guide`, `Entry-Template` | `Meta/` |

GitHub uses only the file name for a link. Thus each file name must be unique in all folders. Use a dash in place of a space (`Meek-Rules`).

## Links and families

- Use the wiki link format: `[[Page]]` or `[[Text|Page]]`. In a table, use `[Text](Page)`, because the pipe of `[[Text|Page]]` breaks the table.
- Link the first use of a concept in an entry to its page.
- The folder of an entry gives its family. The family page shows all its members in a table.
- The tags line of an entry shows its family as a link. An entry in `Entries/Foundations/` has no family, so its tag is "Foundations".

## Data of an entry

A page has no `# Title` line, because GitHub shows the page name at the top. The data of an entry is in an HTML comment at the start of the file. GitHub does not show the comment.

```markdown
<!-- meta
title: PC
kind: algorithm
jax: done (increment 3, `etia_jax.search.pc`)
text: draft
-->
```

| Key | Values |
|---|---|
| `title` | the name in the tables and in the sidebar, for example `Fisher z test` for the page `FisherZ` |
| `kind` | `algorithm`, `CI test`, `score`, `procedure` or `concept` |
| `group` | optional: a subgroup in the family table, for example `Gaussian` |
| `jax` | `done (increment N, ‹module›)`, `in progress (increment N, ‹module›)`, `planned (increment N)` or `no`. Only for the kinds that are not `concept`. |
| `text` | `stub` (only a summary), `draft` (all sections, not reviewed) or `complete` |

**Concepts.** A concept (for example [[Causal-DAG]] or [[Faithfulness]]) is theory, so it has no ETIA-JAX status. When ETIA-JAX has code for a concept, the text names the module. A procedure (for example the [[Meek-Rules]]) is a step that algorithms use. Thus a procedure has a status.

**Visible lines.** The `build` step writes these lines from these data. Do not edit them:

- A tags line in small font at the top: kind, family, group, ETIA-JAX status and text state. For example: <sub>Tags: algorithm · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 3) · draft</sub>

- `❌ Not reviewed.` under the tags line, only when the review box is not ticked.
- `Status: …` as the first line of the "In ETIA-JAX" section, only for entries with a `jax` key.

## Sections of an entry

A `draft` or `complete` entry has these sections, in this sequence: Summary, Assumptions, Description, Pseudo-code, Properties, Variants (optional), In ETIA-JAX (not for a concept), References, See also, Review. The build step adds the Review section with its box. The [[Entry-Template]] gives the text for each section.

## Review

The review tells if a person checked the text of an entry against its references. The last section of each entry is "Review". It contains one box. **The box is the only record of the review**:

- `- [x] **Reviewed.**` means that a person reviewed the entry.
- `- [ ] **Reviewed.**` means that nobody reviewed the entry. The page then shows a red ❌ line at the top.

**To mark a review**

1. Read the entry. Compare the statements with the references. Correct the text if necessary.
2. Click **Edit**. In the "Review" section at the end, change `[ ]` to `[x]`. Click **Save page**.
3. The next `build` removes the ❌ line. The [[Status]] page shows the author and the date of your edit.

**To cancel a review**, do one of these steps:

- Edit the page and change `[x]` back to `[ ]`.
- Open the page history, select the edit that ticked the box, and click **Revert changes**.

The tool never changes the box. It only writes the ❌ line at the top, far from the box. Thus a revert of a tick never conflicts with the changes of the tool.

**Changes after a review.** If the text changes after the tick, the tags line and the [[Status]] page show "the text changed after the review". To confirm the review again, remove the tick and save, then tick the box again and save.

**In the wiki clone**, `python3 _tools/wiki.py check NAME` ticks the box and `python3 _tools/wiki.py uncheck NAME` removes the tick. The commit records the reviewer and the date. Thus commit the change with your own Git name.

The box on the page is not clickable, because GitHub makes task-list boxes clickable only in issues and pull requests.

## Tool

The wiki clone contains `_tools/wiki.py`. GitHub does not show this file as a page.

```bash
git clone https://github.com/kostastsa/ETIA-JAX.wiki.git
cd ETIA-JAX.wiki
python3 _tools/wiki.py new NAME --family Family-X --kind algorithm --jax no --summary "One sentence."
python3 _tools/wiki.py new NAME --family Foundations --kind concept --summary "One sentence."
python3 _tools/wiki.py build     # makes Status, Bibliography, _Sidebar, the family tables and the visible lines
python3 _tools/wiki.py lint      # finds broken links, bad data, missing sections, stale reviews
git add -A && git commit -m "..." && git push
```

Run `build` and `lint` before each push. Do not edit `Status`, `Bibliography`, `_Sidebar` or the member tables of the family pages. The tool makes them.

## Writing rules

- **Language.** Write in Simplified Technical English (ASD-STE100). Code, formulas and quoted names stay as they are.
- **Maths.** Use `$…$` and `$$…$$`. GitHub shows them with MathJax.
- **Pseudo-code.** Use a code block (```` ```text ````) with numbered lines and the names of the Description section.
- **References.** One reference per line, in the format: Authors (year). Title. *Venue* volume(issue): pages. Link (DOI, arXiv or publisher). In the text, cite as "(Author year)". Give the theorem, section or page when a statement comes from one place.
- **Unverified details.** When you cannot check a part of a reference, write it in a "**Not verified.**" paragraph after the reference list.
- **ETIA-JAX facts.** The "In ETIA-JAX" section gives the module, the call, the two modes, and the agreement with ETIA. The source is the README of ETIA-JAX.
