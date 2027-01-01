# Benchmark: 2026-12-30-less-to-read

Date of the runs: 2026-12-30. Model: Claude Opus 5.6. Markers: A, B; a marker that is a model is not a person.

**Complete: every expected reply is there and marked.**

| Configuration | Role | What it is |
| --- | --- | --- |
| native | native | the assistant without skills |
| longer | previous | the named skill before the texts were shortened, commit a94b9eb |
| shorter | explicit | the named skill after it, commit 0ca64b3 |

## Set: held-out

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 22 | 22 | 0 | 0 | 0 | 22 | 355 of 368 | 242 of 246 | 0 | none | 4 | 4 of 4 | 4.57 | 947 |
| longer | 22 | 22 | 0 | 0 | 0 | 22 | 359 of 368 | 239 of 246 | 0 | none | 3 | 4 of 4 | 4.75 | 977 |
| shorter | 22 | 22 | 0 | 0 | 0 | 22 | 354 of 368 | 242 of 246 | 0 | none | 3 | 4 of 4 | 4.64 | 1028 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| shorter | longer | 22 | 0 | share of statements met | -0.015 | -0.039 to +0.008 | 2, 16, 4 | no clear difference | = no clear difference |
| shorter | longer | 22 | 0 | usable, 1 to 5 | -0.114 | -0.318 to +0.068 | 3, 13, 6 | no clear difference | = no clear difference |
| shorter | native | 22 | 0 | share of statements met | -0.002 | -0.035 to +0.029 | 5, 14, 3 | no clear difference | = no clear difference |
| shorter | native | 22 | 0 | usable, 1 to 5 | +0.068 | -0.204 to +0.318 | 7, 10, 5 | no clear difference | = no clear difference |
| longer | native | 22 | 0 | share of statements met | +0.013 | -0.007 to +0.035 | 4, 17, 1 | no clear difference | = no clear difference |
| longer | native | 22 | 0 | usable, 1 to 5 | +0.182 | -0.023 to +0.409 | 8, 11, 3 | no clear difference | = no clear difference |

Agreement of the first two markers on 66 replies: statements 548 of 552, wrong statements 66 of 66, usable 0.21 points apart on average.

## Per skill

| Skill | Class | Rests on |
| --- | --- | --- |
| xnm-component-spec | Worse | 3 cases (3 held-out, 0 other): better 0, level 2, worse 1; shorter against native |
| xnm-data-visualization-design | No clear difference | 3 cases (3 held-out, 0 other): better 0, level 3, worse 0; shorter against native |
| xnm-design-workflows | Helps in some conditions | 4 cases (4 held-out, 0 other): better 3, level 0, worse 1; shorter against native |
| xnm-form-design | Worse | 3 cases (3 held-out, 0 other): better 0, level 0, worse 3; shorter against native |
| xnm-research-review | Helps in some conditions | 3 cases (3 held-out, 0 other): better 1, level 2, worse 0; shorter against native |
| xnm-states-and-feedback-design | No clear difference | 3 cases (3 held-out, 0 other): better 0, level 3, worse 0; shorter against native |
| xnm-ux-statistics | Helps in some conditions | 3 cases (3 held-out, 0 other): better 1, level 2, worse 0; shorter against native |
