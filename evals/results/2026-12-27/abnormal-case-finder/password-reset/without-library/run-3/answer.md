UC-07 only covers the path where everything works. With no alternative or exception flows written, I found 20 missing cases. **Seven are must-haves**; the rest can follow.

The behaviours below are my proposals, not something your file states. Items marked **[confirm]** depend on a product or security decision.

## Must have: the flow breaks or is unsafe without these

| # | Step | Missing case | Proposed behaviour |
|---|---|---|---|
| 1 | 1 | Email has no account | Show the same message as for a real account: "If an account exists for this email, we've sent a link." Do not reveal who is registered. Keep the response time similar too. |
| 2 | 2 | Email never arrives (spam, typo, delay) | "Check your email" screen shows the address entered, a spam hint, "Resend" with a short wait, and "Use a different email". |
| 3 | 3 | Link has expired | "This link has expired" with one button: "Send a new link". Lifetime, e.g. 30–60 min **[confirm]**. |
| 4 | 3 | Link already used, or replaced by a newer one | Links work once, and only the latest is valid. Explain this and offer a new link. |
| 5 | 3 | New password breaks the rules | Show the rules before typing. Put the error next to the field and say what to fix. |
| 6 | 3 | The two passwords do not match | Error on the second field; keep the user on the page. Consider one field with "Show password" instead **[confirm]**. |
| 7 | 4 | Other devices are still signed in | Sign out all other sessions, so someone who stole the old password loses access **[confirm]**. |

## Should have: common situations and abuse

| # | Step | Missing case | Proposed behaviour |
|---|---|---|---|
| 8 | 1 | Email is empty or badly formatted | Inline error; nothing is sent. |
| 9 | 1 | Many requests in a row | Limit by account and by source. The message must not reveal whether the account exists. |
| 10 | 1 | Account uses Google, Apple or company sign-in and has no password | Explain by email, not on screen, how they sign in **[confirm these methods exist]**. |
| 11 | 1 | Account is locked, suspended, deleted or not yet verified | Decide for each state whether a reset is allowed and whether it unlocks the account **[confirm]**. |
| 12 | 1 | User no longer has access to that email | Route to support or another recovery method. Without one, this is a dead end. |
| 13 | 3 | Link opened on another device or browser | It should still work, without needing the original session. |
| 14 | 3 | Mail scanner opens the link before the user does | Opening the link must not use it up; only saving the password does. |
| 15 | 4 | Network or server fails while saving | Say the password was not confirmed as changed, and allow a retry. A double tap must not cause a false error. |
| 16 | 4 | The user did not request the reset | The reset email says "Ignore this if it wasn't you". After a change, send a second email with a way to report it. |

## Edge cases

| # | Step | Missing case | Proposed behaviour |
|---|---|---|---|
| 17 | 3 | Link expires while the user is typing | Explain on submit and offer a new link. |
| 18 | 3 | New password is the same as the old one | Allow or reject **[confirm]**. |
| 19 | 3 | User is already signed in, perhaps to another account | Show which account is being reset. |
| 20 | 4 | Account has two-step verification | A reset must not switch it off or bypass it **[confirm it exists]**. |

The user can also stop at any point, for example by remembering the password. Until step 4 succeeds, the **old password should keep working**, and step 1 needs a "Back to sign in" link.

## Gaps in the use case itself

- **Precondition:** "has an account" hides cases 1, 10 and 11. Suggested: "User is on the sign-in screen and cannot sign in."
- **Postcondition:** covers success only. Add: "The old password no longer works, the link is no longer valid, and the user has been notified." For failure: "The old password is unchanged."
- **Step 4:** does not say where the user goes next: signed in automatically, or back to sign-in **[confirm]**.

## Ready to paste

```
Alternative flows
A1 (step 2) Email not received: user taps "Resend" or "Use a different email". Return to step 2 or 1.
A2 (step 3) Link opened on another device: flow continues at step 3.
A3 (steps 1-3) User stops: password unchanged. Use case ends.

Exception flows
E1 (step 1) No account for this email: same confirmation shown, no reset link sent. Use case ends.
E2 (step 1) Too many requests: neutral message, no further link sent for now. Use case ends.
E3 (step 3) Link expired, used or replaced: system explains and offers a new link. Return to step 1.
E4 (step 3) Password breaks a rule or does not match: inline error. Stay at step 3.
E5 (step 4) Save fails: system shows an error and allows a retry. Stay at step 3.
```

## Screens and emails to add

1. "Check your email", with resend
2. Link no longer valid
3. New password, with rules and error states
4. Could not save, try again
5. "Your password was changed" email

## Questions for you

1. Is email and password the only way to sign in, or are there also Google, Apple, company sign-in or two-step verification?
2. How long should a link last, and should a reset sign out other devices?
3. What should happen to someone who has lost access to their email?

If you can only do a few now, start with **1, 2, 3, 4 and 7**: the first four are where users get stuck or account details leak, and 7 decides whether a reset really protects the account.
