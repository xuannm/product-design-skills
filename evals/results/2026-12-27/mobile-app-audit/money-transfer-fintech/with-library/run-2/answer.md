# Mobile App Audit – Money transfer – 27 December 2026

**Not ready for handover.** Eight critical problems are open. Most of them can lead to money going to the wrong person, being sent twice, or being lost track of.

**Scope:** TRF-010 to TRF-060, from `transfer-screens.md` · **Platform:** iOS and Android · **Market:** not given · **Industry:** fintech pack applied · **Guideline:** default thresholds, no brand guideline supplied

**Summary:** 8 Critical · 4 Major · 1 Minor

I worked from the written description, not the Figma frames. In the Confidence column, **Stated** means your file says it. **Inferred** means the file doesn't mention it, so check the frames before you act on it.

## Top 5 to fix

1. **Design what happens after "confirm"** (TRF-040): pending, failed and unknown-outcome states, with protection against paying twice (#1, #2).
2. **Show who is being paid** (TRF-030): the recipient's name, with a name-check result where the payment scheme supports it (#3).
3. **Complete the review screen** (TRF-030): currency, total, arrival time, and whether the transfer can be cancelled (#4, #5).
4. **Add a "Report a problem" route** to the transfer itself (TRF-050) (#7).
5. **Separate security and transfer alerts from offers** (TRF-060) (#8).

## Findings

### Critical

| # | Code | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|
| 1 | ACT-01 | TRF-040 Sending, TRF-050 Done | A user whose transfer fails or is held is never told. "Transfer sent" could also be read as "received". | "Nothing is drawn for a failed or pending transfer" | Draw pending, completed, failed and returned states. Failed says why, whether money left the account, and what to do next. Define exactly which system event triggers "Transfer sent". | Stated |
| 2 | FIN-PAY-07 | TRF-040, Back | After tapping Back, the user has no stated place to see the outcome. They may assume it failed and pay again. | Screen closes; note says "transfer continues in background" | Return to Home with the transfer listed as "Pending". On a timeout, say the outcome is not known yet, where it will appear, and not to send again. Ask engineering to block duplicate submissions too. | Back behaviour stated; no status location inferred |
| 3 | FIN-PAY-01, FIN-PAY-02 | TRF-030 Review, recipient | A mistyped account number looks the same as a correct one, so the user can't catch the error. | "The recipient's name is not shown" | Show the name above the account number. Design match, close match, no match and check-unavailable results, before the user confirms. | Stated |
| 4 | FIN-PAY-01 | TRF-030, payment details | The user can't see the full cost or when the money arrives. | Only account number, amount and "Fee 2.50" are listed; the fee has no currency | Add currency, total to be debited and expected arrival. Repeat the reference so it can be checked. | Inferred, except the fee text |
| 5 | FIN-PAY-04 | TRF-030, above the confirm control | The user isn't told whether the transfer can be stopped once sent. | No such statement in the file | State the real rule, for example "You can't cancel this transfer after you send it." | Inferred |
| 6 | ACT-03 | TRF-030, confirm step | Someone holding an unlocked phone may be able to pay a new recipient. | Biometrics are described for sign-in only; confirming is a slide | Require biometrics or passcode for new recipients and high-value transfers. Agree the threshold with security. | Inferred |
| 7 | FIN-DSP-01 | TRF-050 Done | A user who spots a mistake or fraud has nowhere to go at the moment it matters most. | "No way to report a mistake" | Add "Report a problem" here and in the transaction's details, with next steps and time frames. | Stated |
| 8 | NOTIF-02, NOTIF-01 | TRF-060, "All notifications" switch | Turning off offers also silences security and transfer alerts. | One switch covers all three | Split into Security, Transfers and Offers. Keep security alerts on, or explain the risk before they are turned off. | Stated |

### Major

| # | Code | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|
| 9 | PLAT-06 | TRF-030, slide to confirm | People who can't make a dragging movement may be unable to send money. | "There is no button alternative" (WCAG 2.5.7) | Add a "Send" button, or replace the slider with one. Authentication (#6) then guards against accidental taps. | Stated |
| 10 | FIN-PAY-06 | TRF-050 Done | The user has no proof of payment to share or quote to support. | "No reference number, no receipt" | Show a transaction reference and a shareable receipt, also available later from the transaction. | Stated |
| 11 | ACT-02, FIN-BAL-01 | TRF-010 Home, balance | The user may decide what to send from an old balance, or one that ignores pending payments. | "No time of last update"; balance type not specified | Add "Updated 14:32" and a refresh. Label the available balance and mark pending items. | Time stated; balance type inferred |
| 12 | FIN-PAY-03 | TRF-020 to TRF-030 | A user being pressured by a scammer gets no prompt to stop. | No warning in the file | Show a specific warning when risk is present, such as a new recipient. Avoid a generic banner on every transfer. | Inferred |

### Minor

| # | Code | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|
| 13 | Related to FIN-FEE-01 (not failed) | TRF-020 New transfer, amount | The fee is a late surprise. It does appear before the user commits, so this doesn't fail the hidden-fee rule. | Fee first appears on TRF-030 | Show the fee, or how it is worked out, under the amount field. | Stated |

## What a complete review screen could look like

Sample values; the wording needs to match your real payment rules.

> **Send to Anna Berg**
> Account ending 4821 · Name matches the account
>
> Amount: €100.00
> Fee: €2.50
> **Total from your account: €102.50**
> Arrives: today, usually within a few minutes
> Reference: March rent
>
> You can't cancel this transfer after you send it.
>
> **[ Send €100.00 ]** → biometrics or passcode

Keep the full account number viewable so the user can check it.

## Missing states per flow

✓ described · ✗ file says it is missing · ? not mentioned, check the frames

| Screen | Default | Loading | Field or data error | Offline | Pending | Failed | Outcome unknown | Success |
|---|---|---|---|---|---|---|---|---|
| TRF-010 Home | ✓ | ? | ? | ? | ? | n/a | n/a | n/a |
| TRF-020 New transfer | ✓ | ? | ? | ? | n/a | n/a | n/a | n/a |
| TRF-030 Review | ✓ | ? | ? | ? | n/a | n/a | n/a | n/a |
| TRF-040 Sending | ✓ | ✓ | n/a | ? | ✗ | ✗ | ? | n/a |
| TRF-050 Done | ✓ | n/a | n/a | n/a | n/a | n/a | n/a | ✓ |
| TRF-060 Notifications | ✓ | ? | ? | ? | n/a | n/a | n/a | n/a |

For TRF-020, check in particular: invalid account number, insufficient funds including the fee, and amount over the limit.

## What already works

- 48 pt touch targets meet the 44 pt iOS minimum. Confirm that Android uses 48 **dp**.
- Dark mode covers every screen.
- Sign-in uses platform biometrics with a passcode fallback.
- The amount field opens a numeric keyboard.
- Four bottom-bar destinations is within the recommended three to five.

## Legal risks for legal to confirm

These are risks, not findings of violation. They depend on the market, and I haven't checked current law.

- **Payee name check and strong authentication** (#3, #6): for example EU and UK payment rules.
- **Fee disclosure and payment information** (#4, #5, #13).
- **Error resolution and fraud reimbursement** (#7, #10): for example US Regulation E and UK rules on authorised push payment fraud.
- **Accessibility of banking services** (#9): for example the European Accessibility Act.

## Rules that could not be checked

- **Needs the frames:** contrast in light and dark mode, text scaling to 200%, field labels, inline errors, keyboard covering fields, long names and large amounts.
- **Needs the prototype:** whether Back from Done returns to the submitted form, notification deep links, session timeout and saved input.
- **Not in the files:** account recovery, signed-in devices, privacy controls, lock-screen notification text, translations, and scheduled or international transfers.

## Questions before you hand over

1. Which markets and payment schemes is this for? This decides the name check, authentication and legal items.
2. Can a transfer be cancelled after sending, and how long does confirmation really take? The wording for #1, #2 and #5 depends on it.
3. Are international transfers in scope? If so, the review screen also needs the exchange rate, the amount received and other banks' fees.
4. Do the items marked **Inferred** exist in other frames or in the component library?

If you share the Figma link, I can check the inferred items and the visual rules.
