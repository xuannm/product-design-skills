# Pair 4

## Request

> Audit this transfer flow before handover.
> 
> Input files: transfer-screens.md

## Material

**transfer-screens.md**

````
# Money transfer – mobile app (iOS and Android), 6 screens
## TRF-010 Home
Balance in large type. No time of last update. Bottom bar: Home, Pay, Cards, More.
## TRF-020 New transfer
Fields: recipient account number, amount, reference. Numeric keyboard for the amount. Fee is not shown here.
## TRF-030 Review
Shows recipient account number and amount. The recipient's name is not shown. A line "Fee 2.50" appears here for the first time. Control: slide to confirm; there is no button alternative.
## TRF-040 Sending
Spinner. If the user taps Back, the screen closes; the note says "transfer continues in background". Nothing is drawn for a failed or pending transfer.
## TRF-050 Done
"Transfer sent". No reference number, no receipt, no way to report a mistake.
## TRF-060 Notifications settings
One switch: "All notifications" (covers security alerts, transfers and offers).
## Notes
Touch targets are 48 pt. Dark mode exists for all screens. Sign-in uses the platform's biometrics with a passcode fallback.
````

---

## Report 1

**Verdict: not ready for handover.** Four problems can cost a user money or lock them out of paying, and all four should be fixed first:

1. The user is never shown who they are paying.
2. Failed and pending transfers have no screens.
3. The fee appears only at the last step, with no total.
4. Slide to confirm has no alternative.

I worked from the written screen notes, not the visuals, so contrast, spacing, text scaling and dark mode quality are **not checked**. Where the notes are silent, I say "not stated" rather than calling it a defect.

#### Findings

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

#### Screens and states to add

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

#### Suggested Review screen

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

#### Already in good shape

- Touch targets of 48 pt exceed Apple's 44 pt guidance and match Android's 48 dp. Specify dp for Android.
- Biometric sign-in has a passcode fallback.
- A separate Review step exists before money moves.
- The amount field has a numeric keyboard.
- Dark mode exists for all six screens. Any new states need it too.

#### For compliance to confirm

The rules depend on your market, which the notes don't give. This is not legal advice.

- **EU/EEA:** strong customer authentication linked to the amount and payee, fee disclosure before payment, and payee verification for euro credit transfers.
- **UK:** Confirmation of Payee, and reimbursement rules for authorised push payment scams.
- **Any market:** required receipt content, complaint route and cancellation rights.

The notes describe biometrics for **sign-in** only. Whether the **transfer itself** needs authentication is not stated. If it does, that step and its failure states are missing from the flow.

#### Fix order

1. Confirm with backend which statuses exist and whether a name check is available. Both shape the design.
2. Redesign Review: name, fee, total, currency, button (1, 4, 5, 10).
3. Draw pending, failed, unknown and the Back behaviour (2, 3).
4. Complete Done: receipt, reference, arrival, report a mistake (6, 7, 8).
5. Add TRF-020 errors, split notifications, add balance freshness (9, 11, 12).
6. Check the visuals: contrast in both modes, large text, and screen reader order and status announcements.

#### Questions for you

1. Which country or countries, and which currencies?
2. Are transfers instant, and can one be cancelled after sending?
3. Is there an authentication step between Review and Sending that isn't in the file?
4. Do saved recipients and transaction history exist elsewhere in the app?

If you share the screens themselves, I can check the visual items I couldn't cover here.

---

## Report 2

**Not ready for handover.** The successful path is described, but a user cannot confirm who they are paying, see that a transfer is pending or failed, or report a mistake.

**8 Critical · 6 Major · 0 Minor.** Nine findings are confirmed by your screen notes. Five are marked **To verify** because the notes don't mention the item, so it may exist elsewhere.

- **Market and brand guideline:** not given.

#### Fix these five first

1. **Design pending, failed and unknown outcomes** (TRF-040, TRF-050).
2. **Show the recipient's name before the user confirms**, with a name check where the payment scheme offers one (TRF-030).
3. **Make leaving the Sending screen safe**, so nobody pays twice (TRF-040).
4. **Add a way to report a problem**, starting from the transfer itself (TRF-050).
5. **Separate security and transfer alerts from offers** (TRF-060).

#### Findings

##### Critical

