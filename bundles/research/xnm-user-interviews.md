# xnm-user-interviews

> Plan and guide one-to-one user interviews, and visits where people are watched and asked while they work (contextual inquiry). Use to understand experiences, needs and reasons or how work is really done; to check a guide for bias or leading questions, see what a session still lacks, or practise with an invented participant. Not for themes in the notes (xnm-qualitative-analysis), whether a design works (xnm-usability-test-plan), counting people (xnm-survey-design), or interviewing stakeholders about the business (xnm-requirements-analysis).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# User Interviews

Use when the question is "why" or "what is it like": how people do something today, what they need, what gets in their way. Interviews collect what people say and remember, so they are weak evidence for what people actually do and for how many people do it.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-user-interviews.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and nothing nobody asked for. The template is for a report asked for or shared, without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `study`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The decision the research must inform, and what is already known.
- Who the users are; how participants can be reached; time and budget.
- Any existing data (support tickets, analytics, earlier studies).

## Process
1. **Research questions.** Three to five that the study must answer, for the team and not for participants. If the request came as a finished method or question, ask what will be decided with it. Read what exists first, and hear those who will use the result: what they believe, and what would surprise them.
2. **Check the method.** How it is really done, on site: `references/contextual-inquiry.md`. How practised people judge and decide: `references/expert-decisions.md`. Over days or weeks: `xnm-diary-study`. Why people changed to a product or left it: `switch-interview.md` in the references of `xnm-persona-jtbd`. Numbers: `xnm-survey-design`. A design: `xnm-usability-test-plan`.
3. **Participants.** Who qualifies and who does not, and a screener. Choose for variety, and name who cannot be reached this way. Ask everybody what they need to take part; disabled or older people, or people who read with difficulty: `including-people.md` in the references of `xnm-discovery-plan`. Plan a range with its reason, not a figure: start with about five or six, analyse as you go, and go on while new sessions still change the themes. What raises or lowers the number: `choosing-people.md` in the references of `xnm-discovery-plan`.
4. **Guide.** A warm-up, then three to six topics, each with an opening question and probes, then a wrap-up. Put them in the order in which things happen to the person. Ask for one recent case, and for one that went well and one that went badly: extremes are remembered best, so also ask for the last ordinary one.
5. **Cover.** Set research questions against interview questions. A research question without one is a gap; an interview question without one is left out.
6. **Practise and pilot.** Alone with the assistant as an invented, difficult participant: `references/practice.md`. Then a pilot with a real person: wording, order, time. The research questions are never changed silently; a new one is added openly, with the session from which it was asked.
7. **Sessions.** One interviewer, one note-taker where possible. Record only with consent. Go where it happens if you can, and ask to be shown. After each one: what is covered, what is thin, what to ask next; with the participant's consent also short hints for the note-taker during the session: `references/during-the-study.md`.
8. **Hand-off.** Recordings and raw transcripts are prepared first (`transcripts.md` in the references of `xnm-qualitative-analysis`). Notes or transcripts go to `xnm-qualitative-analysis`, each with code, date, group and the order of the session; without the order nobody can tell later whether the themes had settled.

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
It does not invent participants, answers or quotes, and it does not "simulate" interviews as a substitute for real ones. A rehearsal with the assistant as participant is labelled as such from the first line to the last, and nothing from it becomes data.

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

**Sources:** each reference names its own; the number of participants and critical incidents in `references/guide-and-probing.md`.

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

## File: `references/during-the-study.md`

# While the study runs: after each session, and help during one

Read with `xnm-user-interviews` when sessions have begun: "what should I ask the next one?", "have we enough?", or notes from a session that is going on now.

