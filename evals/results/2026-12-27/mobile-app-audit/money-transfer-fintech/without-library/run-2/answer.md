# Transfer flow audit: not ready for handover

**Fix five blockers first.** A user can send money to the wrong person without seeing a name, may be unable to confirm without a drag gesture, can leave mid-transfer without learning the result, and ends with no proof or route to help.

I read `--fintech` as "judge this against what a money-moving product needs". I worked from the written screen notes only. I have not seen the visuals, so contrast, text scaling, layout and dark mode quality are **not checked**.

| Severity | Count | Meaning |
|---|---|---|
| Blocker | 5 | Risk of lost money, or some users cannot complete the task |
| Major | 5 | Likely confusion, errors or support calls |
| Minor | 1 | Worth fixing, does not hold up handover |

## Blockers

### 1. The recipient's name is never shown (TRF-020, TRF-030)
Review shows only an account number. One wrong digit can reach a real stranger, and the user has nothing meaningful to check. It also removes a useful defence against scams.

**Fix:**
- Look up the name after the account number is entered, and show it on Review above the number.
- Design four results: match, close match, no match, and check unavailable.
- For no match, state the risk and make "Check details" the main action.
- If your payment rail has no name check, show the name the user typed, labelled "Name not checked".

### 2. Slide to confirm has no alternative (TRF-030)
People with limited dexterity, or using a switch or screen reader, may be unable to send. As described, this fails WCAG 2.2 criterion 2.5.7 Dragging Movements (AA), unless dragging is essential, which it is not here.

**Fix:** Use a button labelled with the action, such as "Send 250.00 to Anna Berg". If you keep the slider, put the button on the same screen, not behind a setting.

### 3. No failed or pending state (TRF-040)
Only the spinner is drawn. Developers will have to invent what happens on a timeout, and a user who cannot tell what happened may pay twice.

**Fix:** Draw these states:

| State | Message | Actions |
|---|---|---|
| Pending | "Your transfer is being processed. You don't need to send it again." | View status, Done |
| Failed, no money taken | "Transfer not sent. No money has left your account." plus the reason | Try again, Edit details |
| Result unknown | "We're still confirming this transfer. Please don't send it again yet." | View status, Get help |
| Offline before sending | "You're offline. Nothing has been sent." | Try again |

Only say "no money has left" when the backend confirms it. Ask engineering to make retries safe, so a repeated request cannot create a second payment.

### 4. Back closes the screen while money is moving (TRF-040)
Many people read Back as "cancel". Here the transfer continues, and the design shows no way to find it again.

**Fix:**
- Tell the user on the screen itself: "You can leave this screen. Your transfer will continue."
- On Back, go to Home with a visible "Transfer in progress" item that opens its status.
- Notify the user of the final result.
- Offer Cancel only if the backend can really stop the payment.

### 5. Done gives no proof and no help (TRF-050)
"Transfer sent" has no reference number, receipt or way to report a mistake. The user cannot prove the payment or act quickly on an error.

**Fix:**
- Show amount, fee, total, recipient name, masked account, date and time, reference number and expected arrival.
- Add "Share receipt" and "Report a problem", and keep both in transaction history.
- Say "sent" only when that is true. If it is only accepted, say "Transfer submitted".

## Major issues

### 6. The fee appears late, with no total (TRF-020, TRF-030)
"Fee 2.50" first appears on Review, with no currency given in the notes.

**Fix:** Show the fee under the amount on TRF-020 and update it as the amount changes. On Review, show amount, fee and **total to leave your account**, each with a currency. If the fee is not known yet, say what it depends on.

### 7. Review leaves out what the user entered (TRF-030)
The reference is not listed, and neither are the source account, arrival time or a way to edit.

**Fix:** Add them, with an Edit action that keeps all entered data. State before confirmation whether the transfer can be cancelled.

### 8. Input errors are not specified (TRF-020)
No states are described for an invalid account number, insufficient funds (including the fee), a limit exceeded, or an amount of zero.

**Fix:**
- Show errors beside the field, say how to fix them, and keep what was typed.
- Show the available balance near the amount.
- Allow paste and group the account digits.
- Offer saved or recent recipients to reduce retyping.
- Define the decimal separator by locale, and the reference's length and allowed characters.

### 9. One switch controls security alerts and offers (TRF-060)
Someone who turns off marketing also loses fraud warnings.

**Fix:** Split into Security, Transfers and Offers. Keep critical security alerts on, or warn clearly before they are turned off. Make offers opt-in where the law requires it. Also show when notifications are blocked in the phone's settings.

### 10. No approval step is described at the point of payment (TRF-030)
The notes cover biometrics for **sign-in** only. An unlocked, signed-in phone may be enough to send money.

**Fix:** Confirm with security whether payment needs its own approval. If so, add biometrics with the passcode fallback after confirmation, show the amount and recipient at that point, and draw the cancelled, failed and locked-out states.

## Minor issue

### 11. The balance has no update time (TRF-010)
An old balance can lead to a failed transfer. Add "Updated 14:32", a refresh action and an offline state. Separate available from pending money. Consider a hide-balance control for public places.

## What already works
- A separate Review step comes before sending.
- 48 pt touch targets meet Apple's 44 pt guidance. On Android, confirm they are built as 48 dp.
- The amount uses a numeric keyboard.
- Biometric sign-in has a passcode fallback.
- Dark mode is included for all screens. Its quality is not checked.

## Rules to confirm with compliance
Which rules apply depends on your market, which the file does not state. These are from my general knowledge, not a legal review:

- **EU:** payment rules on strong authentication, fee disclosure and post-payment information; payee name checks for euro credit transfers; the European Accessibility Act for consumer banking.
- **UK:** Confirmation of Payee and the reimbursement rules for scam payments.
- **US:** Regulation E on receipts and error resolution, with extra disclosures for international remittances.

## Handover checklist
- [ ] Name check, with all four results
- [ ] Confirm button that needs no drag
- [ ] Pending, failed, unknown and offline states
- [ ] Back behaviour, and a place to find a transfer in progress
- [ ] Receipt with reference number and "Report a problem"
- [ ] Fee and total, with currency, before Review
- [ ] Full Review content, with Edit
- [ ] Field errors, limits and insufficient funds
- [ ] Payment approval, including its failure states
- [ ] Separate notification controls
- [ ] Balance update time and stale state
- [ ] Screen reader labels, focus order, and spoken updates when the transfer status changes
- [ ] Large text and dark mode checked on every new state

## Questions for you
1. Which countries and payment types does this cover: domestic, instant, international?
2. Can your bank or payment provider return the recipient's name?
3. Can a transfer be cancelled after confirmation, and until when?
4. Is payment approval handled elsewhere, or missing from the design?

**Next step:** start with TRF-030 and TRF-040, which hold most of the blocker work. If you send the screens, I can check the visual and accessibility items I could not cover here.
