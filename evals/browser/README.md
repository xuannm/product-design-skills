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
