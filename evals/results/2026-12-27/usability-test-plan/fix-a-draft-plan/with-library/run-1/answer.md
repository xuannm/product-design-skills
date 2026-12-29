As drafted, this test would probably come back positive whatever the design is like. The participants know the product, the designer explains the screen first, task 1 names the button to press, and success is people saying it was easy.

The version below tests whether people who work a rota can use the app without help. Items in [brackets] are for you to fill in.

## What I changed

| Draft | Problem | Now |
|---|---|---|
| "Prove that the new design is intuitive" | A test set up to prove something tends to find it, and "intuitive" can't be observed | Find what stops people, to decide what to fix before build |
| 5 colleagues from the product team | They know the app and its vocabulary | 5 people who work rota shifts |
| "Click the blue 'Swap shift' button…" | Gives away the button, its colour and its label | A situation to resolve, with no words from the screen |
| "Do you like the new calendar?" | This is an opinion, not a task | A task that needs the calendar; opinions come at the end |
| "Find out when you work next" | A good goal, but with no success rule | Kept, reworded and moved first as an easy start |
| "Participants say it was easy" | People are polite, and often say this after failing | Success is what they do, checked against a written rule |
| Designer moderates and explains the screen | Explaining removes the thing you are testing | A neutral moderator and no explanation |
| 15 minutes | Too short for a welcome, three tasks and follow-up | 30 minutes, in 45-minute slots |

---

# Test plan: new rota app

**Type:** qualitative, moderated, think-aloud
**Version tested:** [prototype or build, date]

## 1. Goal
Find where people struggle to check their rota and change a shift, and why.

**Decision it supports:** what must be fixed before [build / release].

## 2. Participants
- **Five people who work shifts set by a rota**, plus one for the pilot.
- **Mix:** at least two who are new to their job or rota system, and at least two who have used one for a year or more.
- **Exclude:** the product team, and anyone who has seen the new design.
- **Screening questions:** "How do you find out when you're working?" and "When did you last change a shift with someone, and how?"
- **Incentive:** [amount, or paid work time].

If managers also use the app to build rotas or approve changes, test them as a separate group of about five with their own tasks.

## 3. Setup
- Use the device people would really use, probably their own type of phone.
- Load an invented rota covering at least three weeks, with a colleague called Sam and a shift on Tuesday. Use no real staff data.
- Reset it to the same state before each session.

## 4. Tasks
Read each task aloud and hand it over in writing. End each with: "Tell me when you think you're done."

| # | Read to the participant | Start | Success means | Move on after |
|---|---|---|---|---|
| 1 | "You're planning your week. When do you next need to be at work?" | App just opened | Says the correct day and start time: [answer] | 2 min |
| 2 | "A friend invites you away for the weekend after next. Can you go without missing work?" | App just opened | Gives the correct answer for the correct weekend: [answer] | 3 min |
| 3 | "Something has come up and you can't work on Tuesday. Sam has told you he'll work it for you. Sort that out." | App just opened | Request sent to Sam for the Tuesday shift, **and** the participant correctly says what happens next | 5 min |

**After task 3, ask:** "As things stand now, who is working on Tuesday? How do you know?" Someone who thinks the change is agreed when it is only requested may miss a shift.

If a task is finished with the moderator's help, record it as assisted, not as a success.

## 5. Session (30 minutes)

| Min | Part |
|---|---|
| 0–3 | Welcome and consent |
| 3–7 | Warm-up: "How do you find out when you're working now?" "Tell me about the last time you couldn't make a shift." |
| 7–9 | Explain thinking aloud and practise on an unrelated app |
| 9–23 | Three tasks |
| 23–28 | Follow-up questions |
| 28–30 | Thanks, incentive, what happens to the recording |

**Opening script:** "We're testing the design, not you. Nothing you do is wrong. Please say what you're looking at, what you're trying to do and what you expect to happen. I can't help during the tasks, but everything you run into is useful. You can stop at any time."

**Follow-up questions**
- "What, if anything, was harder than you expected?"
- "What, if anything, was unclear about the calendar?"
- "How does this compare with the way you check your rota now?"

## 6. Moderating
Someone other than the designer should moderate. The designer can observe silently, on a video link if possible. If the designer has to moderate, they should read from the script and have someone else take notes.

| When the participant… | Say |
|---|---|
| Goes quiet | "What are you thinking?" |
| Asks "Should I press this?" | "What would you do if I weren't here?" |
| Asks what something does | "What do you expect it to do?" |
| Reaches a part that isn't built | "That part isn't built yet. What did you expect to see?" |
| Is stuck at the time limit | "Let's leave that one there." |

Don't explain the screen, praise correct steps or defend the design.

## 7. What to record
For each participant and task, note:
- the first thing they tapped
- the result: done, done with help, or not done
- where they hesitated or went wrong
- what they said, word for word

## 8. Judging the results
There is no pass mark. Five people can show that a problem exists, but not how common it is. Report counts such as "3 of 5", not percentages.

| Severity | Meaning |
|---|---|
| **Critical** (fix before going on) | Someone leaves with the wrong idea of when they work, changes the wrong shift, or can't finish |
| **Major** | They finish, but only after a serious detour or with help |
| **Minor** | A brief hesitation, and they recover alone |

A Critical problem counts even if only one person has it. Fix the main problems, then test again with new participants.

## 9. Pilot
Run one full session a day or two earlier with someone outside the team. Check the task wording, timing, recording and reset. Leave the pilot out of the results.

## 10. Consent and privacy
- Get consent before recording. Say who will see it and when it will be deleted: [date].
- If participants are your customers' or your own staff, don't let their managers observe or see individual results.
- Remove names from notes and the report.

---

## Questions for you
1. **How does a swap work?** I assumed Sam has to accept. If a manager approves it, or you must take one of Sam's shifts in return, task 3 and its success rule need to change.
2. **Who uses the app?** I assumed staff checking their own shifts, not managers.
3. **Can you recruit real shift workers?** If not, use people from outside the product team who have worked shifts, and state that limit in the report.
4. **Do you need a number**, such as a success rate for stakeholders? That is a separate test with a fixed script, no thinking aloud and roughly 20 to 40 or more people.

Start by booking participants, since that usually takes longest. Then walk through all three tasks in the prototype, including likely wrong turns, before the pilot.
