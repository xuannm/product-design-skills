# From research to a design decision

Read with `xnm-research-repository`, or in workflow WF-12. The first steps (evidence to insight to need) stand in `xnm-research-review`; this page begins where the design begins.

## The chain
| Step | Says | ID | Made with |
|---|---|---|---|
| Insight | why something happens, for whom | IN- | `xnm-research-synthesis`, checked with `xnm-research-review` |
| Need | what people have to get done, no solution | ND- | `xnm-persona-jtbd` |
| Opportunity | a need chosen because helping there would matter most. In an opportunity tree both stand on one level | OP- | `opportunity-tree.md` in the references of `xnm-discovery-plan`; ranked with `xnm-prioritization` |
| Principle | what a good solution here always does, so that two solutions can be compared | PR- | this page |
| Hypothesis | if we …, then …, because …; wrong if … | HY- | `xnm-ideation` |
| Requirement | what the product must do | as in the project, or `REQ-` | `xnm-requirements-analysis`, `xnm-spec-writer` |
| Solution | one way to do it, beside others | the screen or concept | the design skills |
| Acceptance criterion | how one sees that it is built as meant | with the requirement | `xnm-spec-writer` |
| Validation, result | how one sees that it helps people; written before a release, it is a prediction | VA- | `xnm-usability-test-plan`, `xnm-ab-test-plan`, `xnm-ux-metrics-heart`; `prediction-and-result.md` in the references of `xnm-design-decision-record` |

Use the project's own IDs and words where it has them. Each entry names the one it rests on (`Based on`). Steps may be left out when nobody needs them: insight → requirement → criterion is enough for a small change. Do not fill a chain for its own sake.

**An example (invented).** EV-041 "I ring them first, the page was wrong twice" (P2) and EV-044, EV-052 → IN-07 Members who once came for nothing check by phone → ND-03 Be sure before setting out that the tool is there → OP-02 Make the page something one can rely on → HY-04 If the page shows when a tool was last checked, fewer people ring; wrong if these calls do not fall more than calls about other things → REQ-TOOL-012 (proposed) The tool page shows the time of the last check → criterion: the time is never older than the last loan → VA-02 calls about availability for each 100 loans, four weeks before and after, set against calls about other things in the same weeks. Before and after alone would only be described, not credited to the change (`xnm-ab-test-plan`).

## New research meets requirements that exist
Look before writing a new one: same user, same situation, same result means it is there already, perhaps in other words. Then add the evidence to it.

| State | When | Do |
|---|---|---|
| Supported | the evidence says it, for the same users and version | add the evidence ID |
| Weak | one voice, another group, an old version, only a wish | name what is missing |
| Contradicted | the evidence says the opposite | both sides, who decides; change nothing yourself |
| To be reconsidered | the need holds, but the requirement prescribes a solution that the evidence does not carry | propose the need as wording |
| No research | no evidence is named | not wrong: law, contract, technology and strategy are reasons too. Ask for the reason |

The status is one of: proposed, under review, approved, rejected, superseded, or the words of the project. An assistant enters only "proposed".

## Ranking opportunities
Side by side, not as one number: effect on people · how sure (from research) · how many are concerned · how bad when it happens · which groups, above all those shut out · fit with the strategy (from the business, in a column of its own) · risk · effort, only if somebody responsible has given it · what it costs not to know. Strong effect and weak evidence: find out first, cheaply. If a list with one order is wanted, `xnm-prioritization`.

Tools, when they fit: a tree outcome → opportunities → solutions → assumptions → tests when several needs or solutions compete (`opportunity-tree.md` in the references of `xnm-discovery-plan`); "How might we" to open a need for ideas; an assumption map (how sure against how bad if wrong) to choose the first test; a decision log always.

Keep at least two solutions for an important opportunity until something speaks against one. A participant's wish is one possible solution.

## A decision worth keeping
Decision · date · who decided · based on (IDs) · what else was considered · what spoke against it · what would make us open it again. Full form: `xnm-design-decision-record`. A decision without research is recorded as such, not dressed up. What an existing design rests on: `evidence-for-design.md`.

## What each reader needs
| Reader | Give |
|---|---|
| Lead, manager | One page: what we know, what to decide, what it risks, how sure, what is open, what further research would buy. Slides: `xnm-findings-presentation` |
| Researcher | Method, people, register, code book, matrix, limits, what to ask next |
| UX designer | Insight cards, needs, opportunities, changes to persona and journey, hypotheses |
| UI designer | What has to be seen first, what must be readable where, words people use, states that were missing. No look prescribed by research |
| Product owner, analyst | Requirements with evidence and status, criteria, decisions, assumptions |
| QA | For each requirement: situation, people, what must happen, what research saw go wrong; table evidence → requirement → test, with `xnm-spec-traceability` |

Make what was asked for, filled with the material. No empty templates, no set of six documents for one question. File formats as far as tools for them are there; otherwise the content in a form that can be pasted, and a word about it.

## Screens
If a design is connected: link a finding to file, page, frame and node ID, and write what was seen there and when. "Probably on the settings page" is an assumption and is marked. Nothing is changed in the design file without a yes.

## Before something leaves the project
Who may read it? Are people recognisable from the job, the place and the story together? Does a quotation give somebody away? Is consent there for this use? Take out what the reader does not need. Real material never goes into examples, public pages, tests or other projects.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
