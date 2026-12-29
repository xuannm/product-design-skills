The draft would almost certainly "pass", whatever the design is like: insiders are told what to click by the person who designed it, then asked if it was easy. Below are the problems, then a revised plan you can use.

## What to change, most important first

| # | In the draft | Why it is a problem | Change |
|---|---|---|---|
| 1 | Task 1 names the button, its colour and the steps | It tests whether people can follow instructions, not whether they can find and understand the swap | Give a situation and a goal; use no words from the screen |
| 2 | The designer explains the screen first | People are taught the answer before the test starts | No explanation; the first look at the screen is part of the test |
| 3 | 5 colleagues from the product team | They know the product and its vocabulary, and may not work shifts | Recruit people who work from a rota |
| 4 | Success = "participants say it was easy" | People often say this after struggling or failing, especially to the designer | Judge by what they do; use ratings only as support |
| 5 | Goal: "prove that the new design is intuitive" | It looks for confirmation, and "intuitive" cannot be observed | Ask questions that could have a bad answer |
| 6 | Task 2: "Do you like the new calendar?" | It is an opinion question, not a task, and "like" is leading | Replace with a task that needs the calendar; ask about it at the end |
| 7 | The designer moderates | It is hard not to help or defend, and participants soften criticism | Someone else moderates; the designer observes silently |

"Find out when you work next" is a good task. I kept it, and moved it first because it is the simplest.

---

# Revised test plan: new rota app

*I assumed the main users are staff who work shifts. Items in [brackets] are for you to fill in.*

## Goal
Find out where shift workers succeed, hesitate or go wrong when they check their rota and swap a shift, so we can decide what to fix before [release / build / next design round].

**Questions**
1. Can people find their next shift and read the day, time and place correctly?
2. Can people start and finish a swap without help?
3. After asking for a swap, do they know whether it is agreed, and who is working the shift?

This test can find problems. It cannot prove the design is intuitive, or that it beats the current one. For that claim, you would need to compare both versions with more people.

## Participants
- **5 people who work shifts from a rota**, plus 1 pilot and 1 reserve.
- Mix: people new to the job and experienced; people confident and less confident with phones; different shift patterns.
- Include someone who uses larger text or a screen reader, if the prototype supports it.
- Exclude the product team and anyone who has seen the design.
- If managers approve swaps or build rotas, test them as a separate group with their own tasks.

**Screener:** "How do you find out when you are working?" / "When did you last swap a shift, and how?" / "Have you seen or worked on a new rota app?"

If you can only get colleagues, use them for the pilot. Do not count them as results.

## Set-up
- 30 minutes each, one at a time, on the type of device people really use.
- Moderator: [someone other than the designer]. Note-taker: [name]. The designer may watch silently, out of view or on a call.
- Get consent before recording. Use made-up names and shifts, not real staff data.
- The prototype needs:
  - a rota with the next shift not already highlighted by an earlier screen;
  - a Tuesday shift, and Sam plus at least two other colleagues;
  - working wrong turns, not only the correct path;
  - a visible state after the swap request, such as waiting or agreed.
- Reset it to the same starting screen before each session.

## Session

| Minutes | Part |
|---|---|
| 0–3 | Welcome, consent |
| 3–6 | Warm-up: "Tell me about the last time you checked your rota or swapped a shift." |
| 6–22 | Three tasks |
| 22–28 | Closing questions |
| 28–30 | Thanks |

**Opening script**
> "We are testing the app, not you. I didn't design it, so you can't hurt my feelings. Please say what you are thinking as you go. If you ask me something, I may not answer straight away, because I want to see what you would do on your own."

Do not describe the app or the screen.

## Tasks
Read each one aloud and hand it over on a card.

**Task 1: Next shift**
> "You are making plans for this week. Find out when and where you are next working, and tell me."

- *Success:* says the correct day, start time and place.
- *Watch for:* reading the wrong day or week, or someone else's shift.

**Task 2: Swap**
> "Something has come up and you can't work on Tuesday. Sam has told you they are happy to work it instead. Use the app to sort that out."

- *Success:* sends the request for the correct shift, to Sam.
- *Watch for:* where they look first, wrong shift or person, stopping before the request is sent.

**Task 3: Did it go through?**
> "It's now later that day. As things stand, who is working on Tuesday? Show me how you know."

- *Success:* gives the correct status and points to where the app shows it.
- *Watch for:* believing a request is already agreed. This could lead to a missed shift.

If a swap in your app gives the shift away, Task 2 works as written. If Sam must give a shift in return, add: "In return, you will work Sam's Thursday."

**After each task:** "Overall, how difficult or easy was that?" (1 = very difficult, 7 = very easy), then "What made you choose that number?"

**Closing questions**
- "What, if anything, was different from what you expected?"
- "How does this compare with how you do it today?"
- "Tell me about the calendar. What was it showing you?"

## Rules for the moderator
- If asked "Do I press this?", say: "What would you expect to happen?"
- Do not name buttons, point, nod at correct choices or explain the design.
- If someone is stuck for about 2 minutes, or wants to stop, move on. Record any help given.

## What to record

| Participant | Task | Result: alone / with difficulty / with help / failed | First tap | Wrong turns | Ease 1–7 | Quote or observation |
|---|---|---|---|---|---|---|
| | | | | | | |

- **Alone:** correct, with no help and no significant detour.
- **With difficulty:** correct without help, after wrong turns or long hesitation.
- **With help:** needed a hint from the moderator.
- **Failed:** wrong result, gave up, or wrongly believed they had finished.

## How we will decide
Agree this before the first session. These thresholds are my suggestions, not a standard.

| What we see, for each task | Decision |
|---|---|
| Anyone misreads their shift, or wrongly thinks a swap is agreed | Treat as serious even if it happens once: find the cause and fix it |
| 2 or more of 5 fail or need help | Fix and test again |
| 2 or more of 5 succeed with difficulty | Fix the shared cause; retest if the change is large |
| At least 4 of 5 succeed alone, and nobody makes a serious error | Keep the design; list smaller issues |
| Anything else | Review the recordings and decide as a team |

If more than one row applies, use the highest. If someone rates a task as easy but failed it, the failure counts.

Report results as "3 of 5 people", not percentages: the group is too small to predict a rate for all users.

## Steps
1. Fill in the brackets and agree the decision table.
2. Recruit shift workers and prepare the prototype.
3. Run the pilot, then fix unclear tasks and prototype faults.
4. Run 5 sessions, with 10–15 minutes between them for notes.
5. Review the notes together, rank the problems and choose fixes.

---

## Three things to confirm
1. **Who are the users:** only staff, or also managers who approve swaps? Managers would need a second group.
2. **How does a swap work:** does Sam have to accept, does a manager approve, and must a shift be given in return? This sets the correct answer for Tasks 2 and 3.
3. **What decision depends on this test, and when?** If you must show that the new design is better than the old one, this plan needs a comparison.

If you can only do three things now, recruit real shift workers, drop the explanation at the start, and use the rewritten tasks.
