# WF-07 Design to specification

| Field | Value |
|---|---|
| ID | WF-07 |
| Purpose | Turn a finished design into a document that developers build from and testers test against |
| Use when | The screens are settled and the behaviour behind them has to be written down with requirements, states and acceptance criteria |
| Not when | The flow still changes (WF-06); a specification exists and only has to be packed for developers (WF-08); one design system component is meant (`xnm-component-spec`) |
| Needs | IN-1 the design: Figma frames or exported screens, such as R7 of WF-13 |
| Also uses | IN-2 requirements; IN-3 prototype or interaction notes; IN-4 an existing specification and its rules for IDs; IN-5 states known so far: R1 of WF-13, R5 of WF-03 or R4 of WF-04; IN-6 texts with IDs and notes on accessibility: R2 and R6 of WF-13; IN-7 the file of the flows, if the feature was drawn as flows with rules and criteria |
| Before the start | It is known which version of the design counts. If not, take the newest and mark it |
| Skills | `xnm-design-baseline`, `xnm-use-case-writer`, `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder`, `xnm-spec-writer`, `xnm-spec-traceability`, `xnm-figma-production` |
| Leads to | WF-08 to hand it over, with R5 and R6; WF-10 when something changes later |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists the screens and components and fixes the version | `xnm-design-baseline` with Figma; otherwise a numbered list of the pictures | IN-1 | R1 screen inventory | every screen has an ID, and it is said what is in and what is out | yes, the list |
| S2 | Writes the paths across the screens. Only if several roles or paths meet | `xnm-use-case-writer` | IN-2, IN-3, R1 | R2 use cases | every screen lies on a path or is named as left over | no |
| S3 | Sets the states of each screen and how one leads to the next | `xnm-states-and-feedback-design` | IN-1, IN-3, IN-5, R1, R2 | R3 state matrix | loading, empty, error and recovery are each drawn, not needed with a reason, or missing | main screens |
| S4 | Looks for cases nobody drew | `xnm-abnormal-case-finder` | IN-1, R1, R2, R3 | R4 missing cases | every critical case has a proposal, marked for confirmation | critical ones |
| S5 | Writes requirements, interaction rules and acceptance criteria | `xnm-spec-writer` | IN-1, IN-2, IN-3, IN-4, IN-6, R1, R2, R3, R4 | R5 specification with open issues | each requirement holds one behaviour and can be passed or failed, each control says how it is named and used without a pointer, and no value stands there that the material does not give | yes, for the main path |
| S6 | Checks the coverage in both directions | `xnm-spec-traceability`; with IN-7 `flow_specs.py` of `xnm-figma-production`: `trace` for the links, `handover` for what is missing | IN-2, IN-7, R1, R5 | R6 traceability matrix | each requirement has its target, each screen its requirement, and gaps are listed by ID | gaps only |

## Branches
| If | Then |
|---|---|
| There are no requirements | Read them from the design, mark each as inferred, and have the product owner confirm them |
| The requirements are raw notes | Order them first with `xnm-requirements-analysis` and use the result as IN-2 |
| The design contradicts a requirement | Write neither as the truth. Make it an open issue with both places and who decides |
| A requirement has no screen | Ask whether it needs one. An email, a log or a rule is a target too |
| A critical state is missing in the design | Send it back to the designer. The specification may propose it, not decide it |
| Nobody has looked at accessibility yet | `xnm-accessibility-review` on the main screens before S5. What it finds in the design goes back to the designer, what concerns the build into the requirements |
| The project keeps research | Requirements name what they rest on, by ID. "Assumption" is a valid entry; the riskiest go to the open questions |
| A specification exists | Keep its IDs and its form, and write only what is new or different |
| The project has formal requirement levels | Use the V-model mode of `xnm-spec-writer`, and give every requirement its parent |

## When something is missing
Exported screens instead of Figma: work from the pictures and say that components, sizes and hidden states were not read. No interaction notes: describe only what the screens show, and turn the rest into questions. No time limits, amounts or rules: write "to confirm" with the role that knows. No texts file: list the texts as they stand on the screens.

## Results
| Result | For whom | Made of |
|---|---|---|
| Screen specifications with requirement IDs | developer | R1, R5 |
| State matrix and interaction rules | developer, tester | R3, R5 |
| Acceptance criteria | tester | R5 |
| Traceability matrix | product owner, tester | R6 |
| Open issues, each with who answers | the people named | R4, R5, R6 |

## People
The product owner confirms requirements that were inferred from the design. The engineer answers the points marked "to confirm". The specification is ready for review after S6, and approved only when a person says so.

## Done when
Each screen has its requirements, states and criteria, a tester can decide pass or fail without asking the designer, the matrix shows no unexplained gap, and every unknown value is an open issue.

## If it goes wrong
The design changes while the specification is being written: finish the settled screens and compare the versions (WF-10). Most points end as "to confirm": the design is not ready, so hand over the questions first. The matrix shows requirements nobody asked for: ask the product owner before they stay.

## Example
**English:** "The design for gift cards is done. The developers need it in writing by next week."
**Vietnamese:** "Thiết kế xong rồi, giúp mình viết tài liệu mô tả màn hình và tiêu chí nghiệm thu cho dev và tester."

**Answer, shortened:** The specification covers five screens with 18 requirements. Three points block the build: what happens when a code is entered twice, how long a card is valid, and who sees the balance. None of them is in the design. One contradiction: the requirements allow several cards per order, screen GFT-030 has room for one. Example: "REQ-GFT-007 When a code was already used, the system shall refuse it and leave the total unchanged." It is inferred and waits for the product owner. *Then the specification and the matrix.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
