# Six skills that had been worse than none, and motion

1 January 2027. In the runs of December these six had more cases below "no skill" than above it: research review, statistics, forms, states and feedback, data visualisation, component specification. Most of those cases lay near the upper limit and were decided by one statement, and the skills have changed much since. So first release 1.9.0 was tried again on new tasks, then only what still lost was changed.

Eighteen invented tasks, eight in Vietnamese and ten in English; requests and criteria ([tasks.json](tasks.json)) were written before the first run. Each answer came from a session that saw one skill or none, with one to three tasks; two other sessions marked and ranked them without knowing which was which. All sessions are the same model. What they were told: [instructions.md](instructions.md).

## Round 1: release 1.9.0 against no skill
Two tasks for each skill, two readers: four preferences.

| Skill | Release preferred | Statements met, release · none | Led to |
|---|---|---|---|
| `xnm-component-spec` | 4 of 4 | 99 % · 89 % | nothing changed |
| `xnm-data-visualization-design` | 4 of 4 | 94 % · 88 % | nothing changed, see round 2 |
| `xnm-states-and-feedback-design` | 4 of 4 | 100 % · 88 % | nothing changed |
| `xnm-research-review` | 3 of 4 | 98 % · 87 % | nothing changed |
| `xnm-ux-statistics` | 3 of 4 | 100 % · 100 % | nothing changed |
| `xnm-form-design` | **0 of 4** | 96 % · 96 % | changed: it described forms in tables where the other answer drew every screen |

## Round 2: changed skills on new tasks
| Skill, tasks | Order of the two readers | Led to |
|---|---|---|
| Forms, 2 | changed first in all 4; the release was second once and third three times | kept |
| Motion, 2 (sheet, list) | changed before the release in all 4; before no skill in the list, behind it in the sheet | kept, and causes of "slow, jumps, stutters" added |
| Data visualisation, 1 (table) | changed first once, release first once | the change was taken out again |

## Round 3: motion with the causes added
One task (a drawer), against no skill: one reader each way; 98 % against 86 % of the statements. Both named causes that were missing in the table; they stand in it now, and that last wording was not run.

Answers and marks: round [1](answers-round-1.json) and [its marks](marks-round-1.json), [2](answers-round-2.json) and [marks](marks-round-2.json), [3](answers-round-3.json) and [marks](marks-round-3.json).

## What this does not show
- One answer for each task and version, two tasks or fewer for a skill, one model, no person as judge. A preference of 4 of 4 comes from two tasks, not four.
- The criteria were written by the session that later changed the skills, so they may favour what the library cares about.
- Nothing was built: no form was filled in and no movement ran.
- The class in the table [coverage](../../coverage.md) still comes from the December runs, which were marked by other rules, and says "Worse" for the six. Its column "Tried again" counts the preferences of this page from the marks ([retest.json](retest.json)).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
