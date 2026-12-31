# Conventions shared by every plugin

One set of names, IDs, levels and table layouts, so that the output of one skill can be read by the next and merged by `xnm-review-orchestrator`. `tools/check_repo.py` enforces the parts marked (checked).

## Identifiers

| Thing | Format | Example | Notes |
|---|---|---|---|
| Screen | `<AREA>-<nnn>`, matched by `^[A-Z]{2,5}-\d{2,4}` | `PAY-030` | The frame name in Figma starts with it; called ScreenID |
| Figma node | the `node-id` from the frame link | `12:345` | Always given with the file key or the link |
| String | the product's own StringID | `STR-PAY-014` | In the data files of `xnm-ux-writing` the column is `String_ID`, and `Key` identifies one position of a string |
| Requirement, light spec | `REQ-<FEATURE>-<nnn>` | `REQ-PAY-012` | Written by `xnm-spec-writer` |
| Requirement, V-model | `StR-`, `SysReq-`, `FR-<FEAT>-<SCREEN>-<nnn>` | `FR-PAY-HOM010-003` | One level per prefix |
| Any requirement ID | whole match of `\b(?:REQ|FR|NFR|SysReq|StR|BRQ)(?:[-_][A-Z0-9]{1,10})*[-_]\d{1,4}\b`, or the general pattern in `xnm-spec-traceability` when the prefixes are not known | `REQ-001`, `FR-12` | An ID never loses its prefix; references to standards (`ISO-9241-110`) are not requirement IDs |
| Use case | `UC-<FEATURE>-<nn>` | `UC-PAY-03` | |
| Business requirement | `BRQ-<FEATURE>-<nn>` | `BRQ-RFD-01` | Why the organisation does the work, with its measure |
| Business rule | `BR-<AREA>-<nn>` | `BR-RFD-03` | Kept in the rule catalogue of `xnm-business-rules-decision-model`. `BR-` always means a rule, never a requirement |
| Non-functional requirement | `NFR-<FEATURE>-<nnn>` | `NFR-SRCH-001` | |
| Check of a skill | `<GROUP>-<nn>` | `ACT-01` | A group belongs to one skill only (checked) |
| Check of a pack | `<TAG>-<GROUP>-<nn>` | `FIN-PAY-01` | Tags: `SAAS`, `FIN`, `ECOM`, `HLTH`, `TRVL`, `MOB`, `PROP`, `SMH`, `ROBO`, `PRV`, `LGL` (checked) |
| Assumption, constraint | `AS-<nn>`, `CON-<nn>` | `AS-03` | With owner and the date by which it is settled |
| Change | `CHG-<nnn>` | `CHG-014` | One count for design, requirements and rules |
| User story | `US-<FEATURE>-<nn>` | `US-RFD-02` | |
| Acceptance criterion | `AC-<FEATURE>-<nnn>-<n>`; of a use case or story `AC-UC-…-<n>`, `AC-US-…-<n>` | `AC-PAY-012-1` | The number of its requirement, then a count. An NFR has a verification instead |
| Finding | a running number within one report | `#7` | Becomes `id` when published |
| Study | `Q`, `I`, `T`, `S`, `P` and a number; `SES-<nn>` | `Q1`, `I3`, `P01` | Research question, interview question, task, screener question, participant, session |
| Research | `EV-`, `IN-`, `ND-`, `OP-`, `PR-`, `HY-`, `VA-` and a number | `EV-001`, `IN-07` | Evidence, insight, need, opportunity, principle, hypothesis, validation or prediction |
| Opportunity tree | `OC-`, `OP-`, `SO-`, `AS-` and a number | `OC-01` | Outcome, opportunity, solution, assumption |
| Decision | `DEC-<nnn>` | `DEC-012` | Written by `xnm-design-decision-record` |

An ID is never reused for something else, and never renumbered when an item is removed.

## Names of skills, packs and commands

Every name starts with `xnm-`, packs and commands included, so that a person finds the library in a long list of skills (checked). The rest of the name says what the skill makes or checks, in lower-case words joined by hyphens. A pack file that serves one skill has the full name of that skill.

## Levels

Three notations, one scale. The conversion table is generated into `xnm-review-orchestrator`, `xnm-review-publisher` and `xnm-heuristic-evaluation` (checked):

