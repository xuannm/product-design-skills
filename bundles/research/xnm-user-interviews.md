# xnm-user-interviews

> Plan, guide and analyse one-to-one user interviews, and visits where people are watched and asked while they work (contextual inquiry). Use when the team needs to understand people's experiences, needs and reasons, or how work is really done. Also to check an interview guide for bias or leading questions. Not for testing whether a design works (use xnm-usability-test-plan), for counting how many people do something (use xnm-survey-design), or for interviewing stakeholders about the business.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# User Interviews

Use when the question is "why" or "what is it like": how people do something today, what they need, what gets in their way. Interviews collect what people say and remember, so they are weak evidence for what people actually do and for how many people do it.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), find each pack, `xnm-<industry>-pack` or a file the user attached, and apply its `references/xnm-user-interviews.md`, or else its `references/domain-brief.md`, on top: the stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should check. Ask once if the industry is unclear and would change the result.

## The answer
- The result first, then what to do first, in the user's language and the form asked for. The template is for a full report; otherwise leave out what is empty or only shows the work.
- Nothing wrong: say so plainly. An optional check does not hold up a yes.
- Always in: the evidence, risks to safety, privacy or money, contradictions, and what could not be judged.

## Inputs
- The decision the research must inform, and what is already known.
- Who the users are; how participants can be reached; time and budget.
- Any existing data (support tickets, analytics, earlier studies).

## Process
1. **Research questions.** Three to five that the study must answer, for the team and not for participants. If the request came as a finished method or question, ask what will be decided with it. Read what exists first, and hear those who will use the result: what they believe, and what would surprise them.
2. **Check the method.** How it is really done, on site: `references/contextual-inquiry.md`. Over days or weeks: `xnm-diary-study`. Why people changed to a product or left it: `switch-interview.md` in the references of `xnm-persona-jtbd`. Numbers: `xnm-survey-design`. A design: `xnm-usability-test-plan`.
3. **Participants.** Who qualifies and who does not, and a screener. No number is right in general. Start with about five or six people, analyse as you go, and go on while new sessions still change the themes; plan a range, not a figure. More for a broad question, very different people or an interviewer new to it; fewer for a narrow question and people who are alike. A fixed number for each group is often more than needed. Say this reasoning in the plan. Choose for variety (`choosing-people.md` in the references of `xnm-discovery-plan`), and name who cannot be reached this way.
4. **Guide.** A warm-up, then three to six topics, each with an opening question and probes, then a wrap-up. Put them in the order in which things happen to the person. Ask for one recent case, and for one that went well and one that went badly: extremes are remembered best, so also ask for the last ordinary one.
5. **Cover.** Set research questions against interview questions. A research question without one is a gap; an interview question without one is left out.
6. **Pilot** once: wording, order, time. The research questions stay fixed for the whole study.
7. **Sessions.** One interviewer, one note-taker where possible. Record only with consent. Go where it happens if you can, and ask to be shown.
8. **Hand-off.** Notes or transcripts go to `xnm-qualitative-analysis`, each with code, date, group and the order of the session; without the order nobody can tell later whether the themes had settled.

## Rules for questions
| Code | Rule | Weak | Strong |
|---|---|---|---|
| INT-01 | Open, not closed | "Do you use the reminders?" | "Tell me about the last reminder you got. What did you do then?" |
| INT-02 | Not leading: no answer in the question, no praise | "How helpful was the new calendar?" | "What was it like using the calendar?" |
| INT-03 | One thing at a time | "How do you plan the week and share it with your team?" | Two questions, the second only if they mentioned sharing |
| INT-04 | Past and concrete, not "would you" or "do you usually" | "Would you use a weekly summary?" | "Last week, how did you find out what was coming up?" |
| INT-05 | Plain words, none of the team's | "How do you manage your notification preferences?" | "You said the phone kept buzzing. What did you do about it?" |
| INT-06 | The problem, not the solution | "What feature should we add?" | "What was the hardest part of that? What did you try?" |
| INT-07 | Sensitive topics late, with a way to skip | Income as the second question | Near the end: "You can skip this one." |
| INT-08 | Open topics before the concept, the brand or the suspected problem is named | "We think planning is a pain. How is it for you?" | "Walk me through last Monday." |
| INT-09 | Where people want to look good, make every answer normal and ask for the last case | "Do you check the plan every day?" | "Some people never get to it. When did you last open it?" |

A good guide is mostly follow-ups: "What happened next?", "Can you show me?", "What did you do instead?". `references/guide-and-probing.md` has a sample guide, probes, a screener with a trap question, awkward moments and a note-taking template.

When reviewing a guide, list the questions that break a rule, with the words that show it, what it does to the answers and a rewrite. A question that works stays word for word and is not listed; if all work, say that the guide can be used. The check of a whole plan is in `xnm-discovery-plan`.

## What this skill never does
It does not invent participants, answers or quotes, and it does not "simulate" interviews as a substitute for real ones. A guide can be rehearsed with the assistant playing a participant only when that is clearly labelled as rehearsal.

