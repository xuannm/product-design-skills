# Web audit: Flowdesk pricing, sign-up, payment, first dashboard

**Don't release yet.** Two critical problems affect people's money: the 12% platform fee is almost hidden until payment, and nothing confirms that a payment went through. Fix those first, then the sign-up form.

I worked from your written description, not from Figma or a live page. The contrast ratio and the prices with the fee are calculated from your values. Everything else is judged from the text. "All" means both 1440 and 390.

**Count:** 2 critical, 8 major, 0 minor

## Fix in this order

1. **Show the full price on the plan cards** (finding 1).
2. **Design what happens after "Pay"**: success, declined and pending (finding 2).
3. **Repair the sign-up form**: visible labels, written error messages, paste allowed (findings 3–5).
4. **Replace "Submit" on the plan cards and stop the banner rotating** (findings 6–7).
5. **Give the empty dashboard a first step** (finding 8).

Findings 9 and 10 are also major, but they block nobody. They are mostly cuts and copy, so include them if you can.

## Findings

| # | Level | Where | Problem and evidence | Fix | Codes |
|---|---|---|---|---|---|
| 1 | Critical | PRC-010 and PRC-030, all | The cards show 9, 29 and 79, but people pay 10.08, 32.48 and 88.48 per user. The only warning is 11 px grey text at **2.6:1** contrast (4.5:1 needed). The real total first appears at payment. | Put the full price on each card. If the fee must stay separate, show it beside the price: "29 + 3.48 platform fee = 32.48 per user per month". Use readable text; #5F6368 on white gives 6.0:1. Darkening the footnote alone is not enough. | COM-01, WTR-02, PD-04, A11Y-01 |
| 2 | Critical | PRC-030 to PRC-040, all | No confirmation is drawn; the note says "goes to dashboard", which is an empty table. People cannot tell whether they paid, and may pay again or contact support. | Add a confirmation with plan, seats, amount, reference, next charge date and receipt email, then a button to the dashboard. Draw the declined and pending states, and prevent a double payment. State refund terms before "Pay". | COM-04, WFM-06 |
| 3 | Major | PRC-020, all | Errors are a red border only. People who cannot see the colour difference may miss them, and nobody is told what is wrong. | Add a message at each field that gives the cause and the remedy: "Enter an email address like name@company.com". Keep what was typed. | A11Y-06, WFM-04 |
| 4 | Major | PRC-020, all | The six fields have placeholders but no labels. The prompt disappears on typing, so entries are hard to check. | Put a permanent label above each field, linked to it in code. | WFM-02, A11Y-06 |
| 5 | Major | PRC-020, all | The password field blocks paste, which hinders password managers and pushes people towards weaker passwords. | Allow paste and autofill, and add a show/hide control. Check the sign-in page for the same block. | A11Y-07, WFM-03 |
| 6 | Major | PRC-010, all | Every plan button says "Submit". It does not say which plan is chosen or what happens next. | "Choose Starter", "Choose Team", "Choose Business". Carry the chosen plan through sign-up to payment. | WCT-03 |
| 7 | Major | PRC-010, all | The banner changes every 4 seconds with no pause. Slower readers lose the text, and the movement competes with the plans. This fails WCAG 2.2.2. | Show one static offer. If all three must stay, let people move through them by hand. | A11Y-09, WHP-04 |
| 8 | Major | PRC-040, all | A new customer sees column headers and nothing else, straight after paying. | Say what will appear here and offer one main action, such as creating or importing the first item, or sample data. | WST-01, WST-06, SAAS-ONB-01 |
| 9 | Major | PRC-020, all | Phone, company size and "How did you hear about us" are required, with no reason given. | Ask for email and password now. Ask for company only if billing or setup needs it. Move the rest to later, marked optional. | WFM-01 |
| 10 | Major | PRC-010, all | "Welcome to Flowdesk" does not say what the product is or who it is for. | Say what it does and for whom, for example "[What Flowdesk does] for [who]. Choose a plan." | WCT-01, WHP-01 |

## Keep

- Three plans, all priced in the same unit (per user per month).
- Company name, registered address and contact link in the footer.
- Body text contrast of 12.6:1, as stated in your notes.
- One-column layout at 390.

## Please confirm

1. **Can the fee be included in the listed price?** This decides the fix for finding 1. Also, does the 12% apply to every customer and every payment method?
2. **Is "Most popular" true?** I have not counted it as a problem, but it needs sales data. Otherwise use a reason, such as "Best for teams of…".
3. **What does payment show besides the total?** I would expect currency, tax, number of seats, billing period, renewal and how to cancel. The description mentions none of these.
4. **Is there a privacy notice at sign-up?** None is described, and the form collects personal data.

## For legal to check

- **Price display:** a mandatory fee that is barely visible before payment may be a risk under consumer or pricing rules. Which rules apply depends on your markets and on whether you sell to individuals.
- **Accessibility:** findings 1, 3, 4, 5 and 7 may matter under accessibility law, for example in the EU if the service is sold to consumers.

## Not checked

- **Needs a live page:** loading speed, keyboard use, focus, screen-reader output, reflow at 320 px and 200% zoom.
- **Needs the design file:** button and field contrast, target sizes, spacing, visual hierarchy and the look of the 390 layout.
- **Not in the description:** loading and offline states, sign-in, password reset, cancellation, and what each plan includes.

*Method: web audit and persuasive design review, with the SaaS pack. The codes refer to those checklists.*
