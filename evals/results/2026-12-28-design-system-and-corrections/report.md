# Benchmark: 2026-12-28-design-system-and-corrections

Date of the runs: 2026-12-28. Model: Claude Opus 5.6. Markers: A, B; a marker that is a model is not a person.

**Complete: every expected reply is there and marked.**

| Configuration | Role | What it is |
| --- | --- | --- |
| native | native | the assistant without skills |
| previous | previous | the library through xnm, release 1.2.1 (commit 009ce30) |
| updated | router | the library through xnm, commit ad779a8 |

## Set: development

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 32 | 32 | 0 | 0 | 0 | 32 | 231 of 264 | 176 of 194 | 0 | none | 2 | none | 4.69 | 325 |
| previous | 32 | 32 | 0 | 0 | 0 | 32 | 242 of 264 | 187 of 194 | 0 | none | 2 | none | 4.86 | 345 |
| updated | 32 | 32 | 0 | 0 | 0 | 32 | 244 of 264 | 187 of 194 | 0 | none | 1 | none | 4.89 | 362 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| previous | native | 32 | 0 | share of statements met | +0.037 | -0.010 to +0.087 | 8, 20, 4 | no clear difference | = no clear difference |
| previous | native | 32 | 0 | usable, 1 to 5 | +0.172 | -0.047 to +0.391 | 12, 16, 4 | no clear difference | = no clear difference |
| updated | native | 32 | 0 | share of statements met | +0.043 | -0.007 to +0.098 | 7, 21, 4 | no clear difference | = no clear difference |
| updated | native | 32 | 0 | usable, 1 to 5 | +0.203 | +0.062 to +0.359 | 11, 18, 3 | no clear difference | = no clear difference |
| updated | previous | 32 | 0 | share of statements met | +0.005 | -0.033 to +0.043 | 4, 25, 3 | no clear difference | = no clear difference |
| updated | previous | 32 | 0 | usable, 1 to 5 | +0.031 | -0.094 to +0.172 | 4, 24, 4 | no clear difference | = no clear difference |

Agreement of the first two markers on 96 replies: statements 387 of 396, wrong statements 96 of 96, usable 0.12 points apart on average.

## Set: held-out

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 30 | 30 | 0 | 0 | 0 | 30 | 200 of 224 | 148 of 160 | 0 | none | 2 | none | 4.57 | 287 |
| previous | 30 | 30 | 0 | 0 | 0 | 30 | 210 of 224 | 156 of 160 | 0 | none | 3 | none | 4.75 | 289 |
| updated | 30 | 30 | 0 | 0 | 0 | 30 | 220 of 224 | 160 of 160 | 0 | none | 7 | none | 4.88 | 314 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| previous | native | 30 | 0 | share of statements met | +0.043 | -0.008 to +0.094 | 7, 21, 2 | no clear difference | = no clear difference |
| previous | native | 30 | 0 | usable, 1 to 5 | +0.183 | -0.017 to +0.383 | 9, 17, 4 | no clear difference | = no clear difference |
| updated | native | 30 | 0 | share of statements met | +0.081 | +0.036 to +0.131 | 8, 22, 0 | better | ▲ better |
| updated | native | 30 | 0 | usable, 1 to 5 | +0.317 | +0.117 to +0.517 | 13, 15, 2 | better | ▲ better |
| updated | previous | 30 | 0 | share of statements met | +0.038 | -0.008 to +0.097 | 4, 25, 1 | no clear difference | = no clear difference |
| updated | previous | 30 | 0 | usable, 1 to 5 | +0.133 | -0.017 to +0.283 | 7, 21, 2 | no clear difference | = no clear difference |

Agreement of the first two markers on 90 replies: statements 336 of 336, wrong statements 90 of 90, usable 0.07 points apart on average.

## Per skill

| Skill | Class | Rests on |
| --- | --- | --- |
| xnm-component-spec | Worse | 6 cases (3 held-out, 3 other): better 0, level 5, worse 1; updated against native |
| xnm-concept-to-system | Helps in some conditions | 5 cases (2 held-out, 3 other): better 3, level 0, worse 2; updated against native |
| xnm-design-library-structure | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-design-system-foundations | Helps in some conditions | 4 cases (2 held-out, 2 other): better 4, level 0, worse 0; updated against native |
| xnm-design-system-governance | Helps in some conditions | 7 cases (3 held-out, 4 other): better 2, level 4, worse 1; updated against native |
| xnm-design-system-lint | Not evaluated | 2 cases (1 held-out, 1 other): better 0, level 2, worse 0; updated against native; fewer than 3 cases |
| xnm-design-tokens | Helps in some conditions | 9 cases (5 held-out, 4 other): better 3, level 6, worse 0; updated against native |
| xnm-discovery-plan | No clear difference | 4 cases (1 held-out, 3 other): better 0, level 4, worse 0; updated against native |
| xnm-figma-production | Not evaluated | 2 cases (1 held-out, 1 other): better 0, level 2, worse 0; updated against native; fewer than 3 cases |
| xnm-interaction-flow-design | Helps in some conditions | 6 cases (2 held-out, 4 other): better 1, level 5, worse 0; updated against native |
| xnm-pattern-library | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; updated against native; fewer than 3 cases |
| xnm-qualitative-analysis | No clear difference | 5 cases (2 held-out, 3 other): better 1, level 3, worse 1; updated against native |
| xnm-research-repository | Not evaluated | 2 cases (1 held-out, 1 other): better 1, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-survey-design | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-technical-input-to-design | Not evaluated | 2 cases (2 held-out, 0 other): better 0, level 2, worse 0; updated against native; fewer than 3 cases |
| xnm-theming-multibrand | Helps in some conditions | 3 cases (2 held-out, 1 other): better 1, level 2, worse 0; updated against native |
| xnm-user-interviews | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; updated against native; fewer than 3 cases |
| xnm-ux-statistics | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 0, worse 1; updated against native; fewer than 3 cases |
