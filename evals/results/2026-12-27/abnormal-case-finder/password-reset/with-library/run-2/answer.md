# Missing cases: UC-07 Reset password

UC-07 describes only the path where everything works. I found **22 missing cases, 3 of them critical**. Write these three first:

- **1a:** the email has no account, and the reply reveals that.
- **2b:** someone else asked for the reset.
- **4b:** the password changes, but an intruder stays signed in.

I compared the cases with the use case text only. No screens were attached, so I can't say whether any of them is already drawn. Every behaviour below is a proposal, and **[confirm]** marks what depends on your product or dev team.

## The ten to fix first

IDs are branch numbers: 3a leaves the main flow at step 3, so you can paste them in as alternative or exception flows.

| ID | Situation | Proposed behaviour | UI to draw | Suggested text | Level |
|---|---|---|---|---|---|
| 1a | The email has no account. Saying so lets anyone test who is a customer. | Show the same screen, with similar timing, whether or not the account exists. | "Check your email" screen | "If this email has an account, we've sent a reset link." | Critical |
| 2b | The user gets a reset email they did not ask for. | The old password keeps working until step 4 is complete. The email says what to do. | Email content | "Didn't ask for this? Ignore this email. Your password hasn't changed." | Critical |
| 4b | The password is changed, but other devices stay signed in, perhaps including an intruder's. | End other sessions, or offer to **[confirm]**. Send a "password changed" email with a way to report it. | Success screen and email | "Password changed. We've signed you out on other devices." | Critical |
| 3a | The link has expired, either before opening or while the form is open. | Explain, and offer a new link from the same screen. Lifetime **[confirm]**. | Full-page error with a button | "This link has expired. Send a new one." | High |
| 3b | The link was already used, or a newer one replaced it. Some mail security scanners also open links before the user does. | Only the newest link works. Opening the page must not use up the link; only saving does **[confirm]**. | Same page as 3a, different text | "This link no longer works. Use the latest email or send a new link." | High |
| 2a | The email is late, in spam, or never arrives. | Show the address entered, a spam hint, Resend after a short wait, and "Change email". | "Check your email" screen | "No email? Check spam or send it again in 0:30." | High |
| 4a | The connection drops after Save. The password may have changed, but a retry says the link is used. | Check the result before showing an error. If it is unknown, send the user to try the new password. Ignore a double tap on Save. | Saving state, then a message | "We couldn't confirm the change. Try signing in with your new password." | High |
| 1b | The account signs in with Google, Apple or company sign-in and has no password. | Keep the screen from 1a. Explain the sign-in method in the email only **[confirm]**. | Email variant | "You sign in with Google, so there's no password to reset." | High |
| 3c | The new password breaks the rules, or matches the old one if you forbid that **[confirm]**. | Show the rules before typing. Keep the form open and name the rule that failed. | Hint and field error | "Use at least [n] characters." | High |
| 2c | The user can no longer open that mailbox. | Offer a recovery route with an identity check. Never change the email on request alone **[confirm]**. | Link to a help or recovery flow | "Can't use this email? Get help." | High |

## The other twelve

| ID | Situation | Proposed behaviour | Level |
|---|---|---|---|
| 1c | The email is empty, badly formed or mistyped | Field error for a bad format. A valid-looking typo is caught by showing the address in 2a. | Medium |
| 1d | Many requests in a row, or a double tap on Send | Send once per tap and limit repeats: "Too many requests. Try again in [n] minutes." | Medium |
| 1e | No connection or a server fault when requesting or opening the link | Keep the typed email and offer Retry. Don't show "Check your email". | Medium |
| 1f | The account is locked, suspended or not yet verified | Decide whether a reset unlocks it. Explain by email, not on screen **[confirm]**. | Medium |
| 2d | The email language differs from the app language | Use the account language, or the language of the request **[confirm]**. | Low |
| 3d | The two passwords don't match | Error on the second field; keep the first entry. A "show password" control could replace typing twice. | Medium |
| 3e | The link opens on another device, or where the app isn't installed | The reset works fully in a browser. | Medium |
| 3f | Someone is already signed in, perhaps to a different account | Show which account is being reset (partly hidden) before saving. | Medium |
| 3g | The user leaves the form halfway | Nothing changes. The link still works until it expires. | Medium |
| 3h | The user relies on a screen reader or a password manager | Allow paste and autofill, and announce errors. | Medium |
| 4c | The save clearly fails | Say the old password still works, and offer Retry with the same link. | Medium |
| 4d | What happens after "Password changed" | Decide: signed in automatically, or sent to sign-in? Two-step verification, if you have it, should still apply **[confirm]**. | Medium |

## Where the gaps are

Every ID below is missing from the use case. A dash means I found no case that changes what the user sees.

| Dimension | 1 Request | 2 Email | 3 New password | 4 Save |
|---|---|---|---|---|
| Device or app state | – | – | 3e, 3g | – |
| Connection and system faults | 1e | 2a | 1e | 4a, 4c |
| User and account | 1b, 1f | 2c | 3f | 4d |
| Data entered | 1a, 1c | – | 3c, 3d | – |
| Time and repeated actions | 1d | 2a | 3a, 3g | 4a |
| Several links or devices | – | – | 3b, 3e | 4b |
| Language | – | 2d | – | – |
| Input and accessibility | – | – | 3h | – |
| Security | 1a, 1d | 2b, 2c | 3a, 3b | 4b, 4d |

I left out power, because it adds nothing specific here. Display conditions such as large text and small screens need the actual screens.

The use case also needs a **failure postcondition**: "The old password still works and no session has changed."

## Questions for product and dev

1. How long does a link last, and does a new one cancel the old one?
2. Which sign-in methods exist besides email and password? Is there two-step verification?
3. Does a reset end other sessions and unlock a locked account?
4. Where does the user land after success?
5. What is the recovery route when the mailbox is lost?
6. What product is this for? I used no industry rules. For banking, health or business accounts, the identity checks and company sign-in cases may be stricter, and a security specialist should review 1a, 2b, 2c and 4b in any case.

If you send the screens, I can mark which of the 22 are already designed.
