As drafted, the test would probably come back positive whether or not the design works: the participants know the product, the designer explains the screen, task 1 names the button, and success is people being polite. I've rewritten the plan so it can show you where the design fails.

If you change only three things, recruit people who work shifts, stop explaining the screen, and replace the task wording.

## What I changed and why

| In your draft | Problem | Now |
|---|---|---|
| "Prove that the new design is intuitive" | A test set up to prove something hides problems, and "intuitive" can't be observed | Find what stops people doing three key jobs, to decide what to fix before build |
| 5 colleagues from the product team | They know the app and its vocabulary | 5 people who work shifts and haven't seen the design |
| Task 1: "Click the blue 'Swap shift' button…" | Gives away the button, its colour and its label, so it only tests reading | A situation with a goal, using none of the words on the screen |
| Task 2: "Do you like the new calendar?" | An opinion question, not a task | A task that needs the calendar, with questions about it afterwards |
| Task 3: "Find out when you work next" | Good goal, but no rule for success | Kept, moved first as an easy start, with a success rule |
| Success: "participants say it was easy" | People often say "easy" after struggling | Judged on what they do, against a written rule |
| 15 minutes | Too short for a welcome, tasks and follow-up | 45 minutes |
| Designer moderates and explains the screen first | Explaining removes the thing you are testing, and people soften criticism in front of the author | Someone else moderates, with no explanation. The designer observes silently |

## Test plan: new rota app (qualitative)

*Items in [brackets] are for you to fill in. Times and limits are my starting points; adjust them after the pilot.*

### 1. Goal and decision
Find out where and why shift workers get stuck when they check their rota, check their availability and arrange cover. The results decide **what to fix before [build / release]**.

This round finds problems. Five people can't prove the design is easy, give a meaningful success rate, or show it beats the old one.

### 2. Scope
- **Version:** [prototype link or build, and date]
- **Device:** the type participants normally use for their rota, probably their own phone
- **Test data:** an invented team with a realistically full rota, reset between sessions. Use no real colleagues' names or shifts
- **Not working in the prototype:** [list]

### 3. Participants
Five people, plus one for the pilot and one reserve.

- **Include:** works shifts that change from week to week, and has checked a rota in the last month. Mix ages, confidence with phones, and people who do and don't use a rota app now.
- **Exclude:** the product team, anyone who has seen the design, and anyone who builds software for a living.
- **Managers:** if they build rotas or approve changes in this app, they are a separate group with different tasks. Test about five of them in their own round.
- **Incentive:** [amount], or paid work time if they are your own staff.

**Screener**
1. What is your job, and what hours did you work in the last two weeks?
2. How do you find out when you are working?
3. When did you last need someone to cover for you? What did you do?

### 4. Tasks
Read each one aloud and hand it over in writing. Match the days and names to your test data.

| | Read to the participant | Start | Success means | Move on after |
|---|---|---|---|---|
| **T1** | "You're making plans for the week and want to know when you're next in work. Tell me when you've found out." | Home screen | Says the correct day and start time, unaided | 3 min |
| **T2** | "A friend has invited you away on the weekend of [date]. Find out whether you could go." | Home screen | Gives the correct answer for both days, unaided | 4 min |
| **T3** | "You're due in on Tuesday, but something has come up. You've spoken to Sam, who is happy to work it instead. Sort that out, and tell me when you think you're done." | Home screen | The request is sent for the right day and to Sam, **and** they can say correctly whether they still have to work on Tuesday | 6 min |

- **Check T3 against the real feature.** If "Swap shift" means an exchange, add "and you'll work Sam's Thursday". If a manager must approve it, a correct answer is "I'm still down for it until it's approved".
- **Optional T4, if it is built:** "Your plans have changed and you can work Tuesday after all. Put things back." Limit: 4 minutes.

**After each task, ask:**
- "What did you expect to happen there?"
- "How was that compared with what you expected?"

**After T2, also ask:** "Talk me through what this screen is telling you." This replaces "Do you like the calendar?"

### 5. What to record
For each person and task, note:

- Result: done alone, done with help, or not done. **Done with help does not count as success.**
- First thing they tapped, wrong turns, and where they hesitated
- What they said, word for word
- What they believed had happened at the end

**A problem blocks release if** someone can't finish a task, or finishes believing something false about when they work. One case is enough to investigate, because the cost is a missed shift.

### 6. Session (45 minutes)

| Min | Part |
|---|---|
| 0–5 | Welcome and consent |
| 5–10 | "How do you find out when you're working? Tell me about the last time you needed cover." |
| 10–13 | Practise thinking aloud on an unrelated app |
| 13–33 | Tasks and follow-up questions |
| 33–40 | "What stood out? What, if anything, would you change?" |
| 40–45 | Thanks, incentive, spare time |

**Opening script**
> "Thanks for coming. We're testing the design, not you, so nothing you do is wrong. I didn't design it, so you can be frank. As you go, say what you're looking at, what you're trying to do and what you expect to happen. I can't help during the tasks, but everything you run into is useful. You can stop at any time. Are you happy for me to record this?"

**When the moderator is tempted to help**

| Participant | Moderator |
|---|---|
| "Should I tap this?" | "What would you do if I weren't here?" |
| "What does this do?" | "What do you expect it to do?" |
| Goes quiet | "What are you thinking?" |
| Is stuck | Waits for the time limit, then: "Let's leave that one there" |

If the designer is the only possible moderator, drop "I didn't design it", keep strictly to the script, and have someone else take notes.

### 7. Pilot
Run one full session a day or two before, with someone outside the team. Leave it out of the results. Check that:

- [ ] Each task is clear on first reading
- [ ] No task repeats a word from the button or menu that solves it
- [ ] Likely wrong turns work in the prototype, not just the ideal path
- [ ] You can judge every success rule from your notes or recording
- [ ] It fits in 45 minutes, and recording and data reset work

### 8. Consent and privacy
- Taking part is voluntary. If participants are your own staff, tell them their manager won't see individual results.
- Record only with consent. Hide notifications and personal content if they use their own phone.
- Store recordings in [place], open to [names], and delete them by [date]. Use P1–P5 in notes.

### 9. Roles and schedule
- **Moderator:** [not the designer] · **Notes:** [name] · **Silent observer:** the designer
- **Pilot:** [date] · **Sessions:** [dates], no more than 3–4 a day · **Review:** [date], within a day or two of the last session

### 10. Reporting
List problems from most to least severe, each with where it happened, what people did, a quote, a count such as "3 of 5", and a recommended fix. Include what worked. Avoid percentages and "users prefer". Then fix the worst problems and test again with five new people.

## Questions for you
1. **What does "Swap shift" do:** exchange, give away, or request approval? This changes T3 and its success rule.
2. **Who uses the app:** only staff, or managers too? If both, you need a second round.
3. **Do you need a number**, such as proof that it beats the old app? That is a different test, with roughly 40 or more people, fixed tasks and no thinking aloud.

I assumed a workplace app for shift staff in general. If it is for a particular setting, such as hospital wards, ask someone who runs rotas there to check that the tasks are realistic.
