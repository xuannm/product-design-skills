# Rows outside the key: are they real?

The external key names one fault for each fragment, so it cannot say whether another row is a real problem or a false alarm. These rules judge the rows outside the key of [part A](../results/2026-12-27-demoted-findings/README.md). They were written after the match with the key was known and before any row was judged.

## Rows
Every row of `external-key-unseen/rows.csv` that neither matcher matched with the key, from all five runs of `new`, `old` and `none`. `evals/scripts/rows_outside.py prepare` writes them in random order (seed 20261228). Two markers, two different models, judge every row in separate sessions.

A marker sees the fragment, the problem and the fix of the row, and the other rows of the same answer for the same fragment. Set-up, run and level are removed, and so is the column with the WCAG criterion, because its wording ("None failed") would show the set-up.

## Classes
The marker takes the first class that applies.

| Class | A row belongs here when |
| --- | --- |
| **not supported** | The fragment contradicts the row, or the row rests on something that the fragment does not show and the row does not say so. A row that names its condition ("if this asks for the user's own number") is supported when the condition is plausible for the fragment |
| **duplicate** | Another row of the same answer for the same fragment reports the same fault with the same fix. A second consequence of one fault is a duplicate; a second fault of the same element is not |
| **too small** | The observation is right, but no user can be named for whom the fix changes anything |
| **real** | The observation is right and the row, or the fragment, shows who is affected and how. It need not break a criterion |

When in doubt between "real" and another class, the marker takes the other class.

## Published
For each set-up and each marker: rows per run and share of the four classes; agreement of the markers and Cohen's kappa; every row with both classes.

## Decision, for both libraries in the same way
Extend the rule "Every problem is a finding" to all skills with a findings table when, for **both** markers,

1. at least 80 % of the rows of `new` are "real", and
2. `new` has no more "not supported" rows per run than `none`.

Otherwise the rule stays in the two tested skills and is taken out of every other skill.

## Repeat
```
python evals/scripts/rows_outside.py prepare evals/results/2026-12-27-demoted-findings/external-key-unseen evals/demoted-findings/sample/input.md <folder>
python evals/scripts/rows_outside.py score <folder>
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
