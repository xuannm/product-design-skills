**Not ready to hand over yet.** 13 points block it, and most of them are quick. Three need a decision from Leila before Monday (points 1, 2 and 3), so start with those.

I compared all 6 screens with the spec and strings.csv, recalculated dates and prices, and measured contrast and sizes.

## Blocks the handover

### Decisions for Leila

**1. When does a cancellation take effect?** (05, 06, R7, `cancel.last`, `ended.last`, `mail.cancel_subject`)
- R7 says a cancellation counts for the next box if it is made in time. Then the 15 April box is not sent. But 05 and 06 say "Your last box leaves on 15 April 2027", so the person pays another £18.00. Pausing at the same moment does skip April.
- This is exactly the kind of payment people dispute. **Should be:** if made in time, no further box. That needs a second text:
  - EN "You won't get another box and you pay nothing more."
  - DE "Du bekommst keine weitere Box und zahlst nichts mehr."
- Keep "Your last box leaves on {date}" for cancellations after the deadline. The email subject needs the same two versions.

**2. Is the deadline 3 or 5 days?** (spec)
- R7 and R8 say 3 days. "Special cases" says 5, because the labels are printed then. The spec also says there is nothing open.
- **Should be:** one number everywhere. If the labels really are printed 5 days before, it has to be 5.
- Also show it to the customer, on 02 and 05: "Changes for the 15 April box are possible until {date}."

**3. What does "Change the pause" do?** (04)
- No rule describes it. Does it open 02? Do the 3 months count from today or from the original date?
- And how does a paused person cancel? 04 shows no way. **Should be:** a rule in the spec, and a visible "Cancel subscription" on 04.

### Screens

| # | Where | Is | Should be |
|---|---|---|---|
| 4 | 02, fourth option | "6 months" | Remove. R4 allows 1, 2 or 3. |
| 5 | 02, "Cancel subscription" | About 12 px, grey `#A4ABB2`, 2.32:1, alone at the bottom of the page | A button directly under "Continue", same width and text size, outlined like "Go back" on 03. R10 says "no grey small print", and contrast must be 4.5:1. This is the most serious fairness problem: it looks hidden on purpose. |
| 6 | 03 (both dates) and 04 | 15 July 2027 | **15 June 2027**. 15 April plus 2 months (R5). |
| 7 | 04, price | £19.50 a month | £18.00 a month (R1: a pause doesn't change the price) |
| 8 | 04, sentence | "Your next **parcel** leaves on…" | "Your next **box** leaves on…" (`paused.next`, "Words we use") |
| 9 | 05, question and button | "Why are you leaving? **(required)**", and "Cancel subscription" is greyed out | "(optional)", and the button is active from the start (R11, `cancel.reason`) |
| 10 | 03 and 05 | Only the default state | Four states are missing: saving and saving failed, for each screen (R13). Texts for them are missing too, see below. |

### Strings

| # | Key | Is | Should be |
|---|---|---|---|
| 11 | `cancel.cta`, German | "Abbrechen" | "Abo kündigen". "Abbrechen" means "abort", so a German customer would think it leaves the page without cancelling. |
| 12 | `paused.next`, German | "Deine nächste Box ist unterwegs." | "Deine nächste Box geht am {date} raus." The current text says the box is already on its way, and the date is missing. |
| 13 | `pause.cta` | Exists twice: "Continue" (02) and "Pause subscription" (03) | Rename the one for 03 to `confirm.cta`. Otherwise one text overwrites the other. |

**New texts for point 10:**

| Suggested key | EN | DE |
|---|---|---|
| `save.busy` | Saving… | Wird gespeichert… |
| `save.failed` | That didn't work. Nothing was changed. | Das hat nicht geklappt. Es wurde nichts geändert. |
| `save.retry` | Try again | Erneut versuchen |

## Doesn't block, but fix it soon

**Before German goes live**

14. `cancel.r3`, German: "Mir haben die Boxen nicht gefallen" has 34 characters, the limit is 28. → "Die Boxen gefielen mir nicht" (28). By your own rule this is a hard limit, so do it with 11 to 13.
15. `confirm.title` with one month gives "Pause for 1 months?" and "1 Monate pausieren?". → Add a key for one: "Pause for 1 month?" / "1 Monat pausieren?"
16. Three texts become too long once a long date is filled in ("15 September 2027"):
    - `cancel.last` DE 79 of 72 → "Letzte Box: {date}. Danach zahlst du nichts mehr."
    - `ended.last` DE 49 of 44 → "Deine letzte Box: {date}."
    - `mail.pause_subject` EN 51 of 48 → "Subscription paused until {date}"
17. `mail.pause_subject`, German: "bis {date}" → "bis zum {date}".
18. `confirm.resume` says "weitermachen", the button on 04 says "wieder starten". → "Du kannst jederzeit wieder starten."
19. German needs its own formats for the placeholders: "15. April 2027" and "18,00 £". Add this to the spec.
20. **Ask a lawyer before release:** if you sell to consumers in Germany, the law on the cancellation button (§ 312k BGB) probably applies. It sets the wording of the buttons ("Verträge hier kündigen", "jetzt kündigen") and requires that people can cancel without signing in. I can't judge whether it covers you.

**Clarity**

21. 04, "Start again now": nothing says when the next box and payment would then come. Add the date before anything is saved.
22. 04: the badge and the headline both say "paused". One is enough, but R9 asks for the badge.
23. 03: the back arrow and "Go back" do the same thing. Harmless.

**For the developers**

24. The back arrow (02, 03, 05) and the menu icon need a tap area of 44 × 44 px and a name for screen readers. The arrow itself is 10 × 18.
25. The options on 02 and 05 are real radio groups with the heading as their label. "Saving" and the error message are announced.
26. German and enlarged text (200%) should be tested on all six screens. I only have English pictures.

## Checked and right

The £198 yearly price (11 × £18), sizes of options and buttons (48 px or more), all other text contrast, and the remaining texts on all six screens match strings.csv. 01 and 03 have everything R3 and R6 ask for. There is no discount and no extra question, as R12 promises.

**Suggested order:** send Leila points 1 to 3 today. Then fix 4 to 9 in Figma, 11 to 14 in the file, and draw the four states last. Those take the most time.
