I rewrote the plan as a small qualitative test, meant to find problems and fix them. As drafted, it would almost certainly come back positive, whatever the design is like. The new plan is below, ready to edit. Items marked **[assumed]** are my guesses, so please check them.

## What changed and why

| Your draft | Problem | Now |
|---|---|---|
| "Prove that the new design is intuitive" | A test can't prove this. It can only show where people succeed or get stuck, and a goal of proof makes bad news easy to dismiss. | Four research questions that the design can fail |
| 5 colleagues from the product team | They know the product and its vocabulary, and they want it to do well. | 5 people who work from a rota and haven't seen the design |
| "Click the blue 'Swap shift' button…" | It gives away the button, its colour and the steps, so it only tests whether people can follow instructions. | A situation to sort out, with no on-screen words |
| "Do you like the new calendar?" | This is an opinion question, not a task. Liking something doesn't show it can be used. | A task that can only be done by reading the calendar |
| "Find out when you work next" | Good goal, but it has no start point or success rule. | Kept, moved first as an easy start, with both added |
| "Participants say it was easy" | People often say this after struggling, especially to the designer. | What people do, plus an agreed definition of a blocking problem |
| 15 minutes | Too short for a welcome, tasks and follow-up. | 45 minutes |
| The designer moderates and explains the screen first | The explanation removes the first-use problems you need to see. People also soften criticism in front of the designer. | No explanation. Someone else moderates and the designer observes silently |

**If you can only change three things:** recruit real rota workers, drop the explanation, and rewrite the swap task.

---

# Test plan – new rota app – 27 December 2026 – Mode: qualitative

## 1. Decision and research questions

**Decision:** is the design ready to build, or does it need another round? **[assumed]** Decided by: ____

- **Q1.** Can people who work from a rota find their next shift without help, and where do they look first?
- **Q2.** When they can't work a shift, how do they try to hand it to a colleague, and where do they stop?
- **Q3.** After asking for the change, do they correctly understand who is now due to work?
- **Q4.** Can they read the calendar well enough to plan their own time around it?

## 2. Scope

- **Screens:** next shift, calendar, shift swap and its confirmation or status. Version: ____
- **Device:** the one staff would really use, probably their own type of phone **[assumed]**
- **Test data:** an invented rota with at least two months of shifts, a full team and realistic names. No real staff data.
- **Prototype:** it must also survive likely wrong turns, such as opening the wrong day or choosing the wrong colleague. List anything that is faked.

## 3. Method

Moderated, one-to-one, thinking aloud, either remote or in a quiet room near the workplace. This suits a design that can still change. Five people can show that a problem exists, but not how common it is, so the report will have no percentages or pass mark.

## 4. Participants

- **Who:** 5 people who work changing shifts. Recruit 6 in case one drops out.
- **Mix:** different workplaces or roles, a range of confidence with apps, and both new and long-standing users of the current rota method. Include someone who uses larger text or a screen reader if you can.
- **Exclude:** the product team, anyone who has seen the design, and the moderator's friends or direct reports.
- **Managers:** if they build or approve rotas in the app, they are a separate group, with 5 more people and their own tasks.
- **Incentive:** ____ (or paid working time)

**Screener**
1. How are your working hours decided? *(Include: they change from week to week)*
2. How do you find out when you are working? *(Open question)*
3. When did you last change a shift with someone, and how did you do it? *(Aim for at least 3 who have done it)*
4. Have you seen or worked on a new rota app recently? *(Exclude if yes)*

## 5. Tasks

Read each task aloud and also hand it over in writing. Always finish with: "Tell me when you think you're done."

| ID | Read to the participant | Start point | Success means | Stop rule | Answers |
|---|---|---|---|---|---|
| T1 | "A friend wants to meet up this week. Before you reply, check when you next have to be at work." | App's first screen | Says the correct day and start time | 3 min | Q1 |
| T2 | "Something has come up and you can't work on Tuesday. Sam has told you he's happy to do it instead. Sort that out." | App's first screen | The request for the correct day, to Sam, is sent | 6 min | Q2 |
| T3 | "Your partner asks whether you're definitely free on Tuesday now. What do you say, and how do you know?" | Prepared screen: request sent, Sam has not answered | Says it is not settled yet, and points to what shows that | 3 min | Q3 |
| T4 | "Some friends are planning a weekend away next month. Which weekends could you go?" | App's first screen | Names every free weekend and no others | 4 min | Q4 |

