# WF-10 Change and impact

| Field | Value |
|---|---|
| ID | WF-10 |
| Purpose | Find out what a change touches, update only that, and know what to test again |
| Use when | A requirement, an API, a text or a design has changed, or is about to, and other work already rests on it |
| Not when | Nothing exists yet that could be affected (WF-01 or WF-03); only the list of differences is wanted (`xnm-design-change-log`) |
| Needs | IN-1 the change: request, new version, message, or R6 of WF-14; IN-2 what exists: requirements, designs or specification |
| Also uses | IN-3 the version before the change; IN-4 traceability matrix or test cases; IN-5 texts and translations; IN-6 the file of the flows, old and new, if there is one |
| Before the start | It is clear whether the change is decided or only considered. If not, treat it as considered and update nothing |
| Skills | `xnm-design-baseline`, `xnm-technical-input-to-design`, `xnm-requirements-analysis`, `xnm-design-change-log`, `xnm-spec-traceability`, `xnm-abnormal-case-finder`, `xnm-prioritization`, `xnm-design-decision-record`, `xnm-figma-production` |
| Leads to | WF-03 or WF-04 for a new way through the task, WF-13 for changed or added screens, WF-07 for the specification, WF-09 for the retest, each with R5 |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Fixes the state before the change | `xnm-design-baseline` with Figma; otherwise a list of files and versions | IN-2, IN-3 | R1 baseline | every document has a version, or is marked unknown | yes, a list |
| S2 | Says exactly what is different | by kind: `xnm-technical-input-to-design` (API), `xnm-requirements-analysis` (requirement), `xnm-design-change-log` (design and its texts; other texts are compared by their IDs), flows with `flow_specs.py compare` of `xnm-figma-production` | IN-1, IN-3, IN-5, IN-6, R1 | R2 change list | each change has an ID, the old and the new value and a source, and new wording is apart from new behaviour | yes |
| S3 | Follows each change to requirements, screens, states, components, texts and tests | `xnm-spec-traceability`; with IN-6 `flow_specs.py trace` and the ID of the rule, screen or branch | IN-2, IN-4, IN-6, R1, R2 | R3 impact matrix | each change has its affected items, or "none found" with where it was looked for | screens and requirements |
| S4 | Looks for situations the change makes possible. Only if behaviour changes | `xnm-abnormal-case-finder` | IN-2, R2, R3 | R4 new cases | each critical new case has a proposal or a question | critical ones |
| S5 | Orders the updates and says what to test again | `xnm-prioritization` | R2, R3, R4 | R5 update plan and regression checklist | each affected item has an action, an owner, a place in the order and a check, for a prototype its scenarios; what stays untouched is named | yes, the first steps |
| S6 | Records the choice. Only if there was more than one reasonable answer, or an earlier decision is overturned | `xnm-design-decision-record` | R2, R3, R5 | R6 decision record | a named person has decided, or it says "not decided" | no |

## Branches
| If | Then |
|---|---|
| The change is only considered | Do S1 to S5, give the size of the impact, and stop before any update. End with the question for the person who decides, and the first step after a yes |
| There is no version from before | Rebuild it from the design and the documents, mark it so, and take a baseline now |
| There are no links between requirements and screens | Build them for the affected part only, from names and content, marked as inferred |
| Only words changed, not behaviour | Leave out S4. The changed texts, their fit, and a list of the translations that have to be checked again are enough. New wording comes from `xnm-ux-writing`; the file for the translation from `xnm-writing-review`. Say that the translations themselves were not looked at |
| A rule, right, price, duty or role changes | In S3 also `change-impact.md` of `xnm-requirements-analysis`: cases already running, old records, who loses what, from which date it counts |
| The change contradicts another requirement | Stop at that point, show both, and name who decides. The rest goes on |
| Part of it is already built | List it apart, with what the developers have to undo or migrate |

## When something is missing
No reason for the change: write "reason not recorded" and ask, never guess. No test cases: write the regression checklist from the affected screens. A file that cannot be opened: list it as not checked, not as unaffected. No owners: name roles.

## Results
| Result | For whom | Made of |
|---|---|---|
| Summary of the change | everybody | R1, R2 |
| Impact matrix with affected files | team | R3, R4 |
| Updates in order | designer, writer, developer | R5 |
| Regression checklist | tester | R5 |
| Decision with its reason | whoever asks later | R6 |

## People
The owner of the change confirms R2 before others start to update. The product owner decides if scope or date moves. An approval given before the change does not cover the parts it touches.

## Done when
Each change is followed to its end or to a named gap, each affected item has an update and a check, the untouched parts are named, and nobody has to start over.

## If it goes wrong
The impact is larger than the change is worth: say so with the matrix, and offer the smaller version. New effects show up during the update: add them to R3 and check S5 again. A second change arrives: give it its own ID, and follow both where they meet.

## Example
**English:** "Engineering changed the delivery API: slots can now expire. Which of our screens are affected?"
**Vietnamese:** "Yêu cầu vừa đổi, khách được hủy đơn trong 24 giờ. Những màn hình và tài liệu nào phải sửa?"

**Answer, shortened:** (to the first request) Three of eleven screens, one requirement and two texts are affected. New behaviour: a slot can run out while the customer is paying. No screen shows that today, so DLV-030 needs a new state. That comes first. REQ-DLV-006, "the slot is kept until payment", is no longer true. Open: how long is a slot held? The new document does not say (engineering). Not affected: address, basket, account. *Then the matrix, the order of updates and the regression checklist.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
