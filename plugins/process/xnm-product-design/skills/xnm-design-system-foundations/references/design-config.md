# The facts of a design system, kept by the project

**Read what is there first:** handbook, token file, library, code, decisions in the conversation. If these can be opened, no workbook is needed and nothing is copied out of them. It helps for what stands nowhere: which side leads, who decides, agreed exceptions, names that differ, what nobody can open.

## Use
1. Name the system, its version and where its truth lies, in half a sentence. Two sources disagree: show both with place and date, ask which holds; a confirmed entry is not overwritten by a message.
2. Take what the task needs: rules, parts, tokens, limits, open points. Unknown stays unknown.
3. What the project has agreed goes before general advice, exceptions too. Raise it again only for accessibility, safety, law or loss.

## The workbook
`assets/Design-System-Config.xlsx`, and `.example.xlsx` with an invented system. Not reachable: `python scripts/tech_book.py template Design-System-Config.xlsx`; no Python: `templates/design-system/` of the repository, or a table with the same headings. Own workbooks, headings and languages work too.

| Call | Gives |
|---|---|
| `tech_book.py look file` | how sheets and columns were read; one question for an unclear one |
| `tech_book.py check file` | gaps, doubled IDs, broken links, contradictions, shares without what was looked at |
| `tech_book.py brief file --profile "Web" --about "button"` | what this design has to respect. The row of the platform itself (sheet 08) is not in it: read it too |
| `tech_book.py compare old new --design list.csv` | what changed and what names it |
| `tech_book.py apply changes.json` | shows only; writes with `--mode`, confirmed entries with `--approved-by "Name"`, `--copy` leaves the file alone |

**Filling it in from words or documents:** list the changes (sheet, row, before, after, source), wait for a yes, write, read again. Not said: `Unknown`. Tokens and components stay where they are; the file points to them. Own columns, sheets and formulas are kept. The form of `changes.json` stands at the top of `project_book.py`.

Technology and its limits belong in the technical configuration (`xnm-technical-input-to-design`); one fact stands in one place.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
