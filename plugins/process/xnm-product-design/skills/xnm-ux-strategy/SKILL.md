---
name: xnm-ux-strategy
description: "Set or review the direction of a product and its experience: why it exists, which customers first, where the market leaves room, what sets it apart, whether the value proposition holds, what the business model asks of the design, principles that decide something, and what not to do. Use for a product or UX strategy, positioning, market size, or when design work is a list of unrelated requests. Not for scheduling work (xnm-ux-roadmap), ranking items (xnm-prioritization), rivals' screens (xnm-design-benchmark-research) or finding out something nobody knows yet (xnm-discovery-plan)."
user-invocable: false
---

# UX Strategy

Use when the team needs to say where the experience should be in one to three years and how it will get there. A strategy is a set of choices: what to focus on, and what not to do.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-ux-strategy.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `plan`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## How much
| Asked | Answer |
|---|---|
| One question: which customers, what sets us apart, is this proposition good, does this idea fit the business | That answer on one page, from the material, with what is not known. Read the reference for it |
| "What should we design and measure for this goal?" | One line from goal to measure: `metric-record.md` in the references of `xnm-ux-metrics-heart` |
| A strategy, or the review of one | The process below |

| Read | For |
|---|---|
| `references/market-and-position.md` | customer groups, size of a market, value proposition, position, what to take away, keep or add, opportunities |
| `references/business-model.md` | who pays, decides and uses; plans, trials, platforms, organisations; whether an idea fits the business |

A strategy for the experience joins four things: how the business wants to win, a value others do not give, research that has tested it, and an experience that keeps the promise (after Levy, *UX Strategy*, O'Reilly 2015). Where one is missing, say which.

## Inputs
- The business strategy and goals, as written by the business.
- What is known about users: research, `xnm-persona-jtbd`, `xnm-journey-map-service-blueprint`.
- The current state: audit results, metrics, competitor picture (`xnm-design-benchmark-research`).
- Constraints: technology, budget, regulation, team.

## Process
1. **Diagnosis.** In one page: who the users are, what they are trying to do, where the experience fails them today, what competitors do, and what the business needs. Who pays, who decides and who uses are kept apart, and so are what people use today instead and what they would give up. Every statement cites its evidence or is marked as an assumption. What rivals do, an opinion inside the company or one voice is no finding about customers.
2. **Vision.** A short description of the experience the product should offer, from the user's side, concrete enough to say no to things. Test it: could a competitor claim the same sentence? Does it rule anything out?
3. **Goals and measures.** Three to five goals that connect user outcomes to business outcomes, each with a measure and a target (`xnm-ux-metrics-heart`).
4. **Principles.** Three to seven guiding principles that settle real trade-offs ("clarity over density"), each with an example of a decision it decides and what it costs. Test: could a sensible team choose the opposite? If not, it is no principle.
5. **Focus areas.** The few bets that will move the goals, each with the assumption that would sink it and how to find out; what is kept and protected; what is reduced or taken away; an explicit list of what will not be done. "Add nothing" and "leave it as it is" are valid results.
6. **Plan.** Hand the focus areas to `xnm-ux-roadmap`.
7. **Review points.** When the strategy is revisited and what evidence would change it.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Vision | "Be the easiest product to use." | "A team lead plans the week in ten minutes on a phone and trusts it on Wednesday." |
| Goal | "Improve usability." | "Half of new teams finish their first plan within a day (today: one in five)." |
| Principle | "Keep it simple." | "Speed for the weekly task over flexibility for the rare one", with a decision it settled |
| Focus | Eleven priorities | Three bets, and a written list of what will not be done this year |
| Evidence | "Users want…" | "In 9 of 12 interviews…; analytics for March show…"; the rest marked as assumed |

## Review checklist
| Code | Check |
|---|---|
| STR-01 | The diagnosis rests on evidence, with sources |
| STR-02 | The vision is specific to this product and excludes something |
| STR-03 | Each goal has a measure, a baseline or a plan to get one, and a target |
| STR-04 | Each goal traces to a business goal as the business wrote it |
| STR-05 | The strategy says what will not be done |
| STR-06 | Principles decide trade-offs; none is a platitude ("easy to use") |
| STR-07 | It fits the organisation's capacity and constraints |
| STR-08 | Payer, decider and user are told apart, and the one on whom the others' value hangs is served |
| STR-09 | No figure about market, revenue, cost or conversion without source; a calculated one shows its formula and its assumptions |
| STR-10 | A gap among rivals is called a need only with findings about people |
| STR-11 | Where goals pull apart, one goes first and the price is said |

## Output
**Asked for in Figma, as slides or PDF:** 10 to 15 pages, each with one statement and its picture: the ask, why customers leave, where we stand, what we give up, principles as trade-offs, goal to work, journey, do and leave, from today to the target. Rules, an example and the script: `document-pages.md` in the references of `xnm-figma-production`. As text, short:
```
# UX strategy – <product> – <period>
## Diagnosis (with evidence): who, need, what they use today, business
## Value proposition and position · what is protected
## Vision
## Goals, measures and targets
## Principles, each with an example decision
## Focus areas · Not doing
## Risks and assumptions · what to find out first
## Review date and what would change the strategy
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
