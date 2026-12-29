# Missing cases: UC-07 Reset password

UC-07 covers only the ideal path. I found **20 missing or incomplete cases**. Three are critical because they decide whether someone else can get into, or stay in, the account.

If you only add a few now, add these:
- **An expired or already used link** (case 5) and **an email that never arrives** (case 6). Both are likely, and both leave the user stuck.
- **An email with no account** (case 4). The precondition "has an account" hides this case, because the system can't know it until the user types an email.
- **What happens to other signed-in devices** (case 1). If the user is resetting because someone got in, changing the password alone may not remove that person.

The main flow also has two gaps:
- **After step 1:** nothing says what the user sees. It needs a "Check your email" screen.
- **After step 4:** nothing says where the user goes next: signed in, or back to the sign-in page.

## Top ten

Behaviours are proposals. **[Confirm]** means the answer depends on a product, security or engineering decision.

| # | Step | Situation | Proposed behaviour | UI and suggested text | Level |
|---|---|---|---|---|---|
| 1 | 4 | Other devices are still signed in when the password changes | Sign out other sessions and cancel all unused reset links **[Confirm]** | Success screen: "Password changed. We signed you out on your other devices." | Critical |
| 2 | 2, 4 | Someone else requested the reset | Keep the old password working until step 4. Send a second email once the password has changed, with a way to get help | Reset email: "Didn't ask for this? Ignore this email. Your password stays the same." | Critical |
| 3 | 4 | The account uses two-step verification | Still ask for the second step; a reset must not bypass it. The postcondition needs to say so **[Confirm]** | Verification screen: "Enter your code to finish signing in." | Critical |
| 4 | 1 | No account uses this email | Show the same screen, with similar timing, whether or not the account exists, so nobody can test who is registered | "If this email has an account, we've sent a reset link." | High |
| 5 | 3 | The link has expired, was already used, or was replaced by a newer one | Explain, and offer a new link on the same screen. Set the link lifetime **[Confirm]** | Full page: "This link no longer works. Get a new one." Button: "Send new link" | High |
| 6 | 2 | The email is late, in spam, or went to a mistyped address | Show the address entered, let the user change it, and offer resend after a short wait | "Check your email" screen: "No email? Check spam, or send it again." | High |
| 7 | 1 | The user signs up with Google, Apple or company sign-in and has no password | Show the usual screen, then explain the right sign-in method in the email, not on screen **[Confirm these methods exist]** | Email: "You sign in with Google, so there's no password to reset." | High |
| 8 | 2 | The user can no longer open that inbox | Offer another recovery route **[Confirm which]** | Link: "Can't use this email?" | High |
| 9 | 4 | The connection drops, or the user taps Save twice | Disable the button while saving. If the save worked but the reply was lost, a retry must not show only "link already used" | "We couldn't confirm the change. Try signing in with your new password." | High |
| 10 | 3 | The passwords don't match, break the rules, or repeat the old one | Show the rules before typing. Put the error beside the field and keep the link valid | "Passwords don't match." / "Use at least [n] characters." | High |

## Other cases

| # | Step | Situation | Proposed behaviour | Level |
|---|---|---|---|---|
| 11 | 1 | Many requests in a row, by the user or an attacker | Limit requests per account and per source, without locking the real user out of sign-in **[Confirm]** | Medium |
| 12 | 1 | The email is empty, badly formed, or has a stray space | Trim spaces. Show a format error beside the field | Medium |
| 13 | 1, 3 | The user is offline, or the service is down | Keep the typed email. Say that nothing was sent, and offer "Try again" | Medium |
| 14 | 1 | The account is suspended, deleted or not yet verified | Keep the neutral screen. Explain by email where appropriate **[Confirm]** | Medium |
| 15 | 3 | The link opens on another device, or in a browser when the app is installed | The reset works anywhere, and the original device can go on to sign in | Medium |
| 16 | 3 | A mail security scanner opens the link before the user does | Use up the link when the new password is saved, not when the page opens | Medium |
| 17 | 3 | The browser is already signed in to a different account | Show which account is being reset, partly masked | Medium |
| 18 | 3 | The user leaves midway, or the link expires while they type | Reopening a valid link works. If it expired, go to case 5 | Medium |
| 19 | 1, 3, 4 | The user relies on a screen reader, keyboard or password manager | Announce errors and success, allow paste and autofill, and add "Show password" | Medium |
| 20 | 2 | The email is not in the user's language | Use the account language, or the language of the request | Low |

## Coverage by step

Numbers refer to the cases above. A dash means I found no relevant case.

| Situation type | 1 Request | 2 Email | 3 New password | 4 Saved |
|---|---|---|---|---|
| App or browser interrupted | – | – | 18 | – |
| Connection and server | 13 | 6 | 13 | 9 |
| Other devices | – | – | 15 | 1 |
| User and account | 4, 7, 14 | 8 | 17 | – |
| Data entered | 12 | 6 | 10 | – |
| Time and repeated actions | 11 | 6 | 5, 18 | 9 |
| Automated systems | – | – | 16 | – |
| Language | – | 20 | – | – |
| Input and accessibility | 19 | – | 19 | 19 |
| Security | 4, 11 | 2 | 5 | 1, 2, 3 |

**Status in the use case:** 19 missing and 1 partial. Case 10 is partial because step 3 asks for the password twice but never says what happens if the two differ.

**Status in the design:** not checked, because I only had the use case. Some of these screens may already exist.

## Questions to settle first

1. How long does a link last, and does a new link cancel the old one?
2. After a reset, are other devices signed out, and is the user signed in automatically?
3. Which sign-in methods exist: password only, Google or Apple, company sign-in, two-step verification?
4. What can someone do if they have lost access to their email?
5. What kind of product is this? I applied no industry rules. For banking, health or business software, ask a security or compliance specialist to check identity proof, activity records and administrator-managed resets.

Levels are my judgement of likelihood and harm, not based on your data. If you have support tickets about sign-in, use them to check the order.

Once you've answered the questions, I can write the confirmed cases into UC-07 as alternative and exception flows.