## Output
```
# Interview study – <topic> – <date>
## Decision to inform and research questions
## Method check (why interviews, and what they will not tell us)
## Participants: criteria, screener, number and stopping rule
## Interview guide (warm-up, topics with probes, wrap-up) · which research question each topic serves
## Consent, recording and data handling
## Session logistics and note-taking template
## Next step: analysis
```

---

## File: `references/contextual-inquiry.md`

# Contextual inquiry: watching the work and asking while it happens

Read with `xnm-user-interviews` when the question is how something is really done: with which tools, workarounds, interruptions and other people. People leave out of an interview what they do without thinking; here it can be seen.

## Does it fit?
| Situation | Do |
|---|---|
| Complex or expert work, many tools, handovers, a place that shapes it | Contextual inquiry |
| The person must not be interrupted (danger, a customer in front of them, high concentration) | Watch in silence, note the time of each question, ask afterwards |
| It happens rarely, at night, or over weeks | `xnm-diary-study`, or a walk through the last case with its real papers and files |
| One page or one form has to be improved | `xnm-usability-test-plan` |
| How many do it this way | Not this method. It shows what exists, not how common it is |

## Four principles
| Principle | Means | Goes wrong when |
|---|---|---|
| **Context** | Be there while the real work is done, with the person's own things | A meeting room, a demonstration, "normally I would…" |
| **Partnership** | They are the expert and work; you are the apprentice who watches and asks | Question after question: it has become an interview. Or you explain the product: you have become the expert |
| **Interpretation** | Say what you think it means, there and then, and let them correct it | The meaning is made up later at the desk |
| **Focus** | Know what you came to learn, so that you see it, and notice what does not fit it | Everything is noted and nothing understood, or only what was expected is seen |

## Before
1. Two to four things to find out, and what the team already believes about each. The beliefs are what the visit should be able to break.
2. Which piece of work, and when it really takes place. Come then. A task done specially for you is a demonstration, and is noted as one.
3. People who do the work themselves, not those who manage it; different places, experience and pressure. Start with a few, look at the notes after each visit, go on while visits still change the picture.
4. Permission from the person **and** from whoever is responsible for the place. Settle what may be photographed or recorded, what must not be seen (names, accounts, contracts), and what happens with bystanders who agreed to nothing. A manager's yes is not the person's yes.
5. Two people at most: one asks, one notes. Safety rules of the place, and somebody who knows where you are.
6. A first visit as a pilot.

## The visit, often one to two hours
| Part | What to do | Words |
|---|---|---|
| **1. Start**, about 10 minutes | Who you are, what it is for, that the work is looked at and not the person, consent, what is not recorded. A short overview of their work | "What would you be doing now if I were not here?" |
| **2. Change over**, 1 minute | Say that the interview ends and the work begins | "Please carry on as usual. I will watch and sometimes ask. If it is a bad moment, say wait." |
| **3. Watch and ask**, most of the time | Watch, wait for a pause, ask about what just happened, offer your reading, go back to watching | "You wrote that on paper first. What is the paper for?" |
| **4. Close**, about 10 minutes | Tell them in a few sentences how you understood the work. Let them correct it. Ask what was unusual today | "Did I get that right? What did I not see today?" |

**Ask when** they use something that is not part of the system, repeat a step, go back, wait, sigh, ask a colleague, skip something, or do other than what they told you at the start.

**A reading that can be refused:** "It looks as if you check it twice because the first figure is often old. Or is it something else?" A quick "yes, sort of" is not a yes; wait. Use it sparingly: each one also puts an idea into their head.

| When | Then |
|---|---|
| They stop working and talk in general | "Could you show me with the one you have open?" |
| They ask how it should be done | "I would like to see your way first. I will come back to it at the end." |
| It turns into a list of complaints | "When did that last happen? Is it still there to see?" |
| The boss stands beside them | Ask for part of the time alone. If it cannot be had, note it with the findings |
| They do it neatly, by the book | Stay longer, ask for the last one that went wrong, look at what lies around |
| You see something dangerous or private | Stop. Follow the rule agreed before the visit, not the study |

## Notes
Keep apart what was seen, what was said, and what you think. Write the time, so that order and waiting can be read later.

| Time | Seen | Said (word for word) | Things used | Interruption or handover | My reading, and was it confirmed? |
|---|---|---|---|---|---|
| 10:14 | Copies four numbers from the screen to a sticky note, turns to the second screen, types them in | "It logs me out if I switch." | Sticky note, two systems | Phone rang between number 2 and 3 | The note is a memory against the logout. Confirmed |

Take along, with permission: a sketch of the place, photographs of notes, lists and labels people made themselves, empty forms. A home-made aid marks a gap in the product.

## Afterwards
1. On the same day, both who were there go through the notes and mark what is seen, said and guessed.
2. Hand over to `xnm-qualitative-analysis`, each visit with code, place, date and order. From several visits: the steps as they really are, the workarounds and what each makes up for, the breaks, who depends on whom. `xnm-journey-map-service-blueprint` or `xnm-business-process-model` can hold the result.
3. Compare the way it was described, the way it is laid down and the way it was done. The differences are often the finding. They are never reported so that one person can be recognised.

