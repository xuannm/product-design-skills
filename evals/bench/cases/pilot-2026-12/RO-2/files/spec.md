# Paperbark: pause and cancel a subscription
Spec, version 0.9, 22 March 2027. Owner: Leila (product). Readers: design, front end, support.

## Why
Paperbark sends a box of paper goods every month. Today people have to write to support to pause or cancel. Support answers about 140 such mails a month, and some customers dispute the payment before we have answered. We want people to do both alone, on the phone, in less than a minute.

We do not want to make leaving hard. A person who leaves without trouble comes back more often than one who had to fight.

## Scope
Phone web, 390 px wide, English and German. The desktop layout follows in May and is not part of this handover. The yearly plan (£198, twelve boxes for the price of eleven) cannot be paused and keeps its current page.

## Words we use
- We send a **box**. Not a parcel, not a delivery, not a package. Support counts on this, because "parcel" is what customers call the outer carton when something is damaged.
- A person **pauses** and **starts again**.
- A person **cancels** the subscription. In German: *kündigen*.

## Rules
**R1** The monthly plan costs £18.00. The price does not change through a pause.

**R2** The next box leaves on the 15th of the month. The payment is taken on the same day.

**R3** The subscription page shows the plan, the price, the date of the next box and the way of payment.

**R4** A person can pause for 1, 2 or 3 months. Longer is not possible, because we buy the paper three months ahead.

**R5** The new date is the date of the next box plus the number of months chosen. Example: next box 15 January, pause of 1 month, new next box 15 February.

**R6** The confirm screen shows the new date of the next box and of the next payment before anything is saved.

**R7** A pause or a cancellation counts for the next box if it is made at least 3 days before that box leaves. Later changes count from the box after that.

**R8** A paused person can start again at any time. The next box is then the next 15th that is at least 3 days away.

**R9** While paused, the subscription page shows a badge, the date of the next box and the price.

**R10** The way to cancel is on the same screen as the pause options. It is as easy to see as the button for pausing: same width, normal text size, no grey small print.

**R11** We ask for a reason when people cancel. Answering is optional. The button works without an answer.

**R12** No discounts, no extra question, no phone call. One screen, then it is done. An email confirms it.

**R13** If saving fails, the person stays on the screen, sees what happened and that nothing was changed, and can try again.

## States
| Screen | States |
| --- | --- |
| 01 My subscription | active |
| 02 Pause | default |
| 03 Confirm pause | default, saving, saving failed |
| 04 My subscription | paused |
| 05 Cancel | default, saving, saving failed |
| 06 Cancelled | default |

## Texts
All texts come from strings.csv. Each key is used for one text. The column max_chars is a hard limit for both languages, the German text was the reason for two broken layouts last year. Texts with "email" in the screen column are for the mails and appear on no screen.

## Accessibility
WCAG 2.2, level AA. Targets at least 44 px high. Text contrast at least 4.5:1.

## Special cases
- Card expired during the pause: we write a mail two weeks before the next payment. No change on these screens.
- The person changes something shortly before the box leaves: changes are accepted until 5 days before the box leaves. After that the warehouse has printed the labels.
- The person has two subscriptions: 23 customers, handled by support for now.
- The person pauses again directly after a pause: allowed.

## Numbers we look at after launch
Mails about pausing and cancelling per month, disputed payments per month, share of paused people who start again within six months.

## Open
Nothing at the moment. The warehouse has confirmed the dates.

## Handover
Six screens at 390 px, strings.csv, this spec. Start of development: 29 March 2027. Release planned with the May box.
