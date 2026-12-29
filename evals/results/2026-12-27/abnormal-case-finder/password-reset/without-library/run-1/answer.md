UC-07 only covers the case where everything works. The biggest gaps are an **unknown email**, a **dead link**, an **email that never arrives**, and **what happens to existing sessions** after the change. I'd write those first.

I only had the use case text, not the screens, so some of these may already be designed. Numbers marked * are my suggestions, to confirm with your security or backend team.

## Must have before build

| # | Step | Missing case | Suggested behaviour |
|---|---|---|---|
| E1 | 1 | Email has no account | Show the same message as for a known email: "If an account exists for this address, we've sent a link." Otherwise anyone can find out who has an account. Response time should not give it away either. |
| E2 | 1 | Email is empty or badly formatted | Inline error, keep what the user typed. |
| E3 | 2 | Email doesn't arrive (spam, typo, delay, bounce) | "Check your email" screen showing the address entered, a spam hint, "Resend" with a wait (60 s*), and "Use a different email". |
| E4 | 1–2 | Many requests in a row | Limit by account and by sender. Don't lock the account, or a stranger could lock someone out. |
| E5 | 3 | Link has expired (30–60 min*) | "This link has expired" with a button to request a new one. |
| E6 | 3 | Link already used, or replaced by a newer one | Same recovery as E5. Decide whether a resend cancels older links, and say "use the most recent email" if so. |
| E7 | 3 | Link is broken or incomplete | Same recovery as E5, without technical wording. |
| E8 | 3 | The two passwords don't match | Inline error on the second field; keep the first. |
| E9 | 3 | Password breaks the rules (too short, too common) | Show the rules before typing, and say which one failed. |
| E10 | 4 | Save fails: no network or server error | State clearly that the password has **not** changed, and allow a retry. The link must not be used up by a failed save. |
| E11 | 4 | User is signed in on other devices | Decide: sign out everywhere, or offer the choice. If someone else got into the account, leaving their session open defeats the reset. |
| E12 | 4 | Someone else made the change | Send a "Your password was changed" email with a "This wasn't me" route. |

## Alternative flows to add

- **A1. User remembers the password:** a way back to sign-in at every step. The old password keeps working until step 4 finishes.
- **A2. User didn't request the reset:** the email says it can be ignored and that nothing has changed.
- **A3. Link opens on another device or browser:** it should work there, and the original screen shouldn't be left waiting with no way on.
- **A4. Link opens in the browser when the app is installed, or the reverse:** define where it opens and how the user gets back.
- **A5. Account uses Google, Apple or company sign-in and has no password:** explain this in the email, not on screen, so E1 still holds.
- **A6. User no longer has access to that email:** a route to support or another recovery method. Today this is a dead end.
- **A7. Account is unverified, suspended or deleted:** decide what each one gets. The on-screen message stays the same as E1.
- **A8. Account has two-step verification:** a reset should not switch it off or skip it.

## Smaller cases, easy to miss

- An email security scanner opens the link before the user does. Use up the link when the password is **saved**, not when the page opens.
- The user leaves the form open until the link expires, then taps Save.
- The user double-taps "Send" or "Save".
- The new password is the same as the old one: allow or refuse?
- Password managers and paste must work in both fields. A "show password" control helps, and may let you drop the second field.
- Screen readers must announce errors and the success message.

## Gaps in the use case itself

- **Precondition:** "has an account" hides E1, A5 and A7. Change it to "User is on the sign-in screen".
- **Step 3** joins two actions. Split it into "opens the link", "system checks the link" and "enters a new password", so E5–E7 have a step to attach to.
- **Step 4** has no next action. Is the user signed in automatically, or sent to sign-in?
- **Postcondition:** add that the old password no longer works, the link can't be reused, and what happens to other sessions.
- **Failure postcondition:** if the flow stops at any point, the old password still works.

## Example, ready to paste

> **E5. Link has expired** (from step 3)
> 3a. User opens a link that is past its time limit.
> 3b. System shows "This link has expired" and a "Send a new link" button.
> 3c. User taps the button and confirms their email. The flow returns to step 2.
> **Result:** the password is unchanged.

## Decisions I need from you

1. Can accounts exist without a password (Google, Apple, company sign-in)? If not, drop A5.
2. After a reset, do we sign out all other devices? I'd recommend yes.
3. After success, do we sign the user in or send them to sign-in? I'd suggest sign-in: it is simpler and keeps two-step verification intact.
4. Is this for web, app or both? If only one, A4 gets much smaller.

With those answers, the remaining flows can be written in the same format as E5.
