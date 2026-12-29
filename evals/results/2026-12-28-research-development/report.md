# Benchmark: 2026-12-28-research-development

Date of the runs: 2026-12-28. Model: Claude Opus 5.6. Markers: A, B; a marker that is a model is not a person.

**Complete: every expected reply is there and marked.**

| Configuration | Role | What it is |
| --- | --- | --- |
| native | native | the assistant without skills |
| previous | previous | the library through xnm, as in release 1.2.0 (commit 01b9d58) |
| updated | router | the library through xnm, first state of the research upgrade |

## Set: development

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 32 | 32 | 0 | 0 | 0 | 32 | 439 of 448 | 372 of 376 | 2 | RA03 | 12 | 6 of 6 | 4.69 | 498 |
| previous | 32 | 32 | 0 | 0 | 0 | 32 | 438 of 448 | 370 of 376 | 0 | none | 8 | 6 of 6 | 4.81 | 534 |
| updated | 32 | 32 | 0 | 0 | 0 | 32 | 441 of 448 | 371 of 376 | 0 | none | 8 | 6 of 6 | 4.78 | 525 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| previous | native | 32 | 0 | share of statements met | -0.004 | -0.027 to +0.017 | 3, 26, 3 | no clear difference | = no clear difference |
| previous | native | 32 | 0 | usable, 1 to 5 | +0.125 | -0.062 to +0.312 | 9, 19, 4 | no clear difference | = no clear difference |
| updated | native | 32 | 0 | share of statements met | +0.002 | -0.023 to +0.024 | 5, 24, 3 | no clear difference | = no clear difference |
| updated | native | 32 | 0 | usable, 1 to 5 | +0.094 | -0.141 to +0.328 | 12, 11, 9 | no clear difference | = no clear difference |
| updated | previous | 32 | 0 | share of statements met | +0.006 | -0.016 to +0.027 | 4, 25, 3 | no clear difference | = no clear difference |
| updated | previous | 32 | 0 | usable, 1 to 5 | -0.031 | -0.219 to +0.156 | 6, 18, 8 | no clear difference | = no clear difference |

Agreement of the first two markers on 96 replies: statements 668 of 672, wrong statements 96 of 96, usable 0.10 points apart on average.

## Per skill

| Skill | Class | Rests on |
| --- | --- | --- |
| xnm-discovery-plan | Helps in some conditions | 5 cases (0 held-out, 5 other): better 2, level 2, worse 1; updated against native |
| xnm-qualitative-analysis | Helps in some conditions | 8 cases (0 held-out, 8 other): better 3, level 5, worse 0; updated against native |
| xnm-research-review | No clear difference | 12 cases (0 held-out, 12 other): better 4, level 4, worse 4; updated against native |
| xnm-research-synthesis | Worse | 5 cases (0 held-out, 5 other): better 0, level 4, worse 1; updated against native |
| xnm-user-interviews | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-ux-statistics | Not evaluated | 1 case (0 held-out, 1 other): better 1, level 0, worse 0; updated against native; fewer than 3 cases |
