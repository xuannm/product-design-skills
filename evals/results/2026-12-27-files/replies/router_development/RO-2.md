Not ready for Monday yet: 13 points block the handover. Most are quick corrections, but two need Leila first. The more important one: by the spec, someone who cancels in time should not get the April box, and the screens say they will, so they would pay £18.00 more.

## Decisions for Leila, today if possible

| # | Where | The conflict | What to decide |
|---|---|---|---|
| 1 | Screens 05 and 06, `cancel.last`, `ended.last`, against R7 | R7: a cancellation made at least 3 days before a box leaves counts for that box. So cancelling before 12 April means no April box and no payment. The screens say "Your last box leaves on 15 April 2027". | If R7 holds, cancelling in time needs its own text: "You get no more boxes and pay nothing more." The present text is then only for late cancellations. If the April box is meant to go out, R7 has to change. |
| 2 | Spec: R7 and R8 against "Special cases" | 3 days before the box leaves in one place, 5 days in the other (labels printed). "Open" says nothing is open. | One number, in all three places. If the labels are the reason, it is probably 5. |

## Blocks the handover

| # | Where | Now | Should be |
|---|---|---|---|
| 3 | 03, both dates, and 04, date | 15 **July** 2027 | 15 **June** 2027: 15 April plus 2 months (R5) |
| 4 | 04, price | £19.50 a month | £18.00 a month (R1: a pause does not change the price) |
| 5 | 02, fourth option | "6 months" | Remove it. R4 allows 1, 2 or 3. |
| 6 | 02, "Cancel subscription" | Small pale grey text at the very bottom, 2.32:1 | A button as wide as "Continue", normal text size, contrast at least 4.5:1, close below it (R10). As drawn, it hides the way out, exactly what the spec wants to avoid. |
| 7 | 05, question and button | "(required)", and the button is disabled | "(optional)" as in `cancel.reason`, and the button active from the start (R11). |
| 8 | 04, sentence | "Your next **parcel** leaves on …" | "Your next **box** leaves on …" (`paused.next`; "parcel" is ruled out in the spec) |
| 9 | 03 and 05, states | "saving" and "saving failed" are missing on both, and so are their texts | Draw all four and add keys. Failure for 03: "We couldn't save this. Your subscription has not changed. Please try again." / „Das hat nicht geklappt. An deinem Abo hat sich nichts geändert. Bitte versuch es noch einmal.“ |
| 10 | strings.csv, `pause.cta` | The key exists twice: "Continue" (02) and "Pause subscription" (03). One will overwrite the other. | Rename the second one to `confirm.cta`. |
| 11 | strings.csv, `confirm.title` | With 1 month: "Pause for 1 months?" / „1 Monate pausieren?“ | Add a key for one: "Pause for 1 month?" / „1 Monat pausieren?“ |
| 12 | German: `cancel.cta` and `paused.next` | „Abbrechen“ means abort, so people think they are leaving the page. „Deine nächste Box ist unterwegs.“ says the box is already on its way, and the date is gone. | „Abo kündigen“ and „Deine nächste Box geht am {date} raus.“ |
| 13 | strings.csv, texts over the hard limit | See below. | See below. |

### Texts over the limit

Counted with full dates as on the screens; "September" is the longest month.

| Key | Limit | Length | Shorter version |
|---|---|---|---|
| `cancel.r3`, German | 28 | 34 | „Boxen gefallen mir nicht“ (24) |
| `cancel.last`, German | 72 | 73 in May, 79 in September | „Letzte Box am {date}. Danach zahlst du nichts mehr.“ (63) |
| `ended.last`, German | 44 | 45 in April, 49 in September | „Letzte Box am {date}.“ (33) |
| `mail.pause_subject`, English | 48 | 51 in September | "Subscription paused until {date}" (43) |

The two "last box" texts also depend on point 1, so change them together.

## Does not block

| # | Where | Point | Suggestion |
|---|---|---|---|
| 14 | 04, "Start again now" | It leads to a payment, but the button doesn't say when. | One line below it: "Next box and payment: {date}." |
| 15 | 04, paused | Someone who wants to cancel has to guess that the way is behind "Change the pause". | "Change the pause or cancel" / „Pause ändern oder kündigen“ (26 characters each; the limit is 24 and would need raising). |
| 16 | `sub.history` | After the first box: "1 boxes so far" / „Bisher 1 Boxen“ | A key for one box. |
| 17 | `confirm.resume`, German | „weitermachen“, but the button says „wieder starten“. | „Du kannst jederzeit wieder starten.“ |
| 18 | 03, late pause | If the pause comes too late, the coming box is still sent and paid for. No screen says so. | A line with the date of the box that still leaves. Use the rule from point 2. |

## Accessibility

Apart from point 6, I found no failures on the pictures: body text is at least 6.13:1, buttons and options are 48 to 56 px high, and selected options and the paused badge don't rely on colour alone. To write down for the developers:

- Back arrow and menu are drawn 10 and 18 px wide: clickable area at least 44 × 44 px, with names ("Back", "Menu").
- The options in 02 and 05 are real radio groups, with the heading as the group's name.
- "Saving" and "saving failed" are announced by screen readers.
- Not visible on pictures: focus outline, keyboard use, zoom to 400%.

## For your legal contact

For consumers in Germany, the law has specific requirements for cancelling online, including the wording of the buttons. Ask whether „Abo kündigen“ is enough or a wording like „Jetzt kündigen“ is needed, and whether cancelling must also work without signing in. That is a question, not a finding.

## Fine as it is

Screens 01 and 06 match the strings, and 01 also has everything R3 asks for. The steps are short, there is no discount pop-up and no extra question. The rest of the German is correct and uses "du" throughout.

**Order for today:** send Leila points 1 and 2. Meanwhile do 3 to 8 on the screens and 10 to 13 in the strings, then draw the four states. If her answer comes by Monday, the handover can still work.
