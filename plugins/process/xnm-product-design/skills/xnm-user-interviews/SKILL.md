---
name: xnm-user-interviews
description: "Plan and guide one-to-one user interviews, focus groups, and visits where people are watched and asked while they work (contextual inquiry). Use to understand experiences, needs and reasons or how work is really done; to choose between a focus group and interviews; to check a guide for bias or leading questions, see what a session still lacks, or practise with an invented participant. Not for themes in the notes (xnm-qualitative-analysis), whether a design works (xnm-usability-test-plan), counting people (xnm-survey-design), or interviewing stakeholders about the business (xnm-requirements-analysis)."
user-invocable: false
---

# User Interviews

Use when the question is "why" or "what is it like": how people do something today, what they need, what gets in their way. Interviews collect what people say and remember, so they are weak evidence for what people actually do and for how many people do it.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-user-interviews.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `study`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The decision the research must inform, and what is already known.
- Who the users are; how participants can be reached; time and budget.
- Any existing data (support tickets, analytics, earlier studies).

## Process
1. **Research questions.** Three to five that the study must answer, for the team and not for participants. If the request came as a finished method or question, ask what will be decided with it. Read what exists first, and hear those who will use the result: what they believe, and what would surprise them.
2. **Check the method.** How it is really done, on site: `references/contextual-inquiry.md`. How practised people judge and decide: `references/expert-decisions.md`. A focus group, asked for or already held: `references/focus-groups.md`; what people say among each other, not how many think so or whether a design works. Over days or weeks: `xnm-diary-study`. Why people changed to a product or left it: `switch-interview.md` in the references of `xnm-persona-jtbd`. Numbers: `xnm-survey-design`. A design: `xnm-usability-test-plan`.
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
