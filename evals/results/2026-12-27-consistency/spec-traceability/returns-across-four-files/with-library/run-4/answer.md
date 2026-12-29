# Returns v1.3: requirements, screens, tests and changes

**Not ready to hand over yet.** Two requirements have no screen and no test, three screens and two tests contradict the requirements, and one test covers a feature you removed. Most fixes are text edits. The real work is label failure (REQ-07) and support-started returns (REQ-09).

On paper 7 of 9 requirements have both a screen or email and a test. Reading the content, only REQ-03 (damage photo) fits everywhere with nothing open.

## Fix before Friday

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | TRACE-01, TRACE-06 | Critical | REQ-07 | No screen or state for a failed label, and no test. S5 has only the success text. | No row in screens.csv or tests.csv names REQ-07 | Draw the failure state with a retry. Add the test below. | Confirmed |
| 2 | TRACE-01 | Critical | REQ-09 | Support can start a return, but nothing shows where, and no test covers it. | No row names REQ-09 | Name the support tool or screen and add a test, or move REQ-09 out of this release (question 1). | Confirmed gap |
| 3 | TRACE-07 | Major* | S1 Choose items | The screen counts from the order; the requirement counts from delivery. Customers could think they are too late when they are not. CHG-04 did not reach the screen. | S1 "after ordering"; REQ-01 "after delivery" | "Return within 30 days after delivery." | Confirmed |
| 4 | TRACE-07 | Major* | S2 Reason | The text for "Other" is still optional on screen, although CHG-01 says S2 was updated. | S2 "(optional)"; REQ-02 "at least 10 characters" | "Other: tell us more (at least 10 characters)". Check whether the export or the design is out of date. | Confirmed |
| 5 | TRACE-07 | Major* | S4 Summary | The customer sees the item price, not the refund they will get. | S4 "Shipping costs are deducted later"; REQ-05 wants the amount with shipping deducted, before sending | Show item price, shipping deduction and final refund. T5 is already right and would fail against S4. | Confirmed |
| 6 | – | Major | T2 | The test expects the old behaviour, so a correct build fails it. | T2 "Next stays active" with empty text; REQ-02, CHG-01 | Replace with the version below. | Confirmed |
| 7 | – | Major | T6 | The test uses the old limit, so an email after 12 minutes would pass. | T6 "15 minutes"; REQ-06 and CHG-02 "5 minutes" | Change to 5 minutes. | Confirmed |
| 8 | – | Major | T8 | It tests Exchange, which is no longer in the release. | CHG-03 removed REQ-10 | Remove T8 from this release's tests. Do not reuse its ID. | Confirmed |
| 9 | TRACE-06 | Major | REQ-04: S4, T4 | The gift card case is neither drawn nor tested. | S4 and T4 cover only a card | Add an S4 variant, "Refund to: a new gift card", and a test. | Confirmed |

\* The checklist rates a text mismatch as Minor. I raised these because each tells the customer a different rule or amount.

## Smaller points

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 10 | TRACE-04 | Minor | S6 Track return | No requirement asks for this screen, and its "3 to 5 days" promise has no source or test. | "serves" is empty | Add a requirement and a test, or remove S6 (question 2). | Confirmed |
| 11 | – | Minor | S5 Sent | It says the label is already in the inbox, but the email may take 5 minutes. "On its way" may also sound as if the parcel has shipped. | S5; REQ-06 | "Return request sent. We'll email your label within 5 minutes." | Inferred |
| 12 | – | Minor | S1, REQ-08 | S1 says final sale items are greyed out. It is unclear whether the reason appears by the item. | S1 text; T7 "reason is shown" | Show "Final sale: cannot be returned" on the item. | To verify in the design |
| 13 | – | Minor | T1 | It would miss the old order-date rule if the order and delivery dates are close. Day 30 is untested. | T1 gives no order date | Use the version below. | Confirmed |
| 14 | – | Minor | S3 Photo | The limit of 3 photos is only on the screen. | S3 "up to 3"; REQ-03 "at least one" | Add the limit to REQ-03 and test a fourth photo. | Confirmed |

## Matrix

| Requirement | Screen or email | Test | Result |
|---|---|---|---|
| REQ-01 Return window | S1: old rule | T1: right, incomplete | Drift |
| REQ-02 Reason | S2: old rule | T2: old rule | Drift |
| REQ-03 Damage photo | S3 | T3 | OK |
| REQ-04 Refund method | S4: card only | T4: card only | Gift card missing |
| REQ-05 Refund amount | S4: contradicts | T5: right | Drift |
| REQ-06 Label email | Email (text not supplied), S5 | T6: old limit | Drift |
| REQ-07 Label failure | None | None | Missing |
| REQ-08 Final sale | S1: reason unclear | T7 | To verify |
| REQ-09 Support starts return | None | None | Missing |

| Change | Requirement | Screen | Test |
|---|---|---|---|
| CHG-01 "Other" text | Updated | **S2 not updated** | **T2 not updated** |
| CHG-02 5 minutes | Updated | No time shown | **T6 not updated** |
| CHG-03 Exchange removed | Removed | None left | **T8 still there** |
| CHG-04 From delivery | Updated | **S1 not updated** | T1 fits, but see #13 |

## Test text to paste

New IDs continue from T8.

| ID | Covers | Steps and expected result |
|---|---|---|
| T1 | REQ-01 | Ordered 40 days ago, delivered 29 days ago: return can start. Delivered 30 days ago: it can start. Delivered 31 days ago: it cannot. |
| T2 | REQ-02 | Choose Other. Empty or 9 characters: Next stays inactive. 10 characters: Next becomes active. |
| T6 | REQ-06 | Send a return: the email with the label arrives within 5 minutes. |
| T9 | REQ-07 | Make label creation fail: the customer is told and can try again. When the retry works, the label email arrives. |
| T10 | REQ-04 | Order paid by gift card: the summary names a new gift card, and the refund goes to a new gift card. |
| T11 | REQ-09 | Support starts a return for a customer: the return is created. *Complete once question 1 is answered.* |

The day-30 result assumes "within 30 days" includes day 30.

## Questions for you

1. **REQ-09:** is support's part in this release, and in which tool? If it is out, remove it from v1.3 and log the change.
2. **S6:** is tracking in scope, and who confirmed "3 to 5 days"?
3. **REQ-05:** which shipping costs are deducted: the original delivery, the return, or both? The S4 text and T5 depend on it.
4. **REQ-04:** what happens when an order was paid partly by gift card and partly by card?
5. **REQ-06:** who holds the text of the label email? It is not in the files.
6. **Which countries does this cover?** Ask legal to check the shipping deduction, the final sale rule and the mandatory reason against local withdrawal rights and rules on faulty goods. This is a risk to check, not a finding of violation.

## What I checked

- **By script:** `trace_check.py` on the IDs in your four files reported 11 gaps. They are the missing links for REQ-07 and REQ-09 (4), S6 without a requirement (1), references to the removed REQ-10 (2), and changes that no test names by ID (4). The REQ-10 reference in the change log is expected. The last four only mean that your tests do not cite change IDs.
- **By reading:** every contradiction in text, limits and behaviour. A script cannot see these.
- **Not checked:** the actual designs, the working build, the email and accessibility. I had only the screen texts. Your files do not mark requirements as mandatory or optional, so I treated all nine as mandatory.
- **Method:** the `spec-traceability` skill with the e-commerce pack.

**Suggested order:** settle questions 1 to 3, correct S1, S2, S4, T2, T6 and T8, then draw the label failure and gift card states. I can recheck the updated files before you hand over.
