# WF-09 Build QA

| Field | Value |
|---|---|
| ID | WF-09 |
| Purpose | Find out where a build departs from what was agreed, who has to fix it, and how to see that it is fixed |
| Use when | Something is built, even in part, and has to be checked against design and criteria |
| Not when | There is only a design (WF-05); two versions of the design are compared (WF-10); only the look of a few screens, or only a UAT, is asked for (`xnm-design-build-parity`) |
| Needs | IN-1 the build: a link, an app or captures; IN-2 the design that counts |
| Also uses | IN-3 specification with acceptance criteria, and the QA checklist or test workbook in R6 of WF-08; IN-4 final texts and translations; IN-5 the last QA report |
| Before the start | Version of the build and of the design are known, or marked unknown in the report |
| Skills | `xnm-design-build-parity`, `xnm-browser-check`, `xnm-spec-traceability`, `xnm-accessibility-review`, `xnm-writing-review`, `xnm-review-publisher` |
| Leads to | WF-09 again for the retest; WF-10 when the design has to change; WF-14 around the release, with the faults in R6 that ship |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Pairs build and design, and says what the evidence allows: picture, running build, or real device | `xnm-design-build-parity` | IN-1, IN-2 | R1 pairs with the level of evidence | each pair has the same state, size and language, or the difference is noted; screens without a partner are listed | yes |
| S2 | Compares the look | `xnm-design-build-parity` | IN-1, IN-2, R1 | R2 visual differences | each one gives the expected and the actual value and its place | main screens |
| S3 | Tries behaviour and states against the criteria. Only with a running build | `xnm-spec-traceability` for which criterion belongs where; `xnm-browser-check` for a page on this computer or a test address; otherwise a person tries it | IN-1, IN-3, R1 | R3 result per criterion | each is passed, failed or not checked, with what was done and what was seen | main task and its failures |
| S4 | Checks accessibility | `xnm-accessibility-review`, with the measurements of `xnm-browser-check` where the page can be opened | IN-1, R1 | R4 barriers | what needs the code or a screen reader is named as not checked, unless it was | main task |
| S5 | Checks the texts, against IN-4 first | `xnm-writing-review` | IN-1, IN-4, R1 | R5 text findings | a wrong text and a text that could be better are kept apart | wrong texts |
| S6 | Joins the findings, sets level and owner, and says how to test again | `xnm-review-publisher`, its format of a finding | IN-5, R1, R2, R3, R4, R5 | R6 QA report | each finding has expected, actual, evidence, level, who fixes it (build, design or specification) and a condition for the retest | yes, critical and major |

## Branches
| If | Then |
|---|---|
| There are only pictures of the build | Judge look and text. Behaviour, focus and timing are "not checked", never "passed" |
| The picture is a photo of a screen | Compare layout and content only. Say that colour and size cannot be judged |
| The build follows a newer or older design | Settle first which version counts. Until then list the differences without blame |
| The design does not work in the build, such as a real name that is too long | Make it a design fault with an owner in design, and use WF-10 if other screens share it |
| A criterion has several parts and one could not be seen | The criterion is not checked as a whole. Name the part that was seen to hold and what would settle the rest |
| The difference was agreed during development | Ask for the source, record it with `xnm-design-decision-record`, and have the design follow |
| Somebody asks whether it can be released | A recommendation, with what has to be fixed first. The decision is a person's: name who takes it |
| People of the business try the build (UAT) | Prepare and report it with `uat.md` of `xnm-design-build-parity`; its defects join R6 under their IDs, ideas for the design do not |
| Fixes come back | Test their conditions and the neighbours that use the same part, not everything |

## When something is missing
No design for a state: check it against the specification, or report that nothing says how it should be. No acceptance criteria: compare with design and prototype, and call the result a comparison, not an acceptance. No access to the build: ask for captures, with a list of screen, state, size and language. No device: say what was seen in a simulator or a browser.

## Results
| Result | For whom | Made of |
|---|---|---|
| Findings: expected and actual, level, evidence, fix | developer, designer | R6 |
| State of each criterion | tester, product owner | R3 |
| What was not checked and why | everybody | R1, R3, R4 |
| Checklist for the retest | tester | R6 |

## People
Developer and designer go through the critical and major findings together. The product owner decides what may ship with a known fault. The report recommends. It does not release.

## Done when
Each pair and each criterion is passed, failed or not checked, each failure has an owner and a condition for the retest, and nobody can read "not checked" as "fine".

## If it goes wrong
The build changes during the check: note the version of each finding and check the critical ones again. A finding cannot be repeated: keep it with the circumstances, marked "to verify". There are more differences than anyone can fix: look for the shared cause, such as one component or one token.

## Example
**English:** "The new search is on staging. Does it match what we designed?"
**Vietnamese:** "Dev vừa gửi ảnh chụp bản build, so với thiết kế giúp mình xem lệch chỗ nào."

**Answer, shortened:** (to the first request) Nearly, but one thing should stop the release: with no results the page stays blank. The design shows a message and "Clear filters" (SRC-030). Expected and actual are in row 1. Retest: search for a word that finds nothing, with and without a filter. Two more need a fix: the old label "Go" and a filter that closes on every choice. Checked in a desktop browser. Not checked: phones, and any use with a screen reader. *Then the report and the criteria.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
