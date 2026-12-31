# WF-12 Research to requirements

| Field | Value |
|---|---|
| ID | WF-12 |
| Purpose | Turn findings into needs, opportunities and proposed requirements that lead back to the evidence, and compare them with the requirements that exist |
| Use when | Findings or insights exist and somebody asks for requirements, for the decisions they support, or for what the design team should do next |
| Not when | Only notes exist and a direction for the design is wanted (WF-02); requirements are ready and a prototype is wanted (WF-03); only an entry in a research file is to be changed (`xnm-research-repository`) |
| Needs | IN-1 findings or insights, or the notes they come from, such as R1 of WF-02 or R7 of WF-14 |
| Also uses | IN-2 requirements, decisions and tests that exist; IN-3 the research files of the project; IN-4 the goals of the business; IN-5 the present design |
| Before the start | It is known for which product version and which users the findings hold. If not, say it is unknown and go on |
| Skills | `xnm-qualitative-analysis`, `xnm-research-synthesis`, `xnm-research-review`, `xnm-research-repository`, `xnm-prioritization`, `xnm-ideation`, `xnm-requirements-analysis`, `xnm-usability-test-plan` |
| Leads to | WF-03 to try a solution, with R6; WF-14 before the release, with R7; WF-07 when the design is settled, WF-10 when an agreed requirement has to change |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Brings the findings into one list with their evidence. Raw notes are analysed first, several studies are joined | `xnm-research-synthesis`; `xnm-qualitative-analysis` for one set of notes | IN-1, IN-3 | R1 findings with evidence IDs | every finding names its sources and what speaks against it | yes, the findings the request is about |
| S2 | Checks whether the findings carry a requirement | `xnm-research-review` | R1 | R2 verdict for each finding, with limits | findings that do not hold are set aside with the reason | only for those that lead to a "must" |
| S3 | Compares with what exists: supported, weak, contradicted, to be reconsidered, not there yet | `xnm-research-repository` | R1, R2, IN-2 | R3 state of requirements and decisions | no need that is covered already is listed as new | yes, if requirements exist |
| S4 | Names needs and opportunities and puts them in order | `xnm-prioritization` | R1, R2, IN-4 | R4 needs and opportunities in order | research and business reasons stand in different columns; no effort is invented | the first three |
| S5 | Finds at least two solutions for the first opportunities. Only if a way to solve it is wanted | `xnm-ideation` | R4, IN-5 | R5 alternatives with hypotheses | each says what would show it wrong | no |
| S6 | Writes requirements as proposals, with criteria | `xnm-requirements-analysis` | R3, R4, R5, IN-2 | R6 proposed requirements | each names its evidence or its other reason, describes a need and not a screen, and can be tested | yes |
| S7 | Says how one will see whether it helps people | `xnm-usability-test-plan` | R4, R6 | R7 plan for validation | each risky assumption has a check that can fail | only the riskiest |

## Branches
| If | Then |
|---|---|
| A finding contradicts an agreed requirement | Put both sides before the owner. Change nothing; the way to a change is WF-10 |
| A requirement has no research | Ask for its reason first. Law, contract or strategy may be enough |
| A finding holds only for some users | The requirement names them, and says what the others get |
| Evidence is weak and the harm would be great | Propose the check before the requirement |
| The findings name a solution ("users want a filter") | Go back to the difficulty behind it |
| The result is to be entered in project files | Show the changes and write after a yes |

## When something is missing
No requirements that exist: say that doubles could not be looked for. No version: call the requirement provisional. No owner: leave approval open. No evidence for a finding: keep it as an assumption, and write no requirement on it alone.

## Results
| Result | For whom | Made of |
|---|---|---|
| Proposed requirements with evidence and criteria | product owner, analyst | R6 |
| What research says about existing requirements and decisions | product owner | R3 |
| Needs, opportunities and alternatives | designer | R4, R5 |
| What to validate, and how | researcher, QA | R7 |
| Findings that were set aside, with the reason | team | R2 |

## People
The product owner approves, changes or rejects. Until then everything is proposed (`Draft`); afterwards `Agreed in v<n>` with name and date. Engineering gives effort, the business gives value. The researcher confirms that a finding is not stretched.

## Done when
Each proposed requirement leads back to evidence and forward to a criterion and a check, nothing exists twice, contradictions with agreed requirements are on the table, and the reader knows what to decide.

## If it goes wrong
Nothing can be derived: say which findings are missing and end with the questions. More than about ten requirements come out: go back to S4 and keep those that serve the first opportunities. New research arrives: repeat S1 to S3 for the findings it touches.

## Example
**English:** "Here are our nine findings on returns and the current requirement list. What should change in the list?"
**Vietnamese:** "Từ chín phát hiện về việc trả hàng này, danh sách yêu cầu hiện tại cần sửa gì?"

**Answer, shortened:** Three proposals, one conflict, two requirements without a reason. New: people must be able to see before paying who pays for the return (F2, F5; 6 of 8, moderate). Conflict: REQ-014 asks for a printed label, but five of six people under F3 had no printer; owner of returns decides. REQ-009 and REQ-017 rest on nothing we were given: is there another reason? Not taken over: F7, one person, old version. *Then the table with evidence, criterion and check.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
