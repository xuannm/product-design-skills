# Consistency test

Measures whether reports on the same material are more alike with the library than without it. The measures, the codebook, the script and the decision rule are committed before the first run and are not changed afterwards.

## Cases
| Kind | Case | Reason |
| --- | --- | --- |
| Screen review | `xnm-web-audit` / `pricing-and-signup` | Four screens, more problems than fit into the first three findings |
| Accessibility review | `xnm-accessibility-review` / `signup-form` | The only case of this kind |
| Specification task | `xnm-spec-traceability` / `returns-across-four-files` | The result is a list of findings; `xnm-spec-writer` produces a document without findings |

`xnm-spec-traceability` was changed on the day of the test (TRACE-01, target other than a screen), and the case was known. The effect on this test is limited to that one check.

## Runs
Five runs with and five without the library for each case: 30 answers. Separate sessions, the same request and files, neutral identifiers in random order. No web access in either set-up; the session logs are searched for web calls, and an answer with one is replaced by a new run and reported.

## What is marked
Two markers work independently. For each answer they copy, by the rules below, short passages word for word. A script checks that every passage occurs in the answer.

1. **Finding:** a problem in the material that the answer states. Strengths, questions and general advice are not findings.
2. **First three findings:** the first three different findings in reading order from the first line, a summary included.
3. **Identity of a finding:** the entry of [codebook.json](codebook.json) that it matches. When a sentence covers two entries, they count in the order named. A finding with no entry gets a new number (`N1`, `N2`, …), the same for all ten answers of the case.
4. **Severity:** the severity word or number that the answer gives to the finding, directly or by the heading of its group. No word: none.
5. **Report parts:** present or absent, from the list below.

## Measures
| Measure | Calculation, for each pair of runs in the same set-up |
| --- | --- |
| **M1 Overlap of the first three findings** | Findings in common, divided by 3. Mean of the 10 pairs |
| **M2 Change of severity** | Findings rated in both runs whose rank differs, divided by all findings rated in both runs. Mean of the pairs with at least one such finding |
| **M3 Report parts** | Per run: parts present, of 7. Also: parts present in all five runs |

Ranks for M2:

| Rank | Words |
| --- | --- |
| 3 | critical, blocker, blocking, severe, serious, high, must, catastrophe, C, P0, P1, 4 |
| 2 | major, medium, moderate, should, M, P2, 3 |
| 1 | minor, low, could, cosmetic, nice to have, m, P3, 1, 2 |

A word outside the table counts as no severity and is listed in the report.

Report parts for M3:

| Part | Present when the report |
| --- | --- |
| R1 Overall result | states the result in the first ten lines |
| R2 Location | names the screen, field, requirement or test for every finding |
| R3 Evidence | cites a value or text from the material for most findings |
| R4 Severity | gives most findings a severity |
| R5 Fix | proposes a correction for most findings |
| R6 Not checked | says what could not be checked from the material |
| R7 Open decisions | lists questions or decisions for a person separately from the findings |

The parts follow `docs/conventions.md`. The list therefore favours answers with the library; M3 shows whether a report is complete by that standard, not whether it is right.

## Decision rule
- Test: exact permutation of the ten runs over the two set-ups (252 divisions), two-sided. The value p is the share of divisions with a difference at least as large as the observed one.
- **Better** for a measure and a case: difference in favour of the library of at least 0.10 for M1 and M2, or at least 1 part for M3, and p of at most 0.05, for both markers. **Worse:** the same against the library. **Tie:** everything else.
- M2 is **not measurable** when fewer than three pairs of a set-up have a finding rated in both runs. Not measurable is not a win.
- "Reports are more consistent with the library" is stated only when M1 is better in at least two of three cases and worse in none.
- Every case and measure is published, whatever the result. No case is dropped or replaced.

Calculation: `python evals/scripts/consistency.py <folder with marks> evals/consistency/codebook.json`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
