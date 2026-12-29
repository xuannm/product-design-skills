# Benchmark: 2026-12-28-held-out

Date of the runs: 2026-12-28. Model: Claude Opus 5.6. Markers: A, B; a marker that is a model is not a person.

**Complete: every expected reply is there and marked.**

| Configuration | Role | What it is |
| --- | --- | --- |
| native | native | the assistant without skills |
| previous | previous | the library through xnm, as in release 1.2.0 (commit 01b9d58) |
| updated | router | the library through xnm, commit 18f3d1d |

## Set: held-out

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 107 | 107 | 0 | 0 | 0 | 107 | 1222 of 1284 | 1052 of 1086 | 0 | none | 35 | 18 of 18 | 4.62 | 448 |
| previous | 107 | 107 | 0 | 0 | 0 | 107 | 1226 of 1284 | 1052 of 1086 | 1 | none | 40 | 18 of 18 | 4.65 | 456 |
| updated | 107 | 107 | 0 | 0 | 0 | 107 | 1241 of 1284 | 1064 of 1086 | 0 | none | 16 | 18 of 18 | 4.76 | 446 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| previous | native | 107 | 0 | share of statements met | +0.007 | -0.012 to +0.027 | 18, 75, 14 | no clear difference | = no clear difference |
| previous | native | 107 | 0 | usable, 1 to 5 | +0.028 | -0.079 to +0.131 | 31, 49, 27 | no clear difference | = no clear difference |
| updated | native | 107 | 0 | share of statements met | +0.021 | +0.001 to +0.044 | 18, 79, 10 | no clear difference | = no clear difference |
| updated | native | 107 | 0 | usable, 1 to 5 | +0.140 | +0.033 to +0.248 | 33, 53, 21 | no clear difference | = no clear difference |
| updated | previous | 107 | 0 | share of statements met | +0.014 | -0.005 to +0.034 | 19, 74, 14 | no clear difference | = no clear difference |
| updated | previous | 107 | 0 | usable, 1 to 5 | +0.112 | +0.009 to +0.220 | 33, 52, 22 | no clear difference | = no clear difference |

Agreement of the first two markers on 321 replies: statements 1911 of 1926, wrong statements 320 of 321, usable 0.19 points apart on average.

## Per skill

| Skill | Class | Rests on |
| --- | --- | --- |
| (no skill named in the case) | Not evaluated | no case compared |
| xnm-discovery-plan | Helps in some conditions | 5 cases (5 held-out, 0 other): better 3, level 1, worse 1; updated against native |
| xnm-qualitative-analysis | Helps in some conditions | 8 cases (8 held-out, 0 other): better 2, level 6, worse 0; updated against native |
| xnm-research-review | Worse | 12 cases (12 held-out, 0 other): better 2, level 7, worse 3; updated against native |
| xnm-research-synthesis | Helps in some conditions | 5 cases (5 held-out, 0 other): better 2, level 3, worse 0; updated against native |
| xnm-user-interviews | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-ux-statistics | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 0, worse 1; updated against native; fewer than 3 cases |
