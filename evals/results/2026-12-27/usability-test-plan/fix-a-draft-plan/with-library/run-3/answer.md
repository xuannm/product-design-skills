The draft would probably "succeed" whatever the design is like: it tests people who know the product, tells them what to click, and then asks if it was easy. I've rewritten it as a small qualitative test that finds what goes wrong. The rewritten plan is ready to use once you fill in the **[brackets]**.

## What I changed and why

| In the draft | Problem | Now |
|---|---|---|
| "Prove that the new design is intuitive" | Sets out to confirm, so problems get explained away. Five people can't prove it either | Find what stops staff from checking and swapping shifts, before a named decision |
| 5 colleagues from the product team | They know the product, its vocabulary and probably the design | 5 people who work to a rota, plus a separate pilot person |
| "Click the blue 'Swap shift' button…" | Gives away the button, its colour and its label, so it only tests following instructions | A situation with a goal, using none of the words on the screen |
| "Do you like the new calendar?" | An opinion question, not a task | Removed. Neutral questions at the end instead |
| "Find out when you work next" | Good goal, but no start point or definition of done | Kept, reworded and moved first as the easy opener |
| Success = they say it was easy | People are polite, and often say "easy" after failing | Success = what they did, judged by a written rule |
| Designer explains the screen first | Removes the first-use difficulty you want to see | No explanation of the screen |
| Designer moderates | Hard not to defend or hint | Someone else moderates; the designer observes silently |
| 15 minutes | Too short for consent, warm-up, tasks and follow-up | 45 minutes |

---

# Test plan: rota app, [date]

**Mode: qualitative (find and fix)**

## 1. Goal and decision
Find where and why shift workers struggle to see when they work and to get a shift covered.

**Decision it supports:** [for example, what must be fixed before development starts on (date)].

## 2. Scope
- **Version:** [prototype or build name], on [participants' usual device, probably a phone]
- **Screens:** calendar, shift details, swap
- **Faked in the prototype:** [for example, notifications, Sam's reply]

## 3. Method
One-to-one, moderated, thinking aloud, 45 minutes, [in person or remote]. Test, fix the worst problems, then test again with new people.

## 4. Participants
**Five people who work shifts set by someone else.** Managers who build the rota do a different job. If their screens are in scope, run a separate group of about five.

| Screening question | Take | Exclude |
|---|---|---|
| In the last month, did your working days or hours change from week to week? | Yes | No |
| How do you find out when you're working? | A mix: app, paper, group chat | – |
| When did you last change a shift with someone? | At least 3 who have done so in the last 3 months | – |
| Have you seen or worked on this new design? | No | Yes, and anyone on the product team |

Include a mix of new and long-standing staff, and people who are less confident with apps. Pay [incentive], or run sessions in paid time.

## 5. Tasks
**Test data (invented):** in the prototype, today is Sunday. The participant works Monday 14:00–22:00 and Tuesday 07:00–15:00. Sam is a colleague who is free on Tuesday.

Tell participants: "For today, imagine it's Sunday and this is your own rota." Read each task aloud and hand it over in writing.

| # | Read to the participant | Start | Success means | Stop after |
|---|---|---|---|---|
| 1 | "A friend wants to meet up tomorrow. Find out whether you're free, and from what time. Tell me when you think you're done." | App's first screen | Says they work 14:00–22:00 on Monday, having read it from the app | 4 min |
| 2 | "Something has come up and you can't work on Tuesday. Sam has told you he's happy to do it for you. Sort that out, and tell me when you think you're done." | App's first screen | The request is sent for the right day and to Sam, without help | 6 min |
| 3 | "It's later that day. Are you still expected in on Tuesday? How do you know?" | Request sent, no reply yet | Correctly says where things stand, and points to what told them | 4 min |

Task 3 is my addition. Someone who wrongly believes a shift is covered may not turn up, which is worse than a slow swap. Drop it if the prototype can't show a pending request.

**If someone doesn't finish task 2,** put the prototype into the "request sent" state yourself before task 3.

## 6. What to record
For each task: finished alone, finished with help, or not finished; the path taken and wrong turns; where they hesitated; exact quotes; what they expected instead. **A task finished with help is not a success.**

## 7. What counts as a blocking problem
There is no pass mark, because five people can't support one. Agree these before the first session. A problem is blocking if it makes even one participant:
- leave with the wrong day or time for a shift
- send a request for the wrong shift or to the wrong person
- believe a shift is covered when it isn't
- be unable to continue without help

## 8. Session script

| Min | Part | Say or do |
|---|---|---|
| 0–5 | Welcome | "We're testing the design, not you. Nothing you do is wrong, and you can stop at any time. Is it OK if we record the screen and your voice?" |
| 5–10 | Warm-up | "How do you find out when you're working? Tell me about the last time you needed to change a shift." |
| 10–13 | Practice | "As you go, say what you're looking at, what you're trying to do and what you expect to happen. I can't help during the tasks." Practise on an unrelated app. |
| 13–33 | Tasks 1–3 | Stay quiet. Follow up briefly after each task. |
| 33–40 | Wrap-up | "What stood out?" "Was anything different from what you expected?" "How does this compare with what you do now?" |
| 40–45 | Buffer | Thank them, give the incentive, explain what happens to the recording. |

**When the moderator is tempted to help**

| Participant | Moderator |
|---|---|
| Goes quiet | "What are you thinking?" |
| "Should I tap this?" | "What would you do if I weren't here?" |
| "What does this do?" | "What do you expect it to do?" |
| "That's odd." | "Odd?" Then wait. |
| Reaches something not built | "That part isn't built. What were you expecting there?" |
| Reaches the time limit | "Let's leave that one there." Record it as not finished. |

## 9. Pilot
Run one full session 1–2 days before, with someone outside the team who hasn't seen the design. Leave it out of the results. Check that:
- [ ] tasks are understood on first reading
- [ ] no task uses a word that appears on the button or menu it needs
- [ ] likely wrong turns lead somewhere and back
- [ ] the prototype resets to each start point
- [ ] recording works and the session fits 45 minutes

## 10. Consent and privacy
- Taking part is voluntary. Managers are not told who took part or how anyone did.
- Use invented names and shifts, never a real rota.
- Store recordings in [place], limit access to [names], and delete them by [date].

## 11. Roles and schedule
Moderator: [not the designer]. Note-taker: [name]. Observers, including the designer: silent, with questions passed on for the end.

Pilot [date] · Sessions [date], up to 5 in a day with 15-minute gaps · Team review [the next day]

## 12. Reporting
List problems by severity: where, what happened, how many people met it ("3 of 5"), a quote and a suggested fix. Also list what worked. Don't report percentages or claim the design is "proven intuitive". A fair conclusion is "we saw no blocking problems with these five people on these tasks".

---

## Please confirm
1. **Who uses the app?** I assumed staff checking their own shifts on a phone.
2. **What does a swap do?** I assumed Sam simply takes the Tuesday shift. If he gives one back, or a manager must approve, the wording and success rules for tasks 2 and 3 need to change.
3. **What decision depends on this test, and when?** If you need a figure such as "90% can swap a shift", that is a different study: about 20 people for a rough estimate and 40 or more for a benchmark, with no thinking aloud.

**If you can't recruit shift workers in time,** use colleagues from outside the product team who work shifts. Product-team colleagues can help you rehearse the script, but not serve as the pilot or as participants.

*Basis: a general usability-testing method plus additions for business software. I haven't seen the prototype, so check the task wording against its real labels. Ask HR or your privacy lead to check the consent and recording arrangements for employees.*
