# xnm-user-interviews

> Plan, guide and analyse one-to-one user interviews. Use when the team needs to understand people's experiences, needs and reasons. Also to check an interview guide for bias or leading questions. Not for testing whether a design works (use xnm-usability-test-plan), for counting how many people do something (use xnm-survey-design), or for interviewing stakeholders about the business.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# User Interviews

Use when the question is "why" or "what is it like": how people do something today, what they need, what gets in their way. Interviews collect what people say and remember, so they are weak evidence for what people actually do and for how many people do it.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-user-interviews.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The decision the research must inform, and what is already known.
- Who the users are; how participants can be reached; time and budget.
- Any existing data (support tickets, analytics, earlier studies).

## Process
1. **Research questions.** Write 3 to 5 questions the study must answer. They are for the team, not for participants.
2. **Check the method.** If the question is about behaviour in context, propose observation or `xnm-diary-study`; if it is about numbers, `xnm-survey-design`; if it is about a design, `xnm-usability-test-plan`.
3. **Participants.** Define who qualifies and who does not, and write a screener. Plan for themes to stabilise rather than for a fixed number: a common start is about 5 to 8 per distinct user group, fewer when people are alike and the question is narrow; analyse after each few sessions, and stop when new sessions stop changing the themes. State this reasoning in the plan. Choose people for variety (ways to do it: `choosing-people.md` in the references of `xnm-discovery-plan`) and name who cannot be reached this way: people who left, who do not use the channel you recruit through, who need another way to take part.
4. **Guide.** Semi-structured: a warm-up, then 5 to 8 open topics, each with an opening question and follow-up probes, then a wrap-up. Ask about specific recent events ("Tell me about the last time…"), not about habits in general or about the future.
5. **Pilot** the guide once and adjust wording. Keep the research questions fixed for the whole study.
6. **Sessions.** One interviewer, one note-taker where possible. Record only with consent.
7. **Hand-off.** Notes or transcripts go to `xnm-qualitative-analysis`, each with its code, date, group and the order of the session; without the order nobody can tell later whether the themes had settled.

## Rules for questions
| Code | Rule |
|---|---|
| INT-01 | Open, not closed: "How did you…" rather than "Did you…" |
| INT-02 | Not leading: no answer suggested in the question, no praise of the product |
| INT-03 | One thing per question |
| INT-04 | About the past and the concrete, not "would you" and "do you usually" |
| INT-05 | Plain words, none of the team's jargon |
| INT-06 | No request for a design solution; ask about the problem |
| INT-07 | Sensitive topics come late, with a way to skip |

| INT-08 | Open topics before the concept, the brand or the suspected problem is named |
| INT-09 | Where people want to look good, ask for the last case and make every answer normal ("some people never get to it") |

When reviewing an existing guide, list the questions that break a rule, with the words that show it, what it does to the answers and a rewrite. A question that works stays word for word and is not listed; if all work, say that the guide can be used. The check of a whole plan is in `xnm-discovery-plan`.

## Weak and strong questions
| Rule | Weak | Strong |
|---|---|---|
| INT-01 open | "Do you use the reminders?" | "Tell me about the last reminder you got. What did you do then?" |
| INT-02 not leading | "How helpful was the new calendar?" | "What was it like using the calendar?" |
| INT-03 one thing | "How do you plan the week and share it with your team?" | Two questions, the second only if they mentioned sharing |
| INT-04 past and concrete | "Would you use a weekly summary?" | "Last week, how did you find out what was coming up?" |
| INT-05 plain words | "How do you manage your notification preferences?" | "You said the phone kept buzzing. What did you do about it?" |
| INT-06 the problem, not the solution | "What feature should we add?" | "What was the hardest part of that? What did you try?" |

A good guide is mostly follow-ups. Plan the opening question for each topic and the probes that dig into what the person just said: "What happened next?", "Why was that?", "Can you show me?", "What did you do instead?". `references/guide-and-probing.md` has a sample guide, the probes, a screener with a trap question, what to do in awkward moments, and a note-taking template.

## What this skill never does
It does not invent participants, answers or quotes, and it does not "simulate" interviews as a substitute for real ones. A guide can be rehearsed with the assistant playing a participant only when that is clearly labelled as rehearsal.

## Output
```
# Interview study – <topic> – <date>
## Decision to inform and research questions
## Method check (why interviews, and what they will not tell us)
## Participants: criteria, screener, number and stopping rule
## Interview guide (warm-up, topics with probes, wrap-up)
## Consent, recording and data handling
## Session logistics and note-taking template
## Next step: analysis
```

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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
