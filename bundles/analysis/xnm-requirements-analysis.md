# xnm-requirements-analysis

> Turn raw input (a brief, meeting notes, interviews, tickets, a list of wishes) into analysed requirements: classified, testable, traced, checked for conflicts and gaps. Also sorting customer requests by need, business case and feasibility, the impact of a business change, and whether process, rules, data and states agree. Use before design or specification. Not for the screen-by-screen spec of a finished design (xnm-spec-writer), quality attributes alone (xnm-nonfunctional-requirements) or design from engineering documents (xnm-technical-input-to-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Requirements Analysis

Use when the team has statements about what is wanted and needs requirements it can design, build and test against. This skill does the analysis; the models that support it are in the other skills of this plugin (`xnm-business-process-model`, `xnm-use-case-model`, `xnm-domain-model`, `xnm-state-machine-model`, `xnm-sequence-model`, `xnm-business-rules-decision-model`, `xnm-nonfunctional-requirements`).

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-requirements-analysis.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and nothing nobody asked for. The template is for a report asked for or shared, without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- Whatever exists: a brief, notes, transcripts, tickets, emails, an existing specification, a contract, a current-state process.
- Who asked for the work and who decides.
- Ask in one message everything whose answer changes the scope, with choices, and wait for it. The rest becomes an open question in the result.

## Beyond the list
Open only the page that is asked for or that a finding calls for; without raw input to analyse, it stands alone and the process below is left out.

| Asked | Page |
|---|---|
| A heap of requests from customers, support or sales: what is behind them, what to answer | `references/customer-requests.md` |
| Is it worth it, can it be done, which option | `references/business-case.md` |
| What does this change touch, for whom, shall we do it | `references/change-impact.md` |
| Do process, rules, data, states and requirements agree | `references/model-consistency.md`; also before a specification rests on two or more models |

## The four kinds of requirement
Keep them apart; most confusion comes from mixing them.

| Kind | Answers | Written by | Example |
|---|---|---|---|
| Business requirement | Why is the organisation doing this, and how will it know it worked? | Sponsor | "Cut the time to refund an order from 9 days to 2." |
| Stakeholder requirement | What does a group of people need in order to do their work? | Each stakeholder group | "A support agent needs to see why a refund failed." |
| Solution requirement, functional | What must the solution do? | Analyst, with design and engineering | "The system shall show the provider's rejection reason on the refund record." |
| Solution requirement, non-functional | How well must it do it? | Analyst, with engineering | "The refund status shall update within 5 s of the provider's answer." |
| Transition requirement | What is needed only to move from the old state to the new one? | Analyst, with operations | "Open refunds created before go-live shall be migrated with their history." |

A design decision ("a blue button", "use a dropdown") and a project task ("train the agents") are neither: record them in their own lists.

## Process
1. **Stakeholders.** List every group that uses, pays for, operates, supports, regulates or is affected by the result. For each: what they need, their influence on the decision, and who speaks for them. A group with no named person is a risk.
2. **Scope and context.** Draw the boundary: what is inside the solution, which people and systems sit outside and exchange something with it, and what is explicitly out of scope. A use-case diagram from `xnm-use-case-model` shows this on one page.
3. **Extract.** Read every source and pull out each statement of need. Keep the source and, where there is one, the exact words. Do not add requirements nobody stated; a need you think is missing goes to the gap list in step 6 as a question.
4. **Classify** each statement into the kinds above, or into: assumption, constraint, business rule (hand to `xnm-business-rules-decision-model`), design decision, open question.
5. **Rewrite** each requirement so that it is:
   - **atomic**: one need; split on "and", "or", "as well as";
   - **unambiguous**: no "fast", "easy", "user-friendly", "etc.", "if possible", "as appropriate";
   - **testable**: someone could write a test that passes or fails;
   - **free of solution** unless the solution is a real constraint;
   - **traced**: its source and the business requirement it serves.
   Give IDs in the library's format: `BRQ-<FEAT>-<nn>` for business requirements, `StR-<FEAT>-<nnn>` for stakeholder requirements, `REQ-<FEAT>-<nnn>` for solution requirements. `BR-` is kept for business rules and is never used for a requirement.
6. **Analyse the set**, not only each line:
   - conflicts: two requirements that cannot both hold; say who has to decide;
   - duplicates and near-duplicates;
   - gaps: walk the process (`xnm-business-process-model`), the life cycle of each main object (`xnm-state-machine-model`) and create / read / change / remove / list for each entity (`xnm-domain-model`), and note what no requirement covers;
   - orphans: a solution requirement that serves no business or stakeholder requirement is either missing its reason or is not needed.
7. **Verify and validate.** Verify: each requirement meets the quality rules of step 5. Validate: each one, if delivered, moves a business requirement, and its stakeholder confirms it. An assistant can verify; only the stakeholders validate. Mark every requirement `Draft`, `Verified` or `Validated by <name, date>`; never mark one validated on a person's behalf.
8. **Prioritise** with the method the team already uses, or Must / Should / Could / Won't this time. A set in which everything is Must is not prioritised: ask what would be cut first.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-01 | Every requirement has an ID, a kind, a source and a status | M |
| REQA-02 | Every requirement is atomic and testable; vague words are replaced by a measure or raised as a question | M |
| REQA-03 | Every solution requirement traces up to a stakeholder or business requirement | M |
| REQA-04 | Every business requirement has a measure and a target | M |
| REQA-05 | Conflicts are listed with the person who decides, not resolved silently | C |
| REQA-06 | Assumptions and constraints are listed apart from requirements | m |
| REQA-07 | No requirement was added that no source supports; proposed additions are in the gap list as questions | C |
| REQA-08 | Out of scope is written down | M |
| REQA-09 | Nothing is marked validated without a named person and a date | C |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Vague | "Refunds should be fast." | "REQ-RFD-004 The system shall send the refund to the payment provider within 60 s of approval. Source: ops lead, workshop 12 Jan. Serves BRQ-RFD-01." |
| Compound | "The agent can approve, refuse and comment on a refund and the customer is told." | Four requirements: approve, refuse with a reason, add a comment, notify the customer of the outcome. |
| Solution as requirement | "Add a dropdown of refusal reasons." | "The agent shall record one reason for a refusal from a list the team maintains." The dropdown is noted as a design idea. |
| Invented | A requirement for partial refunds that no source mentions. | Gap list: "No source says whether part of an order can be refunded. Who decides?" |
| Conflict | Two requirements silently merged into one. | "REQ-RFD-007 (refund without return) conflicts with REQ-RFD-011 (goods must be received first). Decision needed from the head of operations." |

## Output
```
# Requirements analysis – <feature or project> – <date>
Sources read: <list> · Packs applied: <list or none>

## Stakeholders
| Group | Needs | Influence | Speaks for the group |

## Scope
In: … · Out: … · Outside parties and systems: …

## Requirements
| ID | Kind | Requirement | Source | Serves | Priority | Status |

## Business rules, assumptions and constraints
| ID | Kind | Statement | Source |

## Conflicts, gaps and open questions
| # | Type | What | Who decides |

## Design ideas and project tasks noted (not requirements)
```
Export the tables to Excel when the team needs to track them. Suggest the next model to build, and `xnm-spec-writer` once a design exists.

---

## File: `references/business-case.md`

# Is it worth it, and can it be done?

Read for a business case, a feasibility study, or "should we do this at all". It prepares a decision; the sponsor takes it, and finance owns the figures. Direction, position, price and what one customer brings: `xnm-ux-strategy`. Ranking many items: `xnm-prioritization`. How many people a problem touches, from product data: `xnm-behavior-analytics-review`.

## Method
1. **The decision:** what is to be decided, by whom, until when, and what money or time it releases. Often it is only the next step, and then only that has to be justified.
2. **The need, without the solution.** Whose problem, how large, since when, with evidence. "We have no app" is a missing solution.
3. **Options, at least three:** leave it as it is · the smallest that reaches the goal, also without software (a rule, a role, training) · the proposal; a larger one if somebody wants it. All are measured against the first. "As it is" is a forecast: volume grows, contracts end, people leave; not free, and not painted black.
4. **Must-haves first.** What an option has to fulfil is written down before the options are judged. One that fails is out, whatever else it offers.
5. **Can it be done?** For each option left:

   | Side | Ask |
   |---|---|
   | Technical | Does it exist, fit and carry the load? `xnm-technical-input-to-design` |
   | Data | Are they there, good enough, allowed for this use? |
   | Operation | Who runs it on an ordinary Monday, at the peak, when it fails? |
   | People | Do those who must work differently gain or lose? Who can do it, and has time? |
   | Law and contract | What has to be cleared, by whom? Flag it, do not conclude |
   | Time | What must be finished first? Which date is fixed, and why? |
   | Money | Is it there in the year it is needed, also for running it? |

   Status: yes, on condition, no, not known; with evidence. **No average:** one "no" that cannot be moved ends the option. "Not known" gets the smallest test that settles it, its upper cost, and beforehand which result means stop.
6. **Benefits as a chain:** what the solution allows → who does what differently → which result changes → what that is worth. The middle is where cases fail. Each benefit has an owner, today's value, the time it starts and how it is measured.
   - Part them: **money that really stays** · **time set free** · **loss or risk avoided** · **not in money**. Time set free is money only if somebody says what happens with it.
   - The same benefit counts once: faster handling and fewer staff hours are often one.
   - Write down who is worse off.
7. **Costs over the whole life:** build or buy, change to work, moving data, both ways side by side, training, the time of our own people, running, support, changes, switching off. Money already spent is left out: it is gone in every option.
8. **Calculate only with figures that were given.** Low, likely and high, each with source and date; the formula is shown; all options over the same period. Discount rate and period come from finance. A missing figure stays empty with the question that would find it. A "usual" return of other firms is not put in its place.
9. **Try to break it.** Which two or three assumptions carry the result? How far may each fall until the answer turns over? Late by half a year, half the use, costs at the high end: does it still hold? Estimates of one's own project tend to be too good; compare with similar ones that are finished.
10. **Recommend:** go · go to the next point of decision, on conditions · stop · leave it as it is. With what would change your mind, what you do not know, and when somebody checks whether the benefit came.

**Without figures** the answer is not "no case": say what it hangs on, which one figure would decide, the cheapest way to get it.

## Example (invented)
A form saves 6 minutes in each of 20,000 cases a year: 2,000 hours. One hour costs 30, building it 90,000, running it nothing extra. All hours used: 60,000 a year, paid back after 1.5 years. The decision looks at three years, so 30,000 a year are needed: it holds only while at least half of the freed hours are really used for something. **That is the question for the head of operations,** not the 6 minutes.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-10 | Options include leaving it as it is, as a forecast, and one without new software or the reason why there is none | M |
| REQA-11 | Every figure has source, date and range; none is invented; formulas are shown | C |
| REQA-12 | Feasibility is judged side by side, with evidence, without an average; a blocker stands in the verdict | C |
| REQA-13 | Every benefit has a chain, an owner, today's value and a measure; none counts twice; freed time is not called money by itself | M |
| REQA-14 | Costs cover the whole life and the change-over; money already spent is out | M |
| REQA-15 | The point where the answer turns over is given for the assumptions that carry it | M |

## Output
```
# Business case – <change> – <date> – for decision by <name> until <date>
Recommendation, in three sentences: what, why, on which conditions
## Need and goal (today → wanted)
## Options | What | Must-haves met | Benefit | Cost over <period> | Largest risk |
## Feasibility | Side | Status | Evidence | Condition or test |
## Benefits | Benefit | Kind | Chain | Today | Target | From when | Owner |
## What the result hangs on | Assumption | Low – likely – high | Turns over at | Source |
## Not known · who is worse off · when the benefit is checked
```
A benefit becomes a business requirement (`BRQ-`) with the same measure.

**Sources:** IIBA, BABOK Guide v3, on value and recommendation, including to do nothing; HM Treasury, The Green Book, on the comparison with business as usual, sunk costs, optimism and values at which the answer turns. The wording and the checks are our own.

---

## File: `references/change-impact.md`

# What does a change touch?

Read when a requirement, rule, role, process or system changes and somebody asks what follows, for whom, and whether to do it. Only the technology or the design changes: `feasibility.md` of `xnm-technical-input-to-design` and WF-10 of `xnm-design-workflows`.

## Method
1. **Say the change in one line:** before → after, from when, why, asked by whom, source. "New refund policy" is no change; "refund up to 60 days instead of 30, from 1 March" is.
2. **Follow the traces** from the thing that changes:
   - what **names** it: requirements, rules, steps, screens, texts, tests, manuals, contracts;
   - what **uses its result**: later steps, other decisions, reports, partners, bills, pay;
   - what **says the same elsewhere**: the same rule in another channel, country, form, spreadsheet or in people's heads;
   - what **assumed the old state**: limits, staffing, stock, deadlines, promises to customers.
   Go on from each hit until nothing changes any more. IDs help (`trace_check.py` of `xnm-spec-traceability`); what has no ID is found by asking those who do the work.
3. **Look at each area once:** customers · roles, authority, workload · process and handovers · rules and controls · data, old records and reports · events and interfaces · screens and texts · law and contracts · support and training · measures and targets · other changes at the same time. Mark each: **touched** (shown) · **perhaps** (reason) · **looked at, not touched** · **not known** (who knows). An area left out in silence reads as "nothing".
4. **For each group of people:** what do they stop, start, do differently, keep? How many, how often? **What do they lose:** time, a say, income, routine, standing? What else changes for them in the same weeks? Averages over groups hide the one that carries the change. A group that must act so that the benefit comes, and gains nothing, is the largest risk.
5. **Cases already running.** For each open state (`xnm-state-machine-model`): old way to the end, new way from now, or by choice? Which date counts: application, event or decision? Who tells those concerned? Old records: move, keep, or mark?
6. **Rate by what happens,** not by a sum of points: **work or a right stops** · **work is done differently** · **to know about**. Beside it: can it be taken back, until when, how.
7. **Decide.** Benefit, cost with the work done again, delay for what is promised, urgency (law, safety, a date), and what happens without it. Choices: accept · a smaller version · later · refuse. The owner of the thing decides, not the analyst; the decision goes to `xnm-design-decision-record` when it is costly or disputed.
8. **Afterwards:** bring requirements, models, rules, tests and texts to one new version; check them with `model-consistency.md`. Agree how one will see that people really work the new way, and what makes us go back.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-16 | The change is stated as before and after, with date, reason and source | M |
| REQA-17 | Every area is marked touched, perhaps, not touched or not known; the list says what it rests on | M |
| REQA-18 | Running cases and old records have a rule and a date that counts, or an open question with its owner | C |
| REQA-19 | Each group touched has what stops, starts, stays and is lost; a group that loses is named | M |
| REQA-20 | Taking it back is described, or the point after which it is impossible | M; C for money, rights or safety |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Result | "Impact: high (7.5 of 10)" | "Stops work: 40 open refunds between day 31 and 60 have no rule. Done differently: support. Not known: the partner shops' contract." |
| People | "Users need training." | "Shift leads lose the right to refuse and get the complaints. Nobody has spoken with them." |

## Output
Verdict first: accept, smaller, later or refuse, with the one thing that must be settled before. Then
`| # | Area | What is touched (ID) | Before → after | Who | Mark | Effect | To do, owner | Until |`
and running cases, groups, taking it back, not known.

---

## File: `references/customer-requests.md`

# What customers ask for

Read when a heap of requests from customers, support, sales or reviews is to be sorted and answered. Public reviews: `public-feedback.md` in the references of `xnm-design-benchmark-research`. The order of the needs afterwards: `xnm-prioritization`.

A request is a solution somebody thought of, for a difficulty they seldom name. Not an order, and not noise.

1. **Take apart, one row each:** words as written · who (kind of customer, role, paying or not, how long) · where it came in · what they were trying to do · what they do instead today · what it costs them. Not said: empty, never guessed.
2. **Faults out first.** Something broken, unsafe or against a promise is no wish; it goes to its owner today. A thing that exists and was not found is a finding about the way to it.
3. **Group by the difficulty, not by the function.** "Export to Excel", "more columns" and "print" may be one: "my manager wants to see it and has no access". And one word may hide three: five who say "calendar" want five things. A group whose need nobody stated is called a guess, with the question that settles it: "When did you last miss it? What did you do then?"
4. **Read the number rightly.** Say people, companies and requests apart; ten mails of one firm are one firm. The heap shows who **writes**: many, loud, new, large. Missing are those who left, gave up or do not know that one may ask. So "at least 14 customers in 9 firms", not "14% want it". A sale that hangs on it is a fact about one sale.
5. **Decide for each need:** solve (find several ways: `xnm-ideation`) · find out first · there is a way already, show it · not ours, with the reason · one customer's own: an exception costs for ever. Frequent is not grave, and grave may be rare: access, safety, money and data stand beside the list.
6. **Answer those who asked:** what was understood, what happens or not, why. No date nobody has promised. A clear no is better than "on our list". Tell them when it is there.

| Need (in their words) | Stated or guessed | Asked for | Who: people · firms · kind | What they do today | Decision, reason | Answer to them |
|---|---|---|---|---|---|---|

IDs and words of the original stay; a need that is taken on becomes a stakeholder requirement (`StR-`) with these requests as its source.

**Sources:** loud few, groups mixed, paying and free taken alike, and the request taken for the need: Des Traynor, "5 mistakes we all make with product feedback" (Intercom). The need behind a wish for a function: Sagan Schultz, "Building what customers need" (Linear, 2025). Steps and table are ours.

---

## File: `references/model-consistency.md`

# Do the models tell the same story?

Read when two or more models of one subject exist (process, use cases, rules, domain model or ERD, state machine, sequence, requirements), before a specification, or after a change to one of them. Compare only what is there. A missing model is a finding only when a question hangs on it.

## Method
1. **Same subject?** Scope, as-is or to-be, version, date and level of each. Different ones are not compared: that is the first finding.
2. **Names first.** List actors, things, states, events and answers from each model side by side. One word for two things and two words for one cause most of the other contradictions. The glossary of `xnm-domain-model` decides.
3. **Lay them against each other** (table below), in both directions.
4. **Tell three cases through all models at once:** the normal one, a refusal, and an event at the worst moment (cancelled while being paid). Note at each step: who, state, rule, data, message. Where the story breaks is a finding that comparing lists does not show.
5. **Do not choose the winner.** Give both statements with their places and sources, and who decides. The newer, prettier or more detailed model is not the right one for that. Then correct all models that say it, not one.

## What has to agree
| Between | Must hold | Sign of trouble |
|---|---|---|
| Process · use cases | Each step a system supports is part of a use case; its actor is the lane | A use case no step needs; the agent approves in one, the team lead in the other |
| Process · rules | Each decision names its rule or table; its outgoing lines are exactly the answers of the table | Table: approve, examine, refuse. Diagram: Yes, No |
| Process · data | What a step needs was made by an earlier step or comes in from outside; what is made is used | A check needs the income nobody asked for |
| Process · states | Each change of status is made by a step or event; the object ends in a state that fits the end of the process | Process ended, order still "Open" |
| Events · states | Each event has an answer in each state; a deadline has the same length everywhere | 14 days in the diagram, 10 in the rule |
| Rules · data | Each condition is a fact in the model, with the same unit and the same allowed values, known at the time of the decision | "Good customer" exists only in the rule |
| Rules · roles | Who may decide in the rule has the step; nobody approves their own request unless a source allows it | Limit for the team lead, but the step lies with the agent |
| States · data | Status values are the states, no more; what a state requires is mandatory there, not always | "Paid" without a date of payment; "On hold" only in the list of codes |
| How many · process | "None or many" in the data has its loop and its empty case in the process | Several refunds for one order, the process ends after the first |
| Sequence · process | Same order across parties; each message has its event; failures lead to a path that exists | The provider rejects, the process knows only success |
| Requirements · models | Each requirement is found in a model, each exception of a model in a requirement or an open question | An exception everybody knows and nobody has written down |
| Goal · data | What the business requirement or the case measures can be measured with data the process records | "Median waiting time" without a recorded start |

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-21 | Compared models have the same scope, time and level, or the difference is the first finding | M |
| REQA-22 | Every pair that exists was laid side by side both ways; pairs not checked are named | M |
| REQA-23 | Three cases were told through all models, one of them with an event at the worst moment | M |
| REQA-24 | Each contradiction shows both statements with place and source, and who decides; none was settled silently | C |

## Output
Verdict: consistent, or which contradictions block the next step. Then
`| # | Code | Level | Between | Model A says (place) | Model B says (place) | What goes wrong | Who decides |`
Levels: C when money, a right, safety or a stuck case hangs on it; M when somebody would build it wrongly; m for names. Then pairs not checked, and why.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
