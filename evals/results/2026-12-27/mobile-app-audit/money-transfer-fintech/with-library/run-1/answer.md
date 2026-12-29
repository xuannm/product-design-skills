# Mobile App Audit – Money transfer (TRF-010 to TRF-060)

**Not ready for handover.** The successful path is described, but a user cannot confirm who they are paying, see that a transfer is pending or failed, or report a mistake.

**8 Critical · 6 Major · 0 Minor.** Nine findings are confirmed by your screen notes. Five are marked **To verify** because the notes don't mention the item, so it may exist elsewhere.

- **Scope:** 6 screens, iOS and Android, from `transfer-screens.md`. I had no Figma file, so nothing was measured and there are no node IDs.
- **Method:** mobile app audit checklist with the fintech pack. Codes in brackets are its rules.
- **Market and brand guideline:** not given.

## Fix these five first

1. **Design pending, failed and unknown outcomes** (TRF-040, TRF-050).
2. **Show the recipient's name before the user confirms**, with a name check where the payment scheme offers one (TRF-030).
3. **Make leaving the Sending screen safe**, so nobody pays twice (TRF-040).
4. **Add a way to report a problem**, starting from the transfer itself (TRF-050).
5. **Separate security and transfer alerts from offers** (TRF-060).

## Findings

### Critical

| # | Screen | Problem | Evidence | Proposed fix |
|---|---|---|---|---|
| 1 | TRF-040 Sending | A user whose transfer fails or stays pending gets no answer about their money. (ACT-01, ACT-04) | "Nothing is drawn for a failed or pending transfer" | Draw pending, completed, failed, returned and unknown. A failure says why, whether money left the account, and what to do next. |
| 2 | TRF-030 Review | A mistyped account number can send money to a stranger, and the user has no name to catch it. (FIN-PAY-01, FIN-PAY-02) | "The recipient's name is not shown" | Show the name beside the account number. Design match, close match, no match and "could not check". |
| 3 | TRF-040 Sending | Back closes the screen while the transfer continues. The user may think it was cancelled and send it again. (FIN-PAY-07, MNV-03) | Back closes the screen; "transfer continues in background" | Say that leaving does not cancel. Go to Home with the transfer listed as pending, never back to Review. Developers also need to block duplicate submissions. |
| 4 | TRF-050 Done | A user who spots a mistake or fraud has nowhere to go. (FIN-DSP-01) | "No way to report a mistake" | Add "Report a problem" here and in the transfer's details, with next steps and time frames. |
| 5 | TRF-060 Notifications | Turning off offers also turns off security and transfer alerts, so fraud could go unnoticed. (NOTIF-01, NOTIF-02) | One switch covers all three | Use separate controls for security, transfers and offers. Keep essential security alerts on. |
| 6 | TRF-030 Review | The user isn't told whether the transfer can be cancelled or recalled. (FIN-PAY-04) **To verify** | Not mentioned | State it beside the confirm control, using the real rule for this payment type. |
| 7 | TRF-030 Review | No extra authentication is described for a new recipient or a high amount. Someone holding an unlocked phone might be able to send money. (ACT-03) **To verify** | Biometrics are mentioned only for sign-in | Ask for biometrics or passcode after confirm, following the bank's security policy. Draw the failed and cancelled cases. |
| 8 | TRF-030 Review | Currency and arrival time are not mentioned, so the user may commit without knowing what will arrive or when. (FIN-PAY-01) **To verify** | Only account number, amount and "Fee 2.50" are listed | Show amount, fee and total debited, all with currency, plus expected arrival. |

### Major

| # | Screen | Problem | Evidence | Proposed fix |
|---|---|---|---|---|
| 9 | TRF-030 Review | People who cannot drag cannot confirm. This includes some switch, screen reader and motor-impaired users. (PLAT-06; WCAG 2.5.7) | "There is no button alternative" | Add a "Send" button. Authentication (finding 7) can guard against accidental taps. |
| 10 | TRF-020 → TRF-030 | The fee first appears after the amount is entered, so the user may have to go back and change it. | Fee not shown on TRF-020; first appears on TRF-030 | Show the fee and total on TRF-020 as soon as they can be calculated. |
| 11 | TRF-050 Done | The user has no proof of payment and nothing to quote to support. (FIN-PAY-06) | "No reference number, no receipt" | Show reference, recipient, amount, fee, date and status, with "Share receipt". |
| 12 | TRF-010 Home | The user cannot tell whether the balance is current or includes a pending transfer. (FIN-BAL-01, ACT-02) | "No time of last update" | Add "Updated 10:42" and refresh. Label the available balance and mark pending items. |
| 13 | TRF-020 / TRF-030 | No scam warning is mentioned at the moment of risk. (FIN-PAY-03) **To verify** | Not mentioned | Show a specific warning for risky cases, such as a new recipient. Avoid a generic banner on every transfer. |
| 14 | TRF-020 New transfer | No input errors or offline behaviour are described. (FRM-03, FRM-04, ACT-06) **To verify** | Not mentioned | Draw invalid account, insufficient funds including the fee, limit reached and offline. Keep what the user typed. |

**On finding 10:** the fee does appear before the user commits, so this does not break the pack's hidden-fee rule. The Major level is my judgement.

## Missing states

| Step | Described | Still to draw or confirm |
|---|---|---|
| Home | Default | Loading, stale balance, offline, pending transfer |
| New transfer | Default | Invalid account, insufficient funds, limit reached, offline |
| Review | Default | Name-check results, authentication failed, fee changed |
| Sending | In progress | Pending, failed, timeout or unknown, connection lost after confirming |
| Done | "Transfer sent" | Completed, returned |

## Suggested wording

Adjust these to what your payment system can actually confirm.

- **Pending:** "Your transfer is being processed. You can leave this screen. We'll show the result in Activity."
- **Unknown:** "We can't confirm this transfer yet. Don't send it again. Check its status in Activity."
- **Failed, only if confirmed:** "Transfer not sent. No money has left your account."
- **Sent:** "Transfer sent. Expected to arrive by [date and time]." Don't say "received" unless the receiving bank confirms it.

"Activity" is a placeholder: the notes don't show where past transfers are listed.

## What already works

These are as stated in your notes, not measured.

- Touch targets are 48 pt, which meets the iOS minimum. Confirm they are 48 dp on Android.
- Dark mode exists for all screens.
- Sign-in uses biometrics with a passcode fallback.
- There is a review step before sending, and the amount field uses a numeric keyboard.

## For legal and compliance to confirm

These are risks, not findings of violation. They depend on your market, and I did not check current law.

- Strong authentication for payments
- Recipient name checking
- Fee, arrival-time and cancellation disclosures
- Fraud reporting and error resolution
- Accessibility rules for banking services

## Not checked

- Contrast, text scaling, spacing and actual touch areas
- Field labels, paste and autofill
- Translations and long names or amounts
- Hidden account content in notifications and the app switcher
- Differences between iOS and Android behaviour

## Questions for you

1. Which market is this for, and are transfers domestic, international or both?
2. Can a transfer be cancelled or recalled after confirming, and how long can it stay pending?
3. Does the payment scheme return the recipient's name?
4. Do the five "To verify" items exist in another file?

Send the Figma link when you have it, and I can check the visual items and add node IDs.
