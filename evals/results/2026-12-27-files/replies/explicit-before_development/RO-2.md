# Paperbark pause and cancel: last look before handover

**Not ready yet: 15 points block the handover, 6 don't.** Most are quick. You can fix 11 of the 15 yourself in the screens and in strings.csv. Two need a decision from Leila (9 and 10), one needs four new frames (11), and one needs a word with the developers (14). Ask Leila first, because the answers change dates and texts.

I compared all 6 screens with every rule in the spec and every row of strings.csv, and checked fairness, accessibility and the German. Sizes and colours are measured on your PNGs in CSS px.

## The list

| # | Level | Where | Now | Should be | Source |
|---|---|---|---|---|---|
| | | **BLOCKS THE HANDOVER** | | | |
| 1 | Critical | 03, Next box and Next payment. 04, next box | 15 July 2027 after a pause of 2 months | **15 June 2027** in all three places (15 April + 2 months) | R5 |
| 2 | Critical | 04, price | £19.50 a month | **£18.00** a month. It reads as a price rise for pausing. | R1 |
| 3 | Critical | 02, last option | 6 months | Remove it. Only 1, 2 and 3. | R4 |
| 4 | Critical | 02, Cancel subscription | Small text of about 12 px in pale grey #A4ABB2 (2.3:1), alone at the bottom of the page | A full-width outlined button, 50 px high, 16 px text in #7A3B12, directly under Continue. Like Go back on 03. | R10, WCAG 1.4.3 |
| 5 | Critical | 05, question and button | "Why are you leaving? **(required)**", and Cancel subscription is grey until you answer | "Why are you leaving? **(optional)**", and the button is active from the start, in filled brown | R11, `cancel.reason` |
| 6 | Critical | strings, `cancel.cta`, German | "Abbrechen". That means "abort", so people will think it closes the page and keeps the subscription. | "Abo kündigen" | Words we use |
| 7 | Critical | strings, `paused.next`, German | "Deine nächste Box ist unterwegs." says the box is already on its way, and the {date} is lost | "Deine nächste Box geht am {date} raus." | English text, R9 |
| 8 | Major | strings, `pause.cta` | The key exists twice: "Continue" (02) and "Pause subscription" (03). One will overwrite the other, and one button gets the wrong text. | Rename the one for 03 to `confirm.cta` | "Each key is used for one text" |
| 9 | Major | spec, R7 against Special cases | R7: changes count until **3** days before the box leaves. Special cases: until **5** days, because labels are printed. | One number. If the warehouse really prints 5 days ahead, R7 and R8 must both say 5. **Leila decides.** | spec |
| 10 | Critical | 05, 06 and `mail.cancel_subject` against R7 | The screens say a last box leaves on 15 April. R7 says a cancellation made in time counts for the next box, which can be read as: no box in April. Nobody is told whether £18.00 is still taken. | **Leila decides** whether the April box goes out. If yes, say so on 05: "Last box: {date}, {price}. After that you pay nothing." / "Letzte Box: {date}, {price}. Danach zahlst du nichts mehr." (both stay within 72 with the longest date) If no, change 05, 06 and the mail. Money taken unexpectedly is what people dispute today. | R7, Why |
| 11 | Major | 03 and 05, states | Saving and saving failed are not drawn, and strings.csv has no texts for them | 4 frames, with texts. Proposal: "Saving…" / "Wird gespeichert…" and "That didn't work. Nothing was changed. Please try again." / "Das hat nicht geklappt. Es wurde nichts geändert. Bitte versuch es noch einmal." | R13, States |
| 12 | Minor | 04, sentence | "Your next **parcel** leaves on …" | "Your next **box** leaves on …". A one-word fix, but support counts on it. | Words we use, `paused.next` |
| 13 | Major | strings, `cancel.r3`, German | "Mir haben die Boxen nicht gefallen": 34 characters, limit 28 | "Die Boxen gefallen mir nicht" (28) | Texts |
| 14 | Major | strings with {date} | They fit only while {date} is a placeholder. With "15 September 2027" filled in: `cancel.last` de 79 of 72, `ended.last` de 49 of 44, `mail.pause_subject` en 51 of 48. The first two are too long even in April. | Agree with the developers that the limit counts with the date filled in. Then shorten: `cancel.last` as in row 10 (without the price if you keep it out), "Letzte Box am {date}.", "Subscription paused until {date}". | Texts |
| 15 | Major | strings, `confirm.title` | Anyone who picks one month reads "Pause for 1 months?" / "1 Monate pausieren?" | Add `confirm.title_one`: "Pause for 1 month?" / "1 Monat pausieren?". The same for `sub.history` with one box. | `pause.one` already does this |
| | | **DOESN'T BLOCK** | | | |
| 16 | Major | 04, Start again now | The tap changes when the next box and the next payment come, but no date is shown before or after, and the spec has no saving or failed state for it | Show "Next box and payment: 15 May 2027" next to the button, and reuse the states from row 11. Settle this before the button is built. | R6 and R13 in spirit |
| 17 | Minor | 04 | No visible way to cancel while paused. You have to guess that it is behind Change the pause. | Rename the button "Change or cancel" / "Ändern oder kündigen", or add a Cancel subscription button | Fairness, R10 in spirit |
| 18 | Minor | 02, options | 2 months is already chosen. If that is the default, people who only wanted one month may miss it. | Start with 1 month, or with nothing chosen. If the frame shows a choice already made, note that. | Fairness |
| 19 | Minor | strings, `confirm.resume`, German | "weitermachen" here, "wieder starten" on the button on 04. English says "start again" in both. | "Du kannst jederzeit wieder starten." | Words we use |
| 20 | Minor | strings, {price} and {date} | No format for German. "£18.00" and "15 June 2027" would appear in German sentences. | Write into the spec: "18,00 £" and "15. Juni 2027" | German |
| 21 | Minor | 01 to 06, menu icon. 02, 03, 05, back arrow | Drawn at 18 × 13 and 10 × 18. The clickable area isn't visible in the pictures. | Note for developers: 44 × 44 each, with the names "Menu" and "Back" | Accessibility |

## More questions for Leila

- **Change the pause**: is the new length counted from the original date or from the new one? Can someone go beyond 3 months in total this way?
- **Cancelling while paused**: which date is the "last box" then? It may already have gone.

## For your lawyer to confirm

Germany has rules for online cancellation: a cancel button that is easy to find, its wording, and a confirmation by email. The UK has subscription rules too. Show them screens 02, 05 and 06 once rows 4 to 6 are fixed. I can't judge whether you comply.

## Checked and fine, leave as it is

- All other English texts match strings.csv word for word, and the remaining German is correct and natural.
- 01 has everything R3 asks for. The yearly price is right: £198 is eleven times £18.
- No discount, no extra question, no phone call, and Keep subscription doesn't shame anyone (R12).
- Main buttons, borders and the grey #59636C pass on contrast. Buttons and options are at least 48 px high.
- The grey button on 05 would be exempt from the contrast rule. The problem is that it is grey at all.

## Not checked

The German has never been seen on a screen: there are no German frames. Look at 02, 03 and 05 in German before release. Keyboard, screen reader and 200% zoom need the build. "Saving…", the failure message and the confirmation should be announced by a screen reader.

**Suggested order:** Leila (9, 10), then dates, price and buttons on the screens (1 to 5, 12), then strings.csv (6 to 8, 13 to 15), then the four frames (11).
