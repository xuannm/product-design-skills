# Mobile App Audit – Money transfer – 27 December 2026

**Not ready for handover.** The main gap is what happens after the user slides to confirm: failed and pending transfers have no screens, and the user can leave without learning the outcome. The review step also doesn't show who will receive the money.

**Scope:** TRF-010 to TRF-060 (6 screens), from the written description in `transfer-screens.md`. I haven't seen the visual designs.
**Platform:** iOS and Android · **Market:** not stated · **Industry:** fintech pack applied · **Guideline:** none supplied, so default thresholds were used

**Summary:** 8 Critical (1 to verify) · 5 Major (1 to verify) · 0 Minor

## Top 5 to fix

1. **Draw pending, failed and unknown outcomes**, and make it safe to leave the Sending screen (#1, #2).
2. **Show the recipient's name on Review**, with a name check where the payment scheme offers one (#3).
3. **Complete the Review screen**: total, currency, arrival time, and whether the transfer can be cancelled (#4, #5).
4. **Add "Report a problem"**, a reference number and a receipt to the finished transfer (#6, #10).
5. **Split the notification switch**, so turning off offers doesn't turn off security alerts (#7).

The slide-to-confirm control (#9) is rated Major, but fix it before handover too. Some people can't complete a transfer without a button.

## Findings

Confidence: **Stated** means the file says so. **Inferred** means the file doesn't mention it, so it may exist elsewhere. Nothing was measured.

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | ACT-01 | Critical | TRF-040 Sending, TRF-050 Done | A user whose transfer fails or is held has no screen telling them so. "Transfer sent" also doesn't say whether the money has arrived. | "Nothing is drawn for a failed or pending transfer" | Draw the states listed below. Use "sent" only once the bank has accepted the transfer, and never to mean "received". | Stated |
| 2 | FIN-PAY-07, MNV-03 | Critical | TRF-040, Back | Back closes the screen while the transfer continues. The user may think it was cancelled and pay again. | "transfer continues in background" | On leaving, say the transfer is still in progress, where its status will appear, and not to send it again. Show it as pending on Home. Engineering must also block duplicate submissions. | Stated; the repeat payment is a likely consequence |
| 3 | FIN-PAY-01, FIN-PAY-02 | Critical | TRF-030 Review | With only an account number to check, one wrong digit could send money to a stranger unnoticed. | "The recipient's name is not shown" | Show the name above the account number. Where the scheme supports a name check, design match, partial match, no match and check unavailable. | Stated |
| 4 | FIN-PAY-01 | Critical | TRF-030 Review | The user can't confirm the full cost or timing. No total or arrival time is listed, and the fee has no currency. | Lists only account number, amount and "Fee 2.50" | Show amount, fee, total debited, currency and expected arrival together. Repeat the reference the user entered. | Fee text stated; the rest inferred |
| 5 | FIN-PAY-04 | Critical | TRF-030 Review | The user isn't told whether the transfer can be cancelled once sent. | Not mentioned | State the real rule beside the confirm control, for example "You can't cancel this transfer after you send it." | Inferred |
| 6 | FIN-DSP-01 | Critical | TRF-050 Done | Someone who spots a mistake or fraud has no route to act, when speed matters most. | "no way to report a mistake" | Add "Report a problem" here and in the transaction's details, with next steps and time frames. | Stated |
| 7 | NOTIF-02, NOTIF-01 | Critical | TRF-060 Notification settings | Turning off offers also silences security and transfer alerts. | One switch "covers security alerts, transfers and offers" | Separate the three. Keep essential security alerts always on, and make offers independent. | Stated |
| 8 | ACT-03 | Critical, **to verify** | TRF-030 → TRF-040 | Someone holding an unlocked phone may be able to send money. Biometrics are described for sign-in only. | No authentication step described at confirmation | Ask for biometrics or passcode for a new recipient or a high-value transfer. Draw the failed and cancelled authentication states. | Inferred |
| 9 | PLAT-06 | Major | TRF-030, slide to confirm | People who can't drag precisely may be unable to send money. | "there is no button alternative" | Add a "Send" button, or replace the slider with one. Keep the authentication step as protection. (WCAG 2.5.7) | Stated |
| 10 | FIN-PAY-06 | Major | TRF-050 Done | The user has no proof of payment and nothing to quote to support. | "No reference number, no receipt" | Show a copyable reference, amount, fee, recipient, date and status, plus "Share receipt". | Stated |
| 11 | ACT-02, FIN-BAL-01 | Major | TRF-010 Home | The user may spend against an out-of-date balance. The file also doesn't say if it is the available or booked balance. | "No time of last update" | Label it "Available balance", add "Updated 14:32" and a refresh, and mark pending transfers. | Update time stated; balance type inferred |
| 12 | – (reviewer judgement) | Major | TRF-020 New transfer | The fee appears only after the form is complete, so some users will go back to change the amount. | "Fee is not shown here" | Show the fee, or how it is calculated, under the amount as soon as it is known. | Stated |
| 13 | FIN-PAY-03 | Major, **to verify** | TRF-020 / TRF-030 | No scam warning is described at the moment of risk. | Not mentioned | Show a short, specific warning for a new recipient or unusual payment. Avoid a generic banner on every transfer. | Inferred |

**On the fee (#12):** I did not rate this Critical. The fee does appear before the user confirms, so it isn't a charge revealed after commitment (FIN-FEE-01).

## States to add after confirming

The wording is a draft. Check it against what the payment system can actually guarantee.

| State | Draft message | Actions |
|---|---|---|
| In progress | "Sending 100.00 to Alex Morgan" | Go to Home |
| Pending | "Your transfer is being processed. You don't need to send it again." | View status |
| Outcome unknown (timeout, lost connection) | "We can't confirm this transfer yet. Don't send it again. Check its status in your activity." | View status |
| Failed, money not taken | "Transfer not sent. No money has left your account." Add the reason. | Fix the cause or try again |
| Returned later | "Your transfer was returned. 100.00 is back in your account." Add the reason. | View details |
| Sent | "Transfer sent. Expected to arrive today." | Share receipt, Report a problem |

## Missing states per flow

✓ described · ✗ the file says it is missing · ? not mentioned, please confirm · – not applicable

| Screen | Default | Loading | Error | Offline | Pending | Timeout |
|---|---|---|---|---|---|---|
| TRF-010 Home | ✓ | ? | ? | ? | ? | ? |
| TRF-020 New transfer | ✓ | – | ? | ? | – | – |
| TRF-030 Review | ✓ | ? | ? | ? | – | ? |
| TRF-040 Sending | ✓ | ✓ spinner | ✗ | ? | ✗ | ? |
| TRF-050 Done | ✓ | – | – | – | ✗ | – |
| TRF-060 Settings | ✓ | ? | ? | ? | – | – |

For TRF-020, cover an invalid account number, insufficient funds and an exceeded limit.

## What already passes

- **Touch targets:** the stated 48 pt meets the iOS minimum of 44 pt. Confirm that Android uses 48 dp.
- **Dark mode:** exists for all screens.
- **Sign-in:** uses platform biometrics with a passcode fallback.
- **Main navigation:** four destinations, within the recommended three to five.

## Legal risks for legal to confirm

These are questions, not findings of violation. The rules depend on the market, and I have not checked current law.

- Strong authentication for payments (#8)
- Recipient name checks (#3)
- Disclosure of fees and timing before payment (#4, #12)
- Error, fraud and dispute handling (#6)
- Accessibility law for banking services (#9)

## Rules that could not be checked

- **Needs the design file:** contrast, text scaling to 200%, long names and large amounts, field labels, focus order, and iOS and Android differences.
- **Needs the prototype or specification:** field validation, paste and autofill, keeping input after an error, repeated taps, session timeout, and where the user goes after Done.
- **Needs notification content:** whether lock-screen messages expose a balance, full account number or code.
- **Not in the supplied screens:** sign-up, account recovery, privacy, cards, and scheduled or international transfers.

## Questions before you revise

1. **Which markets and payment schemes** will this launch in? This decides the name check, cancellation wording and authentication rules.
2. **How long does a transfer take to be accepted, and can it fail or be returned later?** This decides which states in #1 are needed.
3. **Is there an authentication step after the slide?** If so, #8 may close.
4. **Do error, offline or pending screens exist in another file?** If so, send them and I'll update the state table.
