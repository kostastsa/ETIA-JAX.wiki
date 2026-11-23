# Wiki guide

This page tells how the wiki works and how to change it.

## Page types

| Type | Name | Folder |
|---|---|---|
| Entry (algorithm, CI test, score, concept, procedure) | the name of the item, for example `PC` | `Entries/<family>/` |
| Family | `Family-<name>` | `Families/` |
| Pages for the full wiki | `Status`, `Bibliography`, `Map`, `Wiki-Guide`, `Entry-Template` | `Meta/` |

GitHub uses only the file name for a link. Thus each file name must be unique in all folders. Use a dash in place of a space (`Meek-Rules`).

## Links

- Use the wiki link format: `[[Page]]` or `[[Text|Page]]`.
- Link the first use of a concept in an entry to its page.
- Each entry has a family. The family page shows all its members in a table.

## The status table

Each entry starts with a status table directly under its title:

| Field | Values |
|---|---|
| Family | a link to one family page |
| Group | optional: a subgroup of the family, for example `Gaussian` |
| Kind | `algorithm`, `CI test`, `score`, `concept` or `procedure` |
| In ETIA-JAX | `done (increment N, ‹module›)`, `in progress (increment N, ‹module›)`, `planned (increment N)`, `no`, or `n/a` (a concept with no code) |
| Entry | `stub` (only a summary), `draft` (all sections, not checked) or `complete` |
| Review | `unchecked`, or `checked by NAME, DATE, body HASH` |

## Sections of an entry

A `draft` or `complete` entry has these sections, in this sequence: Summary, Assumptions, Description, Pseudo-code, Properties, Variants (optional), In ETIA-JAX, References, See also. The [[Entry-Template]] gives the text for each section.

## Review

The review tells if a person checked the text of an entry.

1. Read the entry. Compare the statements with the references.
2. Correct the text if necessary.
3. Run `python3 _tools/wiki.py check NAME --by YOURNAME` in the wiki clone. The tool writes the date and the hash of the body into the Review field.
4. Commit and push.

The hash covers the text after the status table. If the text changes after the check, the [[Status]] page shows the review as `stale`. A change to the status table (for example "planned" to "done") does not make a review stale.

## Tool

The wiki clone contains `_tools/wiki.py`. GitHub does not show this file as a page.

```bash
git clone https://github.com/kostastsa/ETIA-JAX.wiki.git
cd ETIA-JAX.wiki
python3 _tools/wiki.py new NAME --family Family-X --kind algorithm --jax no --summary "One sentence."
python3 _tools/wiki.py build     # makes Status, Bibliography, _Sidebar and the family tables
python3 _tools/wiki.py lint      # finds broken links, missing fields and sections, stale reviews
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
