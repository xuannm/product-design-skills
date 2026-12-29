# Transfer flow audit: TRF-010 to TRF-060

**Verdict: not ready for handover.** Four problems can cost a user money or lock them out of paying, and all four should be fixed first:

1. The user is never shown who they are paying.
2. Failed and pending transfers have no screens.
3. The fee appears only at the last step, with no total.
4. Slide to confirm has no alternative.

I read `--fintech` as "audit this as a regulated money product". I worked from the written screen notes, not the visuals, so contrast, spacing, text scaling and dark mode quality are **not checked**. Where the notes are silent, I say "not stated" rather than calling it a defect.

## Findings

**Blocker** = fix before handover. **Major** = fix before release. **Minor** = fix when you touch the screen.

| # | Screen | Severity | Problem | Fix |
|---|---|---|---|---|
| 1 | TRF-030 | Blocker | Only the account number is shown, not the recipient's name. A mistyped digit or a scammer's account looks normal. | Look up the account name after entry. Show the result on TRF-020 and TRF-030, with states for match, close match, no match and check unavailable. |
| 2 | TRF-040 | Blocker | Nothing is drawn for failed or pending. Developers will have to invent what users see when money is in doubt. | Draw both, plus "status unknown" for a lost connection (see below). |
| 3 | TRF-040 | Blocker | Back closes the screen while the transfer continues. Users may think they cancelled, or send it again. | On Back, go to Home with a visible "Transfer in progress" item. Say plainly that leaving does not cancel. Block duplicate submissions on the server too. |
| 4 | TRF-030 | Blocker | The fee first appears at Review, with no total and no currency ("2.50" of what?). | Show the fee on TRF-020 as soon as the amount is known. On Review, show amount, fee, **total to be taken** and currency. |
| 5 | TRF-030 | Blocker | Slide is the only way to confirm. This can shut out people with motor impairments and fails WCAG 2.2 SC 2.5.7 (AA) unless a non-dragging option exists. | Use a button, "Send 250.00 EUR", or keep the slider and add an equivalent button. |
| 6 | TRF-050 | Major | No reference number or receipt, so the user cannot prove or trace the payment. | Add reference (with copy), recipient, amount, fee, total, date and time, and a shareable receipt. Keep it all in transaction history. |
| 7 | TRF-050 | Major | No way to report a mistake, at the moment many people notice one. | Add "Something wrong with this transfer?" here and in the transaction detail. Don't promise a refund unless the operation can deliver one. |
| 8 | TRF-050 | Major | "Transfer sent" does not say whether the money has arrived. | Separate "Sent", "Arrives by [date/time]" and "Received", using only statuses the backend really knows. |
| 9 | TRF-060 | Major | One switch covers security, transfers and offers. Turning off marketing also turns off fraud alerts. | Split into three. Offers off by default. Keep critical security alerts on, or warn clearly before they are turned off. |
| 10 | TRF-030 | Major | Reference is entered on TRF-020 but not listed on Review. No edit route is stated. | Show every entered field, with an Edit link that keeps the data. |
| 11 | TRF-010 | Major | The balance has no "last updated" time, so an old figure can look current. | Add "Updated 14:32", a refresh action, and an offline state. Separate available balance from pending money. |
| 12 | TRF-020 | Major | No validation or error states are described. | Draw the cases listed below, with each message next to its field. |
| 13 | TRF-010 | Minor | The balance is in large type with no hide option stated. It can be read over a shoulder. | Add a show/hide control and hide the balance in the app switcher. |
| 14 | TRF-020 | Minor | A keyboard is specified only for the amount. | Match the account field to its format: numeric only if the account number is digits only (an IBAN is not). Allow paste and group the digits. |

## Screens and states to add

**Transfer result (TRF-040 / TRF-050)**

| State | Suggested copy | Actions |
|---|---|---|
| Pending | "Your transfer is being processed. You don't need to send it again." | View status, Back to Home |
| Failed, no money taken | "Transfer not sent. No money has left your account." Add the reason if known. | Try again, Edit details |
| Status unknown | "We're still checking this transfer. Please don't send it again yet." | View status, Get help |

Only use "No money has left your account" when the backend confirms it.

**New transfer (TRF-020)**

- Invalid or incomplete account number
- Amount above the available balance, **including the fee**
- Amount above a daily or per-transfer limit
- Zero amount, or too many decimals
- Reference too long or with unsupported characters
- No connection
- First payment to a new recipient, with a short scam warning

## Suggested Review screen

```
Send to       Anna Schmidt  ✓ Name matches
Account       •••• 4821            Edit
Amount        250.00 EUR           Edit
Fee           2.50 EUR
Reference     Rent May             Edit
--------------------------------------
Total         252.50 EUR
Arrives       Today, usually within minutes

[ Send 250.00 EUR ]
```

Values are examples. Let the user reveal the full account number so they can check it.

## Already in good shape

- Touch targets of 48 pt exceed Apple's 44 pt guidance and match Android's 48 dp. Specify dp for Android.
- Biometric sign-in has a passcode fallback.
- A separate Review step exists before money moves.
- The amount field has a numeric keyboard.
- Dark mode exists for all six screens. Any new states need it too.

## For compliance to confirm

The rules depend on your market, which the notes don't give. This is not legal advice.

- **EU/EEA:** strong customer authentication linked to the amount and payee, fee disclosure before payment, and payee verification for euro credit transfers.
- **UK:** Confirmation of Payee, and reimbursement rules for authorised push payment scams.
- **Any market:** required receipt content, complaint route and cancellation rights.

The notes describe biometrics for **sign-in** only. Whether the **transfer itself** needs authentication is not stated. If it does, that step and its failure states are missing from the flow.

## Fix order

1. Confirm with backend which statuses exist and whether a name check is available. Both shape the design.
2. Redesign Review: name, fee, total, currency, button (1, 4, 5, 10).
3. Draw pending, failed, unknown and the Back behaviour (2, 3).
4. Complete Done: receipt, reference, arrival, report a mistake (6, 7, 8).
5. Add TRF-020 errors, split notifications, add balance freshness (9, 11, 12).
6. Check the visuals: contrast in both modes, large text, and screen reader order and status announcements.

## Questions for you

1. Which country or countries, and which currencies?
2. Are transfers instant, and can one be cancelled after sending?
3. Is there an authentication step between Review and Sending that isn't in the file?
4. Do saved recipients and transaction history exist elsewhere in the app?

If you share the screens themselves, I can check the visual items I couldn't cover here.
