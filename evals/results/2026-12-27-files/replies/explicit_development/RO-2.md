Not ready to hand over yet: 12 points block it. Most are one-word or one-number fixes. The work is in the four missing states (11). The part that isn't in your hands is two contradictions in the spec that only Leila can settle (1 and 2), so send her those today.

## Blocks the handover

**Decisions for Leila**

| # | Where | What it says now | What it should be |
|---|---|---|---|
| 1 | spec, R7 and Special cases | R7 accepts changes up to **3 days** before the box leaves. Special cases says **5 days**, because the labels are printed. R8 also uses 3 days. | One number everywhere. If the warehouse really prints 5 days before, it has to be 5, otherwise people pay for a box they stopped in time. |
| 2 | 05, 06, `cancel.last`, `ended.last`, `mail.cancel_subject` against R7 | 01 shows the next box on 15 April. By R7, someone who cancels in time stops that box. But 05 and 06 say "Your last box leaves on 15 April 2027". A pause made on the same day does skip April (R5). | Leila decides: does cancelling in time stop the next box or not? Then: <br>• Stopped: "You will get no more boxes and pay nothing more." <br>• Still sent: say that it costs money. "Your last box leaves on 15 April. We take £18.00 that day." <br>If it depends on the date, you need both texts. |

**Money, dates and fairness**

| # | Where | What it says now | What it should be |
|---|---|---|---|
| 3 | 03, Next box and Next payment; 04, next box | 15 July 2027 | **15 June 2027**: 15 April plus 2 months (R5) |
| 4 | 04, price | £19.50 a month | **£18.00 a month** (R1). As drawn, pausing looks like a price rise. |
| 5 | 02, fourth option | 6 months | Remove it. Only 1, 2 or 3 (R4). |
| 6 | 02, "Cancel subscription" | Small text at the bottom of the screen, #A4ABB2 on white, 2.32:1 | A button right under Continue, the same width, height and text size, with a brown outline like "Pause or cancel" in 01 (R10). This also fixes the contrast (4.5:1 needed) and the 44 px height. |
| 7 | 05, reason | "Why are you leaving? **(required)**", and the cancel button is grey until you answer | "**(optional)**" as in `cancel.reason`, and the button active from the start (R11). |

**Texts and German**

| # | Where | What it says now | What it should be |
|---|---|---|---|
| 8 | 04, next box | "Your next **parcel** leaves on …" | "Your next **box** leaves on …" (`paused.next`, Words we use) |
| 9 | strings, German | `cancel.cta`: "Abbrechen". That means "abort", so a German customer thinks it closes the screen. | "**Abo kündigen**" |
| | | `paused.next`: "Deine nächste Box ist unterwegs." That means "is on its way", and {date} is missing. | "**Deine nächste Box geht am {date} raus.**" |
| | | `cancel.r3`: 34 characters, limit 28 | "**Boxen gefallen mir nicht**" (24) |
| | | `cancel.last` and `ended.last`: with "15. April 2027" filled in they are 75 (limit 72) and 45 (limit 44) | Rewrite together with 2, and count with the longest date, "15. September 2027" |
| 10 | strings, keys | `pause.cta` exists twice: "Continue" for 02 and "Pause subscription" for 03. One will overwrite the other. | Rename the second to `confirm.cta` |
| | | `confirm.title` has only the plural: "Pause for 1 months?", "1 Monate pausieren?" | Add `confirm.title_one`: "Pause for 1 month?" / "1 Monat pausieren?" |

**Missing**

| # | Where | What is missing | What it should be |
|---|---|---|---|
| 11 | 03 and 05 | "Saving" and "saving failed" for both, so four states | Draw them. Failed: stay on the screen, say what happened and that nothing was changed, offer to try again (R13). |
| 12 | strings | No text for any of those states | For example: "Saving…" / "Wird gespeichert…"; "That didn't work. Nothing was changed." / "Das hat nicht geklappt. Es wurde nichts geändert."; "Try again" / "Erneut versuchen" |

## Doesn't block, but note it

| # | Where | Point | Suggestion |
|---|---|---|---|
| 13 | 04 | Someone who is paused and wants to cancel finds no way on this page. It is behind "Change the pause". | "Change pause or cancel" / "Pause ändern oder kündigen" (raise the limit from 24 to 28) |
| 14 | spec, after cancelling | If a last box is still to come, what does My subscription show until then? Only active and paused exist. | Leila adds a state, or says that the page stays as it is. Depends on 2. |
| 15 | spec, Change the pause | Is the new length counted from 15 April or from the new date? The second would allow more than 3 months. | One sentence in R5 |
| 16 | 03, late change | If someone pauses after the cut-off, the April box still leaves and is paid for, but 03 shows only the later date. | Add a line for that case: "Your box on 15 April still leaves." |
| 17 | `confirm.resume`, German | "weitermachen", while the button in 04 says "wieder starten" | "Du kannst jederzeit wieder starten." (35, limit 44) |
| 18 | `mail.pause_subject`, English | With "15 September 2027" it is 51 characters, limit 48 | "Subscription paused until {date}" |
| 19 | all screens | Menu and back are only icons, and strings.csv has no names for them | Add "Menu" / "Menü" and "Back" / "Zurück" for screen readers. Clickable area 44 × 44. |

**For legal to confirm:** if you sell to consumers in Germany, there are special rules for a cancellation button online, including its wording and how it is reached. Have someone check 02 and 05 before the May release. I can't judge that.

## Fine as it is

- Plan, price, next box and payment in 01. The £198 yearly plan is eleven times £18.
- Nobody gets a discount offer, an extra question or a phone call. "Keep subscription" is neutral and doesn't try to make people feel guilty. Keep that.
- Apart from the points above, the English on the screens matches strings.csv.
- Apart from the cancel link, the text I measured passes 4.5:1. The grey button in 05 goes away with 7. Buttons and options are at least 44 px high.
- "Paused" has an icon and a word, not only a colour.

## Not checked

- **The German on screen.** I only have English pictures, so I checked meaning and character counts, not whether it fits. Put the German into 02, 03 and 05 once before Monday. Have a native speaker read my suggestions.
- **Keyboard, screen reader, 200% text and focus:** not visible in the pictures, so test them on the build.
- **The text of the emails.** Only the two subjects are in the file.

If you do 3 to 10 first, you'll have most of the list behind you in one sitting. Send me the new screens and strings.csv after that, and I'll check just the changed places.
