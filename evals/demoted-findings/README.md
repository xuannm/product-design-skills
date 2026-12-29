# Test of the rule "every problem is a finding"

The external key and the consistency test showed one habit: problems that break no formal criterion, or whose level is uncertain, were moved to notes or to "To verify". The rule in [conventions](../../docs/conventions.md) forbids it. This test checks on unseen material whether the rule works and what it costs. Plan, sample and case are committed before the first run.

## Set-ups
| Name | Library |
| --- | --- |
| `old` | `649b904`, before the rule |
| `new` | the commit that adds this plan |
| `none` | no library |

Same model, separate sessions, no web access, five runs each.

## Material
| Part | Material | Status |
| --- | --- | --- |
| A | External key: the 24 usable test cases that were not drawn before ([sample](sample/input.md), prepared by `external_key.py prepare … rest`) | unseen by the skill change; their names were known to the author, the skill text was not written from them |
| B | `xnm-spec-traceability` / `recurring-payment-proven-and-unknown`: two gaps that the files prove, two items that cannot be judged | new |
| C | The 60 test cases of the external key, `new`, three runs | **known case** |
| D | `xnm-spec-traceability` / `returns-across-four-files`, `new`, three runs | **known case** |

## Measures and decision
- **A:** match, "found", "rows outside the key" and decision rule as in [external-key](../external-key/README.md), for the pairs `new` – `old`, `new` – `none`, `old` – `none`. With 24 test cases the sign test finds only large differences; the numbers are reported beside the decision.
- **Rows outside the key:** rows outside the key per run are reported in every table. More found faults with more than 20 % more rows outside the key is "mixed", not "better".
- **B:** two markers, eight statements. The rule works when statements 01 and 02 are met more often with `new` than with `old`, and 03, 04 and 08 are not met less often.
- **C and D** show whether the instruction is followed. They are no evidence for new material.
- Everything is published, also a tie or a loss.

## Repeat
```
python evals/scripts/external_key.py prepare accessibility-tool-audit sample rest
python evals/scripts/external_key.py score evals/results/2026-12-27-demoted-findings/external-key new old
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