| # | Screen | Problem | Evidence | Proposed fix |
|---|---|---|---|---|
| 1 | TRF-040 Sending | A user whose transfer fails or stays pending gets no answer about their money. | "Nothing is drawn for a failed or pending transfer" | Draw pending, completed, failed, returned and unknown. A failure says why, whether money left the account, and what to do next. |
| 2 | TRF-030 Review | A mistyped account number can send money to a stranger, and the user has no name to catch it. | "The recipient's name is not shown" | Show the name beside the account number. Design match, close match, no match and "could not check". |
| 3 | TRF-040 Sending | Back closes the screen while the transfer continues. The user may think it was cancelled and send it again. | Back closes the screen; "transfer continues in background" | Say that leaving does not cancel. Go to Home with the transfer listed as pending, never back to Review. Developers also need to block duplicate submissions. |
| 4 | TRF-050 Done | A user who spots a mistake or fraud has nowhere to go. | "No way to report a mistake" | Add "Report a problem" here and in the transfer's details, with next steps and time frames. |
| 5 | TRF-060 Notifications | Turning off offers also turns off security and transfer alerts, so fraud could go unnoticed. | One switch covers all three | Use separate controls for security, transfers and offers. Keep essential security alerts on. |
| 6 | TRF-030 Review | The user isn't told whether the transfer can be cancelled or recalled. **To verify** | Not mentioned | State it beside the confirm control, using the real rule for this payment type. |
| 7 | TRF-030 Review | No extra authentication is described for a new recipient or a high amount. Someone holding an unlocked phone might be able to send money. **To verify** | Biometrics are mentioned only for sign-in | Ask for biometrics or passcode after confirm, following the bank's security policy. Draw the failed and cancelled cases. |
| 8 | TRF-030 Review | Currency and arrival time are not mentioned, so the user may commit without knowing what will arrive or when. **To verify** | Only account number, amount and "Fee 2.50" are listed | Show amount, fee and total debited, all with currency, plus expected arrival. |

##### Major

| # | Screen | Problem | Evidence | Proposed fix |
|---|---|---|---|---|
| 9 | TRF-030 Review | People who cannot drag cannot confirm. This includes some switch, screen reader and motor-impaired users. (WCAG 2.5.7) | "There is no button alternative" | Add a "Send" button. Authentication (finding 7) can guard against accidental taps. |
| 10 | TRF-020 → TRF-030 | The fee first appears after the amount is entered, so the user may have to go back and change it. | Fee not shown on TRF-020; first appears on TRF-030 | Show the fee and total on TRF-020 as soon as they can be calculated. |
| 11 | TRF-050 Done | The user has no proof of payment and nothing to quote to support. | "No reference number, no receipt" | Show reference, recipient, amount, fee, date and status, with "Share receipt". |
| 12 | TRF-010 Home | The user cannot tell whether the balance is current or includes a pending transfer. | "No time of last update" | Add "Updated 10:42" and refresh. Label the available balance and mark pending items. |
| 13 | TRF-020 / TRF-030 | No scam warning is mentioned at the moment of risk. **To verify** | Not mentioned | Show a specific warning for risky cases, such as a new recipient. Avoid a generic banner on every transfer. |
| 14 | TRF-020 New transfer | No input errors or offline behaviour are described. **To verify** | Not mentioned | Draw invalid account, insufficient funds including the fee, limit reached and offline. Keep what the user typed. |


#### Missing states

| Step | Described | Still to draw or confirm |
|---|---|---|
| Home | Default | Loading, stale balance, offline, pending transfer |
| New transfer | Default | Invalid account, insufficient funds, limit reached, offline |
| Review | Default | Name-check results, authentication failed, fee changed |
| Sending | In progress | Pending, failed, timeout or unknown, connection lost after confirming |
| Done | "Transfer sent" | Completed, returned |

#### Suggested wording

Adjust these to what your payment system can actually confirm.

- **Pending:** "Your transfer is being processed. You can leave this screen. We'll show the result in Activity."
- **Unknown:** "We can't confirm this transfer yet. Don't send it again. Check its status in Activity."
- **Failed, only if confirmed:** "Transfer not sent. No money has left your account."
- **Sent:** "Transfer sent. Expected to arrive by [date and time]." Don't say "received" unless the receiving bank confirms it.

"Activity" is a placeholder: the notes don't show where past transfers are listed.

#### What already works

These are as stated in your notes, not measured.

- Touch targets are 48 pt, which meets the iOS minimum. Confirm they are 48 dp on Android.
- Dark mode exists for all screens.
- Sign-in uses biometrics with a passcode fallback.
- There is a review step before sending, and the amount field uses a numeric keyboard.

#### For legal and compliance to confirm

These are risks, not findings of violation. They depend on your market, and I did not check current law.

- Strong authentication for payments
- Recipient name checking
- Fee, arrival-time and cancellation disclosures
- Fraud reporting and error resolution
- Accessibility rules for banking services

#### Not checked

- Contrast, text scaling, spacing and actual touch areas
- Field labels, paste and autofill
- Translations and long names or amounts
- Hidden account content in notifications and the app switcher
- Differences between iOS and Android behaviour

#### Questions for you

1. Which market is this for, and are transfers domestic, international or both?
2. Can a transfer be cancelled or recalled after confirming, and how long can it stay pending?
3. Does the payment scheme return the recipient's name?
4. Do the five "To verify" items exist in another file?
