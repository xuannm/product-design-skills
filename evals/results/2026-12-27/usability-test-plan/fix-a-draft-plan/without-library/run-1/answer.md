The draft would probably "pass" whatever the design is like: colleagues who know the product, a designer who explains the screen first, a task that names the button, and success measured by politeness. Below is a version you can run, then the reasons for the changes.

Items in **[brackets]** are my assumptions or gaps for you to fill. I haven't seen the app.

---

# Usability test plan: new rota app

## Goal
Find out where people who work shifts get stuck when they check their rota and swap a shift, so we can decide what to fix before **[release / build / next design round]**.

**Questions to answer**
1. Can people find their next shift, and read the day, time and place correctly?
2. Can people start and finish a shift swap without help?
3. After asking for a swap, do they know what happens next and who is working the shift?

## Participants
- **5 people who work shifts and check a rota on their own device**, plus 1 for a pilot.
- Nobody from the product team, and nobody who has seen the new design.
- Include a mix of: people new to the job and experienced, confident and less confident with apps, and at least one person who uses larger text or another accessibility setting.
- If managers also use the app to build rotas or approve swaps, treat them as a second group with their own tasks and about 5 more people.

**Screening questions**
- In the last month, how many shifts did you work that were set by a rota?
- How do you check when you are working?
- When did you last swap a shift? How did you do it?
- Have you seen or worked on a new version of this app? *(If yes, exclude.)*

## Set-up
- **Length:** 30 minutes each, with 15 minutes between sessions.
- **Device:** the participant's usual type, **[phone assumed]**.
- **Moderator:** someone who did not design the screens. The designer watches silently and takes notes. If the designer has to moderate, they follow the script word for word and someone else takes notes.
- **Prototype data:** a realistic rota with a next shift, a Tuesday shift, and a colleague called Sam who can cover it. Other colleagues and shifts should be tappable, so that wrong choices are possible.
- **Consent:** ask before recording. Say who will see the recording and when it will be deleted. Participation and performance must not be reported to anyone's manager.

## Session

| Time | Part |
|---|---|
| 0–3 min | Welcome and consent |
| 3–7 min | Questions about how they check and swap shifts today |
| 7–22 min | Tasks 1 and 2 |
| 22–28 min | Follow-up questions |
| 28–30 min | Thanks and close |

**Opening script**
> "We are testing the app, not you. If something is confusing, that is useful to us. I didn't design this, so you won't hurt my feelings. Please say what you are thinking as you go. I may not answer questions during a task, because I want to see what you would do on your own."

Do not show or explain the screen.

### Task 1: next shift
> "You're making plans for the week and need to know when you're next at work. Use the app to find out, then tell me the answer."

- **Start:** the app's first screen
- **Success:** says the correct day, start time and place **[if the app shows a place]**
- **Watch for:** where they look first; reading the wrong day, week or person

### Task 2: swap a shift
> "Something has come up and you can't work on Tuesday. Sam has told you he's happy to take your shift. Use the app to sort that out, and tell me when you think you're done."

- **Start:** the app's first screen, not Tuesday's shift
- **Success:** the request is sent for the correct shift, to Sam **[adjust if swaps take effect immediately]**
- **Then ask, before they leave the screen:** "What happens now? Who is working on Tuesday at this moment?"
- **Watch for:** not finding how to start; wrong shift or person; stopping before it is sent; believing the swap is agreed when it is only requested

### If someone is stuck
1. Wait. Silence is fine.
2. Ask, "What would you try next?"
3. After about 2 minutes without progress, or if they want to stop, give one small hint and mark the task "with help".
4. If they are still stuck, move on and mark it "not completed".

If they ask "Do I press this?", answer: "What would you expect it to do?"

### Follow-up questions
- After each task: "How easy or difficult was that, from 1 (very difficult) to 7 (very easy)? What made you choose that number?"
- "Tell me what you see on this calendar. What does each part mean?"
- "Was there anything you expected to find that wasn't there?"
- "How does this compare with how you do it today?"

## What to record

| Participant | Task | Result: alone / with help / not completed | Wrong turns | Correct understanding afterwards? | Ease 1–7 | Quote or observation |
|---|---|---|---|---|---|---|
| | | | | | | |

## Success criteria
Agree these before the first session. They are suggested starting points, not industry standards.

| Task | Ready to move on | Fix and test again |
|---|---|---|
| 1. Next shift | 5 of 5 correct, without help | Anyone needs help or gives a wrong day or time |
| 2. Swap a shift | At least 4 of 5 finish without help **and** nobody is wrong about who is working | 2 or more need help or fail, **or** anyone is wrong about who is working |

One person's misunderstanding is enough to act on here because it could mean a missed shift.

Ease scores help explain what you saw. They do not override it: "easy" after a failed task is still a failed task.

## After the sessions
1. List each problem with the number of people affected and the evidence.
2. Rank by consequence first (could someone miss a shift?), then by how many people hit it.
3. Agree a fix and an owner for the top problems, then test again with new people.

Report counts such as "3 of 5", not percentages. Five people can reveal common problems, but cannot prove that the design is intuitive or predict how many users will struggle.

---

# What I changed and why

| Draft | Problem | Now |
|---|---|---|
| "Prove that the new design is intuitive" | Looks for confirmation, and can't be proved by a small test | Find where people get stuck, tied to a decision |
| 5 product team colleagues | They know the product and its vocabulary | 5 shift workers who haven't seen it |
| "Click the blue 'Swap shift' button…" | Gives away the label, colour and location, so it only tests following instructions | A situation and a goal, with no interface words |
| "Do you like the new calendar?" | An opinion, not a task, and it invites a polite yes | "Tell me what you see. What does each part mean?" |
| "Find out when you work next" | A good task, but it came last, after people had learned the screen | Kept, reworded and moved first |
| "Participants say it was easy" | People often say this even after failing | What they did and understood, with ease as support |
| Designer moderates and explains first | Teaches the answer and makes criticism awkward | Neutral moderator, no explanation |
| 15 minutes | Too tight for consent, tasks and follow-up | 30 minutes |

# Before you book people
1. **Run the pilot.** Check that the prototype allows wrong turns and that the timing works.
2. **If you can only get colleagues,** use people outside the product team who work shifts. Product team members are fine for the pilot only.

**Three answers would change the plan:**
- Does a swap need Sam's or a manager's approval? This sets the correct answer to "Who is working on Tuesday?"
- Is the app for staff only, or managers too?
- What decision will this test inform, and by when?
