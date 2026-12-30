# xnm-requirements-analysis

> Turn raw input (a brief, meeting notes, interviews, tickets, a list of wishes) into analysed requirements: classified, testable, traced, checked for conflicts and gaps. Use before design or specification. Not for the screen-by-screen spec of a finished design (use xnm-spec-writer) quality attributes alone (use xnm-nonfunctional-requirements) or design from engineering documents (use xnm-technical-input-to-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Requirements Analysis

Use when the team has statements about what is wanted and needs requirements it can design, build and test against. This skill does the analysis; the models that support it are in the other skills of this plugin (`xnm-business-process-model`, `xnm-use-case-model`, `xnm-domain-model`, `xnm-state-machine-model`, `xnm-sequence-model`, `xnm-business-rules-decision-model`, `xnm-nonfunctional-requirements`).

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-requirements-analysis.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Project research
Look whether the project keeps research: in this conversation, its instructions, its files or their configuration. None: go on, without a question and without a word about it. Some: look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. How to look it up, word it and where it stands: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- Whatever exists: a brief, notes, transcripts, tickets, emails, an existing specification, a contract, a current-state process.
- Who asked for the work and who decides.
- Ask at most three questions, and only those whose answer changes the scope.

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
