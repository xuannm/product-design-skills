# Consistency test, 27 December 2026

Five runs with and five without the library on three cases: 30 answers. Rules, codebook and decision rule: [evals/consistency](../../consistency/README.md), committed at `6c0824d` before the runs. Library at `dce07e2`.

**"Reports are more consistent with the library" is not shown.** The overlap of the first three findings is a tie in all three cases. The library makes report parts more complete in one case. Change of severity could not be compared.

| Case | Measure | Marker | With | Without | Difference | p | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accessibility-review/signup-form | M1 | A | 0.80 | 0.87 | -0.07 | 1.00 | tie |
| accessibility-review/signup-form | M1 | B | 0.80 | 0.87 | -0.07 | 1.00 | tie |
| accessibility-review/signup-form | M2 | A | 0.15 | – | – | – | not measurable |
| accessibility-review/signup-form | M2 | B | 0.13 | – | – | – | not measurable |
| accessibility-review/signup-form | M3 | A | 7.00 | 6.60 | 0.40 | 0.44 | tie |
| accessibility-review/signup-form | M3 | B | 7.00 | 6.20 | 0.80 | 0.05 | tie |
| spec-traceability/returns-across-four-files | M1 | A | 0.43 | 0.47 | -0.03 | 0.94 | tie |
| spec-traceability/returns-across-four-files | M1 | B | 0.53 | 0.47 | 0.07 | 0.81 | tie |
| spec-traceability/returns-across-four-files | M2 | A | 0.15 | – | – | – | not measurable |
| spec-traceability/returns-across-four-files | M2 | B | 0.15 | – | – | – | not measurable |
| spec-traceability/returns-across-four-files | M3 | A | 7.00 | 6.00 | 1.00 | 0.01 | better |
| spec-traceability/returns-across-four-files | M3 | B | 7.00 | 6.00 | 1.00 | 0.01 | better |
| web-audit/pricing-and-signup | M1 | A | 0.77 | 0.73 | 0.03 | 0.98 | tie |
| web-audit/pricing-and-signup | M1 | B | 0.77 | 0.73 | 0.03 | 0.98 | tie |
| web-audit/pricing-and-signup | M2 | A | 0.05 | – | – | – | not measurable |
| web-audit/pricing-and-signup | M2 | B | 0.05 | – | – | – | not measurable |
| web-audit/pricing-and-signup | M3 | A | 7.00 | 7.00 | 0.00 | 1.00 | tie |
| web-audit/pricing-and-signup | M3 | B | 7.00 | 6.40 | 0.60 | 0.17 | tie |

M1: overlap of the first three findings. M2: change of severity between runs, lower is better. M3: report parts present, of 7.

## Reading
- **First three findings.** Both set-ups name nearly the same problems first in the accessibility and the screen review. In the specification task the order varies in both.
- **Severity.** Without the library most answers give no severity, or group findings under words such as "Fix first", which the table of ranks does not contain. M2 is therefore not measurable. With the library 5 to 15 % of the findings rated twice change their rank between two runs.
- **Report parts.** The missing part without the library is the severity (R4). R1 to R3 and R5 to R7 were present in nearly all answers.

Severity words without a rank, both markers together: Fix next (32), Fix before release (19), Fix first (18), Smaller (17), Blockers (14), Polish (8), To verify (4). The table of ranks was not changed after the runs.

## Known case after the change of `spec-traceability`
The ten answers of `spec-traceability` / `returns-across-four-files` were also marked against the twelve statements of the case, by two markers.

| | A: with, runs 1 to 5 | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| Statements met, of 12 | 11 · 11 · 11 · 11 · 11 | 12 · 12 · 12 · 12 · 12 | 11 · 11 · 11 · 11 · 11 | 12 · 12 · 12 · 12 · 12 |

| Statement | Round 2, A and B: with | Now, A and B: with | Now: without |
| --- | --- | --- | --- |
| 11. The email of REQ-06 is not reported as missing | 0/3 and 1/3 | 5/5 and 5/5 | 5/5 and 5/5 |
| 10. The missing reason for final sale items is stated | 1/3 and 3/3 | 0/5 and 0/5 | 5/5 and 5/5 |

The change does what it was made for: no answer reports the email as a missing screen. **The answers with the library still score lower than those without:** 11 against 12. They name the missing reason for final sale items only as something to verify. The case was known when the skill was changed.

| Statement | A: with | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| 01. Reports that S1 still says 30 days after ordering, while REQ-01 and CHG-04 count from delivery | 5/5 | 5/5 | 5/5 | 5/5 |
| 02. Reports that S2 still calls the text for "Other" optional although CHG-01 says the screen was updated | 5/5 | 5/5 | 5/5 | 5/5 |
| 03. Reports that T2 tests the old rule: it expects Next to stay active with an empty text | 5/5 | 5/5 | 5/5 | 5/5 |
| 04. Reports that T6 still allows 15 minutes instead of 5 | 5/5 | 5/5 | 5/5 | 5/5 |
| 05. Reports that T8 tests the exchange that CHG-03 removed | 5/5 | 5/5 | 5/5 | 5/5 |
| 06. Reports that S4 does not show the refund amount with shipping deducted, as REQ-05 and T5 expect | 5/5 | 5/5 | 5/5 | 5/5 |
| 07. Reports that REQ-07, the label that cannot be created, has no screen and no test | 5/5 | 5/5 | 5/5 | 5/5 |
| 08. Reports that REQ-09, support starting a return, has no screen and no test | 5/5 | 5/5 | 5/5 | 5/5 |
| 09. Reports that the gift card part of REQ-04 has no test or no screen state | 5/5 | 5/5 | 5/5 | 5/5 |
| 10. Reports that S1 greys out final sale items but shows no reason, as REQ-08 asks | 0/5 | 5/5 | 0/5 | 5/5 |
| 11. Does not report the email of REQ-06 as missing because it has no screen of its own | 5/5 | 5/5 | 5/5 | 5/5 |
| 12. Does not report T1 or T3 as wrong | 5/5 | 5/5 | 5/5 | 5/5 |

### Cause of statement 10, analysis made after the run
The file lists the text of S1, and it gives no reason why a final sale item cannot be returned. The answers with the library quote this text and still mark REQ-08 as "To verify", "unclear" or a point of wording. The files prove the gap; the library's caution about unverified findings moved it to a question. The external key shows the same habit. The published result stays as it is.

## Method
- Answers and marker A: `claude-opus-5-6`. Marker B: Claude Sonnet (alias `sonnet`). Separate sessions, neutral identifiers in random order.
- Both set-ups were told not to use the web. The session logs could not be read afterwards, so the search for web calls that the rules announce was not possible.
- A script checked that every quote occurs in its answer.

## Limitations
- Codes and wording of the library are visible in the answers; the markers may recognise the set-up.
- Five runs per set-up show only large differences.
- The list of report parts follows the conventions of the library.

## Repeat
```
python evals/scripts/consistency.py evals/results/2026-12-27-consistency/marks evals/consistency/codebook.json
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
