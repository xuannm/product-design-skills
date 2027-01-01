---
name: xnm-discovery-plan
description: "Plan the research before a decision: what has to be learned, and how; problem, assumptions, research questions, method, whom to ask and what such a sample can say; studies of a market, concept or brand; the opportunity solution tree; the Word and Excel files a study needs (plan, guide, invitations, consent draft, study book). Use at the start of a project, for which research comes first and who may do it, how much evidence a decision needs, how to choose people or include disabled, older or low-literacy ones, whether a concept is any good, a pre-mortem, or to check a research plan for bias. Not for one study's guide, form or tasks (xnm-user-interviews, xnm-survey-design, xnm-usability-test-plan), judging finished conclusions (xnm-research-review), the direction (xnm-ux-strategy), the whole project (xnm-design-thinking-plan) or choosing a skill (xnm)."
user-invocable: false
---

# Discovery Plan

Use when the team does not yet know enough to say what should be built, or asks how to find out. Research is worth its cost only when an answer could change a decision. This skill finds that decision, looks at what is already known, and chooses the smallest study that can answer the rest. Its product is agreement on a problem and a way to learn, not a design.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-discovery-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `plan`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- What triggered the work: a strategy goal, a complaint, a metric, a request for a specific feature.
- Who decides, by when, and what already exists: research, data, earlier attempts.
- Limits: time, money, access to people.

What triggered the work, or the decision it serves, is missing: ask what is open in short rounds of one to four, with choices, and wait. A missing limit is no obstacle: say what you took and go on. The user wants no questions: take the likeliest and say so first.

## Which job
| Asked | Do |
|---|---|
| "We want to find out why…", "which method?", "how should I study this?" | Steps 1 to 5. Usually one page |
| "Plan the discovery" | All steps, the full template |
| "Check this plan, these questions, this guide" | `references/plan-check.md`. What is right stays word for word; if nothing is wrong, say so |
| "Prepare the study", "make the files", invitations, a consent form | `references/study-kit.md` and `scripts/study_kit.py`: one description, a folder of files with shared IDs |
| "Is this concept any good?", "how do we test the idea?" | `references/concept-test.md`: a reading, a test, or both, never mixed up |
| "What should we research next?" with needs, ideas or a backlog on the table; an opportunity solution tree | `references/opportunity-tree.md`: one thing to find out first, and why |
| "How sure do we have to be?", "can we stop researching?", hardly any time, people or money, a decision already made | `references/enough-evidence.md`: the least evidence by what being wrong would do |
| Several teams or questions want research, a research roadmap, regular talks with users, colleagues doing research | `references/research-programme.md` |
| Two or more studies that build on each other | `references/combining-studies.md` |
| "What could make this fail?", a pre-mortem of a feature, release or plan | `references/pre-mortem.md` |
| A market, customer groups, how a brand is seen, changes over time | `references/market-studies.md` |
| "Whom do we ask?", "how many?", "is this representative?" | `references/choosing-people.md` |
| Disabled or older people, people who read with difficulty or are unsure with technology: finding, inviting, holding sessions, what it shows | `references/including-people.md` |

## Process
1. **Reframe the request as a problem.** If the brief names a solution ("add a chatbot"), ask what it is meant to achieve and for whom, and write that down as the starting problem.
2. **The decision.** What will be done differently depending on the answer, who decides, when, what it costs to be wrong and whether it can be undone. No decision depends on it: say so and propose to leave the study out.
3. **Known, assumed, unknown.** Three lists. Each assumption gets a note on how risky it is if wrong and how it could be checked. Existing data that already answers a question ends that question. Hear those who decide before planning: what they expect, what they fear, which result they would not believe.
4. **Questions.** Two to five research questions for the riskiest unknowns. Keep the levels apart:
   | Level | Example (invented) |
   |---|---|
   | Business objective | Fewer cancelled orders this year |
   | Research objective | Understand what happens before a cancellation |
   | Research question | What do people try before they cancel, and where does it fail? |
   | Interview question | "Tell me about the last order you cancelled. What happened first?" |
   | Hypothesis | People cancel because they do not find how to change the address |
   | Criterion | Go on with the change flow if people looked for it before they cancelled, in most of the cases we see |
   A question is repaired when it holds its answer, names a solution, asks for everything at once, or cannot be answered by the method chosen.
5. **Method.** The question decides: does it ask what people do, can do, say, or how many, or what caused something? Then access, time, risk and what exists: `references/method-choice.md`. Recommend one way, say in a line why, what it cannot show, whom to recruit, and the runner-up with what would make it better. Then one line for each likely result: if we see this, we do that. Two results that lead to the same step mean a smaller study, or none.
6. **Plan** who does what and by when, with a fixed end date and what counts as enough to decide (`references/enough-evidence.md` when being wrong is dear or nobody agrees). Discovery that never ends is a failure mode.
7. **Synthesise** (`xnm-qualitative-analysis` for one set of notes, `xnm-research-synthesis` for several sources), then frame the problem: a problem statement, the outcomes wanted and how they would be measured (`xnm-ux-metrics-heart`), what is out of scope.
8. **Decide next:** ideas (`xnm-ideation`), more research on a named gap, or stop because the problem is not worth solving. Stopping is a valid result. Whichever it is, keep the decision with its evidence: `xnm-design-decision-record`.

## Rules
| Code | Rule |
|---|---|
| DSCV-01 | No solution is designed during discovery; ideas are parked in a list |
| DSCV-02 | Every finding is labelled evidence or assumption |
| DSCV-03 | The problem statement names who has the problem, in what situation, and what it costs them |
| DSCV-04 | Outcomes are stated as changes for users or the business, not as features |
| DSCV-05 | The plan has an end date and a decision owner |
| DSCV-06 | Every method comes with what it cannot show for this question |
| DSCV-07 | No number of participants without its reason. For a figure: the precision or the smallest difference that matters, the significance level and power, the base rate and the design; what is not known is asked for or declared as an assumption |
| DSCV-08 | A small qualitative sample is chosen for variety and never called representative. "How many to be representative" is answered with what it depends on first, then with cases, never with one bare number |
| DSCV-09 | Who cannot take part because of the way of recruiting, the place, the language or the tool is named, with a remedy: `references/including-people.md` |
| DSCV-10 | In a check, a fault is one that would change what the study can show. Taste is not a fault |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Problem statement | "We need a chatbot." | "New customers contact support about delivery dates 3 times more often than returning ones; we do not know why." |
| Question | "Do users like the new planner?" | "How do people plan the week today, and where does the plan break?" |
| Method | "Interviews, a survey and a test." | "Watch six people do it this week. Not a survey: people cannot tell you what they overlook. It will not show how common it is; your logs do." |

## Output
Short answer: the way to go and why · what it will not show · whom to ask and how to reach them · what to prepare · how the result is read · the alternative. For a plan:
```
# Discovery – <topic> – <date>
## Trigger, the decision, who takes it, by when
## Known · Assumed (with risk) · Unknown
## Research questions (which decision each one serves)
## Way to learn: method, why, what it cannot show, alternatives
## People: who, who is left out otherwise, how reached, consent and data
## Material, pilot, owners, schedule, what counts as enough
## Findings (once research is done), each labelled evidence or assumption
## Problem statement · Desired outcomes and measures · Out of scope
```

**Sources:** understanding the problem before solutions, and that a discovery may end without a project: Maria Rosala, "Discovery: Definition", Nielsen Norman Group (2020). The levels of questions and the rules are common research practice; the references name their own sources.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
