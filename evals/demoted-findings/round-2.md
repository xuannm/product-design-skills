# Round 2: two limits on the rule

The rule "Every problem is a finding" made reports longer, and one additional row in six was a duplicate or too small to act on ([result](../results/2026-12-27-demoted-findings/README.md)). Two limits were added to it in `xnm-accessibility-review` and `xnm-spec-traceability`:

- one fault, one row: a second consequence of the same fault goes into the same row;
- an observation is left out when no user can be named for whom the fix changes anything.

This test asks whether the limits remove such rows without losing faults. Plan, sample and the changed skills are committed before the first run.

## Set-ups
| Name | Library |
| --- | --- |
| `old` | `779209d`, the rule without the two limits |
| `new` | the commit that adds this plan |
| `none` | no library |

Same model, separate sessions, no web access, five runs each, the request of [prompt.md](prompt.md).

## Material
24 fragments from the test cases of the [ACT Rules Community Group](https://github.com/act-rules/act-rules.github.io), commit `9741a95`, W3C Software and Document License ([notice](LICENSE-W3C)). No version of the skills was tested on them or written from them. `evals/scripts/act_key.py` draws one failed example of each of 24 rules at random (seed 20261229) from the 52 atomic rules about WCAG that have a usable one. [excluded.csv](sample-2/excluded.csv) lists the 17 rules without. HTML comments are removed; nothing else is changed. The key is the name of the rule and the group's own description of the example.

The two limits speak in general terms. They were written from the rows of round 1 and before these fragments were drawn. The fragments are harder and more technical than those of round 1; numbers of the two rounds are not compared.

## Measures and decision
1. **Found**, rows outside the key and the decision for each pair of set-ups: as in [external-key](../external-key/README.md).
2. **Rows outside the key:** classes, markers and condition of [rows-outside](rows-outside.md), unchanged. The condition holds when for **both** markers at least 80 % of the rows of `new` are "real" and `new` has no more "not supported" rows per run than `none`.
3. **The limits work** when, for both markers, `new` has a smaller share of "duplicate" and "too small" rows than `old`, and `new` is not "worse" than `old` in measure 1.

If the condition of measure 2 is met, the rule qualifies for the other skills with a findings table; the author decides whether it is extended. If it is not met, nothing is extended. The condition is not lowered. The result is published in every case.

## Limitation known before the run
The test cases are public. The model may know them from its training; this affects all set-ups.

## Repeat
```
git clone https://github.com/act-rules/act-rules.github.io && git -C act-rules.github.io checkout 9741a95ebe8921d568d1b69af73c1a2ed02532ef
python evals/scripts/act_key.py act-rules.github.io evals/demoted-findings/sample-2
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
