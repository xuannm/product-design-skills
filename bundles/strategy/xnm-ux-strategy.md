# xnm-ux-strategy

> Set or review the direction of a product and its experience: why it exists, which customers first, where the market leaves room, what sets it apart, whether the value proposition holds, what the business model asks of the design, principles that decide something, and what not to do. Use for a product or UX strategy, positioning, market size, or when design work is a list of unrelated requests. Not for scheduling work (xnm-ux-roadmap), ranking items (xnm-prioritization), rivals' screens (xnm-design-benchmark-research) or finding out something nobody knows yet (xnm-discovery-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/business-model.md`

# What the business model does to the experience

Read when somebody asks who pays, which plan to offer, or whether an idea fits the business. Take the lines that hold here; do not fill in a canvas nobody asked for.

## Who is who
One person may hold several roles, or each role another person. Write down for each: what they want, what they see of the product, what makes them stop.

| Role | Asks | Forgotten when |
|---|---|---|
| Pays, renews | is it worth the money, can I show it | only the daily user is looked at |
| Decides or influences | is it safe, does it fit what we have | the trial is made for one person |
| Uses it daily | does it help me now | the buyer's list of functions decides |
| Sets it up, administers | how much work do I get | there is no way to do it for many at once |
| Is touched without having chosen it | why me, what is kept about me | nobody asked them |

**Who has to act so that the others get value?** If one group enters what the others read, that group is the bottleneck, whatever the ratings of the others say.

## What each model asks of the design
| Model | Design for | Look out for |
|---|---|---|
| one purchase | the decision, the first use, help years later | nothing pays for service afterwards: say how long it lasts |
| subscription | value in every period; pause, change, leave as easily as join | people who pay and do not use it are no success |
| free plan with a paid one | value before the limit; the limit is seen before it is met | what a free user costs, who moves down from paying |
| trial by time or by result | the first result inside the trial | a trial that ends before the task comes round once |
| marketplace, platform | both sides; which side is scarce | trust, disputes, what happens before there is enough of both |
| sold to organisations | roles, rights, many accounts, export, proof for the buyer | users never see who bought it, or why |
| sold through others to people | whose customer is it, whose name, who helps | two parties ask the same person the same thing |
| internal tool | time in the task, errors, training | "they have to use it" hides the cost |
| device with software | setting up, offline, shared use, handing on, the end of support | the app lives shorter than the thing |
| public service | everybody has to be able to, other ways beside it | no choice of customers: nobody may be left out |

Two questions that change much: **own or shared** (on a shared or rented thing: no accounts by default, nothing left behind for the next person) and **often or once a year** (what comes once a year is not learned: it has to explain itself every time).

## Checking an idea against the business
1. What has to be done for it every day, by whom? (support, content, checking, delivery)
2. What does one more user cost, and what does one more bring? Unknown is a fine answer; a guess is not.
3. On whom does it hang? (a partner, a store, a data source) What if they change the terms?
4. Who earns less by it, inside or outside?

**Figures.** Revenue, cost, numbers of customers and shares that pay come from the user, with their date. What is missing is named with the question that would find it. A "usual" rate from other companies is not put in its place, not even as an example that looks like a forecast. "Does it pay?" without these figures is answered with: what it hangs on, how to find out, the smallest step that shows it.

A rival doing the same shows that they decided so. It does not show that it pays them.

---

## File: `references/market-and-position.md`

# Market, position, being different

Read for: where is the opportunity, which customers first, how big is the market, how do we stand out, is this value proposition any good. Studies to find it out: `market-studies.md` in the references of `xnm-discovery-plan`. Looking at products of others: `xnm-design-benchmark-research`.

## Customers in groups
A group is worth having when it would get **another design, another message or another way to reach it**. Divide by what people try to do, how often, in which situation, and what they use today. Age, sex and income describe; they seldom divide. Test: put two people of one group side by side. Would the same screen serve both?

| Look for | Sign |
|---|---|
| underserved | they build their own way round, or give up, and have a reason to care |
| already served | small complaints, no wish to change |
| not yet a user | does without, by another means or not at all: ask what that costs them |

Which first: how heavy the difficulty is · whether we can solve it better than what they use now · whether we can reach them · what they bring. A small group is kept when the harm to it is heavy (access, safety, money).

**What holds people where they are** is part of the market: data and habits they would lose, others who would have to come along, contracts, fear of the change. A better product that ignores these loses to "nothing".

## How large is it?
Three numbers, each narrower: everybody with the task (TAM), those this product and its limits can serve (SAM), those that can be won in a stated time with stated means (SOM). Build them from below: number of people or firms × share with the task × share that could pay × price × times a year.

| Input | Value | Kind | Source, date, what if it is half |
|---|---|---|---|

Kind is **found** (source named), **calculated** (formula shown) or **assumed**. One assumed factor makes the result an assumption. Missing inputs stay as letters in the formula, with where they could be found; an invented number is worse on a slide than a gap. A pilot of a few dozen people carries no share of a market.

## Is the value proposition any good?
Say it in one line: for **whom**, in which **situation**, **what becomes better**, against **what they do today**, and **why one should believe it**. Then:
- Could a rival say the same sentence? Then it says nothing.
- Is it an outcome of the person or a property of the product ("smart", "integrated")?
- Which word is not proven? Numbers of customers, awards, "number one" have to be true.
- Does the product keep it in the first use? (`xnm-onboarding-design`)
- Which part rests on people's own words, which on our wish?

## Standing somewhere
A place in people's minds rests on what they compare and choose by. Before a map: do customers choose by these two things? A map is drawn only with a value for each product **measured or judged in the same way**, source beside it. Without values the axis stays open and the way to fill it is named. Own users' praise does not place us against others.

## What to do otherwise
Take the list of what everybody in this field offers and ask of each: **take away · reduce · make better · keep as it is · add**. (The questions eliminate, reduce, raise, create come from Kim and Mauborgne, Blue Ocean Strategy; "keep" is added here, because what already works is easily lost.) At least one line under "take away" or "reduce", or the plan only grows.

- **Protect first.** What do customers praise, what do nearly all use? A rival's strength is worth copying only if our people have that task.
- **Little used** can mean not wanted, not found, or needed by few who bring much. Look at who, how often and what they bring, before it goes. First hide it for new customers, then remove.
- **A convention of the field** is kept where people have learned it, and questioned where it serves the maker.
- **Another field** with the same difficulty gives a principle, not a screen.

## An opportunity has six fields
| Field | Holds |
|---|---|
| Seen at others | what, where, date |
| Known about people | finding with its source, or "nothing yet" |
| Assumed about the business | who pays, what it brings |
| Our bet | "For … when …, if we …, then …, because …" |
| Hangs on | technology, partner, law, people |
| To find out first | the assumption that would sink it, the cheapest honest test |

**Nobody offers it** may mean: nobody wants it, it was tried, it is not allowed, it costs too much, or nobody has seen it. It is never a proof of need. What rivals did, an article, a manager's workshop and one customer's sentence are four kinds of weak; together they are still not "customers want".

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
