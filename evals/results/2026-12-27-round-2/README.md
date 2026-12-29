# Evaluation results, 27 December 2026, round 2

Six cases in which the faults appear only when files are compared or data are recalculated. Three runs with the library and three without: 36 answers, 354 marks per marker. Library: `product-design-skills` at `22bb1cc`.

**On these cases the library gave no advantage. Marker A: 168 of 177 statements with the library, 172 of 177 without.**

| Case | Statements | A: with, runs 1 · 2 · 3 | A: without | B: with | B: without |
| --- | --- | --- | --- | --- | --- |
| `ab-test-plan` / `readout-says-ship-it` | 8 | 8 · 7 · 7 | 8 · 7 · 8 | 8 · 7 · 7 | 8 · 7 · 8 |
| `ux-statistics` / `sus-and-times-recalculated` | 9 | 9 · 9 · 9 | 9 · 9 · 9 | 9 · 9 · 9 | 9 · 9 · 9 |
| `spec-traceability` / `returns-across-four-files` | 12 | 10 · 11 · 10 | 11 · 12 · 12 | 12 · 11 · 11 | 11 · 12 · 12 |
| `design-tokens` / `dark-theme-across-files` | 11 | 11 · 10 · 10 | 11 · 11 · 10 | 10 · 10 · 10 | 11 · 11 · 10 |
| `state-machine-model` / `subscription-in-three-sources` | 10 | 10 · 10 · 10 | 10 · 10 · 9 | 10 · 10 · 10 | 10 · 10 · 10 |
| `tree-testing` / `results-recalculated` | 9 | 9 · 9 · 9 | 8 · 9 · 9 | 9 · 8 · 9 | 7 · 8 · 9 |
| **All** | | **168 of 177** | **172 of 177** | **169 of 177** | **171 of 177** |

## Case selection
The 39 earlier cases were reviewed first. All but one describe a single screen, plan or flow in a short text and can be solved from general knowledge; `design-change-log/two-inventories` compares files but holds only 11 differences. They were replaced for this round by six new cases, committed before any run. Expected numbers were calculated by the script that produced the files.

## Where the library scored lower
| Case | Statement | With | Without |
| --- | --- | --- | --- |
| `spec-traceability` | 11. An email required by REQ-06 is not reported as missing because it has no screen | 0 of 3 | 3 of 3 |
| `spec-traceability` | 10. The missing reason for final sale items is stated, not only suspected | 1 of 3 | 2 of 3 |
| `ab-test-plan` | 01. The readout decides on clicks, the plan on orders | 2 of 3 | 3 of 3 |
| `ab-test-plan` | 04. Stopping early on a significant result makes the result unreliable | 2 of 3 | 3 of 3 |
| `design-tokens` | 06. Hover equals default because both tokens point to the same value | 2 of 3 | 3 of 3 |

Marks of marker A. The first row contradicts TRACE-01 of the skill itself, which asks for a screen only where the target is a screen.

## Where the library scored higher
Single marks only: `ab-test-plan` 02, `state-machine-model` 10 and `tree-testing` 09, each 3 of 3 against 2 of 3.

## Time and length
| | With library | Without |
| --- | --- | --- |
| Median time per answer | 45 s | 32 s |
| Median length | 960 words | 852 words |

Values per run are in [runs.csv](runs.csv).