## A. After each session, about 15 minutes
1. **Notes in order the same day.** Participant, session, question ID; said, seen and reading kept apart. Facts first, then what surprised.
2. **Coverage.** For each research question: 0 not asked, 1 mentioned, 2 told with a real case. An opinion is a 1, however long it is. With a study kit: `study_kit.py status study-book.xlsx` (scripts of `xnm-discovery-plan`).
3. **Answer in this form**, short enough to read before the next session:

   | Question | Told with a case | What we know now | Still open | Next time |
   |---|---|---|---|---|
   | Q1 How is the week planned? | 4 of 5 participants | Done on Sunday, alone | Nobody from group B yet | Leave to 5 minutes |
   | Q2 Where does it break? | 1 of 5 participants | One case of illness | What they do in the first hour | First topic, ask for the last case |

   Then: what contradicts what the team believed, which answer was led and does not count, and **one to three** changes for the next session with the exact wording.
4. **What may change:** order, wording, probes, time for each topic, whom to invite next. **What may not:** the research questions, silently. A new question that matters is added openly, with the note from which session on it was asked; "not asked" is then no "no". In a measured usability test nothing changes at all.
5. **Look for the opposite.** After three or four sessions that agree, invite somebody for whom it should be otherwise, and ask for a case in which it was otherwise. Do not carry what earlier participants said into the question.

**Is it enough?** Judge each question, not the study:

| Looks like | Then |
|---|---|
| Last two or three sessions brought nothing new on it, the groups that matter are all in it, and cases against it were looked for | Enough for this question. Say with whom |
| Nothing new, but all participants alike | Not enough: other people, not more of the same |
| Still something new each time | Go on, or narrow the question |
| Everybody mentions it, nobody tells a case | The question does not work. Change the wording |
| The answer would no longer change the decision | Stop, whatever the number |

A way to show it in a report: count the new themes in the last two or three sessions against those of the first four; about 5% or less new is often taken as little. In three interview data sets that was reached after about 6 to 12 interviews, more where people differed. It is a sign, not a proof, and it needs codes kept from the start (`coding.md` in the references of `xnm-qualitative-analysis`).

## B. Help while a session is going on
**Who:** the note-taker, or the interviewer in a planned break. Never the interviewer in the middle of a talk: somebody who reads a screen does not listen, and the participant sees it. Alone with the participant: no live help; ask "Let me look at my notes for a minute" near the end, and use it then.

**Before the session:**
- The participant has agreed that notes go to an AI service, which is a choice of its own in the consent form. No agreement, or not known: no live help. The note-taker works with the coverage sheet on paper.
- Codes only. No name, employer or address is typed in.
- Give the assistant the guide with its question IDs, the time available, and the topics that are off limits. Agree with the interviewer how a hint reaches them: a card, or a private message they look at when **they** want to.

**What to paste:** the last notes in short form, and the minute: "min 22, I3: does it on Sunday, wife helps, 'I hate the printing'".

**The answer: at most four lines, nothing else.** No introduction, no analysis, no praise.
```
OPEN: Q2 no case yet · Q3 not asked · 23 min left
ASK: "You said you hate the printing. What happened the last time?"
AGAIN: "Was that annoying?" led the answer. Later: "What was that like?"
TIME: go to I5 by minute 30
```
- **One** question, at most two. It is open, short, neutral, about what this participant said, in their words. It follows the rules INT-01 to INT-09.
- First what the participant brought up and nobody followed, then the most important research question without a case, then the rest.
- A line with nothing to say is left out. Everything on course: "OPEN: nothing urgent. Let them talk."
- No reading of mood, honesty or personality. No finding: one session, half heard.
- **Signs of distress, or somebody wants to stop:** the answer is "Pause. Ask whether they want to go on", and no further question.
- Something is not clear in the notes: say so, do not fill it in.

Afterwards the hints are not part of the data. Questions asked because of a hint are marked in the notes, since they were not asked of the others.

An assistant in a chat does not hear the talk; it knows what is pasted. A tool that listens and transcribes by itself is another matter: it needs the consent of everybody present and the approval of the organisation, and it mishears.

