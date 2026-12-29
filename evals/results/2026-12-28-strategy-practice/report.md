# Benchmark: 2026-12-28-strategy-practice

Date of the runs: 2026-12-28. Model: Claude Opus 5.6. Markers: A, B; a marker that is a model is not a person.

**Complete: every expected reply is there and marked.**

| Configuration | Role | What it is |
| --- | --- | --- |
| native | native | the assistant without skills |
| previous | previous | the library through xnm, release 1.2.1 (commit 009ce30) |
| updated | router | the library through xnm, commit c4dfc92 |

## Set: development

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 43 | 43 | 0 | 0 | 0 | 43 | 330 of 370 | 273 of 286 | 0 | none | 8 | none | 4.66 | 380 |
| previous | 43 | 43 | 0 | 0 | 0 | 43 | 334 of 370 | 276 of 286 | 0 | none | 8 | none | 4.84 | 359 |
| updated | 43 | 43 | 0 | 0 | 0 | 43 | 346 of 370 | 282 of 286 | 0 | none | 5 | none | 4.90 | 365 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| previous | native | 43 | 0 | share of statements met | +0.010 | -0.029 to +0.049 | 9, 29, 5 | no clear difference | = no clear difference |
| previous | native | 43 | 0 | usable, 1 to 5 | +0.174 | +0.012 to +0.337 | 12, 27, 4 | no clear difference | = no clear difference |
| updated | native | 43 | 0 | share of statements met | +0.039 | +0.002 to +0.077 | 10, 31, 2 | no clear difference | = no clear difference |
| updated | native | 43 | 0 | usable, 1 to 5 | +0.233 | +0.093 to +0.384 | 13, 26, 4 | no clear difference | = no clear difference |
| updated | previous | 43 | 0 | share of statements met | +0.029 | -0.004 to +0.067 | 6, 35, 2 | no clear difference | = no clear difference |
| updated | previous | 43 | 0 | usable, 1 to 5 | +0.058 | -0.046 to +0.163 | 7, 32, 4 | no clear difference | = no clear difference |

Agreement of the first two markers on 129 replies: statements 551 of 555, wrong statements 129 of 129, usable 0.08 points apart on average.

## Set: held-out

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 43 | 43 | 0 | 0 | 0 | 43 | 316 of 358 | 252 of 268 | 0 | none | 8 | none | 4.71 | 346 |
| previous | 43 | 43 | 0 | 0 | 0 | 43 | 311 of 358 | 250 of 268 | 0 | none | 2 | none | 4.83 | 358 |
| updated | 43 | 43 | 0 | 0 | 0 | 43 | 338 of 358 | 261 of 268 | 0 | none | 6 | none | 4.87 | 362 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| previous | native | 43 | 0 | share of statements met | -0.020 | -0.062 to +0.019 | 6, 28, 9 | no clear difference | = no clear difference |
| previous | native | 43 | 0 | usable, 1 to 5 | +0.116 | -0.012 to +0.244 | 10, 29, 4 | no clear difference | = no clear difference |
| updated | native | 43 | 0 | share of statements met | +0.056 | +0.011 to +0.102 | 13, 27, 3 | better | ▲ better |
| updated | native | 43 | 0 | usable, 1 to 5 | +0.163 | +0.012 to +0.302 | 14, 23, 6 | no clear difference | ▲ better |
| updated | previous | 43 | 0 | share of statements met | +0.077 | +0.037 to +0.117 | 17, 25, 1 | better | ▲ better |
| updated | previous | 43 | 0 | usable, 1 to 5 | +0.046 | -0.046 to +0.140 | 6, 34, 3 | no clear difference | ▲ better |

Agreement of the first two markers on 129 replies: statements 526 of 537, wrong statements 129 of 129, usable 0.16 points apart on average.

## Per skill

| Skill | Class | Rests on |
| --- | --- | --- |
| xnm-abnormal-case-finder | Helps in some conditions | 3 cases (2 held-out, 1 other): better 2, level 1, worse 0; updated against native |
| xnm-ai-experience-review | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-conversion-review | Not evaluated | 2 cases (1 held-out, 1 other): better 1, level 0, worse 1; updated against native; fewer than 3 cases |
| xnm-data-visualization-design | No clear difference | 4 cases (2 held-out, 2 other): better 0, level 4, worse 0; updated against native |
| xnm-discovery-plan | Helps in some conditions | 7 cases (2 held-out, 5 other): better 3, level 4, worse 0; updated against native |
| xnm-form-design | Worse | 8 cases (4 held-out, 4 other): better 1, level 5, worse 2; updated against native |
| xnm-interaction-flow-design | Helps in some conditions | 21 cases (10 held-out, 11 other): better 6, level 15, worse 0; updated against native |
| xnm-navigation-review | Not evaluated | 2 cases (1 held-out, 1 other): better 0, level 2, worse 0; updated against native; fewer than 3 cases |
| xnm-onboarding-design | No clear difference | 3 cases (1 held-out, 2 other): better 0, level 3, worse 0; updated against native |
| xnm-persona-jtbd | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; updated against native; fewer than 3 cases |
| xnm-research-review | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 0, worse 1; updated against native; fewer than 3 cases |
| xnm-responsive-adaptive-design | Not evaluated | 2 cases (1 held-out, 1 other): better 0, level 2, worse 0; updated against native; fewer than 3 cases |
| xnm-search-ux-review | Helps in some conditions | 7 cases (3 held-out, 4 other): better 3, level 3, worse 1; updated against native |
| xnm-spec-writer | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; updated against native; fewer than 3 cases |
| xnm-states-and-feedback-design | Worse | 7 cases (3 held-out, 4 other): better 0, level 6, worse 1; updated against native |
| xnm-survey-design | Not evaluated | 2 cases (2 held-out, 0 other): better 1, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-ux-metrics-heart | Helps in some conditions | 3 cases (2 held-out, 1 other): better 1, level 2, worse 0; updated against native |
| xnm-ux-strategy | Helps in some conditions | 11 cases (5 held-out, 6 other): better 5, level 6, worse 0; updated against native |
