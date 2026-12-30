# WF-08 Developer handoff

| Field | Value |
|---|---|
| ID | WF-08 |
| Purpose | Check that an approved design can be built, and give developers one place from which to build it |
| Use when | The design is agreed and development is about to start |
| Not when | The behaviour is not written down and the feature is more than a small change (WF-07 first); the question is whether the design is good (WF-05); something is already built (WF-09) |
| Needs | IN-1 the design that was agreed on |
| Also uses | IN-2 specification or requirements; IN-3 prototype; IN-4 design system; IN-5 final texts and translations: R2 of WF-13; IN-6 what is known about accessibility: R5 and R6 of WF-13; IN-7 the file of the flows, if there is one |
| Before the start | There is a record of who approved the design. If not, prepare the package and leave its status open |
| Skills | `xnm-design-baseline`, `xnm-browser-check`, `xnm-design-system-lint`, `xnm-abnormal-case-finder`, `xnm-accessibility-review`, `xnm-spec-traceability`, `xnm-writing-review`, `xnm-figma-production` |
| Leads to | WF-09 when a build exists, with the QA checklist in R6; WF-14 before the release; WF-10 when the design changes after this |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Fixes the version that is handed over | `xnm-design-baseline` | IN-1 | R1 baseline record | version, screens and open comments are listed, and the approval has a name or is marked missing | yes, version and screens |
| S2 | Checks components and tokens. Only if the design file can be read | `xnm-design-system-lint` | IN-1, IN-4, R1 | R2 departures from the design system | each departure is to be fixed, meant as new, or accepted for now | no |
| S3 | Checks that states, interactions and accessibility are defined | `xnm-abnormal-case-finder`; `xnm-accessibility-review` unless IN-6 covers this version; `xnm-browser-check` when a prototype goes with the package; with IN-7 dead ends, rules without a test and open questions by `flow_specs.py handover` of `xnm-figma-production` | IN-1, IN-2, IN-3, IN-6, IN-7, R1 | R3 missing states, behaviour and barriers | each critical case and each barrier that stops a task is drawn, written in IN-2, or a question with an owner | critical ones |
| S4 | Checks that specification and design say the same. Only if IN-2 exists | `xnm-spec-traceability` | IN-2, R1 | R4 coverage and contradictions | every contradiction names both places and who decides | no |
| S5 | Lists what has to be delivered as a file: icons, pictures, sounds, fonts, texts | no skill: read from the inventory in R1; `xnm-writing-review` compares translations that came back with the texts that were sent | IN-1, IN-5, R1 | R5 asset list | each asset is there with its format and place, or missing with who delivers it; no text is missing in a language that is released | missing ones |
| S6 | Puts the package together: links, notes for the build, dependencies, checklist for QA | no skill: gathered from R1 to R5, with links to IN-2 and no second specification; with IN-7 the test cases come from `flow_specs.py tests` | IN-2, IN-3, IN-7, R1, R2, R3, R4, R5 | R6 handoff package with its readiness | a developer who was not there finds the version, the behaviour, the assets and the open points, and readiness is one of three: ready, ready with named gaps, not ready | yes, one page |

## Branches
| If | Then |
|---|---|
| There is no specification | For a small change, the prototype and notes on behaviour in R6 are enough. For more, do WF-07 first |
| A critical state is missing, or a requirement has no screen | Back to the designer, by name if there is one. Do not leave it to the developer to invent |
| A hard-coded value or an unknown component is found | Name both values and ask the owner of the design which one is meant. The approval may have been given to either, so neither is right until a person says so. Work on everything else can start. Change the file only after a yes |
| Design and specification disagree | Say which one counts only if a person has decided it. Until then that screen is not ready |
| A translation is missing or was never checked | Name language and texts as a gap. Hand them over as `localization.md` in the references of `xnm` says. "All texts are there" is no statement that they are right |
| Development has already begun | Hand over screen by screen, the ones without open points first |
| The design changed after the approval | Name the difference and ask whether the approval still holds, with WF-10 if it is more than one screen |

## When something is missing
No approval on record: name who has to give it. Only exported screens: leave out S2 and say that tokens and components were not checked. No final texts: mark the texts on the screens as not final. No contact in engineering: list the dependencies by role. No acceptance criteria: write the QA checklist from the visible behaviour and mark it as a proposal.

## Results
| Result | For whom | Made of |
|---|---|---|
| Handoff package with readiness | developer | R6 |
| Notes for the build: components, tokens, behaviour | developer | R2, R3, R6 |
| Asset list | developer | R5 |
| References to states and behaviour | developer, tester | R3, R4 |
| QA checklist | tester | R6 |
| Open dependencies, each with who settles it | engineering, product owner | R3, R4, R5, R6 |

## People
The design lead or the product owner approves the version before the handoff. An engineer looks at R6 and says what is unclear. That conversation is part of the handoff, not a formality after it.

## Done when
One version is named, each state is drawn, written or asked for, each asset is there or has an owner, and the first screen can be built without a question to the designer.

## If it goes wrong
The package comes out as not ready: hand over the ready screens, with a list of what the others wait for. Developers ask the same thing twice: the answer belongs into the specification, not into a chat. An asset cannot be delivered in time: agree on a placeholder and note its replacement.

## Example
**English:** "The profile redesign got the go from Kim. Get it ready for the developers, please."
**Vietnamese:** "Kim đồng ý bản hồ sơ cá nhân mới rồi. Gom hết những gì dev cần để thứ Hai họ bắt đầu làm."

**Answer, shortened:** Ready with two gaps: eight of nine screens can be built now. Gap 1: PRF-040 has no state for a picture that is too large (designer). Gap 2: the icon for "verified" exists only as a bitmap (brand team). You say that Kim approved it. I found no note of it in the file, so please add the link. For the build: the list on PRF-020 uses the existing component, and only the header is new. *Then the package with links, the asset list and the QA checklist.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
