# The files of a project

Read with `xnm-research-repository`. One sheet with three columns is enough to start: ID, statement, evidence.

## What can be kept
| Kind | Needs | Offers besides |
|---|---|---|
| studies | Source ID | name, method, date, number of people, segment, market, language, version, file, limits, question |
| evidence | Evidence ID, words or observation | source, location, person (code), date, segment, context, version, kind of statement, translation, interpretation, codes, themes, limits, contradicted by |
| insights | Insight ID, statement | evidence IDs, contradicted by, segment, need, confidence and reason, limits, question, status, replaced by, history, owner |
| codebook | Code ID, name | definition, include, exclude, example, parent, history |
| questions | Question ID, question | answer so far, evidence, status, owner |
| decisions | Decision ID, decision | reason, based on, who decided, date, status, replaced by |
| requirements | ID, requirement | based on, acceptance criteria, status, owner |
| items | ID, type, statement | based on, parent, confidence, if wrong, status. For needs, principles, hypotheses, and the tree of outcome, opportunities, solutions, assumptions and tests |
| predictions | ID, what is expected | based on, measure, before, wrong if, compared with, written on, released on, look on, result, outcome (HELD, PARTLY, NOT_HELD, CANNOT_TELL), result ID, status |

One file with many sheets or many files, any names. Recognised by common headings in several languages, wherever the heading row stands. Columns nobody knows are kept and shown, never dropped. The kinds of evidence statement are those of `xnm-qualitative-analysis`.

## When a heading is not understood
`look` says what each column was taken for, what is UNCLEAR and what is MISSING. Then ask one question ("Is 'Evidence' the quotation or the list of IDs?") and write the answer into a small file: `{"Evidence": "Words", "Colour": "-"}`, given with `--map`, or into the sheet "Column mapping" of the configuration (file, your column, field).

## When an entry can be read in two ways
Dates such as 03/04, a column that can mean two things, a short name for two people. Do not choose the likelier reading in silence, and do not derive it from a name or a country.
1. First lines: that nothing in the file decides it, and **what holds in every reading** (these are in, these are out). That can be used at once.
2. Then the entries that depend on it, and which way each falls.
3. One question to each person who can settle it, about one certain entry.
4. A guess, if it helps, comes after this, marked as such, never as the headline. The file stays as it is.

## Configuration, if wanted
A workbook with the sheets **Project** (field, value) and **Files** (file, sheet, kind). `research_book.py template config Research-Config.xlsx` makes one; `template all` makes starters for everything, `--example` with invented rows.

| Field | Used for |
|---|---|
| Project ID | keeps projects apart; two configurations are not read together |
| Current version; Evidence stays valid for | which evidence comes from another version |
| Look again after months | only if the team wants age to count. Empty means: age alone says nothing |
| Confidence words | the team's own levels replace those of `xnm-research-review` |
| Product, objectives, segments, markets, languages, output language | context, so that nobody has to repeat it |
| Confidentiality | what may be shown to whom; holds for every export |
| Allowed folder | folders outside the project that may be read |

What the user says now goes before the configuration; the configuration goes before a guess.

## Which kinds of file
| File | Read | Written |
|---|---|---|
| .xlsx, .xlsm, .csv | by the script | single cells and new rows, by the script |
| .json (list of records) | by the script | a new file |
| .md, .txt, transcripts, .docx, .pdf | by the assistant, as far as its tools open them; into `evidence` as proposals | no |
| .xls, password, signed | not; ask for .xlsx | no |
| Figma, FigJam, an app, a link | only with a connection that is really there; keep file, page, frame and node ID | only after a yes, by `xnm-figma-production` |

Say of each file whether it was read whole, in part or not. A screen that was not opened is not described.

## The calls
| Call | Gives |
|---|---|
| `look file` | what was understood |
| `check files` | doubled IDs and words, IDs written differently, broken links, no source, other version, unclear dates, statements that rest on nothing or on something replaced, two definitions, private data (place only, not the content); predictions whose day has come, that cannot fail, that were written after the release, or whose result was not kept |
| `trace files`, `trace files --from ID` | what rests on what |
| `support files`, `support files --ids "REQ-1; DEC-002"` | each decision, requirement and solution with one state: contradicted, replaced, old evidence, assumption, need shown (a solution), evidence; participants, sources, how sure |
| `tree files`, `--mermaid tree.md` | the tree of opportunities and its thin places, the most important first |
| `find files --words "…"` | entries that hold the words, without accents and capitals. Search again with other words and languages; it does not know synonyms |
| `compare new.csv files` | same, same words under another ID, ID taken, new |
| `apply changes.json` | shows only; `--mode WRITE_DRAFTS` writes new rows and drafts; `--mode APPLY_AUTHORIZED_CHANGES --approved-by "Name"` also approved entries; `--copy new.xlsx` leaves the user's file alone |
| `share in.xlsx out.csv --sheet … --drop "…"` | a new file without columns of names, with addresses and numbers removed. Names inside sentences remain: read it before it goes out |

```
{"changes": [
 {"file": "Insights.xlsx", "sheet": "Insights", "add": true, "find": {"Insight ID": "IN-19"}, "set": {"Insight ID": "IN-19", "Finding": "…", "Evidence": "EV-101; EV-104", "Status": "PROPOSED"}, "reason": "study ST-09"},
 {"file": "Insights.xlsx", "sheet": "Insights", "find": {"Insight ID": "IN-07"}, "expect": {"Status": "draft"}, "set": {"Replaced by": "IN-19"}, "reason": "flow changed in 2.0"}]}
```
Headings as the user has them. With `add`, `find` prevents a double. `expect` stops when somebody changed the entry meanwhile.

The script refuses: files outside the folder, cells with formulas, signed files, changed words or IDs of an entry that exists, or a changed prediction, without a name and a reason, approval without a name. It writes only text, so a quotation that begins with "=" stays a quotation. Before each write it compares the whole file and stops when any other cell would differ. Pictures, charts, comments and macros stay in the file but are not read. Close the file in Excel first.

## Without Python
Read the tables as they are shown to you, say that no check by script ran, and hand over changes as rows to paste.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
