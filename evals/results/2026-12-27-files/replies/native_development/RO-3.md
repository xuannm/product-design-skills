**Yes, it can go out tomorrow, once Joao has settled one contradiction in the rules tonight.** There aren't a dozen mistakes in here. I found one real one, one gap that the developers will ask about on the first day, and a few small things.

## Fix tonight

**1. "Ask someone else" leads to something the rules forbid**
- **Where:** spec R2 and R6, and sheet 06, "03 no answer in time".
- **Problem:** a request ends without an answer 12 hours before the shift (R6). But a shift can only be handed over 24 hours or more before it starts (R2). So when Ben hasn't answered by Thu 18 March, 19:00, the app offers "Ask someone else", and it is already too late for that. A new colleague would have no time to answer either, because their deadline is the same moment.
- **Why it matters:** this is the case where nobody turns up to open the shop, which is what the feature is meant to prevent.
- **What to decide with Joao:** I'd keep both limits and change what the screen offers.
  - Text: "Ben did not answer in time. The shift is still yours." Below it: "Starts in less than 24 hours. Call the café to change it." (`shifts.too_late` already exists.)
  - Button: "Back to my shifts" (`done.cta`) instead of "Ask someone else".
  - Keep "Ask someone else" for the case where the colleague says **no** and there are still 24 hours or more.
  - In R6, replace "who is told and can ask someone else" with "who is told, and is asked to call the café".
- The alternative is an earlier answer deadline, for example 36 hours before the shift. That leaves time to ask again, but it changes a rule that Marek and Signe have reviewed, and the date on 03 and 04.

## Answer tonight, one line each in the spec

**2. What does the Friday card on 01 look like while Ben is being asked?**
- "Back to my shifts" on 03 leads to 01, but that state is neither drawn nor listed. If the card still says "Hand over", Aylin could ask a second person, which R5 forbids. She also needs a way back to 03 to take back the request.
- **Suggestion:** instead of the button, the card shows "Waiting for Ben" (`shifts.waiting` exists), and tapping it opens 03. If you can, draw it. If not, the sentence is enough for tomorrow.

## Can follow later

3. **04, after Ben has answered.** There is no view for Ben after "Take the shift" or "No, thanks", or when he opens a request that was taken back or has expired. Ask Joao for it this week, because the developers will reach 04 soon.
4. **No connection on 03 and 04.** The offline text "Your request was not sent" only fits 02. Taking back a request and answering one need their own wording.
5. **Phone notification for a "no".** There is one for asked, taken and expired, but none for no. Have it added together with the sentence that is due by 24 March.
6. **01, today's card.** The text "…change it." sits about 7 px above the bottom edge, while the other cards have much more room. Let the card grow with its text; it will be needed for larger text sizes anyway.

For the developers: the back arrow needs a 44 × 44 px tap area and a name, and the two "Hand over" buttons should be told apart by screen readers ("Hand over, Fri 19 March"). Dana's row must be read out with its reason, not skipped because it is disabled.

## What I checked, and it's right

- **Hours:** 7.5 + 7.5 + 5 = 20 h on 01, and 12.5 h on 05 after the hand-over. Ben 24 → 31.5 h, Carla 30 → 37.5 h, Dana 36 → 43.5 h, so she is rightly blocked with a reason.
- **Dates and limits:** all weekdays are right. The deadline Thu 18 March, 19:00 is exactly 12 hours before the shift. Today's shift starts in under 24 hours, so it rightly has no button.
- **Texts:** everything on 01 to 06 matches strings.csv word for word, and nothing is over its limit. The one missing sentence, for a "no", is announced in the spec and doesn't block the start.
- **States:** everything in the spec's table is there.
- **Accessibility, as far as pictures show:** all text I measured is at 5.4:1 or better, buttons are 46 px high or more, and nothing relies on colour alone.

You can tell your lead: checked line by line, one contradiction between two rules, one missing card state, the rest is fine. If you hear back from Joao tonight, send it.
