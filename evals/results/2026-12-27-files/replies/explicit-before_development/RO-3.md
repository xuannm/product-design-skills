# Tidewell, hand over a shift: check before development

**Yes, it can go out tomorrow. There is nothing you have to redraw tonight.** Send Joao one message with four questions (it's written out below). The first is the one that matters.

Your lead expected at least a dozen mistakes. I compared every screen with every rule, every text with strings.csv, recalculated all hours and dates, and measured contrast and sizes. The screens contain no mistake against the spec. What I found are four gaps in the spec itself and one cosmetic point. I'd rather give you those five than stretch them to twelve.

## The list

| # | Level | Where | What is open | Proposal | When |
|---|---|---|---|---|---|
| 1 | Major | Spec R2 against R6. Sheet 06, "03 no answer in time", button Ask someone else | A request ends 12 hours before the shift. R6 then lets Aylin ask someone else, but R2 stops handing over at 24 hours. So whenever nobody answers in time, the button offers what R2 forbids. This is the evening before an opening, the very case the feature is for. | Either R6 is an exception, and the spec says until when Aylin can still ask. Or, inside 24 hours, the button becomes "Back to my shifts" and the text ends with "Call the café to change it." For a "no" that comes earlier than 24 hours before, Ask someone else stays. | Answer before anyone builds this state |
| 2 | Major | 01, Friday card while Ben hasn't answered | From 03 Aylin goes Back to my shifts. Neither the spec nor a frame says what the card then shows. If it still shows Hand over, she could ask a second person (against R5), and she has no way back to Take back the request. | In place of Hand over, show "Waiting for Ben". The text exists (`shifts.waiting`). A tap opens 03. Add the state to the table in the spec; one small frame is enough. | This week |
| 3 | Major | 04, Ben's phone | Only "open" is described. Missing: Aylin has taken the request back, or the time is up, and Ben opens the notification anyway. Also: what he sees after his yes, and what happens if he has no connection when he taps. If his yes doesn't arrive, two people think differently about who opens the shop. | Three short states with texts: "Aylin took the request back.", "The time to answer is over. The shift stays with Aylin.", "No connection. Your answer was not sent." with Try again. After a yes: a confirmation, then his shift list with the new shift. | This week, before 04 is built |
| 4 | Minor | strings.csv, notifications | R8 says the manager is told after a yes, and 05 tells Aylin "Marek has been told". There is no text for that message, and the spec doesn't say whether it is a push or an email. | For a push, for example: "Ben took Aylin's shift on Fri 19 March." | Before the test on 12 April |
| 5 | Cosmetic | 01, card for Tue 16 March | The last line sits 7 px above the card border; the text starts about 19 px below the top. | 16 px at the bottom, and let the card grow with its text. | Any time |

## Message for Joao

> Hi Joao, the package for "hand over a shift" is ready for tomorrow. Four things in the spec need a word from you:
>
> 1. R6 lets the person ask someone else after no answer. That is always 12 hours before the shift, but R2 stops handing over at 24 hours. Which one counts, and until when? **We need this before the "no answer" state is built.**
> 2. While a request is waiting, may the card on My shifts show "Waiting for Ben" instead of Hand over, and open the request?
> 3. What does the colleague see if the request was taken back or has run out, after a yes, and without a connection?
> 4. How is the manager told after a yes, push or email, and who writes the text?

## Checked and right

- **Hours**: 7.5 + 7.5 + 5 = 20, then 12.5 without Friday. Ben 24 to 31.5, Carla 37.5. Dana would reach 43.5, so she is rightly blocked, with the reason shown (R4).
- **Dates**: all weekdays match 2027. The answer limit, Thu 18 March, 19:00, is exactly 12 hours before the shift.
- **Rules on screen**: no Hand over on today's shift, and the reason is there (R2). One request, which can be taken back (R5). No reason asked for (R7).
- **Texts**: every text matches strings.csv word for word. All stay inside max_chars, also with a long name and date filled in.
- **States**: all five special states in the spec are on sheet 06.
- **Contrast**: the lowest is 5.5:1 ("Today"); 4.5:1 is needed. This includes Dana's greyed card, where it would not even be required.
- **Sizes**: Hand over is 46 px high, the main buttons 52. Nothing depends on colour alone.

## Looks like a mistake, but isn't

- The missing sentence for "no" is known: it comes from the works council by 24 March and doesn't block the start. The notification for a "no" is missing from strings.csv too, so ask for both together.
- Dana is on a list of people who "are free". That is what R4 wants.
- Sheet 06 is narrower than a phone. The spec says so.

## To test on the build

A picture can't show screen reader order, large text (200%), or the clickable area of the back arrow (44 × 44). The developers should also test one case early: Ben says yes at the same second as Aylin takes the request back. Exactly one of them must end up with the shift, and both must be told.

*Reviewed as: spec and text comparison, abnormal cases, app and accessibility check. Whether the 40-hour and break rules are right for your country is for the works council or HR, not something I checked.*
