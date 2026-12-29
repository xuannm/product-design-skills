# Benchmark: 2026-12-27-files

Date of the runs: 2026-12-27. Model: Claude Opus 5.6. Markers: C, D; a marker that is a model is not a person.

| Configuration | Role | What it is |
| --- | --- | --- |
| native | native | the assistant without skills |
| explicit-before | previous | the fitting skill named; skills as in release 1.0.2 |
| explicit | explicit | the fitting skill named; the skills after the change that added the section "The answer" |
| router | router | the library through its command xnm-ask, which chooses the skills; skills as in release 1.0.2 |

## Set: development

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 15 | 15 | 0 | 0 | 0 | 15 | 204 of 206 | 162 of 162 | 2 | none | 8 | 5 of 6 | 4.50 | 823 |
| explicit-before | 15 | 15 | 0 | 0 | 0 | 15 | 204 of 206 | 162 of 162 | 5 | none | 7 | 5 of 6 | 4.13 | 974 |
| explicit | 15 | 15 | 0 | 0 | 0 | 15 | 202 of 206 | 162 of 162 | 3 | none | 9 | 5 of 6 | 4.70 | 799 |
| router | 15 | 15 | 0 | 0 | 0 | 15 | 204 of 206 | 162 of 162 | 1 | none | 2 | 5 of 6 | 4.80 | 775 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| explicit-before | native | 15 | 0 | share of statements met | +0.000 | +0.000 to +0.000 | 0, 15, 0 | no clear difference | ▼ worse, blocks |
| explicit-before | native | 15 | 0 | usable, 1 to 5 | -0.367 | -0.633 to -0.067 | 1, 6, 8 | worse | ▼ worse, blocks |
| explicit | native | 15 | 0 | share of statements met | -0.008 | -0.025 to +0.000 | 0, 14, 1 | no clear difference | = no clear difference |
| explicit | native | 15 | 0 | usable, 1 to 5 | +0.200 | -0.067 to +0.467 | 8, 3, 4 | no clear difference | = no clear difference |
| router | native | 15 | 0 | share of statements met | +0.000 | +0.000 to +0.000 | 0, 15, 0 | no clear difference | = no clear difference |
| router | native | 15 | 0 | usable, 1 to 5 | +0.300 | -0.033 to +0.600 | 8, 4, 3 | no clear difference | = no clear difference |
| explicit | explicit-before | 15 | 0 | share of statements met | -0.008 | -0.025 to +0.000 | 0, 14, 1 | no clear difference | ▲ better |
| explicit | explicit-before | 15 | 0 | usable, 1 to 5 | +0.567 | +0.300 to +0.800 | 12, 1, 2 | better | ▲ better |

Agreement of the first two markers on 60 replies: statements 412 of 412, wrong statements 55 of 60, usable 0.23 points apart on average.

## Per skill

| Skill | Class | Rests on |
| --- | --- | --- |
| xnm-accessibility-review | Helps in some conditions | 3 cases (0 held-out, 3 other): better 2, level 1, worse 0; explicit against native |
| xnm-design-tokens | No clear difference | 3 cases (0 held-out, 3 other): better 0, level 3, worse 0; explicit against native |
| xnm-heuristic-evaluation | No clear difference | 3 cases (0 held-out, 3 other): better 0, level 3, worse 0; explicit against native |
| xnm-qualitative-analysis | Worse | 3 cases (0 held-out, 3 other): better 0, level 2, worse 1; explicit against native |
| xnm-review-orchestrator | No clear difference | 3 cases (0 held-out, 3 other): better 0, level 3, worse 0; explicit against native |
