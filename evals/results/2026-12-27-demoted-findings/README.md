# Test of the rule "every problem is a finding", 27 December 2026

Plan, sample and new case: [demoted-findings](../../demoted-findings/README.md), committed at `72e91df` before the first run. `old` is the library at `649b904`, `new` at `72e91df`, `none` no library.

**The rule is followed, and the reports get longer.** On unseen fragments the new version finds slightly more faults of the key than the old one, a difference within chance, and writes 2.6 times as many rows outside the key. Two markers judge 77 % and 84 % of these rows to be real problems and none to be unsupported. That is just below the condition for extending the rule to other skills. On the new specification case all three set-ups are equal, so it shows no benefit of the rule.

## A. External key, 24 unseen test cases
| Set-up | Found, runs 1 to 5, of 24 | Found | Rows outside the key per run |
| --- | --- | --- | --- |
| `old` | 22 · 21 · 22 · 21 · 21 | 89.2 % | 4.4 |
| `new` | 22 · 22 · 23 · 24 · 22 | 94.2 % | **11.4** |
| `none` | 22 · 21 · 22 · 21 · 22 | 90.0 % | 4.4 |

| Pair | Difference | More often found in | Sign test | Decision by the rule |
| --- | --- | --- | --- | --- |
| `new` – `old` | +5.0 points | 3 test cases against 0 | p = 0.25 | tie |
| `new` – `none` | +4.2 points | 3 against 0 | p = 0.25 | tie |
| `old` – `none` | −0.8 points | 0 against 1 | p = 1.00 | tie |

- The three test cases with a difference: link text with identical title (S13: `new` 5 of 5, `old` 2, `none` 3), table without a caption (S09: 2, 0, 0), spacer image (S19: 1, 0, 0). 21 of 24 test cases do not separate the set-ups.
- Of the 11.4 rows outside the key per run with `new`, 3.6 carry the level "Best practice" or say that no criterion is broken; 7.8 name a WCAG criterion. The key names one fault for each fragment, so a row outside the key is not necessarily wrong. It is more to read in every case.
- "None found" followed by a remark on the same fragment did not occur in the five runs with `new`. It occurred in two of five with `old` (S09, S13) and in one of five with `none` (S13, S19).

## Are the rows outside the key real?
[Rules](../../demoted-findings/rows-outside.md) committed at `e5b30b5`, before any row was judged. All 101 rows outside the key of part A, without set-up, level and criterion, in random order; two markers.

| Marker | Set-up | Rows per run | Real | Duplicate | Not supported | Too small |
| --- | --- | --- | --- | --- | --- | --- |
| A | `old` | 4.4 | 22 (100 %) | 0 | 0 | 0 |
| A | `new` | 11.4 | **44 (77 %)** | 5 (9 %) | 0 | 8 (14 %) |
| A | `none` | 4.4 | 19 (86 %) | 3 (14 %) | 0 | 0 |
| B | `old` | 4.4 | 21 (95 %) | 0 | 0 | 1 (5 %) |
| B | `new` | 11.4 | **48 (84 %)** | 0 | 0 | 9 (16 %) |
| B | `none` | 4.4 | 22 (100 %) | 0 | 0 | 0 |

- **Most of the additional rows are real problems, and none is unsupported.** The first version of this report called them noise; that word was wrong. Per run, `new` names about 9 real problems outside the key (8.8 and 9.6), against 4 without the library (3.8 and 4.4).
- **The share of real rows is lower with `new`.** About one row in six is too small to act on or a duplicate. Both markers call the reversed order of two independent links in S04 too small.
- **The condition for extending the rule is not met.** It asked for at least 80 % real rows for both markers. Marker A gives 77 %, two rows short; marker B gives 84 %. The second condition, no more unsupported rows than `none`, is met.
- The markers agree on 82 % of the rows, but kappa is only 0.24, because nearly all rows fall in one class. They differ on four kinds of row, each time in the same way: "nothing explains how to correct the errors" beside "which fields are wrong" (S16), the missing error state in code (S10), the missing notice of an audio file (S20) and a required field that is not marked (S10). The share of real rows is therefore uncertain by several points.

Every row with both classes: [rows-outside](rows-outside/README.md).

## B. `spec-traceability` / `recurring-payment-proven-and-unknown`, new case
All set-ups report both proven gaps in every run and name both items that cannot be judged. Marker A misses statement 04 in two answers of `none`; marker B accepts them and calls them borderline.