| Published level | Checklist skills and packs | Heuristic scale | UX writing review |
|---|---|---|---|
| Critical | C | 4 | Critical |
| Major | M | 3 | Major |
| Minor | m | 2 and 1 | Minor |
| Best practice | Best practice | – | – |
| Not reported | – | 0 | – |

**Best practice** is a problem that breaks no requirement and no criterion of the standard under review. It is a finding with a row in the table, counted apart and never presented as a failure of the standard.

Two things are not levels: **Risk** (1 to 3, in `xnm-ux-writing`) describes how much is at stake in a string before any review, **To verify** is a verification state of a finding, and a **Suggestion** in a writing review is a stylistic preference, not an error: it is never counted as a finding.

## Every problem is a finding

- Every problem seen in the material is a row in the findings table. A note, a remark below the table or a list "worth improving" is no place for a problem.
- One fault, one row. A second consequence of the same fault goes into the same row; two faults of one element are two rows.
- An observation is left out when no user can be named for whom the fix changes anything.
- Failures of the standard stand first, by level, and "Best practice" last, so that a longer table stays quick to read. An order that the user prescribes comes first; the rows of one item then follow this order.
- "None found" is allowed for an item only when nothing about that item appears anywhere in the report.
- **To verify** is only for material that is missing or unreadable. When the files show that a required element is absent, the gap is reported with its level.
- When the user prescribes a table, all findings go into it.

The text for the skills is generated by `tools/sync_skills.py` into every skill that has this section: `xnm-accessibility-review` and `xnm-spec-traceability`.

## The findings table

Every review skill reports findings in the same columns, in this order (checked):

`| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |`

A skill may add columns of its own between them (for example `WCAG`, `Principle`, `Harm`), never rename or drop one. "Where" names one screen and one element, and for the web the breakpoint. "Evidence" is something another person can check: a node, a measured value with its inputs, a spreadsheet row, a requirement ID, a quote.

`xnm-review-publisher` stores the same finding as: `id, rule_code, severity, screen_id, node_id, file_key, title, evidence, suggestion, confidence, verification, status`.

## Status words

| Word | Used for | Values |
|---|---|---|
| Finding verification | whether the finding is established | Confirmed, To verify |
| Finding status | the decision of the team after review | Accepted, Rejected (with reason) |
| Confidence | how the finding was established | Measured, Inferred |
| Requirement, use case | how far it is settled | Draft, Verified, Validated by <name, date>, Agreed in v<n> by <name, date>, Deprecated <date, reason> |
| Priority | what is wanted first | Must, Should, Could, Won't this time. A legal duty is Must and is not ranked |
| Obligation | the wording in a specification | Mandatory (shall): agreed for this version, whatever its priority; Recommended (should): may be left out. Never called a level |
| Business rule | whether it holds | proposed, in force, ended; with the dates and which date of a case counts |
| Not decided | somebody has the right to settle it and has not | with who decides and until when |
| Not known | a fact nobody here has | with who could know |
| Not confirmed, Unconfirmed | written down, and those concerned have not said yes | with whom to ask |
| Assumed | taken as true for now, work rests on it | `AS-<nn>`, owner, date |
| TBD | a figure still to be set | with what is needed to set it |
| Open question in a spec | a value the design does not give | `[TO CONFIRM: question]`, or `[TBD – who – by when]` in V-model documents |
| Pack applied | in every report | the packs named, or "no pack" |

## Files

- Reports are Markdown in the conversation unless the user asks for a file.
- Tables meant for a spreadsheet are Excel; the data files of `xnm-ux-writing` are UTF-8 CSV with BOM and fixed column names (its `schemas.md`).
- Nothing is written to a design file, a spreadsheet or a tracker without approval.

## A result for its reader
Every result goes from the conclusion to the evidence that carries it, what has to be decided and by whom, and what to do next. The reader changes order, length and words, never a finding or its level. The table is our own judgement, not a standard.