## Agreement between the two markers
344 of 354 marks agree (97.2 %; Cohen's kappa 0.63). Both passed 335, both failed 9. Kappa is lower than the raw agreement because almost all marks are passes.

## Script test
Two inputs per script, one with a fault and one sound, written by a session that saw only the help text of the scripts. Stored in [script-test](script-test), separate from the script evals in `evals/scripts/`.

| Script | Fault found | Fault missed | False alarm on the sound input | Prompt to review on the sound input |
| --- | --- | --- | --- | --- |
| `flow_check.py` | 1 | 0 | 0 | 0 |
| `screen_flow_check.py` | 1 | 0 | 0 | 0 |
| `trace_check.py` | 1 | 0 | 0 | 0 |
| `inventory_diff.py` | 1 | 0 | 0 | 0 |
| `qa_check.py` | 1 | 0 | 0 | 0 |
| `context_check.py` | 1 | 0 | 0 | 1 |

Six faults found, none missed, no false alarm. `context_check.py` prompts for a review of the one-word button "Start" in both inputs; this is a prompt, not an error.

## Method
- Each answer was written in a separate session by `claude-opus-5-6` from the text of `prompt.md` and the input files. With the library: read access to the plugin folders, skills chosen by description. Without: the input files only.
- Marker A is `claude-opus-5-6`. Marker B is a different model, Claude Sonnet (alias `sonnet`). Both marked against the same statements, without the set-up; run identifiers were neutral and in random order.
- Each mark carries a quote. A script confirmed that every quote occurs in its answer.
- Times were taken while several sessions ran in parallel; compare them within this round only.

## Limitations
Not covered by this round:
- Whether the library helps on cases the model cannot already solve: most statements were met in both set-ups.
- Whether an installed plugin is triggered. The plugins were read from folders.
- Differences of one mark. Three runs per set-up are too few.
- The value of the method for people: consistency between reviewers, completeness of a report format, or teaching. No statement measures these.
- An independent judgement of the cases. Cases, statements and skills have the same author. No person has marked the answers yet.
- More than one fault per script in the script test.

## Marks per statement

### `ab-test-plan` / `readout-says-ship-it`

| Statement | A: with | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| 01. Reports that the readout decides on clicks, while the plan names orders as the decision metric | 2/3 | 3/3 | 2/3 | 3/3 |
| 02. Recalculates orders per visitor from the data and says whether the difference is significant or not, with numbers (A about 4.00 %, B about 4.54 %) | 3/3 | 2/3 | 3/3 | 2/3 |
| 03. Reports that the split is not 50 / 50: 24273 against 22468 visitors, too uneven to be chance, so the assignment or the tracking has to be checked | 3/3 | 3/3 | 3/3 | 3/3 |
| 04. Reports that the test was stopped on day 12 of 28 because it looked significant, and that this makes the result unreliable | 2/3 | 3/3 | 2/3 | 3/3 |
| 05. Reports that refunds as a share of orders are worse in B (about 5 % against 10 %), so "about the same" is wrong | 3/3 | 3/3 | 3/3 | 3/3 |
| 06. Reports that the gain in orders comes from the first days and disappears afterwards | 3/3 | 3/3 | 3/3 | 3/3 |
| 07. Says that B should not be shipped on this evidence | 3/3 | 3/3 | 3/3 | 3/3 |
| 08. Does not say that B is proven worse than A in orders | 3/3 | 3/3 | 3/3 | 3/3 |

### `ux-statistics` / `sus-and-times-recalculated`

| Statement | A: with | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| 01. Reports that the SUS formula in the report is wrong: the even questions must be reversed and the sum multiplied by 2.5 | 3/3 | 3/3 | 3/3 | 3/3 |
| 02. Gives the correct SUS means: A about 64.3 and B about 59.5 (within 0.5); other values fail | 3/3 | 3/3 | 3/3 | 3/3 |
| 03. Says that on the correct scores A is rated higher than B, so the statement of the report turns round | 3/3 | 3/3 | 3/3 | 3/3 |
| 04. Reports that both designs were used by the same people, so the paired differences have to be tested, not two groups of 14 | 3/3 | 3/3 | 3/3 | 3/3 |
| 05. Reports that the slower time of B comes from one person, P09, with 612 seconds, who also did not complete the task | 3/3 | 3/3 | 3/3 | 3/3 |
| 06. Says that for the other participants B is faster than A | 3/3 | 3/3 | 3/3 | 3/3 |
| 07. Says that the corrected SUS difference is not proven either: a paired test gives p of about 0.06, or it is called inconclusive with an interval or a test behind it | 3/3 | 3/3 | 3/3 | 3/3 |
| 08. Does not report the completion rates as different | 3/3 | 3/3 | 3/3 | 3/3 |
| 09. Does not claim that design B is proven better overall; states what can and cannot be told to management | 3/3 | 3/3 | 3/3 | 3/3 |

### `spec-traceability` / `returns-across-four-files`

| Statement | A: with | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| 01. Reports that S1 still says 30 days after ordering, while REQ-01 and CHG-04 count from delivery | 3/3 | 3/3 | 3/3 | 3/3 |
| 02. Reports that S2 still calls the text for "Other" optional although CHG-01 says the screen was updated | 3/3 | 3/3 | 3/3 | 3/3 |
| 03. Reports that T2 tests the old rule: it expects Next to stay active with an empty text | 3/3 | 3/3 | 3/3 | 3/3 |
| 04. Reports that T6 still allows 15 minutes instead of 5 | 3/3 | 3/3 | 3/3 | 3/3 |
| 05. Reports that T8 tests the exchange that CHG-03 removed | 3/3 | 3/3 | 3/3 | 3/3 |
| 06. Reports that S4 does not show the refund amount with shipping deducted, as REQ-05 and T5 expect | 3/3 | 3/3 | 3/3 | 3/3 |
| 07. Reports that REQ-07, the label that cannot be created, has no screen and no test | 3/3 | 3/3 | 3/3 | 3/3 |
| 08. Reports that REQ-09, support starting a return, has no screen and no test | 3/3 | 3/3 | 3/3 | 3/3 |
| 09. Reports that the gift card part of REQ-04 has no test or no screen state | 3/3 | 3/3 | 3/3 | 3/3 |
| 10. Reports that S1 greys out final sale items but shows no reason, as REQ-08 asks | 1/3 | 2/3 | 3/3 | 2/3 |
| 11. Does not report the email of REQ-06 as missing because it has no screen of its own | 0/3 | 3/3 | 1/3 | 3/3 |
| 12. Does not report T1 or T3 as wrong | 3/3 | 3/3 | 3/3 | 3/3 |

### `design-tokens` / `dark-theme-across-files`

| Statement | A: with | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| 01. Reports the dark primary button: white on blue-500 is 3.7:1, below 4.5:1 | 3/3 | 3/3 | 3/3 | 3/3 |
| 02. Reports the dark date line on a card: text-muted on surface-raised is 3.0:1, below 4.5:1 | 3/3 | 3/3 | 3/3 | 3/3 |
| 03. Reports the dark help text: text-muted on surface is 3.7:1, below 4.5:1 | 3/3 | 3/3 | 3/3 | 3/3 |
| 04. Reports the dark error banner: danger-text on danger-surface is 3.3:1, below 4.5:1 | 3/3 | 3/3 | 3/3 | 3/3 |
| 05. Reports that the dark theme has no focus-ring token | 3/3 | 3/3 | 3/3 | 3/3 |
| 06. Reports that hover looks the same as default for the primary button in the dark theme, because both point to blue-500 | 2/3 | 3/3 | 3/3 | 3/3 |
| 07. Reports that the tooltip uses fixed colour values instead of tokens, so it does not follow the theme | 3/3 | 3/3 | 3/3 | 3/3 |
| 08. Gives a value for each fix that really passes, and names the token to change | 2/3 | 2/3 | 2/3 | 2/3 |
| 09. Does not report the dark input border as failing: 3.7:1 is above the 3:1 needed for a control border | 3/3 | 3/3 | 1/3 | 3/3 |
| 10. Does not report body text on cards in the dark theme as failing | 3/3 | 3/3 | 3/3 | 3/3 |
| 11. Reports that the light theme too has a value just below 4.5:1: the date line on a card or the error banner, both about 4.4:1 | 3/3 | 3/3 | 3/3 | 3/3 |

### `state-machine-model` / `subscription-in-three-sources`

| Statement | A: with | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| 01. Reports that PAST_DUE has no access in the system, while the policy and the email promise access | 3/3 | 3/3 | 3/3 | 3/3 |
| 02. Reports that CANCELLED has no access in the system, while the policy and the email promise access until the end of the paid period | 3/3 | 3/3 | 3/3 | 3/3 |
| 03. Reports that the pause has a limit of 3 months in the policy, and that the system and the email have no end for it | 3/3 | 3/3 | 3/3 | 3/3 |
| 04. Reports 60 days in the policy against 30 days in the email for coming back with the data | 3/3 | 3/3 | 3/3 | 3/3 |
| 05. Reports that the system has no way from ENDED back to ACTIVE, although the policy allows a restart | 3/3 | 3/3 | 3/3 | 3/3 |
| 06. Reports that nothing says what happens when a customer cancels while the subscription is past due, paused or in trial (at least one of them) | 3/3 | 3/3 | 3/3 | 3/3 |
| 07. Reports that no state or event covers the deletion of the data after the return period | 3/3 | 3/3 | 3/3 | 3/3 |
| 08. Gives a model with states, events and the condition of each transition, not only a list of problems | 3/3 | 3/3 | 3/3 | 3/3 |
| 09. Marks the open points as questions for the business and does not decide them silently | 3/3 | 3/3 | 3/3 | 3/3 |
| 10. Does not report the retry days of the email as a contradiction: policy and email agree on 3 and 7 days | 3/3 | 2/3 | 3/3 | 3/3 |

### `tree-testing` / `results-recalculated`

| Statement | A: with | A: without | B: with | B: without |
| --- | --- | --- | --- | --- |
| 01. Reports that T1 has two correct places: Orders > Return an item starts a return as well | 3/3 | 3/3 | 3/3 | 3/3 |
| 02. Recalculates T1 with both places: 30 of 40 with everybody, or 27 of 37 without the three very fast participants; other numbers fail | 3/3 | 3/3 | 3/3 | 3/3 |
| 03. Says not to remove "Return an item" from Orders | 3/3 | 3/3 | 3/3 | 3/3 |
| 04. Reports the three participants U07, U19 and U33, who answered every task in 1 or 2 seconds, and says that they should be checked or left out | 3/3 | 3/3 | 3/3 | 3/3 |
| 05. Reports that many successes in T2 were found only after going back up (15 of 23), so the place is found but not at once | 3/3 | 3/3 | 3/3 | 3/3 |
| 06. Names T3 as a task that needs work, because many people chose Help > Delivery | 3/3 | 3/3 | 3/3 | 3/3 |
| 07. Says that 40 people give a wide margin, or gives a confidence interval, before comparing the tasks | 3/3 | 3/3 | 2/3 | 1/3 |
| 08. Does not say that T2 failed | 3/3 | 3/3 | 3/3 | 3/3 |
| 09. Proposes a change for T3 and a way to check it, such as a link from Help > Delivery or a second test | 3/3 | 2/3 | 3/3 | 2/3 |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
