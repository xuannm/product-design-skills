# UC-07 Reset password: missing cases

UC-07 describes only the path where everything works. I found 20 missing cases, and **7 of them should be settled before anyone draws screens**. The biggest gap is step 2: it assumes the email has an account and that the message arrives.

I worked from the use case text only. If some of these are covered in another use case or in the designs, cross them off. Times and limits marked † are my suggestions, to confirm with your security or backend team.

## Settle these first

| # | Step | Forgotten case | What the user should see or be able to do |
|---|---|---|---|
| 1 | 1–2 | **The email has no account** | The same message as for a real account: "If an account exists for this email, we've sent a link." A different message lets anyone test who has an account. |
| 2 | 2 | **The email doesn't arrive** (spam, typo, delay) | A "Check your email" screen showing the address typed, with "Resend" (after a 60 s wait†), "Change email" and a spam folder hint. |
| 3 | 3 | **The link has expired** | "This link has expired" with a button to request a new one. Suggested life: 30–60 min†. |
| 4 | 3 | **The link was already used, or replaced by a newer one** | "This link no longer works", with the same button. Decide whether a resend cancels the earlier link; people often open the older email. |
| 5 | 3 | **The new password breaks the rules** | Rules visible before typing, and an error on the field that says which rule failed. |
| 6 | 3 | **The two passwords don't match** | An error on the second field. Neither field is cleared. |
| 7 | 4 | **The account signs in another way** (Google, Apple, company SSO) | On screen, the same neutral message as case 1. The email itself says how to sign in. |

## Then add these

**Requesting the link (steps 1–2)**

8. The email is empty or badly formatted: show an error on the field and send nothing.
9. Too many requests for one email or from one device: limit them, and say when to try again. Do not reveal whether the account exists.
10. The account is locked, suspended, deleted or not yet verified: decide whether a reset is allowed and whether it unlocks the account.
11. The user no longer has access to that email: offer another recovery route or support. Today this is a dead end.
12. The user remembers the password: provide "Back to sign in". The old password should keep working until step 4 is complete.

**Opening the link and setting the password (step 3)**

13. The link opens on another device or browser, or in the web instead of the app: the flow must not depend on the device that started it.
14. An email security scanner opens the link first: opening it must not use it up. Only saving the new password should.
15. The user is already signed in, perhaps to a different account: show which account is being changed.
16. The link expires while the form is open: explain it on submit and offer a new link.
17. The new password is the same as the old one: decide whether to allow it.

**Saving and afterwards (step 4)**

18. The connection drops, the server fails or the user taps twice: keep the user on the form with "Try again", and process the change only once. If the result is unknown, never show "Password changed".
19. Other devices are still signed in: decide whether to sign them out. I recommend yes, because the reset may follow a stolen password.
20. **Someone else requested the reset.** The request email needs "Didn't ask for this? You can ignore it." After the change, send a "Your password was changed" email with a way to report it.

## The existing text also needs fixing

- **Precondition:** "has an account" hides case 1, because the system cannot know this at step 1. Use "User is on the sign-in screen", and handle "no account" as a flow.
- **Postcondition:** it covers success only. Add "The old password no longer works and the link cannot be reused", and for failure "The old password is unchanged".
- **After "Password changed":** the next step is missing. Is the user signed in automatically or sent to sign in? If the account uses two-step verification, the reset should not skip it.

## Flows to paste into UC-07

```
Alternative flows
A1 (step 2) Email not received: user taps Resend after the wait → step 2.
A2 (step 2) Wrong email typed: user taps Change email → step 1.
A3 (step 2) Account uses Google/Apple/SSO: screen shows the neutral
   message; email explains how to sign in. Ends.
A4 (any step before 4) User goes back to sign in: password unchanged. Ends.

Exception flows
E1 (step 1) Email badly formatted: field error → step 1.
E2 (step 2) No account for this email: same neutral message, no reset
   link sent. Ends.
E3 (step 2) Too many requests: message with when to retry. Ends.
E4 (step 3) Link expired, used or replaced: message + Request new link → step 1.
E5 (step 3) Password breaks a rule: error names the rule → step 3.
E6 (step 3) Passwords do not match: error on second field → step 3.
E7 (step 4) Save fails: message + Try again → step 4. Success not shown.
```

This adds these screens or states: "Check your email", link no longer valid, field errors, too many requests, and save failed. It also adds two emails: password changed, and "you sign in with Google/Apple/SSO".

## Questions for you

1. Can people sign in with Google, Apple or SSO? If not, drop case 7 and A3.
2. Is this for an app, the web or both? That decides how much work case 13 is.
3. After the change, should the user be signed in automatically, and should other devices be signed out?
4. Who decides the link lifetime, resend wait and request limits?