| Reader | Wants to | First | Later, or left out |
|---|---|---|---|
| Leads, product owners | choose or approve | verdict, risk, the choices with what each costs | method, the full list |
| Designers | change the design | what to change, where, why, and what comes first | the request repeated, general theory |
| Developers, testers | build and check | values, states, conditions, acceptance criteria | introductions, impressions |
| Researchers | trust it and use it again | finding, how sure, who was studied, evidence against it | advice that goes beyond the data |
| Legal, safety, compliance | confirm a risk | risk, source, market, what was not checked | a verdict that something complies |
| Not known | understand and go on | conclusion, then detail | a question about their role |

- **Length follows the job.** A question gets an answer, a quick look a short list, a report only what several people work from. A template is a store of parts: a part that is empty or changes nothing for the reader is left out.
- **Never left out, however short:** evidence, risks to safety, privacy or money, contradictions, what could not be judged.
- **Always left out:** an account of the work, stock phrases, a table for one or two points.

## Text shared by skills

The `## Industry`, `## The answer`, `## Project limits`, `## In real use`, `## Project research` and `## Level conversion` sections are generated by `tools/sync_skills.py`. Change them there. They stand in every skill, so that each works alone, and are read each time: keep them short.

## What is read when
- **Always:** names and descriptions. The first sentence says what the skill does, because a host may cut the rest.
- **With the skill:** `SKILL.md`: how to choose, the steps, the rules. At most 21,000 characters (checked); aim at half of that.
- **When a step needs it:** a file under `references/`, named in `SKILL.md` with the moment to read it. One file serves one need, so that nobody reads four areas to use one. Over 100 lines it begins with a line `**Contents:**` (checked).

## Labels for numbers and thresholds
A number in a skill is only as good as where it comes from. Every numeric value or threshold that a skill uses as a criterion carries one of four labels, in a table named "Where the numbers come from":

| Label | Meaning | Must give |
|---|---|---|
| **Standard** | A standard, a regulation or a law | The document and the clause or criterion number, and its level where it has one |
| **Research** | A published study | Author, year, title, and a link (a DOI where one exists) |
| **Platform** | A guideline of a platform owner | The guideline, a link, and the date it was read; "not re-read" where it was not |
| **Judgement** | Design experience or convention | Said plainly. It is a starting point to adjust to the product and its users |

Rules: a Judgement is never dressed as a Standard; a link is given only when it is known to be right, and a source that was not read again says so; a value that differs by market or product is `To verify`. A finding that rests on a Judgement value says so. Five skills carry the table so far (`xnm-color-system`, `xnm-states-and-feedback-design`, `xnm-motion-design-spec`, `xnm-typography-system`, `xnm-layout-grid-design`); the numbers in the other skills are not yet labelled.

## Three kinds of statement in a report
A report that mixes what a script proved, what the assistant judged and what a person must decide cannot be checked. Wherever a result draws on more than one of them, give each its own part, in this order:

| Part | Holds | How to read it |
|---|---|---|
| **Checked by machine** | The output of a script of the library, with the script's name and its input (`flow_check.py` on `machine.json`: 2 errors) | Reproducible: run it again and get the same. It proves structure only, and its limits are stated in the script |
| **Judged by the assistant** | Findings and proposals from reading the material against a skill's checks, each with its evidence and its confidence | An informed opinion. Check the evidence; a second reviewer may differ |
| **For a person to decide** | Open questions, conflicts, trade-offs, anything that needs authority, money, law or knowledge the material does not hold; each with an owner | Not resolved. The report must not read as if it were |

Rules: nothing moves from the second part to the first because it sounds certain; a script result is never reworded into a judgement ("the flow is fine") beyond what the script checks; an item with no owner in the third part is named as such. A check that a script lists as "not checked" goes into this part as not checked, with its reason; it is never left out or counted as passed. When no script was run, say "Checked by machine: nothing" instead of leaving the part out.

```
## Checked by machine
| Script | Input | Result | What it does not cover |
## Judged by the assistant
| # | Finding or proposal | Evidence | Confidence |
## For a person to decide
| # | Decision or question | Why it is open | Owner | Needed by |
```

## Mark on diagrams
Skills add no credit line to a user's report, specification or slide. The drawing scripts put the small mark `xnm` in a corner of a diagram only when the description says `"mark": true`. The source of each method is recorded in the footer of its skill file. Nothing is ever hidden in metadata.
