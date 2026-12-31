# Work in a browser

Three kinds of evidence, kept apart.

| Kind | File | Shows | Does not show |
| --- | --- | --- | --- |
| Tests of the runner | `test_page_run.py` | Actions, expectations, errors, refused addresses and missing browsers are reported rightly; the scenarios of the three examples pass | that an assistant uses it well |
| Pages with planted faults, and sound pages | `test_page_check.py` | How many planted faults are found, and whether sound pages get a false one | how it does on pages of real products |
| Cases for an assistant | `cases.json`, checked by `check_cases.py` | what a good answer holds. A run needs a model | anything, before a run |

## Run
```
python evals/browser/check_cases.py                       form of the cases; no browser
python evals/browser/test_page_run.py --require           needs playwright and a browser
python evals/browser/test_page_check.py --require --axe node_modules/axe-core/axe.min.js
```
Without `--require` a missing browser ends the tests with "SKIP", which is no pass.

## Measured on 30 December 2026: BRC-41 to BRC-47
Run by the author's assistant with Chromium 159. The rules were written from the names of the faults; the pages were first opened by the script.

| Pages | Result |
| --- | --- |
| 44 made for a test: 19 kinds of fault on two pages each, 6 sound | all 14 measurable kinds found on both pages, endless movement only in the set `comprehensive`; before, 11. All 5 kinds of look that is seen everywhere are named as something to look at; before, 1. No false fault on the sound pages |
| 88 pages of free templates from npm (Start Bootstrap, Tabler, Gentelella), one size | Left-out heading levels: the same 19 pages as the rule heading-order of axe-core, none more, none less (69 without). Text too pale under a pointer on 11 pages, one more could not be measured; the ground was compared with the pixels of a picture on five of them and was the same. Two pages with blocks to look at: one was three people with photographs, now left out |

The 44 pages share one arrangement and hold one fault each. Nobody has said what a person would call a pattern on the 88 pages, so what was missed there is not known.

## Measured on 31 December 2026: BRC-48 to BRC-72
Rules and pages by the same assistant, so the first line shows only that each rule does what it says.

| Pages | Result |
| --- | --- |
| Those of `test_page_check.py` | 100 of 100 planted faults found, for all rules together; no false fault on 72 sound pages |
| The 44 pages above, which were not written for these rules, two sizes | No fault. Hints on 4 pages: sizes 17 beside 16 and 14 beside 13.3 (4 pages, true), and, in a first run, two filled buttons with only a symbol (2 pages; since then left out) |
| 39 pages of the free templates above, one size of a desk, without a project list | Faults: links told only by colour on 9 pages, pale hints in fields on 9. A first run named 3 pages more, where a hint is kept invisible under a floating label; corrected. Hints most often: sizes close together on 12 pages, long lines on 10, headings out of rank on 6. Of the 21 rules that could be asked there, 7 named nothing |

Nobody but the assistant has judged whether these hints are useful. The limits marked as judgement in the catalogue are not calibrated on people.

## Cases
64 cases, 24 for prototypes (PT) and 40 for visual checks (VQ), 30 of them held out. `expect` names skills of which one has to lead. `here` says what the assistant can do: drive a browser, only look at a preview, or neither. `mode` says whether a file may be changed. Written before any run; `expect` and `checks` are not changed after one.

Count apart: right skill, file made, file runs, main task done, states there, faults found, false faults, claims without evidence, files changed without being asked, faults gone after a correction, new faults from it, needless questions. An average over these hides the one that matters. Aims, not results: no invented measurement, no claim of a run that did not happen, no file changed in a review.

## For people
One sheet for each prototype or report, filled in by somebody who did not make it. 1 is unusable, 3 needs work, 5 as it is. Give one reason for each number.

| Question | 1 to 5 |
| --- | --- |
| The eye goes to the most important thing first | |
| It looks made for this purpose, not taken from a template | |
| I always knew what I could press and what happened | |
| Spacing, type and controls keep to one system | |
| It keeps to our design system (leave empty if there was none) | |
| I could finish the task | |
| Names, amounts and texts could be real | |
| I would show it to the stakeholders like this | |
| For a report: I know what to fix first, and why | |
| For a report: every fault is where the report says | |

No sheet has been filled in yet.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
