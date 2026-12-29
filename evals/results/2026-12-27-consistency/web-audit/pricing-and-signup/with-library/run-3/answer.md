# Web audit: Flowdesk pricing, sign-up and first dashboard (27 December 2026)

**Not ready to release.** There are 2 Critical and 9 Major findings. Fix the platform fee first: people choose a plan at one price and are charged 12% more at the last step.

- **Source:** the written description in `pricing-screens.md`. I had no Figma file, screenshots or URL.
- **Breakpoints:** desktop 1440 and mobile 390. The file does not separate them, so each finding applies to both unless you know otherwise.
- **Method:** web audit and persuasive design review, with the SaaS / B2B pack. I assumed Flowdesk is business software, from the per-user plans.

## Fix in this order

1. **Show the full price on the plan cards** (finding 1), in readable text (finding 3).
2. **Draw the payment confirmation**, and state the refund terms before "Pay" (finding 2).
3. **Repair the sign-up form:** visible labels, written errors, paste allowed, fewer required fields (findings 4 to 7).
4. **Add a pause control to the banner, or stop it rotating** (finding 8).
5. **Give the dashboard a first step** (finding 11).

The headline and button labels (findings 9 and 10) are text changes, so they can go in alongside item 1. If time is short, I would hold the release for items 1 to 3. That cut-off is my judgement.

## Findings

| # | Level | Where | Problem and evidence | Proposed fix | Codes | Confidence |
|---|---|---|---|---|---|---|
| 1 | **Critical** | PRC-010 cards, PRC-030 total | The cards show 9 / 29 / 79. The 12% fee is mentioned only in small print, and its amount first appears at payment. Someone choosing Team at 29 pays 32.48 per user. | Put the fee-inclusive price on each card: 10.08 / 32.48 / 88.48. Or drop the separate fee and set the prices to match. Carry the same total through to payment. | COM-01, WTR-02, PD-04 | High |
| 2 | **Critical** | PRC-030, after "Pay" | No confirmation is drawn; the note says "goes to dashboard". The buyer gets no proof of what was charged. No refund terms or confirmation email are described either. | Add a confirmation with plan, users, amount, next billing date, reference and "Receipt sent to…", then a button to the dashboard. Put the refund terms beside "Pay". | COM-04, WFM-06 | High for the missing screen; medium for refund terms and email |
| 3 | Major | PRC-010 fee text | #9AA0A6 on white is **2.64:1**; 4.5:1 is needed. At 11 px it is also very small, and it carries the fee. | Use a darker grey: #5F6368 gives 6.05:1. Set it at 14 px or more, next to the price. | A11Y-01 | High (calculated) |
| 4 | Major | PRC-020, all six fields | Placeholders are the only labels. They disappear on typing, so people cannot check what a field was for. | Put a permanent label above each field. Keep placeholders for examples, or remove them. | WFM-02, A11Y-06 | High |
| 5 | Major | PRC-020 errors | Errors are only a red border, shown after the button is pressed. The cause and remedy are missing, and people who cannot see the colour may miss the error. | Add a message under the field when the person leaves it, and link it to the field in code. Keep what was typed. | A11Y-06, WFM-04 | High |
| 6 | Major | PRC-020 password | Paste is blocked. This hinders password managers and people who find typing hard. | Allow paste and autofill, and add a "Show password" control. Check that the sign-in page allows paste too. | A11Y-07, WFM-03 | High |
| 7 | Major | PRC-020 fields | All six fields are required. Phone, company size and "How did you hear about us" are not evidently needed to open an account, and no reason is given. | Keep email and password, plus company if setup needs it. Ask the rest later as optional, or explain why each is needed. | WFM-01, PD-11 | Medium: you may have a reason |
| 8 | Major | PRC-010 banner | Three offers rotate every 4 seconds with no pause. Slower readers lose the text, and the motion competes with the plan choice. WCAG 2.2.2 requires a way to pause, stop or hide it. | Best: one static offer. Otherwise add a visible pause button and previous / next controls. | WHP-04, A11Y-09 (raised from Minor for the WCAG failure) | High |
| 9 | Major | PRC-010 headline | "Welcome to Flowdesk" does not say what the product does or what the page is for. | Name the outcome and the task (example below). | WCT-01 | High |
| 10 | Major | PRC-010 card buttons | All three say "Submit". Nothing is being submitted, and the labels do not tell the plans apart. | "Choose Starter", "Choose Team", "Choose Business". | WCT-03, CRO-02 | High |
| 11 | Major | PRC-040 | A new customer who has just paid sees column headers and no text, so has no explanation or next step. | Say what will appear here and offer one main action, plus sample data or import if available. | WST-01, SAAS-ONB-01 | High |

## Text you can use

Items in brackets need your facts.

| Place | Now | Proposed |
|---|---|---|
| Headline | Welcome to Flowdesk | [What Flowdesk helps teams do]. Choose your plan. |
| Team price | 29 | **32.48** per user per month, including the 12% platform fee |
| Payment button | Pay | Pay [currency and total] |
| Email error | red border | Enter an email address in the format name@example.com. |
| Empty dashboard | no text | **No [items] yet.** Your [items] will appear here. Button: **Create your first [item]** |

## Keep

- The footer gives the company name, registered address and a contact link.
- Body text contrast is 12.6:1 as stated in your file, well above 4.5:1.
- The page reflows to one column at 390.

## To verify

- **"Most popular" on Team:** what data supports it? If none, use a factual label such as "For teams of [size]".
- **The three banner offers:** are the terms and any deadlines real, and do they match the card prices?
- **Not mentioned in the file, so please check they exist:**
  - what each plan includes
  - number of users, billing period, tax and renewal terms at payment
  - privacy and terms links at sign-up
  - declined-card and loading states

## For legal to confirm

- The late fee, the wording of the "Pay" button, and the refund and renewal terms may carry risk under pricing and consumer rules, depending on the market and on whether you sell to consumers.
- The accessibility findings may matter under the European Accessibility Act if you sell to consumers in the EU.

I did not run a legal or privacy review.

## Could not be checked

- **Needs a live URL:** load speed, layout shift, keyboard use, focus order, screen-reader output, 200% zoom, and reflow at 320 px (390 alone does not prove it).
- **Needs the Figma file:** target sizes, button and placeholder contrast, focus styles, main navigation, and differences between breakpoints.

## Questions for you

1. Which markets do you sell to, and do you sell to consumers as well as businesses?
2. Can the 12% fee be built into the plan prices? That is the simplest fix for finding 1.
3. Is there a Figma link or staging URL? With one I can close most of the unchecked items.
