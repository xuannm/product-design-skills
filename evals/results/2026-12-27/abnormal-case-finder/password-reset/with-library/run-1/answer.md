# Missing cases: UC-07 Reset password

UC-07 only describes the version where everything works. I found **26 cases** it should cover: 25 are missing and 1 is partly there. Two are critical because they decide whether a reset really locks an intruder out: **ending other sessions (4b)** and **telling the owner that the password changed (4c)**.

The main flow also has three holes of its own:

- **After step 1,** nothing says what the user sees while waiting for the email.
- **After step 4,** nothing says where the user lands: signed in, or back at sign-in.
- **There is no failure postcondition.** I suggest: "Until step 4 succeeds, the old password keeps working."

I checked the text of the use case only. I had no screens, so some of these states may already be drawn. Behaviours and strings below are proposals. **[TO CONFIRM]** marks those that depend on your system or policy.

## Fix these ten first

IDs are branch numbers, so 3a leaves the main flow at step 3 and can go straight into the use case.

| ID | Situation | Proposed behaviour | UI and suggested text | Level |
|---|---|---|---|---|
| **4b** | The password is changed, but other devices are still signed in. If someone broke in, they stay in. | End all other sessions, or offer to. **[TO CONFIRM]** | Success screen: "Password changed. We signed you out on your other devices." | Critical |
| **4c** | Someone with access to the mailbox resets the password, and the owner is never told. | Send a notice after every change, with a way to report it. Also use a second channel if one is on file. **[TO CONFIRM]** | Email: "Your password was changed. Wasn't you? Secure your account." | Critical |
| **1a** | No account exists for the email entered. Saying so reveals who has an account. | Show the same screen, with the same timing, whether or not the account exists. | "If there's an account for name@example.com, we've sent a reset link." | High |
| **2a** | The email does not arrive: spam, delay, or a typo in the address. | Show the address entered, and offer to resend after a short wait or change the address. | "No email? Check spam, or resend in 0:30." Actions: Resend, Change email | High |
| **3a** | The link has expired. | Explain, and let the user request a new link from that page. | Full page: "This link has expired. Get a new one." | High |
| **3b** | The link was already used, or a newer one replaced it. This is common after tapping Resend. | Only the newest link works. **[TO CONFIRM]** Say what to do, not just "invalid". | Full page: "This link no longer works. Use the latest email, or get a new link." | High |
| **4a** | The connection drops after Save, so the user does not know which password is valid. | Check the result before offering Save again. If it is still unknown, suggest trying the new password. | "We couldn't confirm the change. Try signing in with your new password." | High |
| **1b** | The account signs in through Google, Apple or company SSO and has no password. | Keep the on-screen message from 1a. Explain the right sign-in method in the email. **[TO CONFIRM]** | Email: "You sign in with Google, so there's no password to reset." | High |
| **1f** | The user can no longer open that mailbox. | Offer another recovery route or support, with an identity check. **[TO CONFIRM]** | Link on the waiting screen: "Can't access this email?" | High |
| **3c** | The two passwords differ, or the new one breaks the rules. *Partial: "twice" implies a check, but no outcome is written.* | Show the rules before typing. Put the error at the field and keep the user on the form. | "Passwords don't match." / "Use at least [n] characters." | High |

## The other sixteen

| ID | Situation | Proposed behaviour | Level |
|---|---|---|---|
| **4d** | The account has two-step verification. | A reset must not switch it off or skip it. **[TO CONFIRM]** | Critical if you offer it, otherwise N/A |
| **1d** | Many requests are made for one address, or from one source. | Limit them and state the wait: "Too many requests. Try again in [n] minutes." | Medium |
| **1e** | There is no connection when the request is sent. | Keep the email in the field and offer Retry. Do not show "sent". | Medium |
| **1g** | The account is suspended, deleted or not yet verified. | Keep the neutral screen. Explain the next step by email. **[TO CONFIRM]** | Medium |
| **2b** | The owner gets a reset email they did not request. | Email says: "Didn't ask for this? Ignore it. Your password hasn't changed." | Medium |
| **2c** | The email service is down. | If the outage is known, say so for everyone, so it does not reveal who has an account. | Medium |
| **2e** | The user leaves the app to read the email, and the app restarts. | Return to the waiting screen, not an empty form. | Medium |
| **3d** | The link expires while the user is typing. | Say so on Save and offer a new link. | Medium |
| **3e** | The link opens on another device, or in a browser when the request came from the app. | Let the whole reset work in any browser, then show how to return to the app. | Medium |
| **3f** | The browser is already signed in to a different account. | Show which account is being reset before Save. | Medium |
| **3g** | A mail security scanner opens the link before the user does. | Opening must not use up the link. Only a successful save does. | Medium |
| **3h** | The user relies on a screen reader, large text or a password manager. | Announce errors, allow paste and autofill, and add a "Show password" control. | Medium |
| **1c** | The email is badly formed, for example "name@". | Error at the field: "Enter an email like name@example.com." | Low |
| **2d** | The user remembers the old password and stops. | The old password still works. Keep "Back to sign in" visible. | Low |
| **4e** | Save is tapped twice. | Save once and show progress. The second tap must not cause a "link already used" error. | Low |
| **4f** | The new password is the same as the old one. | Allow it or refuse it with a reason. **[TO CONFIRM]** | Low |

## Coverage by step

Every ID is missing from the use case except 3c, which is partial. "–" means I found no relevant case.

| Dimension | 1. Request | 2. Email | 3. New password | 4. Save |
|---|---|---|---|---|
| App or device state | – | 2e | 3e | – |
| Connection | 1e | – | – | 4a |
| User and account | 1a, 1b, 1f, 1g | 2d | 3f | – |
| Data entered | 1c | – | 3c | 4f |
| Time and repeated taps | – | 2a | 3a, 3d | 4e |
| Several requests at once | – | – | 3b | – |
| System and services | – | 2c | 3g | – |
| Input and accessibility | – | – | 3h | – |
| Security | 1d | 2b | – | 4b, 4c, 4d |

I left out power, connected devices and display conditions because they do not change this flow. If you support several languages, also check which language the email and the reset page use.

## Questions for product and engineering

1. Does a reset end all other sessions? Is the user signed in afterwards?
2. How long does a link last, and does a new request cancel the old link?
3. Which sign-in methods exist: password only, Google or Apple, SSO, two-step verification?
4. What is the recovery route when the mailbox is lost?
5. What are the password rules and the request limits?
6. Can one email address belong to more than one account?
7. **What kind of product is this?** I applied no industry-specific rules. For banking, health, business software or children's accounts, a security or compliance specialist should check identity proof, administrator-controlled resets and notification duties.

Start with questions 1 to 3, because their answers change the most branches. If you share the screens, I can mark which cases are already drawn. I can also write the ten priority cases as full exception flows with acceptance criteria.
