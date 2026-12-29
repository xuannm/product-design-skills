I've rewritten your plan so it can show you where the design fails, which the draft mostly couldn't. The draft tests colleagues who already know the product, tells them which button to press, and counts their opinion as success.

You can use the plan below once you've checked the items marked **[confirm]**. I haven't seen the app, so those are my assumptions.

## What I changed and why

| Draft | Problem | Now |
|---|---|---|
| "Prove that the new design is intuitive" | Sets you up to look for good news, and "intuitive" can't be observed | Questions the test can answer either way |
| 5 colleagues from the product team | They know the product, its terms and probably the design | 5 people who work shifts from a rota |
| "Click the blue 'Swap shift' button…" | Gives away the location, colour and label, so it only tests following instructions | A realistic situation with no interface words |
| "Do you like the new calendar?" | An opinion question, not a task, and it invites politeness | Moved to the end as neutral questions |
| "Find out when you work next" as task 3 | A good task, but the simplest, and by then people have already seen the calendar | Now task 1, with a checkable answer |
| "Participants say it was easy" | People often say this even after failing | Observed results, with an ease rating as support |
| Designer explains the screen first | Teaches people what you are trying to test | No walkthrough |
| Designer moderates | Hard to stay neutral, and people soften criticism | Someone else moderates; the designer observes silently |
| 15 minutes | Too short for an intro, tasks and follow-up | 30 minutes |

---

# Usability test plan: new rota app

## 1. Goal

Find out where shift workers struggle to check their rota and swap a shift, so we can decide what to fix before release. **[confirm the decision and its date]**

**Questions**

1. Can people find their next shift and read the day, time and place correctly?
2. Can they find how to swap a shift without help?
3. After asking for a swap, do they know whether it is agreed or still pending, and which shift they are now expected to work?

**What this test can't tell us:** five sessions can reveal problems, but can't prove the design is easy or give reliable percentages for all users.

## 2. Participants

- **Five people who work shifts** and check a rota at least weekly, plus one reserve.
- **Mix:** different roles or sites, newer and longer-serving staff, and varied confidence with phones. Include someone who uses larger text or a screen reader, if the prototype supports it.
- **Exclude:** the product team and anyone who has seen the new design.
- **Managers** who build rotas or approve swaps have different tasks. If they are in scope, run a separate round.

**Screening questions**

1. How are your working hours decided? *(Include: they change from week to week or follow a shift pattern.)*
2. How do you usually find out when you're working? *(Open answer.)*
3. When did you last swap or give away a shift, if ever? *(Aim for at least three who have done so.)*
4. Have you seen or worked on any new rota tools recently? *(Exclude if it was this one.)*

Offer payment or paid work time. Make clear that their manager won't see individual results.

## 3. Set-up

- **Format:** one-to-one, 30 minutes, with 15 minutes between sessions.
- **Device:** the one they normally use for the rota, probably a phone. **[confirm]**
- **People:** a moderator who didn't design it, and a note-taker. The designer can observe silently.
- **Test data:** a fictional worker, "Alex", with a fixed "today", a next shift, a Tuesday shift, and colleagues including Sam. Write down the correct answers beforehand.
- **Prototype:** wrong turns must work too, including back, cancel, choosing the wrong person and a pending swap. If only the correct path works, it will guide people.
- **Pilot:** one full run with someone outside the team. Fix the script, and don't count the result.

## 4. Session script

### Introduction (4 min)

> "Thanks for helping. We're testing the app, not you, and I didn't design it, so you won't hurt my feelings. Please say what you're thinking as you go. If you ask me a question, I may hold my answer until the end, because I want to see what you'd do on your own. You can stop at any time."

Ask for consent to take part, and separately for consent to record. Don't show or describe the app.

### Warm-up (3 min)

- "Tell me about the last time you checked when you were working."
- "Tell me about the last time you needed to change a shift. What happened?"

### Tasks (15 min)

Give one task at a time, on a card. Return to the start screen between tasks.

> "For today, you're Alex. The app shows Alex's shifts."

**Task 1: next shift**

> "You're making plans for the week. Find out when and where you next need to be at work, and tell me."

- **Success:** says the correct day, start time and place.
- **Watch for:** reading the wrong day, or mistaking someone else's shift for their own.

**Task 2: change a shift**

> "Something has come up and you can't work on Tuesday. Sam has said they're happy to work it for you. Use the app to sort this out."

- **Success:** sends the request for the correct shift to the correct person.
- **Watch for:** where they look first, the words they use, and hesitation before confirming.
- **[confirm]** If a swap means taking one of Sam's shifts in return, add: "You can work Sam's Thursday shift instead."

**Task 3: is it settled?** *(Continue from the final screen of task 2. If they didn't reach it, open it for them and note that.)*

> "It's now Monday evening. From what you can see, who is working on Tuesday? What makes you think that?"

- **Success:** correctly says whether the swap is agreed or pending, and who is expected to work.
- **Watch for:** believing a request is already an agreed swap. That could lead to a missed shift.

**After each task**

- "How easy or difficult was that, from 1 (very difficult) to 7 (very easy)?"
- "What made you choose that number?"

### Closing questions (5 min)

- "What, if anything, was different from what you expected?"
- "How does this compare with how you check your shifts now?"
- "Was anything unclear or missing?"

Leave the remaining 3 minutes as spare time.

### Moderator rules

- Don't name buttons, point, or confirm that something is right.
- If asked "Do I press this?", say: "What would you expect to happen?"
- If they're silent, say: "What are you thinking now?"
- If they're stuck for about a minute or ask to stop, give one small hint and mark the task **with help**. If that doesn't work, mark it **not completed** and move on.

## 5. What to record

| Participant | Task | Result: alone / with help / not completed | First place they looked | Wrong turns | Believed they had finished correctly? | Ease 1–7 | Quote or note |
|---|---|---|---|---|---|---|---|
| P1 | 1 | | | | | | |

Someone who is **wrong but confident** matters more than someone who is slow, because they won't notice the mistake at work. Don't use time as a success measure: thinking aloud slows people down.

## 6. Success criteria

Agree these before the first session. They are suggested decision rules, not statistical proof.

| Task | Ready to move on if |
|---|---|
| 1. Next shift | 5 of 5 correct without help |
| 2. Change a shift | At least 4 of 5 complete it without help, and nobody unknowingly changes the wrong shift |
| 3. Is it settled? | 5 of 5 correctly say who is working |

Use ease ratings to understand results, never to overrule them. A failed task rated 7 is still a failure.

**Rating problems**

- **Critical:** could cause a missed or wrong shift, or stops the task. Fix before release, even if it happens once.
- **Serious:** needed help or caused a long detour. Fix, then retest.
- **Minor:** brief hesitation, then recovered. Add to the backlog.

## 7. After the sessions

1. Debrief for 10 minutes after each session, separating what you saw from what you think it means.
2. Group the problems, then note how many people had each one and how severe it was.
3. Share one page: the answer to each question, the top problems with evidence, and what will change.
4. Fix the critical and serious problems, then retest those tasks with new participants.

---

## Questions for you

1. **How does a swap work?** Does Sam have to accept, does a manager have to approve, and does Alex take a shift in return? This affects tasks 2 and 3 the most.
2. **Who will use the app:** only shift workers, or managers too?
3. **What will you test:** a clickable prototype or a working build, and on which device?
4. **What decision depends on this test, and when is it due?**

If you can't reach real shift workers in time, use colleagues from outside the product team as a pilot only. They can expose problems with the script and obvious usability issues, but they can't tell you whether the app works for your users.
