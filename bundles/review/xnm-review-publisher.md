# xnm-review-publisher

> Send approved review findings to where the team works: Figma annotations, an Excel tracker, tickets, a summary. Use after a review, once findings are approved. Not for building a presentation with a storyline (xnm-findings-presentation) or for the release notes of a design version (xnm-design-release-notes).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Review Publisher

Use after a findings list exists from `xnm-mobile-app-audit`, `xnm-web-audit`, `xnm-translation-check`, `xnm-spec-traceability` or any other review skill, including an industry plugin's, and the user wants the results put into Figma, Jira, Excel, or sent as a report.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-review-publisher.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Required conditions
- Publish only findings the user has **approved**. If not yet approved, present the list as a numbered table and ask: accept all / choose by number / drop by number. Record the reason for rejected items: it improves the rules, and the next review does not raise the item again without something new.
- The report for people to read is the page above, without asking. Ask for the destination of the repair work (one or several): Figma, Excel, Jira CSV.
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
**First: who reads it.** Repair work goes on the layers (way A) or beside them (way B). A review that people are to read, follow and decide on is a document (way C); both can be wanted.
Load the Figma writing guidance before every write call.
- **Way A (preferred): an annotation attached to the node**, if the file's Plugin API supports annotations: content `[<severity>] <rule_code> – <title>` + the proposed fix. Never change the node's design properties. Setting annotations replaces the whole list of the layer: read it first and keep what is there. Groups and sections hold none: use the nearest layer and name the group in the text. To take one back, set the earlier list again.
- **Way B: a page `Review – <date>`**: for each screen with defects, create a frame holding a copy (clone) of the screen, numbered markers at the defective nodes, and note cards on the right (code, level, problem, evidence, proposal). Marker colour by level: Critical red, Major orange, Minor blue. One frame of 1920 × 1080 per screen, main text about 16, more than eight cards on a further one; a summary frame of the same size first.
- **Way C: a review on pages,** by `document-pages.md` of `xnm-figma-production`, opened before the first page: conclusion and what stays, then each larger finding with its screen before and after, the new way through, decisions, and only then the full table. Main text about 16. Captions say what is better in words; codes and finding numbers stand in the table at the end only. No improved screen exists: the present one with the place marked, and the change in words.
- Never delete or edit an original design layer. Keep the list of nodes created so they can be removed.

## Destination 2 – Tracking Excel
openpyxl, one sheet `Findings` with the standard format columns + `Owner`, `Due`, `Fix status`, `Link` (Figma URL `https://www.figma.com/design/<file_key>/?node-id=<node-id with : replaced by ->`). First a sheet `Dashboard`: the answer, key figures, two charts (by screen and by rule, stacked by level) and the problems in short. Then `Findings`: filter, header that stays, coloured levels, every second row in a light tone, thin lines between the columns, widths by content, wrapped text, rows as high as their text. No sheet for each kind of finding.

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
