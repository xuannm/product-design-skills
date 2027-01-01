---
name: xnm-requirements-analysis
description: "Turn raw input into analysed requirements, from a brief, meeting notes, interviews, tickets or a list of wishes: classified, testable, traced, checked for conflicts and gaps. Also drawing out what stakeholders have not said and settling their conflicts, how much analysis and which models, customer requests by need, business case, the impact of a change, whether models agree, and whether a running system was worth it. Use before design or specification. Not for the screen-by-screen spec of a finished design (xnm-spec-writer), quality attributes alone (xnm-nonfunctional-requirements) or design from engineering documents (xnm-technical-input-to-design)."
user-invocable: false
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
