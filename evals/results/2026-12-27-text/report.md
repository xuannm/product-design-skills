# Benchmark: 2026-12-27-text

Date of the runs: 2026-12-27. Model: Claude Opus 5.6. Markers: A, B; a marker that is a model is not a person.

| Configuration | Role | What it is |
| --- | --- | --- |
| native | native | the assistant without skills |
| explicit | explicit | the fitting skill named. Development: skills as in release 1.0.2. Held-out: the skills after the change that added the section "The answer" |
| router | router | the library through its command xnm-ask, which chooses the skills; skills as in release 1.0.2 |

## Set: development

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 20 | 20 | 0 | 0 | 0 | 20 | 234 of 236 | 104 of 106 | 1 | none | 2 | 6 of 6 | 4.70 | 466 |
| explicit | 20 | 20 | 0 | 0 | 0 | 20 | 231 of 236 | 103 of 106 | 1 | none | 3 | 6 of 6 | 4.50 | 534 |
| router | 20 | 20 | 0 | 0 | 0 | 20 | 233 of 236 | 103 of 106 | 0 | none | 3 | 6 of 6 | 4.67 | 508 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| explicit | native | 20 | 0 | share of statements met | -0.012 | -0.031 to +0.000 | 0, 18, 2 | no clear difference | = no clear difference |
| explicit | native | 20 | 0 | usable, 1 to 5 | -0.200 | -0.425 to +0.025 | 4, 8, 8 | no clear difference | = no clear difference |
| router | native | 20 | 0 | share of statements met | -0.003 | -0.030 to +0.025 | 1, 17, 2 | no clear difference | = no clear difference |
| router | native | 20 | 0 | usable, 1 to 5 | -0.025 | -0.275 to +0.225 | 5, 8, 7 | no clear difference | = no clear difference |

Agreement of the first two markers on 60 replies: statements 352 of 354, wrong statements 58 of 60, usable 0.25 points apart on average.

## Set: held-out

Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.

| Configuration | Expected | Executed | Failed | Missing | Invalid or duplicate | Graded | Statements met | Critical and high met | Wrong statements | Critical failures | Unsupported claims | Clean cases without false alarm | Usable, 1 to 5 | Words (not tokens) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| native | 20 | 20 | 0 | 0 | 0 | 20 | 229 of 240 | 102 of 104 | 0 | none | 15 | 10 of 10 | 4.55 | 532 |
| explicit | 20 | 20 | 0 | 0 | 0 | 20 | 240 of 240 | 104 of 104 | 0 | none | 12 | 10 of 10 | 4.47 | 622 |
| router | 20 | 20 | 0 | 0 | 0 | 20 | 234 of 240 | 102 of 104 | 0 | none | 9 | 10 of 10 | 4.58 | 552 |

### Comparison

| New | Old | Cases in common | Left out | Measure | Difference | Interval | Better, level, worse | This measure | Overall |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| explicit | native | 20 | 0 | share of statements met | +0.046 | +0.017 to +0.081 | 6, 14, 0 | no clear difference | = no clear difference |
| explicit | native | 20 | 0 | usable, 1 to 5 | -0.075 | -0.375 to +0.225 | 5, 6, 9 | no clear difference | = no clear difference |
| router | native | 20 | 0 | share of statements met | +0.022 | -0.007 to +0.054 | 4, 15, 1 | no clear difference | = no clear difference |
| router | native | 20 | 0 | usable, 1 to 5 | +0.025 | -0.250 to +0.300 | 8, 6, 6 | no clear difference | = no clear difference |

Agreement of the first two markers on 60 replies: statements 359 of 360, wrong statements 60 of 60, usable 0.20 points apart on average.

## Per skill

| Skill | Class | Rests on |
| --- | --- | --- |
| xnm-behavior-analytics-review | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-business-rules-decision-model | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-color-system | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-component-spec | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-consistency-checker | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-data-visualization-design | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-design-benchmark-research | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-design-build-parity | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-design-decision-record | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-design-system-governance | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-design-system-lint | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-discovery-plan | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; explicit against native; fewer than 3 cases |
| xnm-domain-model | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-ecommerce-pack | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-fintech-pack | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-health-pack | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-ideation | Helps in some conditions | 3 cases (2 held-out, 1 other): better 2, level 0, worse 1; explicit against native |
| xnm-input-and-gesture-design | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-interaction-flow-design | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-journey-map-service-blueprint | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; explicit against native; fewer than 3 cases |
| xnm-navigation-review | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-nonfunctional-requirements | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; explicit against native; fewer than 3 cases |
| xnm-notification-design | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-onboarding-design | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; explicit against native; fewer than 3 cases |
| xnm-pattern-library | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-prioritization | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-privacy-pack | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-responsive-adaptive-design | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-rtl-ltr-bidi-review | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-search-ux-review | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-survey-design | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-theming-multibrand | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-translation | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 0, worse 1; explicit against native; fewer than 3 cases |
| xnm-typography-system | Not evaluated | 1 case (1 held-out, 0 other): better 1, level 0, worse 0; explicit against native; fewer than 3 cases |
| xnm-user-interviews | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-ux-strategy | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-workshop-plan | Not evaluated | 1 case (0 held-out, 1 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
| xnm-writing-review | Not evaluated | 1 case (1 held-out, 0 other): better 0, level 1, worse 0; explicit against native; fewer than 3 cases |