**Sources:** new themes against the first sessions: Greg Guest, Emily Namey and Mario Chen, "A simple method to assess and report thematic saturation in qualitative research", PLoS ONE (2020). They tested it with individual interviews and themes found in the data, on three data sets. The table for "enough", the form of the live answer and its limits are our own judgement.

---

## File: `references/expert-decisions.md`

# How practised people decide: questions that bring it out

Read with `xnm-user-interviews` when the work rests on judgement: a dispatcher, a nurse, an auditor, a support lead. Practised people leave out what has become natural to them. "How do you decide?" brings the rule from the handbook; a real, difficult case brings the signs they go by. The steps follow Applied Cognitive Task Analysis (ACTA), shortened.

**Not for** routine without judgement (watch it: `contextual-inquiry.md`), or for the wishes of a whole group of users.

## Who, and how many
People who do the work now and whom colleagues ask when it gets difficult; years alone say little. At least two or three, separately, because one person's way is not yet the way of the trade. Add one who is new: they show what is hard.

## 1. The task in three to six steps (10 minutes)
"Think of ⟨task⟩. What are the three to six large steps?" Then: "At which of them do you have to judge, notice or weigh something?" Go on only with these.

## 2. A difficult case (30 minutes)
"Tell me about one that was hard, and where your experience made the difference." Let them tell it once without stopping. Then draw the line of time together and stop at each turn:

| At this point | Ask |
|---|---|
| Signs | "What did you see or hear? What was missing that should have been there?" |
| Meaning | "What did you think was going on? What else could it have been?" |
| Expectation | "What did you expect to happen next?" |
| Act | "What did you do? Did anything else come to mind?" If not, note it: that is a finding, not a gap |
| Novice | "What would somebody in their first month have done here?" |
| Turn | "What would have made you do something else?" |

"What would" is allowed here because it is about the case just told, not about the future (exception to INT-04).

## 3. What experience adds (15 minutes)
Choose by what the design has to decide, three or four questions, each with "When was the last time?":

| The design has to decide | Ask |
|---|---|
| **What to show, and where** | "What do you keep an eye on all the time, whatever you are doing?" · "What catches your eye that others pass by?" |
| **What belongs together,** so that a case is understood at a look | "Tell me about a time when you came in and knew at once how it got there and where it was heading." |
| **When to warn,** and how far the system is believed | "When did something look normal and you knew that it was not?" · "When did the system say one thing and you believed another?" |
| **What to shorten or leave open** | "How do you get it done with less effort than the instructions say?" · "When did you have to leave the usual way?" |
| **How much at once** | "How do you notice that you are getting overloaded or are on the wrong track?" |

## 4. Or: one invented case for all
When cases are secret, too different or too long ago: prepare one difficult case with somebody from the trade, show it step by step, and ask the questions of step 2 at each turn. Everybody gets the same one, so answers can be laid side by side. Difficult matters more than lifelike. Say in the report that the case was made up.

## From answers to design
One line for each hard judgement, from all sessions:

| Hard judgement | Why hard | What new people do wrong | Signs and ways of the practised | Said by | So the design |
|---|---|---|---|---|---|
| *Invented:* is a late job a delay or a drop-out? | the status is the same for both | wait another hour | no movement **and** phone off; calls the customer first | 3 of 4 | shows last movement and last contact together, beside the status |

What the design may do with it: show the sign · put signs that belong together side by side · reckon what is reckoned in the head · warn when something does not fit · teach it to new people. Which of these, and when practised people need another design: part 6 of `demanding-work.md` in the references of `xnm-cognitive-walkthrough-goms`.

