# Accessibility review, tried again

2 January 2027. The notes of release 1.10.0 say that `xnm-accessibility-review` was "still behind no skill" when a page that is there has to be repaired. Before anything was changed, release 1.11.0 was tried on new tasks. **It is no longer behind; nothing was changed.**

Six invented tasks, four in English and two in Vietnamese: three to find faults (a checkout, a screen described from Figma, a claim for a tender), three to repair code (a country list, a dialog an hour before a demo, a status message and a table). Requests and criteria ([tasks.json](tasks.json)) were written before the first run. Two answers for each task and version. Each session saw the skill or none and answered three tasks; two other sessions marked the pairs without knowing which was which. All sessions are the same model.

| | Release preferred | Tie | No skill preferred | Statements met, release · none |
|---|---|---|---|---|
| Find faults | 7 of 12 | 3 | 2 | 84 of 84 · 82 of 84 |
| Repair a page | 6 of 12 | 3 | 3 | 110 of 112 · 112 of 112 |
| All | **13 of 24** | 6 | 5 | 194 · 194 of 196 |

No reply made a statement it must not make.

**Where the release was better:** repairs in an order, each with its check; what could not be judged from a description; code that sets an error and also clears it. **Where it was weaker:** in one of two answers to the last task it guessed the status code of the server and the direction of the sort, and said so. Seen once; no rule was added for it.

[Answers](answers.json), [marks](marks.json). In a tie the order in `rank` has no meaning: no skill stands first there, so that [retest.json](retest.json) does not count the tie as a preference.

## What this does not show
- That a change of the skill made the difference: the tasks are not those of 1.10.0.
- Much distance: many preferences were narrow, and nearly all statements were met by both.
- That the code works: it was read, not run. No browser and no screen reader was used.
- A judgement by people. The same model wrote the tasks, answered and marked; 24 readings come from six tasks.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
