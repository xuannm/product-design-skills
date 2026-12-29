Yes, it can go out tomorrow. You don't have to fix anything in the screens tonight.

I didn't find a dozen mistakes. I found one real one, and it is in the spec: two rules contradict each other, and only Joao can settle it. Send him that question tonight. It affects one view, so the developers can start with everything else.

## The one real problem: "Ask someone else" comes too late

- R6: without an answer, the request ends **12 hours** before the shift, and the person "can ask someone else".
- R2: a shift can only be handed over if it starts in **24 hours or more**.

So whenever a request runs out, asking someone else is already forbidden. The button in 06, "03 no answer in time", leads nowhere every time. In your example, Ben's time ends on Thursday at 19:00, and Aylin's shift starts on Friday at 07:00. She is told to ask someone else and can't. That is the situation the feature should prevent: a shift with nobody there to open.

**Message for Joao, ready to send:**

> R2 and R6 contradict each other. A request without an answer ends 12 hours before the shift, but from 24 hours before the shift nobody can be asked any more. What should the person see then?
> A) "Call the café", as on the card in 01.
> B) The answer limit moves earlier, for example to 36 hours before the shift, so that there is time to ask again. Then we also need a rule for requests made later than that.

A is the smallest change:

- `state.expired`: "{name} did not answer in time. The shift is still yours. Call the café." With "Ben" that is 68 characters, limit 72. Longer names need a higher limit, about 80.
- The button becomes "Back to my shifts" (`done.cta`).
- "Ask someone else" stays for the case where the colleague says no and there are still 24 hours or more.

## Three questions for the same message

These are gaps in the spec, not mistakes in your screens. They don't stop the start.

1. **What does the card in 01 show while Ben hasn't answered?** After "Back to my shifts", Aylin needs to see "Waiting for Ben" on Friday's card, without "Hand over" (R5), and get back to 03 to take the request back. That state is neither in the table nor drawn. The text exists: `shifts.waiting`.
2. **What does Ben see after he answers, or if he opens the notification too late?** 04 has only the state "open". Missing are "you took it", "you said no", "the request has ended", and no connection when he taps "Take the shift".
3. **How is Marek told?** 05 says "Marek has been told" (R8), but strings.csv has no text for him.

## If you like: one sentence

`sent.body` in 03 says "Ben can answer until Thu 18 March, 19:00. Until then the shift stays yours." Someone could read that as "after 19:00 it is no longer mine", which is wrong (R1). Clearer: "Ben can answer until Thu 18 March, 19:00. The shift stays yours until Ben says yes." That is 83 characters, limit 96. It is a suggestion, not a condition.

## What I checked, and it is right

- **Hours:** 7.5 + 7.5 + 5 = 20 h in 01, and 12.5 h left in 05. Ben 24 → 31.5 h, Carla 37.5 h. Dana would reach 43.5 h, so she is listed but can't be chosen, with the reason (R4, R9).
- **Dates and limits:** weekdays are right. Tuesday's shift starts in less than 24 hours, so it has no button and says why (R2). Ben's limit is 12 hours before the shift (R6).
- **States:** all the ones the spec asks for are there, five of them on sheet 06.
- **Texts:** everything on the screens matches strings.csv, and nothing is over its limit in your example. `sent.done` and `done.cta` have the same text on purpose; the note says so.
- **Accessibility:** the text I measured is at least 5.4:1, even on Dana's grey card. The buttons are at least 44 px high. Chosen, not available and errors are never shown by colour alone.
- **Known and fine:** the sentence for "the colleague says no" comes by 24 March, as the spec says.

## To test on the build

Screen reader, keyboard, visible focus and 200% text can't be judged from pictures. Try them before the test in the harbour café on 12 April.

If your lead asks about the dozen: every rule, state, text and number was compared, and the result is one contradiction and three open questions, all of them for the spec. I wouldn't add small remarks just to make the list longer.