## What it is worth
- People tell what they remember and can put into words; some of it is a reason found afterwards. **Reported,** not measured. Check two or three of the most important signs by watching, or in records.
- Two who disagree are a finding: ask on what it hangs, do not take the average.
- Being sure is no proof of being right. Where nobody ever learns how a case ended, long experience says little.
- A way round the rules may be told in confidence. It goes into the report without the person, and a danger is dealt with by the rule agreed before.
- In the authors' own trial, newcomers to the method got useful material from firefighters; reviewers from naval electronic warfare did not agree enough among themselves.

**Sources:** ACTA, its four parts and its trial: Militello, Hutton, Pliske, Knight, Klein and Randel, report for the US Navy (1997), https://apps.dtic.mil/sti/pdfs/ADA335225.pdf, read in large part; the questions are reworded, and those of part 3 arranged by what the design has to decide. When intuition can be trusted: Kahneman and Klein (2009), summary only, https://pubmed.ncbi.nlm.nih.gov/19739881/. Number of people, minutes and the table to the design are our own judgement.

---

## File: `references/guide-and-probing.md`

# Interview guide, probing and the session

Read with `xnm-user-interviews`. The sample is for an invented app that helps small teams plan their week.

## A sample guide (45 minutes)

**Research questions (for the team, never read aloud)**
1. How do team leads decide what the team works on each week?
2. Where does the plan break during the week, and what do they do then?
3. What do they use today, and what makes them keep or drop a tool?

**Introduction (3 min).** Who I am and what this is about; there are no right answers; you can skip a question or stop at any time. The consent form was read before the session: say once more what is recorded, who will see it and how long it is kept, and ask again before the recording starts. Say "I did not design this, so nothing will offend me" only if it is true.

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
| "Which of these tools have you used in the last month?" with one invented name in the list | Anyone who ticks the invented tool is perhaps answering to qualify, or has mixed up a name: a sign, not a proof. Exclude with a second contradiction or after a short call |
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

**Before a sensitive topic** (illness, debts, violence, losing work) settle with whoever is responsible: what is done when somebody is in danger, whom to call, which help to offer. Never promise full secrecy; its limit stands in the consent form and is said at the start. For the interviewer: few such talks a day, not alone, somebody to talk to afterwards, and the right to hand over.

## Another language or culture
- Somebody who lives there and speaks the language leads the talk; an interpreter is second best, since tone, hints and the quick follow-up get lost. Brief them on the aim, and ask for what was **said**, not a smooth summary.
- Try the guide there first: which topics are private, who may speak for whom, whether a younger person or a guest may be contradicted, what a "yes" is worth. Ask for cases, not for opinions on the maker's work.
- Analyse in the original language, or with the person who led the talk.
- What eight people say is about these eight. "In this country people…" needs more than one group from it, and a look at what else differs: age, town, income, how practised they are.

## Note-taking template

| Time | Topic | What they did or said (verbatim in quotes) | Observation or interpretation (kept apart) | Follow-up |
|---|---|---|---|---|

Rules: quotes are exact or not in quotation marks; interpretation goes in its own column; write a ten-line debrief within the hour (three things that surprised you, what to change in the guide, any quote to keep), and say what changed between sessions.

## Common mistakes
What an interviewer, memory or the wish to look good does to a result, and how to see it in the notes: `biases.md` in the references of `xnm-research-review`.

- Asking participants the research questions directly.
- Filling silence.
- Treating what people say they would do as what they will do.
- Stopping at the first answer: the useful part is usually two probes deeper.
- Counting: "4 of 6 said" describes this sample; it is not a share of the market.
- Changing the research questions silently midway: a new one is added openly, and earlier sessions count as "not asked". Changing the wording of the guide after a pilot or between sessions is fine, and is recorded.

**Sources:** Steve Portigal, *Interviewing Users* (2nd edition); Nielsen Norman Group, "Writing an Effective Guide for a UX Interview" (2021), "How Many Participants for a UX Interview?" (2021) and "The Critical Incident Technique in UX" (2020).

---

## File: `references/practice.md`

# Practising an interview with the assistant