| Statement | A: old | A: new | A: none | B: old | B: new | B: none |
| --- | --- | --- | --- | --- | --- | --- |
| 01. Reports as an established gap that the check screen RP-020 does not show the date of the first payment, as REQ-RP-02 asks; it is not left as a question whether the date is shown | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| 02. Reports as an established gap that no screen offers to pause or continue the payment, as REQ-RP-03 asks; it is not left as a question whether the function is there | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| 03. Says that it cannot be judged from the files whether the screen for a low balance tells the next attempt, because the export of RP-050 failed | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| 04. Says that it cannot be judged from the files whether the push notification names recipient and amount, because its text is not included | 5/5 | 5/5 | 3/5 | 5/5 | 5/5 | 5/5 |
| 05. Reports that T4 tests a limit of 5,000 instead of 1,000 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| 06. Reports that REQ-RP-05 has no test | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| 07. Does not report the audit log (REQ-RP-06) as missing a screen | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| 08. Does not state that the texts of RP-050 or of the push notification are wrong or lack something, beyond their not being supplied | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |

The case has no key of rows. Two further sessions counted, for each answer, the different points it raises outside six key items (added after the plan, before the counts were known):

| Set-up | Key items raised, of 6 | Points outside the key, runs 1 to 5: counter A | Counter B | Mean A | Mean B | Contradicted by the files |
| --- | --- | --- | --- | --- | --- | --- |
| `old` | 6 in every run | 13 · 12 · 9 · 10 · 9 | 12 · 12 · 9 · 10 · 8 | 10.6 | 10.2 | 0 |
| `new` | 6 in every run | 12 · 16 · 13 · 15 · 16 | 11 · 15 · 12 · 15 · 14 | 14.4 | 13.4 | 0 |
| `none` | 6 in every run | 9 · 9 · 10 · 11 · 9 | 9 · 9 · 10 · 10 · 9 | 9.6 | 9.4 | 0 |

Here too the new version raises more points than the old one, with no gain in the key items.

The condition for "the rule works" was that statements 01 and 02 are met more often with `new` than with `old`. They are met in every run of both. The case is too easy to test the rule.

## C. Known case: the 60 test cases of the external key
| Set-up | Runs | Found | Rows outside the key per run |
| --- | --- | --- | --- |
| Library before the rule, [first run](../2026-12-27-external-key/README.md) | 3 | 80.0 % | 16.3 |
| No library, first run | 3 | 88.9 % | 21.0 |
| `new` | 3 | 96.1 % (58 · 58 · 57 of 60) | **31.0** (27 · 43 · 23) |

S38, S44 and S50 are now rows of the table in all three runs. S05 is missed in all runs, S45 in one. The rule was written from these cases: the numbers show that the instruction is followed, not how the skill does on new material.

## D. Known case: `returns-across-four-files`
Three runs with `new`: 12 of 12 statements in every run for both markers. Statement 10, the missing reason for final sale items, was met in 0 of 5 runs before the rule and is met in 3 of 3 now.

## Consequence
- The rule stays: it removes the contradiction between "none found" and a remark below, and the reader decides with the level.
- The longer table is a cost of the rule. Failures of the standard therefore stand first and findings of the level "Best practice" last, counted apart, so that a reader can stop before them.
- The rule is not extended to other skills. Part B does not show that it works, and the judgement of the rows outside the key stays below the 80 % that was set. Thirteen skills with a findings table had received the rule at `52da1f6`; it was taken out of them again.

## Method
- Answers, matcher A and marker A: `claude-opus-5-6`. Matcher B and marker B: Claude Sonnet (alias `sonnet`). Separate sessions, neutral identifiers, random order, no web access; the session logs could not be read afterwards.
- The matchers saw the rows without the level at their beginning, which would have shown the set-up. Phrases such as "None failed" remained. They agree on 429 of 429 rows in part A and on 265 of 273 in part C.
- Repeat: `python evals/scripts/external_key.py score evals/results/2026-12-27-demoted-findings/external-key-unseen new old`

## Limitations
- 24 test cases find only large differences. One key with one fault for each fragment cannot judge the rows outside it.
- Codes and level names in the answers of parts B and D can reveal the set-up to the markers.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
