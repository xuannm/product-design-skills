I rewrote the plan below. As drafted, it would probably have come back positive whatever state the design is in: insiders take part, the designer explains the screen, the main task names the button, and success is people saying it was easy.

## What I changed and why

| In your draft | Problem | Now |
|---|---|---|
| "Prove that the new design is intuitive" | A test can't prove this, and setting out to prove it hides bad news. | Four questions that can turn out badly for the design, tied to a decision |
| 5 colleagues from the product team | They know the product and its vocabulary. | 5 people who work shifts and have not seen the design |
| Task 1: "Click the blue 'Swap shift' button…" | It gives away the button, its colour, the place and the steps. It only tests whether people can follow instructions. | A situation with a reason to act (T2) |
| Task 2: "Do you like the new calendar?" | This is an opinion, not a task. | A task that needs the calendar (T4), and an open question at the end |
| Task 3: "Find out when you work next" | A good goal, but it has no start point, success rule or stop rule. | Kept, moved first as an easy start (T1) |
| "Participants say it was easy" | People often say this after struggling, especially to the designer. | What they do, checked against a written rule for each task |
| 15 minutes | Too short for a welcome, thinking aloud and several tasks. | 45 minutes, in a 60-minute slot |
| The designer moderates and explains the screen | The explanation removes what you want to observe, and people soften criticism. | A neutral moderator and no explanation. The designer observes silently |

---

# Test plan – rota app – [date] – Mode: qualitative

## 1. Decision and research questions

**Goal as given:** "prove that the new design is intuitive". It is replaced by the decision and questions below.

**Decision (my assumption, please confirm):** whether the rota and shift-swap screens can go to build, or which problems must be fixed first. Decided by: [name].

| | Research question | Tasks |
|---|---|---|
| Q1 | When shift workers want to know when they are working or free, where do they look, and do they read the rota correctly? | T1, T4 |
| Q2 | When they can't work a shift, what do they try first, and where do they stop on the way to an exchange with a colleague? | T2 |
| Q3 | After asking for an exchange, what do they believe has happened, and who do they think is now due to work? | T3 |
| Q4 | When plans change again, can they find how to call the exchange off? | T5 |