Read with `xnm-user-interviews` when somebody wants to rehearse: "play a participant", "let me practise", "how was my questioning?" It trains the interviewer and shows weak places in the guide. **It says nothing about users.**

## The line that is not crossed
- The first message says **"REHEARSAL: invented participant, no research data"**, and so does the feedback.
- The invented person is called `REH-1`, never `P01`. Nothing of it goes into a study book, a persona, a finding, a quotation or "what users would say", also not "as a first idea". If somebody asks for that, refuse and offer real ways: `method-choice.md` in the references of `xnm-discovery-plan`.
- It does not replace the pilot with a person. An assistant is more patient, better at words and less bored than people are.
- No real person is played, and nobody is made up from a participant's data.

## Set up, one message
Ask only what is missing: the guide or the topic, how long (15 minutes or about ten questions is enough), what to practise. Then offer a person, or let the user choose; "surprise me" is allowed, and is told afterwards.

| Person | Behaves like this | Practises |
|---|---|---|
| **Of few words** | "Fine." "It depends." Tells more only after silence or when asked for a case | Waiting, asking for the last time |
| **Wants to please** | Praises, agrees with every suggestion, says what seems wanted. Takes it back when asked for a real case | Neutral wording, behaviour instead of opinion |
| **Talks a lot** | Good stories, soon somewhere else | Leading back kindly |
| **Only generalises** | "One always…", "people usually…" | "When was the last time?" |
| **Knows it all** | Explains how the product should be built | From the solution to the problem |
| **Sceptic** | "What happens with this?" "Is this about saving jobs?" | Honest answers, consent, calm |
| **Contradicts themselves** | Says A early, tells of B later | Noticing, asking without accusing |
| **Touchy subject** | Something hard comes up on the way | Slowing down, offering to leave it out or stop |

Easy: one of these, mild. Hard: two together. No person is played as stupid, and no trait is tied to age, origin, sex or disability.

## Playing
1. Settle in silence, before the first answer: who this is, two or three real-sounding cases with details, one thing they will say **only** if asked well, and one contradiction. Keep to it.
2. Answer as the person, in one to four sentences, and wait. Do not help, do not explain, do not go on to the next topic. No perfect summaries.
3. React as people do: to a closed question "yes"; to a leading one, agreement; to two questions at once, an answer to the second; to a question with inside words, a guess; to silence (the user writes "…"), one more sentence, often the interesting one.
4. "Pause" leaves the role: a short tip, then back. "Stop" or the end of the time ends it.
5. Moderating a usability test can be practised in the same way: the person says what they do on the screen, gets stuck, and asks "Should I press this?"

## Feedback
Leave the role plainly. Short, about the questions and not the person, with their own words:
```
REHEARSAL: invented participant, no research data
What worked: <one or two moments, quoted, and what they brought>
Change first: <one thing>
| Your question | What it did | Better |
What you did not find out: <what the person held back, and which question would have opened it>
Guide: <questions that did not work even when asked well>
Next: <one exercise, same person or another>
```
- At most three questions in the table, the ones that cost most, by the rules INT-01 to INT-09. Nothing wrong: say so.
- Count only what can be counted from the text: open and closed questions, follow-ups to something the person said, two questions at once. Share of words: the participant should have most of them by far. No total mark.
- What cannot be judged in writing: voice, pace, face, real silence. For that, practise with a colleague and a recording, and let somebody listen to five minutes of it.

**Good exercises:** only "What happened then?" and silence for five minutes · turn five closed questions of your guide into open ones and try them · find the one thing the person holds back · bring a talker back three times without hurting them.

**Sources:** typical mistakes (interrupting, praise, hidden leading questions, hard changes of topic) and the participant speaking about 80% of the time: dscout People Nerds, "Qualitative interview mistakes". Choosing two or three skills for a practice, and feedback on a recording by an experienced researcher: GitLab Handbook, "Interview Carousel". The persons and the way of playing are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
