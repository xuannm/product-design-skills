# Pre-release audit: pricing, sign-up, payment, first dashboard

**Verdict: don't release yet.** Fix the platform fee first. The advertised prices are not what people pay, and the only notice is 11 px pale grey text. Next, fix the sign-up form and add a payment confirmation.

I worked from the written description, not rendered screens or code. Findings marked "check" need confirming.

## Fix first: before release

### 1. The real price is hidden until payment (PRC-010, PRC-030)
The cards show 9 / 29 / 79, but a 12 % fee applies to every plan. The total first appears on the payment screen, after a six-field sign-up.

| Plan | Shown | Actually charged, per user per month |
|---|---|---|
| Starter | 9 | 10.08 |
| Team | 29 | 32.48 |
| Business | 79 | 88.48 |

The note's colour, #9AA0A6 on white, has a contrast of about 2.6:1. WCAG AA (1.4.3) requires 4.5:1 for text this size.

**Fix:** put the fee-inclusive price on the cards as the main number. If the fee must stay separate, show it beside the price at body size: "29 + 3.48 platform fee = 32.48 per user / month". Darkening the grey note alone is not enough.

**Legal check:** adding mandatory fees late ("drip pricing") is restricted in several markets, especially for consumers. Ask counsel about your launch markets.

### 2. Sign-up errors are shown only by a red border (PRC-020)
People aren't told what is wrong, and some won't perceive the change at all. This fails WCAG 3.3.1 (Error Identification) and 1.4.1 (Use of Color), both Level A.

**Fix:**
- Put a text message under each field that says how to fix it, such as "Enter an email address like name@company.com".
- Link each message to its field in code, and move focus to the first error or to an error summary.
- Keep everything the user typed.

### 3. Sign-up fields have no labels (PRC-020)
Placeholders vanish on typing, so people can't check their entries, and autofilled forms become hard to review. This fails WCAG 3.3.2 (Labels or Instructions, Level A).

**Fix:** add a permanent visible label above each field, tied to it in code. Show password rules before submission. Set `autocomplete` values for email, new password, company and phone.

### 4. Nothing confirms the payment (PRC-030 → PRC-040)
After "Pay", the user lands on an empty table. They can't tell whether the payment worked, and may pay again or contact support.

**Fix:** add a confirmation screen, or a clear persistent message on the dashboard. Show the plan, number of users, amount charged, next billing date and where the receipt was sent. Also design the processing, declined-card and bank-authentication states, and prevent double charges from repeated clicks.

### 5. The banner rotates every 4 seconds and can't be paused (PRC-010)
This fails WCAG 2.2.2 (Pause, Stop, Hide, Level A) and pulls attention from the plan comparison.

**Fix:** show one static offer. If all three must stay, stop the auto-rotation and let users move between them.

### 6. The password field blocks paste (PRC-020)
This obstructs password managers and encourages weaker passwords. If the login screen does the same, it risks failing WCAG 3.3.8 (Accessible Authentication, AA).

**Fix:** allow paste and add a show/hide control. This is probably a very small change, so ship it with items 2 and 3.

## Fix next: same release if you can

7. **Six required fields is too many (PRC-020).** Phone, company size and "How did you hear about us" don't appear necessary to open an account. Remove them, make them optional, or ask after sign-up. If phone is required, say why.
8. **The plan buttons say "Submit" (PRC-010).** Nothing is being submitted, and three identical buttons are ambiguous out of context. Use "Choose Starter", "Choose Team" and "Choose Business".
9. **The first dashboard is a dead end (PRC-040).** Replace the bare table with one line on what will appear there and one main action. For example: "No projects yet. Create your first project to start tracking work." (Swap in your real object name.)
10. **"Pay" doesn't state the amount (PRC-030).** Use "Pay 32.48 per month", with the real total and currency. Nearby, show the plan, users, fee, any tax, renewal and how to cancel.

## Polish

11. **The headline says nothing about the product or the choice (PRC-010).** Replace "Welcome to Flowdesk" with something like "Choose a plan for your team".
12. **"Most popular" needs evidence.** Keep it only if sales data supports it. Otherwise use a claim you can support, such as "For teams of 5–20", if that is true.

## Already working
- Body text contrast of 12.6:1 is well above the AA minimum.
- The page reflows to one column at 390 px. Also check 320 px, the width WCAG 1.4.10 uses.
- The footer gives the company name, address and a contact link.

## Check: the file doesn't say
- Which currency is it, and is tax included?
- What do the plans include? No features are described, so I can't judge whether people can compare them.
- Where does the user set the number of users? Prices are per user, but no step asks for it.
- Is the chosen plan carried through sign-up, and can it be changed at payment?
- Do the card fields have labels, text errors and autofill?
- Do keyboard use, visible focus, screen reader output, touch target sizes and 200 % zoom work? These need the built pages.

## Suggested order of work
1. **Decide today:** can the fee go into the card price? This needs the pricing owner, and it changes the cards, the payment summary and the button.
2. **One form pass:** items 2, 3, 6 and 7.
3. **One payment pass:** items 4, 9 and 10.
4. **Quick pricing-page edits:** items 5, 8, 11 and 12.
5. **Retest before release:** go from pricing to dashboard on desktop and mobile, by keyboard and with a screen reader. Include a form error and a declined card.

**Two questions for you:** which countries are you launching in, and do you sell to consumers as well as businesses? The answers decide how serious the legal side of item 1 is.