- **T2:** if a swap means taking one of Sam's shifts in return, add: "…if you do his Thursday."
- **T3:** this assumes Sam has to accept. If swaps are instant or a manager approves them, change the prepared screen and the correct answer. It starts from a prepared screen so that people who got stuck in T2 can still do it.
- **Wording check:** if a word in a task also appears as a label in the app, reword the task. Names and days are fine.

## 6. What to record

For each person and task: the first place they look or tap, the route taken, wrong turns, hesitations, exact quotes, any help given, and the outcome (done, done with help, not done). A task finished with help is **not** a success.

## 7. What counts as a blocking problem

Agree this with the decision-maker **before** the first session. Suggested:

- someone believes a shift is covered when it is not, or gets their next shift wrong. **Even one person is enough**, because the result is a missed shift.
- someone can't finish T1 or T2 without help, for a reason that lies in the design.

Any blocking problem means fix and retest. Rate the other problems Major or Minor by how many people met them, how much harm they did, and whether people recovered.

## 8. Session (45 minutes)

| Time | Step |
|---|---|
| 5 min | Welcome and consent |
| 5 min | Warm-up: "How do you find out when you're working?" "Tell me about the last time you couldn't work a shift." |
| 2 min | Practise thinking aloud on an unrelated app |
| 20 min | Tasks T1–T4 |
| 8 min | Follow-up and close |
| 5 min | Margin |

**Opening script**
> "Thanks for helping. We're testing the design, not you, so nothing you do is wrong. I didn't design it, so you can be frank. As you go, tell me what you're looking at, what you're trying to do and what you expect to happen. I can't help during the tasks, but everything you run into is useful. You can stop at any time. Is it all right if I record?"

Do **not** describe or demonstrate the app.

| When they… | Say |
|---|---|
| go quiet | "What are you thinking?" |
| ask "Should I tap this?" | "What would you do if I weren't here?" |
| ask what something does | "What do you expect it to do?" |
| reach the stop rule | "Let's leave that one there." |

**Follow-up:** "What stood out?" "Was there a point where you weren't sure what was happening?" "How does this compare with what you do now?" Opinions about the calendar belong here. Treat them as background, not as evidence that it works.

## 9. Pilot

Run one full session 1–2 days before, with someone outside the team who hasn't seen the design. A colleague from another department is fine. Leave the results out.

- [ ] Every task is understood on first reading
- [ ] No task can be solved by matching its words to a label
- [ ] The prototype supports each task and the likely wrong turns
- [ ] Success can be judged from what is recorded
- [ ] The session fits in 45 minutes
- [ ] Recording, reset between sessions and the note form all work

## 10. Consent and privacy

- Get consent to take part and, separately, to record. People can stop without giving a reason.
- Tell staff that taking part doesn't affect their job. Don't share named results or recordings with their managers.
- Use codes (P1–P5) in notes, limit who can open recordings, and delete them on: ____
- If people show their own rota in the warm-up, don't record it, as it contains colleagues' names.

## 11. Roles and schedule

- **Moderator:** someone who didn't design it: ____
- **Note-taker:** ____
- **Observers:** the designer and at most one or two others, silent, with questions passed on at the end

| When | What |
|---|---|
| Week 1 | Recruit, prepare the prototype, agree section 7 |
| Early week 2 | Pilot and fixes |
| Later in week 2 | 5 sessions over two days |
| Next day | Group the problems, rate them, decide |

## 12. Reporting

List problems by severity, each with the screen, what happened, a count such as "4 of 5", a quote and a recommendation. Add what worked well and the limits of the study. Then fix and retest with new people.

---

## Questions for you

1. **What decision depends on this test, and who makes it?** This could change the scope and section 7.
2. **What happens after someone asks for a swap?** Does the colleague accept, does a manager approve, or is it instant? T2 and T3 depend on it.
3. **Who will use the app: staff only, or managers too?** And in which sector?
4. **Can someone else moderate?** If it has to be the designer, keep strictly to the script, don't mention having designed it unless asked, and have another person take notes and rate the problems. In that case, remove "I didn't design it" from the opening.

**What this is based on:** I saw only the draft plan, not the app, so check the task wording against the real labels. I treated the app as workplace software and used general guidance for that. If it is for a regulated setting such as healthcare, ask someone who knows its staffing and data rules to check the plan.