**What it cannot show:** how common something is, what happens when nobody watches (people work more carefully beside a visitor), and rare cases that did not come up. Say so in the report.

**Sources:** the four principles come from Hugh Beyer and Karen Holtzblatt, "Contextual Design". Parts of the session, and when not to interrupt: Kim Flaherty, "Contextual Inquiry: Inspire Design by Observing and Interviewing Users in Their Context", Nielsen Norman Group (2020). Letting participants ask you to wait, and correct your notes: GOV.UK guidance "Contextual inquiry". The table of awkward moments and the note form are our own.

---

## File: `references/guide-and-probing.md`

# Interview guide, probing and the session

Read with `xnm-user-interviews`. The sample is for an invented app that helps small teams plan their week.

## A sample guide (45 minutes)

**Research questions (for the team, never read aloud)**
1. How do team leads decide what the team works on each week?
2. Where does the plan break during the week, and what do they do then?
3. What do they use today, and what makes them keep or drop a tool?

**Introduction (3 min).** Who I am; I did not design anything we discuss, so nothing you say will offend me; there are no right answers; you can skip a question or stop at any time; may I record, for my notes only?

**Warm-up (5 min).** "Tell me about your team and your role in it." · "What does a normal Monday look like?"

**Topic 1: the last planning session (10 min).** Opening: "Think of the last time you planned the team's week. Walk me through it from the start." Probes: where were you · who else was involved · what did you have open · what took longest · what did you leave out and why.

**Topic 2: when the plan changed (10 min).** Opening: "Tell me about a time last month when the week did not go to plan." Probes: how did you find out · what did you do first · who did you tell and how · what happened to the original plan.

**Topic 3: tools (10 min).** Opening: "Show me what you use to keep track, if you are willing." Probes: how did you come to use this · what did you use before · what made you switch · anything you do outside the tool.

**Wrap-up (5 min).** "If you could change one thing about how planning works for you, what would it be?" (opinion: note it as such) · "What should I have asked that I did not?" · thanks, incentive, what happens to the recording.

## Probes

| To get | Say |
|---|---|
| The next step | "What happened then?" |
| The reason | "What made you do it that way?" (softer than a bare "why", which can sound like a challenge) |
| A concrete case | "Can you give me an example from last week?" |
| Evidence | "Could you show me?" |
| The meaning of a word | "You said it was 'a mess'. What did that look like?" |
| What is missing | "What did you do instead?" |
| More | Silence. Count to five |

## A screener with a trap

| Question | Purpose |
|---|---|
| "Which of these describes your work? (leads a team of 3 to 15 / works alone / leads more than 15 / none)" | Selects the group without revealing which answer qualifies |
| "When did you last plan work for other people? (this week / this month / longer ago / never)" | Recent, real behaviour |
| "Which of these tools have you used in the last month?" with one invented name in the list | Anyone who ticks the invented tool is answering to qualify: exclude |
| "Do you or anyone in your household work in software design or market research?" | Excludes insiders |

Never ask "Do you plan your team's week?": it tells people the answer that gets the incentive.

## Awkward moments

| Moment | Do | Do not |
|---|---|---|
| Short answers | Ask for a story: "Take me through the last time." Wait | Rattle off closed questions |
| A long tangent | "That's useful. I want to make sure we get to… can I bring you back to…?" | Interrupt mid-sentence, or let it run for ten minutes |
| "What do you think I should do?" / "Is that what others say?" | "I'm interested in how it is for you." | Share your view or others' answers |
| They describe a feature they want | "What would that let you do that you can't now?" | Write down the feature as a finding |
| They generalise ("I always…") | "When was the last time? What happened?" | Accept the habit as fact |
| Distress or a sensitive disclosure | Pause, acknowledge, offer to skip or stop | Push on for the data |
| You notice you asked a leading question | Ask again neutrally and mark the first answer as led | Keep the answer |

## Note-taking template

| Time | Topic | What they did or said (verbatim in quotes) | Observation or interpretation (kept apart) | Follow-up |
|---|---|---|---|---|

Rules: quotes are exact or not in quotation marks; interpretation goes in its own column; write a ten-line debrief within the hour (three things that surprised you, what to change in the guide, any quote to keep), and say what changed between sessions.

## Common mistakes

- Asking participants the research questions directly.
- Filling silence.
- Treating what people say they would do as what they will do.
- Stopping at the first answer: the useful part is usually two probes deeper.
- Counting: "4 of 6 said" describes this sample; it is not a share of the market.
- Changing the research questions midway. Changing the wording of the guide after a pilot or between sessions is fine, and is recorded.

**Sources:** Steve Portigal, *Interviewing Users* (2nd edition); Nielsen Norman Group, "Writing an Effective Guide for a UX Interview" (2021), "How Many Participants for a UX Interview?" (2021) and "The Critical Incident Technique in UX" (2020).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
