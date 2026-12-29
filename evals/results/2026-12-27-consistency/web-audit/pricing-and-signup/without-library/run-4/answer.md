# Pre-release audit: pricing, sign-up, payment, first dashboard

**Do not release yet. Fix the platform fee first.** The pricing page shows prices nobody can pay. The 12 % fee appears only in 11 px pale grey text, and its effect on the total is first visible at payment. That is a trust problem and possibly a legal one.

I worked from the written description, not the rendered screens or code. Points that need checking there are marked.

## Fix first, in this order

| # | Screen | Problem | Fix | Severity |
|---|---|---|---|---|
| 1 | PRC-010, PRC-030 | Mandatory fee is hidden until payment | Show the full price on the cards | Blocker |
| 2 | PRC-020 | Errors are only a red border | Add a text message to each field | Blocker |
| 3 | PRC-020 | Fields have no labels | Add permanent visible labels | Blocker |
| 4 | PRC-030 | Nothing confirms the payment | Design success, failure and pending states | Blocker |
| 5 | PRC-020 | Password field blocks paste | Allow paste and autofill | Blocker, small fix |
| 6 | PRC-010 | Banner rotates and cannot be paused | Replace it with one static offer | Blocker, small fix |
| 7 | PRC-030 | "Pay" states no amount or terms | Add an order summary and a specific button | High |
| 8 | PRC-010 | Plan buttons say "Submit" | "Choose Team", and so on | High, small fix |
| 9 | PRC-020 | Six required fields | Ask only for what the account needs | High |
| 10 | PRC-040 | First visit is an empty table | Add an explanation and a first action | High |
| 11 | PRC-010 | Headline says nothing about the product | State the benefit or the choice | Medium |

## Blockers in detail

### 1. The advertised price is not the real price

| Plan | Shown | Actually charged, with 12 % fee |
|---|---|---|
| Starter | 9 | 10.08 |
| Team | 29 | 32.48 |
| Business | 79 | 88.48 |

All figures are per user per month. A ten-person Team plan looks like 290 and costs 324.80.

The disclosure text also fails contrast. #9AA0A6 on white is about **2.6:1**, against the 4.5:1 that WCAG 1.4.3 (AA) requires for text this size.

- **Best fix:** include the fee in the card price and drop the separate line. If everyone pays it, it is part of the price.
- **If the fee must stay separate:** put "32.48 per user / month, including 12 % platform fee" on the card at normal text size and contrast. Making the grey note darker is not enough.
- Add the currency, which the description does not mention, and say whether tax is included.
- **Ask legal before release.** Mandatory fees revealed late ("drip pricing") are restricted in several markets, especially for consumers. The answer depends on where you sell and whether you sell to consumers.

### 2. Errors do not say what is wrong

A red border relies on colour alone (WCAG 1.4.1) and does not describe the error in text (3.3.1).

- Put a message below the field: "Enter an email address like name@company.com".
- Link the message to its field in code, and move focus to the first error or to an error summary.
- Keep everything the user typed.
- Show the password rules before the user submits.

### 3. Placeholders are not labels

They disappear on typing, so people cannot check their entries, and they are often too pale. This puts WCAG 3.3.2 (Labels or Instructions) at risk.

- Put a visible label above every field and associate it in code.
- Use placeholders only for examples, if at all.
- Set `autocomplete` values for email, new password, organisation and phone (1.3.5 applies to fields about the user).

### 4. Payment ends without confirmation

Landing on an empty dashboard after paying leaves people unsure whether it worked. Some will pay again or contact support.

- **Success:** plan, number of users, amount charged, next billing date, where the receipt was sent, and a "Set up your workspace" button. This can be a page or a clear message on the dashboard.
- **Failure:** what happened, whether money was taken, and how to retry with the form data kept where card security rules allow.
- **Processing:** disable the button after the first press and prevent double charges on the server.

### 5. Paste is blocked

This hinders password managers and encourages weaker passwords. It may also fail WCAG 2.2 criterion 3.3.8 (AA) if no other accessible route exists. Remove the block and add a show/hide control.

### 6. The banner cannot be paused

Content that moves automatically for more than five seconds beside other content needs a way to pause, stop or hide it (WCAG 2.2.2, Level A). Four seconds is also short for reading an offer. One static offer solves both; otherwise add a pause button and manual controls.

## High and medium priority

- **7. Payment button and summary.** Show plan, users × price, fee, tax, total, renewal and cancellation terms above the button. Label it "Pay 324.80 per month" with the currency. Some markets require wording that makes the payment obligation explicit.
- **8. "Submit" on plan cards.** Three identical labels do not say which plan is chosen or what happens next. Use "Choose Starter", "Choose Team" and "Choose Business", and carry the choice visibly through sign-up.
- **9. Sign-up length.** Keep email and password. Move company and company size to onboarding unless billing needs them. Make phone optional or remove it, and make "How did you hear about us" optional and later.
- **10. Empty dashboard.** Say what will appear here, why it is useful, and offer one main action, such as "Create your first project" (adapt it to your product). An example or import option helps too.
- **11. Headline.** "Welcome to Flowdesk" does not help anyone choose. Try "Choose a plan for your team", plus one line on what Flowdesk does.

## Missing from the description

- **Number of users:** prices are per user, but no screen asks how many. Without this, the total cannot be right for a team. **Resolve this together with item 1.**
- **Plan differences:** no features or limits are described on the cards.
- **"Most popular":** keep the badge only if sales data supports it.
- **Terms:** no trial, renewal, cancellation or refund information, and no terms or privacy links, are mentioned.

## Already fine

- Body text contrast of 12.6:1 is well above the requirement.
- The layout reflows to one column at 390. Also check it at 320 px, the width WCAG 1.4.10 uses.
- The footer gives the company name, address and a contact link.

## Not checked

Keyboard order, focus visibility, screen reader output, touch target sizes, placeholder and button contrast, card form labels and errors, real mobile layouts, and performance. Test these in the build before release.

## Questions for you

1. Does every customer pay the 12 % fee? If so, can it go into the price?
2. Which countries do you sell in, and to consumers, businesses or both?
3. Where does the customer set the number of users?

**If time is short:** items 5, 6 and 8 look like quick changes to hand over now. Settle the fee and user-count decisions in parallel, because they change the cards, the payment summary and the confirmation.
