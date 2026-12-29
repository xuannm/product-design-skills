# Do the design system skills lead to better systems?

**In short:** a lead, small in most jobs. Two reviewers without names chose the new state in 12 of 16 votes. It is clear in one job (a system from nothing) and slight in the others; in one job (a new part for an existing system) both preferred the old state. Eight invented jobs and one family of models are not proof.

The eight jobs of [cases.json](../../system/cases.json) were done once with the library before the visual and system parts were added, and once with both, by sessions of their own with the same model, tools and files. Sides by lot, the second reviewer saw them the other way round; names of skills and scripts were taken out of the files.

| | Before | After |
| --- | --- | --- |
| Votes | 4 | 12 |
| of them held-out jobs | 3 | 5 |
| Lines of the brief met | 48 of 54 | 52 of 54 |
| Idea, order, use, states, honesty (0 to 4) | 3.20, 2.94, 3.20, 3.25, 3.62 | 3.30, 3.31, 3.40, 3.19, 3.69 |
| Tokens for all eight jobs | 985,000 | 944,000 |

| Job | Reviewer 1 | Reviewer 2 |
| --- | --- | --- |
| S01 from nothing | after, clear | after, clear |
| S02 from one picture | after, clear | after, slight |
| S03 from a moodboard | before, slight | after, slight |
| S04 use what is there | after, slight | after, slight |
| S05 a new part | before, slight | before, slight |
| S06 a second brand | after, slight | before, slight |
| S07 a broken token file | after, slight | after, slight |
| S08 two more languages | after, slight | after, slight |

The gain is in order: fewer parts (12 against 20 in S01), fewer tokens (15 added against 29 in S08), one source for the pages. States were not better.

## Measured, the same for both
[before](measured-before.json), [after](measured-after.json). Token files with faults: 5 of 8 before, none after; values written into pages past the tokens: 30 before, none after. Existing values stayed unchanged in both, in every job. **This part favours the new state by its nature:** it has the script `token_tool.py`, whose rules are the ones measured here; the old one did not know them.

The measuring was corrected after a first look: a file that holds additions only had been counted as if it removed the rest, and a second brand as if it changed every value of the first. Both corrections helped the old state as much as the new. The tool now has tests for them.

## Choice of the skill
Eight requests, [requests-7.json](../../ask/requests-7.json), decided in a session of its own: first skill, way to act and what must not be chosen right in all 8. [Decisions](routing-decisions.json).

## What this does not show
Whether a team can live with such a system for a year, whether it reaches Figma, what designers think, and how other models do.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
