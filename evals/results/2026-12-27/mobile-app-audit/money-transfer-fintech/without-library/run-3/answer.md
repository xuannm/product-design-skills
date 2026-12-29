# Transfer flow audit: TRF-010 to TRF-060

**Verdict: not ready for handover.** Four problems block it: 

1. The user never sees who they are paying.
2. Failed and pending transfers are not designed.
3. The only way to confirm is a slide gesture.
4. There is no transfer reference and no way to report a mistake.

I read `--fintech` as "review this as a financial product", so I weighted money loss, fraud, disclosure and accessibility most heavily. I had the written screen notes only, not the visuals. Contrast, layout, text scaling and dark mode quality are **not checked**.

## Blockers: fix before handover

### 1. Recipient name is missing (TRF-030)
Only the account number is shown. A mistyped digit or a fraudster's account looks the same as the right one, and a sent transfer can be hard to recover.

**Fix**
- Show the recipient's name, bank and account number together on Review.
- If your payment network supports a name check, design four results: match, close match, no match, and check unavailable.
- For "no match", explain the risk and make "Edit details" the main action.
- If no name check is available, ask the user for the name and label it "Name you entered", so it does not look verified.

### 2. Failed and pending states are missing (TRF-040)
The user sees a spinner and nothing else. If they tap Back, the transfer continues but nothing tells them how it ended. They may send it again and pay twice.

**Fix**
- Design these states: sending, pending, sent, failed, and result unknown (timeout or lost connection).
- For each one, say whether money has left the account and what to do next.
- After Back, show the transfer as "Pending" on Home and in the transfer history, then notify the user of the result.
- For an unknown result, say "We're still checking. Don't send it again." Do not offer Retry until the status is known.
- Ask engineering to give each transfer a unique key, so a repeated request cannot create a second payment.

### 3. Slide to confirm has no alternative (TRF-030)
People with limited dexterity, and those using switch or voice control, may not be able to confirm. As described, this fails WCAG 2.2 criterion 2.5.7 Dragging Movements (AA), unless a non-drag method exists that the notes omit.

**Fix:** use a standard button that states the action, such as "Send 250.00 to Anna Lee". If you keep the slider, show the button alongside it, not hidden in accessibility settings.

### 4. No reference, receipt or way to report a mistake (TRF-050)
The user has no proof of payment, and support has nothing to search for. When someone has been defrauded, delay reduces the chance of recovery.

**Fix**
- Show amount, fee, total, recipient, date and time, status, and a reference number that can be copied.
- Add "Share receipt" and "Report a problem". Keep both available from the transfer history.
- Say "Sent" only when that is true. If the bank has only accepted the request, say "Transfer submitted" and give the expected arrival time.

## Major: fix before release

### 5. The fee appears late (TRF-020, TRF-030)
"Fee 2.50" first appears on Review, with no currency and no total listed.

**Fix:** show the fee on TRF-020 as soon as it can be calculated. If it depends on the details entered, say so there. On Review, show amount, fee, **total to leave your account**, currency and arrival time.

### 6. One switch controls security alerts and offers (TRF-060)
Someone who turns off marketing also loses fraud warnings.

**Fix:** split it into Security, Transfers and account activity, and Offers. Keep critical security alerts on, or require a clear warning before they are turned off. Offers should be a separate choice, off by default where consent is required.

### 7. No authentication step is described for the transfer (TRF-030)
The notes cover sign-in only. Someone holding an unlocked phone might be able to send money.

**Fix:** specify when biometrics or passcode are required again, for example for a new recipient, a high amount or unusual activity. Show the amount and recipient at that moment. Include the cancelled, failed and locked-out states.

### 8. No input errors or limits are described (TRF-020)
**Fix:** design these cases:
- invalid account number
- insufficient funds, **including the fee**
- amount over the limit
- zero amount
- reference too long or containing unsupported characters
- no connection

Place each message beside its field, say how to fix it, and keep what the user typed. Show the available balance next to the amount.

## Minor

| # | Screen | Issue | Fix |
|---|---|---|---|
| 9 | TRF-010 | The balance has no update time, so it may be stale. | Add "Updated 14:32", a refresh action and an offline state. |
| 10 | TRF-010 | The large balance is exposed in public. | Add a hide-balance control. |
| 11 | TRF-020 | Typing an account number each time invites errors. | Offer saved and recent recipients, and allow paste. |
| 12 | TRF-030 | The reference is not listed on Review, and no edit route is described. | Show the reference and add an "Edit" action that keeps the data. |
| 13 | TRF-040 | No screen reader behaviour is given for the spinner. | Announce "Sending", then the result. Respect reduced motion. |

## What already works
- Touch targets of 48 pt are a good size for both platforms.
- There is a separate Review step before money moves.
- The amount field uses a numeric keyboard. Check that it includes the decimal separator for each locale.
- Sign-in has a passcode fallback.
- Dark mode is planned for every screen. The new states will need it too.

## Suggested flow

**Home → New transfer (fee shown) → Name check → Review (name and total) → Authenticate if required → Sending → Sent / Pending / Failed / Unknown → Receipt and history**

## Ready for handover when
- [ ] Review shows recipient, amount, fee, total, currency and reference.
- [ ] A transfer can be confirmed without dragging.
- [ ] All five transfer states are drawn, in light and dark mode.
- [ ] Leaving TRF-040 never loses the outcome.
- [ ] The result screen has a reference, a receipt and a way to report a problem.
- [ ] Input errors and authentication failures are drawn.
- [ ] Security alerts are separate from offers.
- [ ] Contrast, large text and screen reader order have been checked on the real screens.

## Questions for you
1. **Which countries and payment networks are in scope?** This decides the rules on name checks, fee disclosure, strong authentication and disputes. Have compliance confirm them; this audit is not a legal review.
2. **Can a transfer be cancelled after confirmation, and for how long?** If so, Sending and Pending need a Cancel action. If not, Review should say so.
3. **Is there a repeat authentication step that the notes leave out?** If so, item 7 becomes a documentation gap.
4. **Are transfers domestic only?** International ones also need the exchange rate and the amount received.

If you can fix only one screen first, start with **TRF-030**: the name, total and button alternative all belong there. Then draw the missing TRF-040 states.
