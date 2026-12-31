---
name: xnm-design-change-log
description: "List what changed in a Figma design between two baselines and record, for each change, what, where, why, who asked and what it affects. Use after a new baseline, before release notes. Not for freezing the design itself (xnm-design-baseline), the reasoning behind one design choice (xnm-design-decision-record), interface text changes for translators (xnm-change-detection) or a build compared with the design (xnm-design-build-parity)."
user-invocable: false
---

# Design Change Log

Use when a design has a new baseline and everyone downstream asks the same question: what is different, and do I have to do anything? The change log answers it once, for all of them, with facts read from the file and reasons supplied by people.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-change-log.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Inputs
- The inventories of the previous and the new baseline (see `xnm-design-baseline`). Without a previous inventory there is nothing to compare: record the new baseline as the first one.
- Where reasons live: comments in the file, tickets, review findings, meeting decisions, requirement changes.
- The specification and its requirement IDs, if one exists, and the translation file if the product is localised.

## Process
1. **Compare the inventories** with `scripts/inventory_diff.py old.json new.json changes.json`. It matches frames by node ID and lists frames added, removed, renamed, moved or resized; texts added, removed or changed; components added or removed; links added or removed; and frames whose picture differs although no text, component or size does. A frame with such a change can hide a second one that is only seen, such as a colour: look at both pictures of every changed frame. What one inventory did not record is not compared. A check that could not run is printed under "Not checked" with the reason: copy those lines into the report, never count them as passed. Without a tool that runs code, compare the two inventories by hand in the same order.
2. **Look at every reported frame,** before and after side by side. The comparison finds that something differs; a person, or the assistant looking at both images, says what the difference is to a user.
3. **Group the raw differences into changes.** One change is one decision, however many nodes it touched: "Added a saved-card option" is one change covering a new checkbox, a new text and a taller frame. Give each change an ID that is never reused: `CHG-001`, `CHG-002`, continuing across baselines.
4. **Classify each change:**
   | Type | Meaning |
   |---|---|
   | Added | A screen, state or element that did not exist |
   | Removed | Something taken out |
   | Flow | The order of screens or where an action leads |
   | Behaviour | What happens on an action, a rule, a state |
   | Layout | Position, size, spacing, structure |
   | Content | Wording, labels, images |
   | Visual | Colour, type, icon, style with no change of meaning |
   | Housekeeping | Renames, moves, component swaps with no visible effect |
5. **Record the reason** for each change, with its source: a requirement (`REQ-`), a review finding, a test result, a decision with date and decider, a defect. The reason is taken from a source or asked from the designer; it is never inferred from the picture. A change with no reason found is recorded as `Reason: not recorded`, and listed for the designer to complete.
6. **Record the impact:**
   | For | Question |
   |---|---|
   | Development | Does built or planned work change? |
   | Test | Which test cases are new or outdated? |
   | Specification | Which requirements or use cases must be updated? |
   | Translation | Which strings are new or changed? |
   | Other designs | Which other screens or platforms share this and must follow? |
   Give each change a size: `major` (flow, scope or behaviour changes; work already done is affected), `minor` (contained in one screen), `none` (housekeeping).
7. **Check completeness:** every difference the comparison reported belongs to a change or is listed as housekeeping; nothing is dropped because it looked small.
8. **Have the designer confirm** the list: reasons, groupings and anything changed on purpose that the comparison could not see (a prototype interaction, a variable value).
9. **Hand the log** to `xnm-design-release-notes`; update the specification with `xnm-spec-writer` and the traceability with `xnm-spec-traceability` where changes touch requirements.

Rules, branches and criteria of flow boards are compared from the file of the flows, with the tests to run again: `flow-specs.md` in the references of `xnm-figma-production`. This skill compares the drawn screens.

## Rules
| Code | Rule |
|---|---|
| DCL-01 | Changes are found by comparing two inventories, not from memory |
| DCL-02 | Every reported difference is accounted for: in a change or as housekeeping |
| DCL-03 | Each change has a permanent ID, a type, the frames and node IDs concerned, and before and after |
| DCL-04 | Each reason has a source; a missing reason is written as not recorded, never invented |
| DCL-05 | Impact is stated for development, test, specification and translation, even when it is none |
| DCL-06 | One decision is one change; unrelated edits are not merged into one entry |
| DCL-07 | Removed screens and elements are listed as prominently as added ones |
| DCL-08 | The designer has confirmed the log before it is published |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Source | "I think we changed the payment screen" | Comparison of two inventories: 11 differences in 5 frames |
| Entry | "Updated checkout" | "CHG-014 · Added · Payment (12:34): option to save the card for next time" |
| Grouping | One row per node: checkbox added, text added, frame resized | One change, with the three differences listed under it |
| Reason | "Improved UX" | "Usability test of 3 March: 4 of 6 participants asked to save the card. Decision by product owner, 5 March" |
| Unknown reason | A plausible reason made up | "Reason: not recorded. To be completed by the designer" |
| Impact | Not stated | "Dev: new field and API call. Test: 2 new cases. Translation: 1 new string. Spec: REQ-PAY-012 added" |
| Removals | Not mentioned | "CHG-016 · Removed · Gift wrap screen (1:30). Reason: dropped from scope, decision of 1 March" |

## Output
```
# Design change log – <previous baseline> → <new baseline>
## Summary: counts by type and size · what a reader must do
## Changes
| ID | Type | Size | Where (page · frame · node ID) | What changed (before → after) | Reason and source | Requested by | Impact: dev · test · spec · translation |
## Housekeeping (no visible effect)
## Reasons not recorded (for the designer)
## Not detectable by comparison, confirmed by the designer
## Follow-up: specification, traceability, translation
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
