---
name: xnm-usability-test-plan
description: "Plan and analyse a usability test with real participants, qualitative (find problems), quantitative (measure against targets) or both, or a first-click test. Use when a design, prototype or product exists to test. Not for needs with no design (xnm-user-interviews), live variants at scale (xnm-ab-test-plan), a category structure (xnm-tree-testing), expert inspection (xnm-cognitive-walkthrough-goms, xnm-heuristic-evaluation) or checking that the prototype is ready (xnm-prototype-test-readiness)."
user-invocable: false
---

# Usability Test Plan

Use when real people must show what an expert review can only estimate: plan a usability test, write its tasks and script, or analyse the data from one.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-usability-test-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The goal of the test and the decision it must support.
- What will be tested: prototype, staging build or product, and which screens or tasks (start with items an audit rated Critical or Major).
- Means available: lab, remote tool, the place of use, recording.
- Time, and how many participants can be recruited from which user groups.

## Step 1: Choose the mode
The two modes answer different questions. Decide first which one the plan is, or whether it is a **mixed** one: both, in separate phases, each with its own number of participants, protocol and results.

| | Qualitative (find and fix) | Quantitative (measure) |
|---|---|---|
| Question | What goes wrong, where, and why? | How well does it perform, against a target or a previous version? |
| When | During design, as often as possible | Before release, for a benchmark, or to compare versions |
| Participants | A handful per distinct user group (often about 5; more when people or paths differ widely or a missed fault is costly), in rounds: test, fix, test again | Enough for the precision needed: roughly 20 for a coarse estimate, 40 or more for a benchmark. Work it out with `xnm-ux-statistics` |
| Protocol | Moderated, think-aloud, the moderator may probe | Identical for everyone, no think-aloud and no probing during tasks (both change time and success) |
| Tasks | May be adapted between sessions when a problem is already understood | Fixed wording, fixed order or counterbalanced, fixed success rule |
| Output | A list of problems with severity, evidence and counts such as "4 of 6" | Success rate, time, errors and ratings, each with a confidence interval |
| Not allowed | Percentages, averages, pass or fail verdicts, "users prefer" | Conclusions from a handful of people; reporting a point estimate without its interval |
| Pass criteria | None. Agree instead what counts as a blocking problem | Yes, written before the test, each with its source |

**Mixed** is right when the decision needs both "how well" and "why", and one phase cannot change what the other measures. The measured part decides the number of participants. Never think-aloud or probing inside a task whose time, success or rating is reported as a measure. Four ways to do it, and what has to be controlled: `references/mixed.md`.

Five participants with a success rate is still no mixed test: five can show that a problem exists, not how common it is. Explain that, and offer the mode that fits the decision.

Whether an idea is understood and matters, and how to compare concepts fairly: `concept-test.md` in the references of `xnm-discovery-plan`. Getting through a prototype does not show that anybody wants it. Other methods for other questions: whether people start in the right place on a screen, a first-click test: `references/first-click.md`; whether they find it in the structure, `xnm-tree-testing`; an unmoderated remote test for scale in real conditions (quantitative mode); `xnm-ab-test-plan` for live variants.

## Step 2: Replace the goal with research questions
A test cannot prove that a design is good; it can answer questions about it. A goal such as "prove that it is intuitive", "validate the design" or "show that users like it" is never carried into the plan, not even reworded as one general aim ("find where people struggle"). Do this before writing any task:

1. Quote the goal as it was given and say why a test cannot reach it.
2. Name the decision that depends on the result, and who takes it.
3. Write two to five research questions. Each one is a question, names the user group and the situation, and can be answered by watching what people do. Each can also turn out badly for the design.
4. Link every task to at least one question. A task without a question is dropped; a question without a task gets one or is moved to another method.

| Given goal | Research questions |
|---|---|
| "Prove that the new booking page is intuitive" | 1. Do first-time customers find a free slot without help, and where do they look first? 2. What do they expect to happen after choosing a slot? 3. At which step do they stop, and what stops them? |

## Step 3: Plan
```
# Test plan – <feature> – <date> – Mode: <qualitative | quantitative | mixed>
1. The goal as given, the decision it must support, and the research questions that replace it (Q1, Q2 …)
2. Scope: screens, version, what is real and what is faked in the prototype
3. Mode and method, with the reason; mixed: the phases in order, n of each, and what keeps one from changing the other; environment (lab / remote / place of use)
4. Participants: user groups, number per group, screening criteria, exclusions, incentive, what each needs to take part, ways of using the product that are not tested
5. Tasks: | ID | Scenario as read to the participant | Start point | Success means | Stop rule | Research question | Linked audit finding |
6. What is recorded
   Qualitative: observations, quotes, where each participant struggled, assists given
   Quantitative: success (binary, by the written rule), time on task, errors, a post-task rating, a post-test questionnaire
7. Qualitative: what counts as a blocking problem · Quantitative: pass criteria with the source of each threshold
8. Session procedure and moderator script
9. Pilot session: date, who, what will be checked
10. Safety and ethics: consent, the right to stop, care with vulnerable participants, no real money or real data at risk
11. Data and privacy: recording, storage, anonymisation, deletion date
12. Schedule, roles (moderator, note-taker, observers), equipment
```
Read `references/tasks-and-moderating.md` before writing the tasks and the script: it holds the rules for scenarios that do not lead, the think-aloud instructions, the neutral prompts, and the pilot checklist. Add a note-taking form (Excel) if the user needs one. People with a screen reader, enlarged text, an interpreter or a helper, or who read with difficulty: `including-people.md` in the references of `xnm-discovery-plan`, also for thinking aloud and for times, which are not pooled with those of others.

Two or more designs are compared: `references/comparing-designs.md` before tasks and people are fixed: same or different people, order, what else must be alike.

Load (NASA-TLX), overview, noticing, or getting back after an interruption is to be measured: `references/measuring-load.md`.

## Step 4: Pilot
One full session with someone outside the team, never skipped. It tests the test, not the design: fix tasks, prototype and timing, and leave its data out of the results.

## Step 5: Analyse and report
Results are there: read `references/analysing.md` for the steps, the rating of severity and the report. In short: check the data and name what is missing before any result; qualitative, a list of problems with severity and "4 of 6", no percentages; mixed, each phase by its own rules; quantitative, each measure with its interval from `xnm-ux-statistics`, and a task passes only when the interval clears the threshold (two designs: by the rule agreed in the plan). Tie the results to earlier audit findings, state who was not tested, and never say that a design "meets" a standard whose procedure was not followed.

**Sources:** a handful of people in rounds: Jakob Nielsen, "Why You Only Need to Test with 5 Users" (2000); about 40 for figures: Raluca Budiu and Kate Moran, "How Many Participants for Quantitative Usability Studies" (2021), both Nielsen Norman Group.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
