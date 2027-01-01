# xnm-requirements-analysis

> Turn raw input into analysed requirements, from a brief, meeting notes, interviews, tickets or a list of wishes: classified, testable, traced, checked for conflicts and gaps. Also drawing out what stakeholders have not said and settling their conflicts, how much analysis and which models, customer requests by need, business case, the impact of a change, whether models agree, and whether a running system was worth it. Use before design or specification. Not for the screen-by-screen spec of a finished design (xnm-spec-writer), quality attributes alone (xnm-nonfunctional-requirements) or design from engineering documents (xnm-technical-input-to-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Requirements Analysis

Use when the team has statements about what is wanted and needs requirements it can design, build and test against. This skill does the analysis; the models that support it are in the other skills of this plugin (`xnm-business-process-model`, `xnm-use-case-model`, `xnm-domain-model`, `xnm-state-machine-model`, `xnm-sequence-model`, `xnm-business-rules-decision-model`, `xnm-nonfunctional-requirements`).

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-requirements-analysis.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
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
| It is still in people's heads or an old system, something seems to be missing, those involved want different things | `references/drawing-out.md` |
| How much analysis, which models, how detailed, for which way of delivery; what is inside and outside; several departments | `references/how-much-analysis.md` |
| A heap of requests from customers, support or sales: what is behind them, what to answer | `references/customer-requests.md` |
| Is it worth it, can it be done, which option | `references/business-case.md` |
| What does this change touch, for whom, shall we do it | `references/change-impact.md` |
| It is in use: was it worth it; keep, improve, replace or end it | `references/does-it-work.md` |
| Do process, rules, data, states and requirements agree | `references/model-consistency.md`; also before a specification rests on two or more models |

## The four kinds of requirement
Keep them apart; most confusion comes from mixing them.

| Kind | Answers | Written by | Example |
|---|---|---|---|
| Business requirement | Why is the organisation doing this, and how will it know it worked? | Sponsor | "Cut the time to refund an order from 9 days to 2." |
| Stakeholder requirement | What does a group of people need in order to do their work? | Each stakeholder group | "A support agent needs to see why a refund failed." |
| Solution requirement, functional | What must the solution do? | Analyst, with design and engineering | "The system shall show the provider's rejection reason on the refund record." |
| Solution requirement, non-functional | How well must it do it? | Analyst, with engineering | "Of 100 pages opened in the refund area, 95 shall show their content within 2 s." |
| Transition requirement | What is needed only to move from the old state to the new one? | Analyst, with operations | "Open refunds created before go-live shall be migrated with their history." |

A design decision ("a blue button", "use a dropdown") and a project task ("train the agents") are neither: record them in their own lists.

## Process
1. **Stakeholders.** List every group that uses, pays for, operates, supports, regulates or is affected by the result. For each: what they need, their influence, what they may decide, and who speaks for them. A group with no named person is a risk.
2. **Scope and context.** Draw the boundary: what is inside the solution, which people and systems sit outside and exchange something with it, and what is explicitly out of scope. On one page: the context picture in `references/how-much-analysis.md` (what is exchanged), or a use-case diagram from `xnm-use-case-model` (who wants what).
3. **Extract.** Read every source and pull out each statement of need. Keep the source and, where there is one, the exact words. Do not add requirements nobody stated; a need you think is missing goes to the gap list in step 6, as a question with the answer you propose.
4. **Classify** each statement into the kinds above, or into: assumption, constraint, business rule (hand to `xnm-business-rules-decision-model`), design decision, open question.
5. **Rewrite** each requirement so that it is:
   - **atomic**: one need; split where "and", "or", "as well as" join two needs, never inside one condition ("returned and below the limit") or one choice ("by card or invoice");
   - **unambiguous**: no "fast", "easy", "user-friendly", "etc.", "if possible", "as appropriate";
   - **testable**: someone could write a test that passes or fails;
   - **free of solution** unless the solution is a real constraint;
   - **traced**: its source, and the business requirement it serves or the duty (law, contract, standard) it meets.
   Give IDs in the library's format: `BRQ-<FEAT>-<nn>` for business requirements, `StR-<FEAT>-<nnn>` for stakeholder requirements, `REQ-<FEAT>-<nnn>` for functional and transition requirements, `NFR-<FEAT>-<nnn>` for non-functional ones; one requirement has one ID, kept by every later document. A time limit inside one behaviour stays with that `REQ-`; one that holds for several is an `NFR-`. Assumptions get `AS-<nn>`, constraints `CON-<nn>`. `BR-` is kept for business rules and is never used for a requirement.
6. **Analyse the set**, not only each line:
   - conflicts: two requirements that cannot both hold; say who has to decide;
   - duplicates and near-duplicates;
   - gaps: walk the process (`xnm-business-process-model`), the life cycle of each main object (`xnm-state-machine-model`) and create / read / change / remove / list for each entity (`xnm-domain-model`), and note what no requirement covers;
   - orphans: a solution requirement that serves no business or stakeholder requirement and meets no duty is either missing its reason or is not needed.
7. **Verify and validate.** Verify: each requirement meets the quality rules of step 5. Validate: each one, if delivered, moves a business requirement or meets a duty, and its stakeholder confirms it. An assistant can verify; only the stakeholders validate. Mark every requirement `Draft`, `Verified` or `Validated by <name, date>`; never mark one validated on a person's behalf. Validated says the need is right, not that it will be built: that is `Agreed in v<n> by <who decides>`. Changed text goes back to `Draft`; what no longer holds is `Deprecated <date, reason>`.
8. **Prioritise** with the method the team already uses, or Must / Should / Could / Won't this time. What law or contract asks for is Must and is not ranked. Among the rest, a set in which everything is Must is not prioritised: ask what would be cut first.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-01 | Every requirement has an ID, a kind, a source and a status | M |
| REQA-02 | Every requirement is atomic and testable; vague words are replaced by a measure or raised as a question | M |
| REQA-03 | Every solution requirement traces up to a stakeholder or business requirement, or to a named duty | M |
| REQA-04 | Every business requirement has a measure and a target | M |
| REQA-05 | Conflicts are listed with the person who decides, not resolved silently | C |
| REQA-06 | Assumptions and constraints are listed apart from requirements | m |
| REQA-07 | No requirement was added that no source supports; proposed additions are in the gap list, marked as proposals | C |
| REQA-08 | Out of scope is written down | M |
| REQA-09 | Nothing is marked validated or agreed without a named person and a date | C |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Vague | "Refunds should be fast." | "REQ-RFD-004 The system shall send the refund to the payment provider within 60 s of approval. Source: ops lead, workshop 12 Jan. Serves BRQ-RFD-01." |
| Compound | "The agent can approve, refuse and comment on a refund and the customer is told." | Four requirements: approve, refuse with a reason, add a comment, notify the customer of the outcome. |
| Solution as requirement | "Add a dropdown of refusal reasons." | "The agent shall record one reason for a refusal from a list the team maintains." The dropdown is noted as a design idea. |
| Invented | A requirement for partial refunds that no source mentions. | Gap list: "No source says whether part of an order can be refunded. Proposed: yes, by item. Head of operations decides." |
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
| ID | Kind | Statement | Source | Owner | Settle by |

## Conflicts, gaps and open questions
| # | Type | What | Proposed | Who decides | Until |

## Design ideas and project tasks noted (not requirements)
```
Export the tables to Excel when the team needs to track them. Suggest the next model to build, and `xnm-spec-writer` once a design exists.

---

## File: `references/business-case.md`

# Is it worth it, and can it be done?

Read for a business case, a feasibility study, or "should we do this at all". It prepares a decision; the sponsor takes it, and finance owns the figures. Direction, position, price and what one customer brings: `xnm-ux-strategy`. Ranking many items: `xnm-prioritization`. How many people a problem touches, from product data: `xnm-behavior-analytics-review`.

## Method
1. **The decision:** what is to be decided, by whom, until when, and what money or time it releases. Often it is only the next step: then only that is released, with a rough range for the whole beside it and the result that would mean stop.
2. **The need, without the solution.** Whose problem, how large, since when, with evidence. "We have no app" is a missing solution.
3. **Options, at least three:** leave it as it is · the smallest that reaches the goal, also without software (a rule, a role, training) · the proposal; a larger one if somebody wants it. All are measured against the first. "As it is" is a forecast: volume grows, contracts end, people leave; not free, and not painted black.
4. **Must-haves first.** What an option has to fulfil is written down before the options are judged. One that fails is out, whatever else it offers. "As it is" stays as the yardstick even if it fails; it can then no longer be recommended.
5. **Can it be done?** For each option left:

   | Side | Ask |
   |---|---|
   | Technical | Does it exist, fit and carry the load? `xnm-technical-input-to-design` |
   | Data | Are they there, good enough, allowed for this use? `data-in-use.md` of `xnm-domain-model` |
   | Operation | Who runs it on an ordinary Monday, at the peak, when it fails? |
   | People | Do those who must work differently gain or lose? Who can do it, and has time? |
   | Law and contract | What has to be cleared, by whom? Flag it, do not conclude |
   | Time | What must be finished first? Which date is fixed, and why? |
   | Money | Is it there in the year it is needed, also for running it? |

   Status: yes, on condition, no, not known; with evidence. **No average:** one "no" that cannot be moved ends the option. "Not known" gets the smallest test that settles it, its upper cost, and beforehand which result means stop.
   **Buy, build or with a partner** is a choice between options, not a matter of belief. Ask of each: does it set us apart, or does everybody need the same (then rather buy)? How much of the *must-haves* does it meet unchanged; every change to a bought product comes back with each new version. Who can change a rule, how fast, at what price? Who holds the data, and how do we get out? Will we have people for it in five years? What if the supplier or partner ends it? A demonstration is no evidence; try your own odd cases.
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
A form saves 6 minutes in each of 20,000 cases a year: 2,000 hours. One hour costs 30, building it 90,000, running it nothing extra. All hours turned to use: 60,000 a year, in time and not in cash; the cost is covered after 1.5 years. The decision looks at three years, so 30,000 a year are needed: it holds only while at least half of the freed hours end a payment (overtime, temporary staff) or go into work worth as much. **Which of the two, and how many hours, is the question for the head of operations,** not the 6 minutes.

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
1. **Say the change in one line:** before → after, from when, why, asked by whom, source. "New refund policy" is no change; "refund up to 60 days instead of 30, from 1 March" is. A project that keeps a change log gives it an ID, `CHG-<nnn>`, in one count with the changes of the design.
2. **Follow the traces** from the thing that changes:
   - what **names** it: requirements, rules, steps, screens, texts, tests, manuals, contracts;
   - what **uses its result**: later steps, other decisions, reports, partners, bills, pay;
   - what **says the same elsewhere**: the same rule in another channel, country, form, spreadsheet or in people's heads;
   - what **assumed the old state**: limits, staffing, stock, deadlines, promises to customers;
   - what it **needs others to be able to do**: a payment provider, a partner, an old system. A change can fail on one thing that was never asked.
   Go on from each hit until nothing changes any more. Search all files for the ID that changes: that finds what names it. `trace_check.py` of `xnm-spec-traceability` shows only missing links, and an old test that names a changed requirement still counts there: list the change under `changes`, and let a test name it only once it was adapted. What has no ID is found by asking those who do the work.
3. **Look at each area once:** customers · roles, authority, workload · process and handovers · rules and controls · data, old records and reports · events and interfaces · screens and texts · law and contracts · support and training · measures and targets · other changes at the same time. Mark each: **touched** (shown) · **perhaps** (reason) · **looked at, not touched** · **not known** (who knows). An area left out in silence reads as "nothing".
4. **For each group of people:** what do they stop, start, do differently, keep? How many, how often? **What do they lose:** time, a say, income, routine, standing? What else changes for them in the same weeks? Averages over groups hide the one that carries the change. A group that must act so that the benefit comes, and gains nothing, is the largest risk.
5. **Cases already running.** For each open state (`xnm-state-machine-model`): old way to the end, new way from now, or by choice? Which date counts: application, event or decision? Who tells those concerned? Old records: move, keep, or mark?
6. **Rate by what happens,** not by a sum of points: **work or a right stops, or money, data or safety is harmed**, also a little and unnoticed · **work is done differently** · **to know about**. Beside it: can it be taken back, until when, how.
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
**For a meeting that decides:** the verdict, then the decisions, few enough for the time there is. For each: the choices with what each costs in money and for whom, the one you advise (always one, also when the data is thin: say so), who decides, and what happens if nobody does. Then the work by person, with the last day on which one can still turn back. No requirement list: that is for those who build, afterwards.

**For those who carry it out:** verdict first (accept, smaller, later or refuse, with the one thing that must be settled before), then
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
   **Pushing back** is an answer like the others: say what was understood, what speaks against it with its evidence, what it would cost others, and the other way to the same end. Before that look for what is right in it; "they use it wrongly" is a finding about the design. A number or a promise that is not there is not made up to win.
6. **Answer those who asked:** what was understood, what happens or not, why. No date nobody has promised. A clear no is better than "on our list". Tell them when it is there.

| Need (in their words) | Stated or guessed | Asked for | Who: people · firms · kind | What they do today | Decision, reason | Answer to them |
|---|---|---|---|---|---|---|

IDs and words of the original stay; a need that is taken on becomes a stakeholder requirement (`StR-`) with these requests as its source.

**Sources:** loud few, groups mixed, paying and free taken alike, and the request taken for the need: Des Traynor, "5 mistakes we all make with product feedback" (Intercom). The need behind a wish for a function: Sagan Schultz, "Building what customers need" (Linear, 2025). Steps and table are ours.

---

## File: `references/does-it-work.md`

# It runs. Does it do what it was for?

Read when a system, process or rule is in use and somebody asks whether it was worth it, why it does not bring what was hoped, or whether to keep, improve, replace or end it. One release of a digital product, from prediction to lesson: WF-14 of `xnm-design-workflows`. Reading usage figures: `xnm-behavior-analytics-review`.

## Three successes, never one
| | Question | Shown by |
|---|---|---|
| **Delivered** | Is what was agreed there? | Acceptance, tests |
| **In use** | Do those it is for work with it, as meant, for how many of the cases? | Records, watching; also what goes past it |
| **Worth it** | Has the result moved, for whom, and does it stay? | The measure of the business requirement |

"On time and in budget" says nothing about the third. The first broken link is where to look: used but no result is another problem than not used.

## Method
1. **What was promised?** Goal, value before, wanted value, by when, what must not get worse; from the business case or the requirement. Nobody wrote it down: agree now what counts, and call the outcome a description, not a success or a failure.
2. **Is it time?** In the first weeks figures often fall because people learn and old cases run on. Say from when on a judgement holds. Harm to people, money or data waits for no date.
3. **Compare honestly.** With before, and with what would have happened anyway: `without-a-split.md` of `xnm-ab-test-plan`. Look at groups, not only the average. Name what else changed. Can it not be told, say so.
4. **Go and look.** Lists kept beside the system, double entry, calls instead of clicks, everything under "other": each shows a need it does not meet, or a rule nobody follows. Do not forbid it before you know what it makes up for.
5. **Where is the cause?** Several may hold; each with evidence.

   | It lies in | Sign | Changing the system helps? |
   |---|---|---|
   | The solution | It cannot do it, is wrong, slow, hard to use | Yes |
   | What it is given | Data late or wrong | Only if it is the source |
   | What is around it | Rule, role, time, training, a bonus for the old way | **No** |
   | The goal | Used as meant, and the result does not follow | No: the assumption was wrong |
   | Outside | Market, law, season | No, perhaps another goal |

6. **Count again.** What it costs today in a year (running, support, work past it) and what it brings from now on. Money already spent is no reason to go on, and none to stop.
7. **Choose** among four, all measured from today:

   | | Right when | Beware |
   |---|---|---|
   | **Keep** | Does its job; more would bring little | Keeping is a decision too: with a date to look again |
   | **Improve** | The cause is known and can be changed for less than it brings | The tenth repair of the same place: compare with replacing |
   | **Replace** | The need stays, the thing cannot carry it (end of support, risk, cost of every change) | Copying the old one function by function. Start from what is used and why; the odd function nobody can explain may be a duty |
   | **End** | The need is gone, or something else meets it | Few users are not no users: who are they, and what do they do the day after? |

   If the cause lies around it, the first proposal is a rule, a role or training. For more than small sums: `business-case.md`.
8. **Before replacing or ending:** who and which other systems use it, also once a year · open cases and to what end they run · data: keep how long, who can read them, erase what · duties, contracts, notice · one last day, told early, and who helps afterwards · how to go back, until when. Both side by side: how long, and which one counts when they differ. Impact on people: `change-impact.md`.
9. **Decide and learn:** the owner decides. Write down which assumption held and which did not; the next case starts from it.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-34 | Delivered, in use and worth it are judged apart, each with evidence or "cannot be told" | M |
| REQA-35 | The result is compared with a value from before and with what else happened; no success is claimed from a goal set afterwards | C |
| REQA-36 | The cause is placed: solution, input, around it, goal, outside; the remedy fits it | M |
| REQA-37 | Keep and end were looked at like the others, from today on; money spent plays no part | M |
| REQA-38 | Before replacing or ending: dependants, open cases, data, duties, last day and way back are settled or open with an owner | C |

## Answer
Verdict in two sentences: which of the three successes holds, what to do. Then `| Promised | Before | Now | What else changed | How sure |`, the causes with evidence, the four choices with cost and what is lost, what must be settled first, who decides, when to look again.

**Example** (invented). "Delivered yes, in use half, worth it not yet. 9 in 10 new repairs are entered, but 4 in 10 are closed by phone, because the workshop is paid by closed jobs and the form takes 6 minutes at the end of a shift. A new system would meet the same bonus. Improve: three fields instead of eleven, and the head of the workshop decides on the bonus. Look again in ten weeks: below 2 in 10 by phone, or we were wrong about the cause."

**Sources:** that a result may be held back by the solution or by the organisation around it, and that ending it is one of the answers, is common ground in business analysis (IIBA, solution evaluation). Method, tables and checks are in our own words.

---

## File: `references/drawing-out.md`

# What nobody said: getting requirements out of people

Read when requirements are still in people's heads, work habits or old systems; when something seems to be missing; or when those involved want different things. How users live with a product: `xnm-user-interviews`. The plan of a workshop: `xnm-workshop-plan`. A heap of requests: `customer-requests.md`.

**Contents:** whom · which way · four kinds of silence · questions · written sources · hand it back · when they disagree · enough? · checks · answer

## 1. Whom, and who decides what
List by what they give, not by rank: who **decides**, who **knows** how it is done, who **has to live with it**, who can **stop** it (law, security, operations, a partner), who **was not asked**. For each open question one name decides, and up to which limit (money, scope, risk). Two names, or none: settle that first, it is cheaper than the requirement. Who decides is seldom who knows; ask both, apart.

## 2. The way follows from what is unknown
| Not known | Take | Not enough by itself, because |
|---|---|---|
| Goal, limits, what must not happen | One-to-one with those who decide | In a group they show unity |
| How the work is really done | Watch it: `contextual-inquiry.md` of `xnm-user-interviews` | People tell the rule, not the detour |
| Exceptions, rare cases | Go through 5 to 10 closed cases, odd ones among them, with those who handled them | Nobody recalls them in the abstract |
| Rules and duties | The text, then those who decide the doubtful cases | Text and practice drift apart |
| Something nobody has yet | A sketch or a rough model to react to, after the need is known | They then discuss the sketch. Show two that differ |
| Handovers, who does what | Both sides at one table, after talks one by one | Before that, the louder side writes the result |
| How many, how often | Records; a survey (`xnm-survey-design`) | Counts what is known; finds nothing new |
| Only the old system knows | Its screens, lists, reports, data and tickets | It also holds what nobody needs any more: ask what breaks without it |

In doubt start with a prepared one-to-one talk and add one way that does **not** rely on what people say. Change the way when: somebody fears for their job or the boss is there (alone, without names) · the subject is personal or dangerous (own time, no group) · nobody with the knowledge can be reached (a stand-in, marked as such, with the date by which a real one is asked).

## 3. Four kinds of silence
| Why it is not said | You notice | Do |
|---|---|---|
| **Goes without saying** for them | A word used as if everybody knew it; steps that jump | Play the newcomer: "What would I get wrong on my first day?" Ask what happens just before and after |
| **Cannot be put into words** | "You just see it" | Let them do it, or sort real cases into two heaps; then ask what parts them |
| **Is not said on purpose** | Sudden short answers, a look at the boss, "officially…" | Ask alone, about "other places", without names. Never press; note that something is open |
| **Is not known to them** | A quick guess, a wish instead of a case | Do not ask further. Try something, or look at data |

What nobody mentions although every such system needs it (cancel, correct, stand in for somebody, end of the year, leaving staff, evidence for an audit) goes to the gap list **as a question**, never as a requirement.

## 4. Questions that lead further
- "Tell me about the last one." Then: "And the last one that went wrong?"
- "What do you do when that is missing?" · "Who calls you when it is late?"
- "What would happen if we left this out?" If nothing: a wish or a habit.
- "What does it have to make possible?" for every solution they name. The solution is noted; it may be a real constraint.
- "How would you see that it is right?" gives the criterion.
- "Who would disagree with you?" gives the next talk.

Not: "Would you use…?", "Do you agree that…?", two questions in one.

## 5. Written sources
A document shows what somebody wanted at its date. Note version, owner, whether it is in force. **Rule, practice and system** side by side: where they differ, do not choose; the difference is the finding, and its owner says which one is meant.

## 6. Hand it back
Within a day or two, in your words with one worked example, asking **"what is wrong or missing here?"** and not "is this all right?". Keep apart: said (who) · seen · concluded by you. No answer is no yes: it stays `not confirmed`, with the date and what is built on it meanwhile.

## 7. When they disagree
First find out what kind it is; most disagreements are not about interests.

| Kind | Test | Way out |
|---|---|---|
| Word | Let each give an example of the term | Two terms; `xnm-domain-model` |
| Fact | "What would show who is right?" | Look it up; do not vote |
| Situation | "When is it like that?" | Both hold, each with its condition |
| Interest | What does each lose if the other gets it? | Ask for the reason behind the position; look for a way that serves both reasons, or trade: this now, that later |
| Value or power | The reasons are clear and still exclude each other | The one entitled decides |

Law, safety and people's rights are not traded, and not outvoted. A middle way that serves nobody's reason (21 days between 14 and 30) is no solution. **Taking it upwards** is a normal step: the question in one sentence, both positions so that each side would sign them, what each costs, what happens if nobody decides, until when. The loser's objection is recorded: `xnm-design-decision-record`. A side that is absent or weak has to be named by you; agreement in the room is no agreement of theirs.

## 8. Enough?
Go on while new talks bring new kinds of case, new roles or contradictions. Stop when every group that matters was heard, two in a row only repeat, the odd cases can be told from start to end, and what is open is either cheap to change later or has an owner. Hard to undo, or people can be harmed: one more source of another kind first.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-25 | Every open question has one person who decides it; those who have to live with the result were asked, or are named as missing | M |
| REQA-26 | What matters rests on two ways of finding out, one of them not a statement (seen, records, cases); else it is marked | M |
| REQA-27 | Said, seen and concluded are apart; nothing counts as confirmed because nobody answered | C |
| REQA-28 | A disagreement has its kind, both positions and who decides; no middle way was made up | C |

## Answer
Plan: `| Not known | Matters because | Who | Way | What it cannot show | By |`. Result: requirements as in `SKILL.md`; differences between rule, practice and system; disagreements `| Question | A says, because | B says, because | Kind | Who decides, until |`; who was not heard.

**Example** (invented). Three leads say returns are checked by two people. In 7 of 9 closed cases one person signed twice, at night. Rule and practice differ: nobody is on duty for the second check. Not written: "the system shall enforce two signatures", which would stop returns at night. Asked: "Is the second check meant for every return, or above an amount?" Head of operations, until Friday.

**Sources:** interviews among the most effective ways, methods such as sorting and thinking aloud less so, from few and unrepeated studies, so a hint and no law: Davis, Dieste, Hickey, Juristo and Moreno (2006), a systematic review of elicitation techniques. Watching finds what talks and workshops miss: Sporsem, Hatling, Tkalich and Stol, "Knowns and Unknowns" (arXiv 2301.10211), one case. Reasons behind positions: Fisher and Ury, *Getting to Yes*. The kinds of silence, the tables and the checks are our own arrangement.

---

## File: `references/how-much-analysis.md`

# How much analysis, and which model?

Read at the start of a larger analysis, when somebody asks which diagrams are needed, how detailed, what "ready" means, or how the analysis fits the way the team delivers. Method of each model: its own skill.

**Contents:** what it is for · which model · context · depth · way of delivery · keeping it alive · who does what · several departments · checks · answer

## 1. What is it for?
Write down who will do or decide what with the result. A document nobody acts on is not made, also if the template has a place for it. A duty to keep evidence (audit, contract) is a use; then make what it asks for, not more.

## 2. The question picks the model
| The question that is open | Model | Leave it out when |
|---|---|---|
| What belongs to it, and who and what is outside? | Context (below) | One screen, nothing outside |
| Who wants to reach what with it? | `xnm-use-case-model` | One role with one goal |
| Who does what in which order, where does it wait? | `xnm-business-process-model` | One person does it in one go: `xnm-interaction-flow-design` |
| What applies when? | `xnm-business-rules-decision-model` | One condition: a sentence |
| What do the words mean, what belongs to what, how many? | `xnm-domain-model` | Everybody means the same by few words |
| What may happen to it, and when? | `xnm-state-machine-model` | It has no status, or two and one way between them |
| Who talks with whom, and if no answer comes? | `xnm-sequence-model` | One system, no partner |
| Where do the data come from and go to? | `data-in-use.md` of `xnm-domain-model` | They are typed and read in one place |
| How well must it do it? | `xnm-nonfunctional-requirements` | Never wholly |

- Start with the question that could bring the rest down, not with the first line of the table. Two or three models are the rule. A second one of the same thing needs its own question.
- **A model is right when it can be told with real cases, not when its notation is.** A clean diagram can describe a process nobody has. Notation, logic and truth are three checks; the last is made by people who do the work.
- Pictures for those who have to agree, tables for those who have to be complete. If a table answers it, no diagram.
- Parts inside the system, services, databases and code are the work of engineering. What analysis brings: the outside parties, what is exchanged and in which words, who owns it, what has to hold if it fails.

## 3. Context: what is inside, what is outside
One box for the system; around it people in their roles and other systems; on each line **what goes over it**, and which way. No technology.
```mermaid
flowchart TB
  M(["Member"]) -->|"booking, cancellation"| S["Tool library: bookings"]
  S -->|"confirmation, reminder"| M
  V(["Volunteer at the desk"]) -->|"handed out, came back"| S
  S -->|"amount due"| P["Payment provider"]
  P -->|"paid, refused"| S
```
Then ask of each line: who owns the other end, can it change without us, what if it stays silent, what personal data go over it. And of what is **not** in the picture: who gets something by hand, by file, by phone? What is out is written beside it, with who does it instead.

## 4. How deep
Not the same for all. Go deeper **only where** one of these holds, and say which:
a mistake costs money, rights or safety · it is hard to undo (data moved, contract signed, promise made) · those who build are far away or bound by contract · it is new to all · many cases or rules meet.

| Depth | Enough when |
|---|---|
| A sentence and a talk | Easy to change, team sits together, done before |
| Sentence, example, criterion | The usual case |
| Table of all cases, or a model | Conditions, statuses, partners |
| Model tried with real cases, checked by a second person | One of the reasons above |

**Stop** when the next step can be taken without guessing, and more analysis would not change it. Then building a small part teaches more. **Go on** when two people read the same text in two ways, when an open question would change what is built first, or when "we will see later" concerns something that cannot be undone. Waiting has a price too: name both.

## 5. The way the team delivers
| | Small steps | Agreed beforehand | Mixed |
|---|---|---|---|
| Settled before the start | Goal, limits, what cannot be undone, qualities for all | The whole scope with criteria | The frame, the interfaces, fixed dates |
| Detail | Just before it is built, for the next piece | For all, before the contract or design | Fixed part for all, the rest piece by piece |
| Agreement | The product owner, piece by piece, with those concerned at the showing | Signature on a version | Both: say which part has which |
| What goes wrong | Nobody sees the whole; processes over several pieces break at the seams | Mistakes come to light late and dear | "Agile" with a fixed list, date and price |
| So | One picture of the whole that is kept true; the hard and the irreversible first | Try the risky part before signing | One list that says what is fixed and by whom |

It is chosen by how much is still unknown and what a change costs, not by taste. Law, a tender or a safety case may demand more on paper; that does not forbid small steps.

## 6. Keeping the set alive
- **A version that counts:** from an agreed point on, what holds has a number, a date and who agreed to what. Before it, change freely; after it, a change goes through `change-impact.md`.
- An ID is never used again. What no longer holds is **marked `Deprecated` with date and reason**, not deleted; changed text goes back to `Draft`; what rested on it is looked at. What replaced it is linked.
- **New detail or new scope?** Same goal, clearer: detail. Another goal, group or case: scope, and the owner says what goes out for it, or who pays with time or money.
- Assumptions, open questions and decisions stand in one list with owner and **date by which they must be settled**: before the first work that rests on them. An assumption past its date is a risk.
- **Words for what is open,** the same in all documents: *not decided* (somebody may settle it and has not) · *not known* (a fact; who could know it) · *not confirmed* (written, but those concerned have not said yes) · *assumed* (work already rests on it) · *proposed* (a value or answer to work with until somebody confirms it) · *TBD* (a figure to be set, and what it takes). They ask for different people; one word for all hides whom.
- Now and then go through it backwards: what has nobody asked about, built or tested since? Still needed?
- Links from goal to requirement to design to test: `xnm-spec-traceability` (its script takes `goals` and `serves`). Do links for what is risky, asked for as evidence or often changed; a complete table nobody keeps is worse than none, because it is believed.

## 7. Who does what
Ask by decision, not by title; titles differ. **Worth it, and in which order:** the product owner or sponsor · **what the need is, complete and without contradiction:** analysis · **how people use it:** design with research · **how it is built, what it costs:** engineering · **how we show it is right:** testers, from the first draft on · **which rule holds:** the owner of the rule. One person may hold several; then somebody else checks. A decision nobody holds is the first open question.

## 8. Several departments, or the whole organisation
Only when the question is where to invest, what is done twice, or who is hit by a change across departments:
1. **What must we be able to do?** 8 to 15 abilities, named by what they give ("decide on a claim"), without department, system or person.
2. **The way of the value:** from what sets a customer off to what they have in the end, 5 to 8 stages; beneath each the abilities it needs.
3. **Judge few:** for the stages that miss the goal, how good is the ability, with evidence, and what is missing: rule, people, information, system. No colours without evidence.
4. **Twice** is only a finding if both do the same for the same cases with the same demands; a difference in law or customers is a reason. Joining them costs those who lose their own way.
5. What several goals depend on goes first; then one process in depth: `gap-analysis.md` of `xnm-business-process-model`.

Reorganising is decided by those who lead. This gives them questions and evidence, no organisation chart.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-29 | Each model or document names the question it answers and who uses it; questions left without a model are named | M |
| REQA-30 | More depth than usual has its reason; what cannot be undone was not left at "later" | M; C for money, rights or safety |
| REQA-31 | Every line of the context says what goes over it and which way; what is outside says who does it | M |
| REQA-32 | After agreement nothing changes without a version, and nothing is deleted without a trace | M |
| REQA-33 | Each assumption and open question has an owner and a date before the first work that rests on it | M |

## Answer
Half a page: `| Question | Model or text | Depth, why | Who takes part | Used by, for | Ready when |`, what is left out on purpose and what that risks, the first step.

**Example** (invented). "Booking of tools, six people, one team, small steps. Needed: context, the states of a booking (cancelled while out? twice booked?), a table for late fees, because money hangs on it. No process diagram: one desk, two steps. No data model yet; it comes when repairs are added. First: the states, with three real bookings, on Tuesday."

**Sources:** a context diagram for everybody, with people and systems and without technology: Simon Brown, c4model.com. Choices that can and cannot be taken back: Jeff Bezos, letter to shareholders for 2015. The rest is practice, arranged by us; it claims no conformity with a standard.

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
| Process · use cases | Each step a system supports is part of a use case. If a person or an outside system does the step, that is its actor; what our system does by itself belongs to the use case that sets it off | A use case no step needs; the agent approves in one, the team lead in the other |
| Process · rules | Each decision names its rule or table; its outgoing lines are exactly the answers of the table | Table: approve, examine, refuse. Diagram: Yes, No |
| Process · data | What a step needs was made by an earlier step or comes in from outside; what is made is used | A check needs the income nobody asked for |
| Process · states | Each change of status is made by a step or event; the object ends in a state that fits the end of the process | Process ended, order still "Open" |
| Events · states | Each event has an answer in each state; a deadline has the same length everywhere | 14 days in the diagram, 10 in the rule |
| Rules · data | Each condition is a fact in the model, with the same unit and the same allowed values, known at the time of the decision | "Good customer" exists only in the rule |
| Rules · roles | Who may decide in the rule has the step; nobody approves their own request unless a source allows it | Limit for the team lead, but the step lies with the agent |
| States · data | Status values are the states, no more; what a state requires is mandatory there, not always | "Paid" without a date of payment; "On hold" only in the list of codes |
| How many · process | "None or many" in the data has its loop and its empty case in the process | Several refunds for one order, the process ends after the first |
| Sequence · process | Same order across parties; each message has its event; failures lead to a path that exists | The provider rejects, the process knows only success |
| Requirements · models | Each requirement a model should carry (step, rule, data, status) is found there, each exception of a model in a requirement or an open question | An exception everybody knows and nobody has written down |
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
