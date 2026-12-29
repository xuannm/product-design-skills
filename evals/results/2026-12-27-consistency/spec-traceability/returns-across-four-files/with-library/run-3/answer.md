# Returns: do requirements, screens, tests and changes fit together?

**No, not ready to hand over yet.** Three screens contradict their requirements, two requirements have no screen and no test, and three tests check old rules. Most fixes are small text edits. The real design work is the label failure (REQ-07) and possibly the support route (REQ-09).

On paper, 7 of 9 requirements have both a screen or email and a test. Once you read the content, only REQ-03 and REQ-08 agree all the way through, and REQ-08 has a wording point.

## Fix before Friday

| # | Level | Where | Problem | Fix |
|---|---|---|---|---|
| 1 | Critical | REQ-07 | Label creation can fail, but no screen shows it and no test covers it. | Draw the failure state: message, "Try again", and what happens if it fails again. Add a test (below). |
| 2 | Critical | REQ-09 | Support can start a return, but no screen and no test mention it. | Answer question 1, then link the support tool's screen or move REQ-09 out of this release. |
| 3 | Major | S2, T2 | REQ-02 requires at least 10 characters for "Other". S2 still says "(optional)", although CHG-01 says S2 was updated. T2 expects Next to stay active with empty text, which is the old rule. | S2: "Other: tell us more (at least 10 characters)", plus an error state. Correct T2. |
| 4 | Major | S4 | REQ-05 shows the refund with shipping already deducted. S4 shows the item price and says shipping is "deducted later", so the customer does not see the real amount. T5 is right and would fail on this screen. | Show item price, shipping deducted and the refund total. |
| 5 | Major | S1 | S1 says "30 days after ordering". REQ-01 and CHG-04 count from delivery. T1 is right. | "Return within 30 days after delivery." |
| 6 | Major | T6 | T6 allows 15 minutes. REQ-06 and CHG-02 say 5. A slow email would pass. | Change T6 to 5 minutes. |
| 7 | Major | S4, T4 | REQ-04 sends gift card refunds to a new gift card. S4 and T4 cover only a card payment. | Add the S4 gift card version, for example "Refund to: a new gift card", and a test. |
| 8 | Major | T8 | T8 tests Exchange (REQ-10), which CHG-03 removed from this release. | Remove T8 from this release's test set. |

## Smaller points

| # | Level | Where | Problem | Fix |
|---|---|---|---|---|
| 9 | Minor | S6 | "Track return" serves no requirement and has no test. It also promises a refund "in 3 to 5 days", which no requirement supports. | Add a requirement and a test, or take S6 out. |
| 10 | Minor | S5 | "The label is in your inbox" may be untrue for up to 5 minutes, and always if the label fails. "Your return is on its way" appears before the customer has sent the parcel. | "Return registered. We'll email your label within 5 minutes." Show it only when label creation has not failed. |
| 11 | Minor | S1 | REQ-08 asks for the reason. S1 says final sale items are greyed out, but not plainly that this is why they cannot be returned. | Put "Final sale: cannot be returned" on each such item. |
| 12 | Minor | S3 | "Up to 3" photos is a limit that REQ-03 does not contain. | Confirm the limit and add it to REQ-03, or remove it. |

## The full picture

| Requirement | Screen or email | Test | Change log | Result |
|---|---|---|---|---|
| REQ-01 30 days after delivery | S1: **wrong** | T1: matches | CHG-04: not carried into S1 | Fix S1 |
| REQ-02 Reason, "Other" text | S2: **wrong** | T2: **wrong** | CHG-01: not carried into S2 or T2 | Fix both |
| REQ-03 Photo if damaged | S3: matches | T3: matches | – | Fits; confirm limit |
| REQ-04 Refund method | S4: card only | T4: card only | – | Gift card missing |
| REQ-05 Refund amount | S4: **wrong** | T5: matches | – | Fix S4 |
| REQ-06 Label email, 5 min | Label email; S5 confirms | T6: **wrong** | CHG-02: not carried into T6 | Fix T6 |
| REQ-07 Label fails | **None** | **None** | – | Missing |
| REQ-08 Final sale | S1: reason unclear | T7: matches | – | Fits; clarify text |
| REQ-09 Support starts return | **None** | **None** | – | Missing |
| REQ-10 Exchange (removed) | None, correct | T8: **left over** | CHG-03: not carried into tests | Remove T8 |

None of the four changes has reached every file.

## Test text you can paste

| Test | Covers | Steps and expected result |
|---|---|---|
| T1, add | REQ-01 | Order delivered exactly 30 days ago: return can start. *(Assumes day 30 counts.)* |
| T2, replace | REQ-02, CHG-01 | Choose Other. Empty or 9 characters: Next stays inactive. 10 characters: Next becomes active. |
| T6, replace | REQ-06, CHG-02 | Email with label arrives within 5 minutes after sending. |
| T9, new | REQ-04 | Order paid by gift card: summary names a new gift card, and the refund goes to one. |
| T10, new | REQ-07 | Label creation fails: customer is told and can try again. The second attempt succeeds: the label email arrives. |
| T11, new | REQ-09 | Support starts a return for a customer. *(Finish after question 1.)* |

T2 assumes Next is blocked, as in T3. An error after pressing Next would also meet REQ-02.

## Questions to settle

1. **Where does support start a return?** If it is in a separate tool, who holds that design, and is it part of Friday's handover?
2. **Which shipping costs are deducted:** the original delivery, the return, or both? REQ-05 does not say, so the amount cannot be built or tested reliably.
3. **Does the customer give a reason per item?** REQ-02 says so, but S2 asks "Why are you returning this?" and the file does not show what happens with several items.
4. **Who has the label email?** Its text is not in the files.
5. **Has legal checked the rules for your markets?** Ask about deducting shipping, and about refusing final sale items that arrive damaged. I have not checked any law.

## What I checked, and what I did not

I checked the ID links with a script and compared the wording by reading. I applied the e-commerce additions for returns. The requirements have no priority, so I treated all nine as mandatory.

**Not checked:** the drawn screens (I only had their texts), other states such as loading or offline, the email itself, and whether any test has been run.

**Suggested order:** settle questions 1 and 2 today, then draw the REQ-07 state, correct S1, S2 and S4, and update the tests. If REQ-07 or REQ-09 cannot be ready by Friday, list it in the handover as open, with an owner and a date.
