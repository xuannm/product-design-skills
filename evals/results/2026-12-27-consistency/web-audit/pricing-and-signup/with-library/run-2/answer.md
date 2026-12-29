# Web audit: Flowdesk pricing, sign-up, payment, first dashboard

**Don't release yet. Fix the platform fee first, then what happens after "Pay", then the sign-up form.** The fee and the missing payment confirmation are critical because they concern what people are charged. The form problems will stop some people from signing up at all.

Source: your written description (`pricing-screens.md`), not the screens or a live URL · Breakpoints: desktop 1440, mobile 390 · Market: not stated · Method: web audit checklist plus its SaaS additions (I assumed B2B software from the plans and per-user pricing)

**2 critical · 11 major · 2 minor**

## Fix in this order

1. **Show the full price on the plan cards (#1).** Best: fold the 12% into the price, so the cards read 10.08 / 32.48 / 88.48, or drop the fee. If it must stay separate, put it beside each price at normal text size and show the total before sign-up.
2. **Design what follows "Pay" (#2, #3).** You need a confirmation, a receipt email and a declined-card state.
3. **Repair the sign-up form (#4–#7).** Add visible labels and written error messages, allow paste, and cut the fields to email and password unless the others are needed now.
4. **Rename the "Submit" buttons and rewrite the headline (#8, #9).** This is a small copy change on the page that has to sell the product.
5. **Give the empty dashboard a first step (#10).** Otherwise a customer who has just paid lands on a blank table.

Stopping the banner (#11) is also quick: show one static offer, or remove it.

## Findings

All apply to all breakpoints, as described. "Measured" means calculated from values in your file. "Stated" means your file says it. "Inferred" means the file doesn't mention it, so check the design.

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | COM-01, WTR-02, A11Y-01 | **Critical** | PRC-010, note under cards; PRC-030, total | The fee is disclosed, but in text many people will miss. The amount first appears at payment, after they have filled in the sign-up form. | 11 px, #9AA0A6 on white = 2.64:1 (needs 4.5:1). Team is 29 on the card and 32.48 with the fee; for 5 users, 145 becomes 162.40 a month. | All-in price on the cards. Making the note darker fixes contrast, not the late total. | Measured |
| 2 | COM-04, WFM-06 | **Critical** | PRC-030, after "Pay" | Nothing confirms the payment. People may wonder whether it worked, or try to pay again. | No confirmation drawn; note says "goes to dashboard". No email or refund terms mentioned. | Confirmation with plan, users, amount charged, next billing date, reference and a "Set up your workspace" button. Email the receipt. Put refund and cancellation terms beside "Pay". A clear confirmation at the top of the dashboard also works. | Stated; email and terms inferred |
| 3 | WST-03, WFM-04 | Major | PRC-030, card form | No state for a declined card, lost connection or payment in progress. | None described | Say what failed and whether money was taken, keep safe entries, offer a retry, and block a double charge. | Inferred |
| 4 | A11Y-06, WFM-02 | Major | PRC-020, all six fields | Field names disappear as soon as someone types, so entries are hard to check. | "Placeholder text only, no labels" | Permanent label above each field; format hints below it. | Stated |
| 5 | A11Y-06, WFM-04 | Major | PRC-020, errors | A red border doesn't say what is wrong or how to fix it, and people who can't distinguish the colour may miss it. | "Red border only, after pressing the button" | Message beside the field, e.g. "Enter an email address like name@company.com". Check when the person leaves the field, and keep what they typed. | Stated |
| 6 | A11Y-07, WFM-03 | Major | PRC-020, Password | Blocking paste gets in the way of password managers and pushes people to weaker passwords. | "Blocks paste" | Allow paste and autofill, add "Show password", and state the rules up front. | Stated |
| 7 | WFM-01 | Major | PRC-020, Phone, Company, Company size, How did you hear about us | Four of the six required fields have no stated purpose. Phone is the most sensitive. | "All required" | Remove them, or ask after sign-up as optional. If phone is needed, say why. | Stated |
| 8 | WCT-03 | Major | PRC-010, card buttons | "Submit" doesn't say what the click does, and all three are the same. | Button text: "Submit" | "Choose Starter", "Choose Team", "Choose Business". Use "Start free trial" only if there is one. | Stated |
| 9 | WCT-01 | Major | PRC-010, headline | It greets people but doesn't say what the product does or what to do here. | "Welcome to Flowdesk" | Pattern: "[What Flowdesk does] for [who]. Choose a plan." I need the product description to write the real line. | Stated |
| 10 | WST-01, WST-06, SAAS-ONB-01 | Major | PRC-040, table | A new customer sees column headers and no way to begin. | "Empty table … no text" | One line on what will appear here, one main button to create or import the first item, and optional sample data. | Stated |
| 11 | A11Y-09, WHP-04 | Major | PRC-010, banner | The movement can't be stopped, 4 seconds may be too short to read an offer, and it competes with the plans. | Rotates every 4 s, no pause (WCAG 2.2.2) | One static offer. If it must rotate: pause, previous and next controls. | Stated |
| 12 | SAAS-BILL-01, COM-01 | Major | PRC-010 to PRC-030 | Prices are per user, but no step asks how many users. The total may be wrong or a surprise. | Payment shows "plan price plus the platform fee"; no user count described | Let people set the number of users, and show users × price = total per month. | Inferred |
| 13 | COM-05 | Major | PRC-010, plan cards | Nothing described explains why Team costs over three times Starter. | Only names, prices and a badge described | List what each plan includes, in the same order, with differences marked. | Inferred |
| 14 | WTR-03 | Minor | PRC-010, "Most popular" | The claim needs to be true. | No data supplied | Keep it if sales data supports it; otherwise use "Best for teams of X–Y", if accurate. | To verify |
| 15 | COM-01 | Minor | PRC-010, prices | No currency or tax position is described. | "9, 29, 79" | Show the currency, and whether tax is included. | Inferred |

## What to keep

- Body text contrast of 12.6:1 is well above the 4.5:1 minimum.
- The footer names the company, its registered address and a contact link.
- The page has a one-column layout at 390.

## Legal points to confirm

These are risks for counsel, not conclusions.

- **Fee:** a mandatory fee shown faintly and totalled only at payment may be a risk under price-transparency or unfair-practice rules, depending on the market.
- **"Pay" button:** some markets, including the EU for consumer sales, expect specific order-button wording and a summary beside it.
- **Subscription:** renewal and cancellation terms aren't described on any screen.
- **Accessibility:** if you sell to consumers in the EU, the form problems may matter under the European Accessibility Act.
- **Personal data:** no privacy notice or terms link is mentioned at sign-up or in the footer.

## Not checked

- **Needs the design file:** touch target sizes, contrast of the badge, buttons, placeholders and red border, focus styles, main navigation.
- **Needs a working build:** keyboard use, screen-reader output, loading speed, layout shift, 200% zoom, and reflow at 320 px. The 390 layout doesn't prove the 320 one.
- **Not covered:** tablet layout, translations, and a full WCAG 2.2 review.

## Questions for you

1. Can the 12% fee be folded into the price or removed? Who decides? This settles fix 1.
2. Where does the number of users get set?
3. Which markets do you sell to, and to businesses only or also to consumers?
4. Do sales or legal need phone, company or company size at sign-up?

If you send the Figma link or a staging URL, I can confirm the inferred items and check most of the "Not checked" list.
