---
name: xnm-discovery-plan
description: "Work out what has to be learned before deciding, and how: the problem, what is known and assumed, the research questions, the method that fits, whom to ask and what such a sample allows one to say; studies of a market, a concept or a brand. Use at the start of a project, when somebody asks which research to do, how to choose people, whether a concept is any good, or to check a research plan for bias before it runs. Not for writing one study's guide, form or tasks (use xnm-user-interviews, xnm-survey-design or xnm-usability-test-plan), judging finished conclusions (use xnm-research-review), deciding the direction (use xnm-ux-strategy), the whole project (use xnm-design-thinking-plan) or choosing a skill (use xnm)."
---

# Discovery Plan

Use when the team does not yet know enough to say what should be built, or asks how to find out. Research is worth its cost only when an answer could change a decision. This skill finds that decision, looks at what is already known, and chooses the smallest study that can answer the rest. Its product is agreement on a problem and a way to learn, not a design.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-discovery-plan.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- What triggered the work: a strategy goal, a complaint, a metric, a request for a specific feature.
- Who decides, by when, and what already exists: research, data, earlier attempts.
- Limits: time, money, access to people.

If one of these is missing, assume the likeliest, say so in the answer and go on. Ask only when two readings lead to different studies, and then one question.

## Which of three jobs
| Asked | Do |
|---|---|
| "We want to find out why…", "which method?", "how should I study this?" | Steps 1 to 5. Usually one page |
| "Plan the discovery" | All steps, the full template |
| "Check this plan, these questions, this guide" | `references/plan-check.md`. What is right stays word for word; if nothing is wrong, say so |

| "Is this concept any good?", "how do we test the idea?" | `references/concept-test.md`: a reading, a test, or both, never mixed up |
| A market, customer groups, how a brand is seen, changes over time | `references/market-studies.md` |
| "Whom do we ask?", "how many?", "is this representative?" | `references/choosing-people.md` |

## Process
1. **Reframe the request as a problem.** If the brief names a solution ("add a chatbot"), ask what it is meant to achieve and for whom, and write that down as the starting problem.
2. **The decision.** What will be done differently depending on the answer, who decides, when, what it costs to be wrong and whether it can be undone. No decision depends on it: say so and propose to leave the study out.
3. **Known, assumed, unknown.** Three lists. Each assumption gets a note on how risky it is if wrong and how it could be checked. Existing data that already answers a question ends that question.
4. **Questions.** Two to five research questions for the riskiest unknowns. Keep the levels apart:
   | Level | Example (invented) |
   |---|---|
   | Business objective | Fewer cancelled orders this year |
   | Product objective | People change an order instead of cancelling it |
   | Research objective | Understand what happens before a cancellation |
   | Research question | What do people try before they cancel, and where does it fail? |
   | Interview question | "Tell me about the last order you cancelled. What happened first?" |
   | Hypothesis | People cancel because they do not find how to change the address |
   | Criterion | Go on with the change flow if people looked for it before they cancelled, in most of the cases we see |
   A question is repaired when it holds its answer, names a solution, asks for everything at once, or cannot be answered by the method chosen.
5. **Method.** The question decides: does it ask what people do, can do, say, or how many, or what caused something? Then access, time, risk and what exists: `references/method-choice.md`. Recommend one way, say in a line why, what it cannot show, whom to recruit, and the runner-up with what would make it better.
6. **Plan** who does what and by when, with a fixed end date and what counts as enough to decide. Discovery that never ends is a failure mode.
7. **Synthesise** (`xnm-qualitative-analysis` for one set of notes, `xnm-research-synthesis` for several sources), then frame the problem: a problem statement, the outcomes wanted and how they would be measured (`xnm-ux-metrics-heart`), what is out of scope.
8. **Decide next:** ideas (`xnm-ideation`), more research on a named gap, or stop because the problem is not worth solving. Stopping is a valid result.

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
| DSCV-09 | Who cannot take part because of the way of recruiting, the place, the language or the tool is named, with a remedy |
| DSCV-10 | In a check, a fault is one that would change what the study can show. Taste is not a fault |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Problem statement | "We need a chatbot." | "New customers contact support about delivery dates 3 times more often than returning ones; we do not know why." |
| Assumption | Written as a fact | "Assumed: people do not see the date on the order page. Risk if wrong: high. Check: five sessions." |
| Question | "Do users like the new planner?" | "How do people plan the week today, and where does the plan break?" |
| Method | "Interviews, a survey and a test." | "Watch six people do it this week. Not a survey: people cannot tell you what they overlook. It will not show how common it is; your logs do." |
| Known already | A study on a question the data has answered | "Where they leave is in the funnel. Only the why is open, so talk to people who left last week." |
| End | Open-ended | An end date and the decision it must enable: build, research further, or stop |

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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