## 2. Scope
- **Covered:** viewing the rota, asking for a swap, its status, and cancelling it. Version: [link]. Device: the one staff would really use, probably their phone [confirm].
- **Not covered:** the manager's side. If managers approve swaps or build rotas in the app, they are a separate group and need their own tasks and about 5 participants.
- **Real or faked:** [list what the prototype can't do, so the moderator recognises it].

## 3. Method
Moderated, one person at a time, thinking aloud, in person or by screen share. The aim is to find problems and their causes, so five people are enough for one round. Fix what you find, then test again with new people.

Five people can't give you a success rate or show that the app "is easy". If you need a figure, run a separate measured test later, with roughly 20 people for a coarse estimate or 40 or more for a benchmark, and no thinking aloud.

## 4. Participants
**Five people who work changing shifts.** Recruit six or seven to allow for no-shows.

| Screening question | Take | Exclude |
|---|---|---|
| Do your working days or hours change from week to week? | Yes | Fixed hours |
| How do you find out when you work? | A mix: app, paper, group chat | – |
| When did you last exchange a shift or ask someone to cover? | A mix, most within a few months | – |
| Do you work in product, design or software, or have you seen this design? | No | Yes |

Include different levels of confidence with apps and, where possible, someone who uses larger text or other accessibility settings. Note whether each person has used the current app, because habits from it affect what they expect. Incentive: [amount], paid even if they stop early.

## 5. Tasks

**Test data to load first.** Everyone uses the same made-up account, so answers can be checked. "Today" is Monday.

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| Participant, this week | off | 14–22 | off | 08–16 | off | 08–16 | off |
| Sam, this week | 08–16 | off | 14–22 | off | 08–16 | off | off |
| Participant, next week | 08–16 | 14–22 | off | off | 08–16 | 08–16 | off |

Add several other colleagues, so that finding Sam takes a real choice.

| ID | Read aloud and hand over on a card | Start point | Success means | Stop rule | Question |
|---|---|---|---|---|---|
| T1 | "You've had a couple of days off and you're planning your week. When do you have to be at work again, and when will you finish?" | Opening screen, signed in | Says Tuesday, 14:00 to 22:00 | 3 min | Q1 |
| T2 | "Your sister is arriving on Tuesday evening and you want to be there. You've spoken to Sam, who is happy to work your Tuesday if you do his Wednesday. Sort that out, and tell me when you think you're done." | Opening screen | Request sent for the right two days with Sam, and participant says they are done | 6 min | Q2 |
| T3 | "Your sister messages: 'So are you definitely free on Tuesday?' What do you tell her, and why?" | Where T2 ended. If T2 failed, open the "request sent" state | Describes the real status correctly, including anyone who still has to agree | 3 min | Q3 |
| T4 | "A friend wants to spend a whole day with you next week. Which days could you offer?" | Opening screen | Names Wednesday, Thursday and Sunday, and no others | 4 min | Q1 |
| T5 | "Your sister's trip is off. You'd rather keep your week as it was." | Opening screen, request still waiting | Request withdrawn, and participant can say which days they now work | 4 min | Q4 |

- Before the pilot, compare each card with the labels on the screens. If someone could succeed by matching a word, reword the card.
- If time runs short, drop T5 first. Leave it out if cancelling is not in the prototype.
- A task finished with help counts as an assist, not a success.

## 6. What to record
For each person and task: first place they looked or tapped, wrong turns, where they hesitated or stopped, what they expected, exact quotes, assists, and the result (done / done with help / not done).

## 7. What counts as a blocking problem
There is no pass mark. Agree this before the first session. A problem blocks the decision if someone:
- misreads the rota and would miss a shift or turn up on the wrong day;
- believes an exchange is settled when it isn't, or the reverse;
- sends a request for the wrong day or person without noticing; or
- can't finish T1 or T2 without help.

One occurrence is enough to discuss it, because the cost at work is a missed or uncovered shift.

## 8. Session (45 minutes)

| Min | Part | What the moderator says or does |
|---|---|---|
| 0–5 | Welcome and consent | "We're testing the design, not you. Nothing you do is wrong. I didn't design this, so you can be frank. You can stop at any time. Is it all right if I record?" |
| 5–10 | Warm-up | "How do you find out when you're working?" "Tell me about the last time you couldn't make a shift." |
| 10–12 | Thinking aloud | "As you go, say what you're looking at, what you're trying to do and what you expect to happen. I can't help during the tasks, but everything you run into is useful." Practise on an unrelated app or website. |
| 12–32 | Tasks T1–T5 | One card at a time. **Do not introduce or explain the screen.** |
| 32–40 | After the tasks | "What stood out?" "Was anything different from what you expected?" "How does this compare with what you do now?" "What would you change?" |
| 40–45 | Close | Observers' questions, thanks, incentive, what happens to the recording |

**Staying neutral**

| When they… | Say |
|---|---|
| go quiet | "What are you thinking?" |
| ask "Should I press this?" | "What would you do if I weren't here?" |
| ask what something does | "What do you expect it to do?" |
| reach an unbuilt part | "That part isn't built. What were you expecting there?" |
| reach the stop rule | "Let's leave that one there." Then note it |

Avoid "good" or "right", and don't nod at correct steps.

## 9. Pilot
Run one full session one or two days before, with someone outside the team. Leave it out of the results.
- [ ] Every card is understood at first reading
- [ ] No card can be solved by matching a word to a label
- [ ] The prototype supports each task and the likely wrong turns
- [ ] The notes are enough to judge each success rule
- [ ] The session fits in 45 minutes
- [ ] Recording works and the test data resets between people

## 10. Consent and data
- Use the made-up account only. No real rotas, colleagues' names or messages on screen or in recordings.
- If participants work for you or a customer, taking part must be voluntary. Their managers do not observe or see individual results.
- Record only the screen and voice. Store recordings in [place], open to [names], deleted on [date]. Use P1–P5 in notes.

## 11. Roles and schedule
- **Moderator:** someone who did not design the screens. **Note-taker:** [name]. **Observers:** the designer and at most two others, silent and out of sight.
- **Schedule:** pilot on day 1, fixes on day 2, five sessions over days 3 and 4, analysis on day 5.

## 12. Analysis
1. Note missing sessions, technical faults and assists first.
2. Merge observations with the same cause into one problem.
3. Rate each Critical, Major or Minor by how many met it, how much it hurt, and whether people recovered.
4. Report counts such as "3 of 5", never percentages, with a quote and a proposed fix. Include what worked well.
5. Answer Q1–Q4, then make the decision in section 1.

---

## Please confirm
1. **What decision follows this test, and who makes it?** I assumed "ready to build or not".
2. **What happens after a swap request?** Does Sam accept, does a manager approve, or both? This sets the correct answer for T3.
3. **Is a swap always a two-way exchange?** If one person can simply cover another, T2 needs different wording.
4. **Can the prototype do T3 and T5?** I haven't seen the screens, so the tasks are based only on your draft.
5. **Who can moderate?** If it has to be the designer, they should read the script word for word, not say it is their design (and drop "I didn't design this"), and have someone else take notes and flag any hints.

If you only have time for three changes: recruit real shift workers, use the new T2 card, and don't explain the screen.

*Basis: a general usability-test method plus additions for business software, which I assumed fits a rota app. Someone who knows your workplace should check the shift patterns, the swap rules, and any staff-consultation or data-protection duties.*
