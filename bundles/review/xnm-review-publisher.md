# xnm-review-publisher

> Send approved review findings to where the team works: Figma annotations, an Excel tracker, tickets, a summary. Use after a review, once findings are approved. Not for building a presentation with a storyline (use xnm-findings-presentation) or for the release notes of a design version (use xnm-design-release-notes).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Review Publisher

Use after a findings list exists from `xnm-mobile-app-audit`, `xnm-web-audit`, `xnm-translation-check`, `xnm-spec-traceability` or any other review skill, including an industry plugin's, and the user wants the results put into Figma, Jira, Excel, or sent as a report.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-review-publisher.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Required conditions
- Publish only findings the user has **approved**. If not yet approved, present the list as a numbered table and ask: accept all / choose by number / drop by number. Record the reason for rejected items: it improves the rules, and the next review does not raise the item again without something new.
- Ask for the destination (one or several): Figma, Excel, Jira CSV, summary.
- Before every write to Figma: state the file, the page and the number of nodes to be added; wait for consent.

## Level conversion
Skills write levels in three ways. They are one scale:

| Published level | Checklist skills and packs | Heuristic scale | Meaning |
|---|---|---|---|
| Critical | C | 4 | The user is harmed or misled, loses money, data or access, or cannot finish a main task |
| Major | M | 3 | A main task is slowed or often goes wrong, or a group of users is excluded |
| Minor | m | 2 and 1 | Friction or polish outside the main tasks |
| Not reported | – | 0 | Judged not to be a problem |

Convert every finding to the published level before merging or publishing. When two skills or a pack rate the same problem differently, keep the higher published level and cite every code. If they judged different conditions (another state, market or group of users), keep each level with its condition instead. "To verify" is a verification state of a finding, not a level.

## Standard finding format (input)
`id, rule_code, severity (Critical/Major/Minor), screen_id, node_id, file_key, title, evidence, suggestion, confidence (Measured/Inferred), verification (Confirmed / To verify), status (Accepted/Rejected), reject_reason`.

`verification` says whether the finding is established; `status` is the reviewer's decision. They are separate: a finding can be Accepted and still To verify, in which case it is published as an item to check, with who checks it and how, and is not counted among the confirmed defects.

If the review named causes, publish them as a list of their own, each with the numbers of its findings; every finding keeps its row. In a tracker, one ticket per cause with its findings linked is usually easier to plan than one per finding: offer it.

## Destination 1 – Figma
Load the Figma writing guidance before every write call.
- **Way A (preferred): an annotation attached to the node**, if the file's Plugin API supports annotations: content `[<severity>] <rule_code> – <title>` + the proposed fix. Never change the node's design properties. Setting annotations replaces the whole list of the layer: read it first and keep what is there. Groups and sections hold none: use the nearest layer and name the group in the text. To take one back, set the earlier list again.
- **Way B: a page `Review – <date>`**: for each screen with defects, create a frame holding a copy (clone) of the screen, numbered markers at the defective nodes, and note cards on the right (code, level, problem, evidence, proposal). Marker colour by level: Critical red, Major orange, Minor blue. One frame of 1920 × 1080 per screen, texts of 24 or larger, more than eight cards on a further one; a summary frame of the same size first.
- Never delete or edit an original design layer. Keep the list of nodes created so they can be removed.

## Destination 2 – Tracking Excel
openpyxl, one sheet `Findings` with the standard format columns + `Owner`, `Due`, `Fix status`, `Link` (Figma URL `https://www.figma.com/design/<file_key>/?node-id=<node-id with : replaced by ->`). Turn on the filter, freeze the header, colour the level column. A sheet `Summary` counting by level × screen × rule.

## Destination 3 – Jira CSV
Critical and Major only (unless the user wants Minor too). Columns: `Summary, Description, Issue Type, Priority, Labels, Component`.
- Summary: `[<rule_code>] <title> – <screen_id>` (≤ 120 characters).
- Description: problem, evidence, proposal, Figma link, confidence.
- Priority: Critical → Highest, Major → High, Minor → Medium.
- Labels: `design-audit`, the rule group code (`ACT`, `L10N`…), the language for a translation defect.
If a Jira/Linear connection exists, ask whether to create the issues directly instead of a CSV.

## Destination 4 – Stakeholder summary
5–8 lines: scope, what lies behind most of it and what to change there (if the review named causes), defect counts by level, the 3 biggest risks (safety, lock-out and legal first), the decisions needed, a comparison with the previous audit if an older file exists. No obscure internal jargon.

## Learning loop
After each publication, update (or create) the file `audit-feedback.xlsx`: rule, number of rejections, reasons. If a rule is rejected > 30% of the time over several runs, propose adjusting its threshold or its description in the matching skill.

## Finish
Report back: what was written, where (file, page, number of nodes/tickets), and how to remove it if needed.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
