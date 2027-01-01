---
name: xnm-spec-traceability
description: "Build a traceability matrix between specs (REQ-IDs), Figma UX and Figma UI. Use to check coverage between documents and designs. Not for writing the spec (xnm-spec-writer), and not for comparing a build with the design (xnm-design-build-parity)."
user-invocable: false
---

# Spec Traceability

Use when the user wants to check requirement documents (Word specs) against UX and UI designs, build a traceability matrix, or find dropped requirements / designs with no requirement. Applies to any app, web or embedded UI. This is the TRACE group among the audit skills.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-spec-traceability.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `audit`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Word specs (.docx). They may hold a requirements table or numbered paragraphs.
- Figma UX and Figma UI links with `node-id`.
- (Optional) the standard ScreenID list / sitemap.

## Check the links by calculation
Where code can run, put the IDs into one JSON file (requirements; screens with the requirements each serves; tests with what each covers; design changes from `xnm-design-change-log`) and run `python scripts/trace_check.py trace.json`. A requirement met by a sound, a voice prompt, a state, an email, a log, a system rule or an interface needs no screen (TRACE-01): give it `"targets": [{"kind": "email", "id": "label email"}]`; without `targets` it needs a screen. A non-functional requirement has the kind `quality`, and its `id` says what it applies to. `BRQ` and `StR` are no requirements of this list, for no screen meets them: put them under `goals`, and let each requirement name in `serves` which it serves, or in `duty` the law, contract or standard it meets. The script then also reports goals nothing serves and requirements that serve none. One with the `status` `Deprecated` or the `priority` `Won't this time` is left out of gaps and coverage and named apart; a screen or test that still points to a deprecated one is a finding. No list of tests yet: the acceptance criteria (`AC-…`) may stand in for it, and the report says so. A changed requirement or rule goes under `changes` like a change of the design; a test names the change only after it was adapted, for the old test still names the requirement. The script reports requirements with no target or no test (an empty or missing list of tests means every one), screens that serve no requirement, changes with no test, tests that check nothing, references to IDs that do not exist and duplicate IDs, and gives the share of requirements that have both their target and a test. IDs are compared exactly. A check that could not run is printed under "Not checked" with the reason: copy those lines into the report, never count them as passed. The script proves that a link exists, not that the screen satisfies the requirement or that the test tests it: read the matrix for that. Whether a rule holds in the build: `intent-and-build.md` in the references of `xnm-design-build-parity`.

For a feature told as flow boards, the trace comes from the file of the flows, and so does what one changed rule touches: `flow-specs.md` in the references of `xnm-figma-production`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Match | Joined because the texts are similar | Joined by ScreenID or REQ-ID; a join by content is marked Inferred |
| Gap | "Some requirements are missing screens." | "REQ-PAY-014 (refund failed) has no UX frame and no UI frame." |
| Target | "REQ-ACC-006 (confirmation email) has no screen: add the email to the screen list." | "REQ-ACC-006: target email, linked to test T6. No screen needed. Question: the text of the email is not in the files; who holds it?" |
| Absent or unknown | "To verify: does SHR-040 show the expiry date?" (all texts of SHR-040 are in the file, none is a date) | "SHR-040 does not show the expiry date that REQ-SHR-009 asks for (TRACE-07)." To verify only if the texts of SHR-040 were not supplied |
| Drift | "UI differs from UX." | "PAY-030: UX has Cancel and Pay; UI has only Pay (node 14:220)." |
| ID read | "MED-HOM010-003" (prefix lost) | "FR-MED-HOM010-003", checked against the document on the first ten IDs |
| Coverage | "Mostly covered." | "41 of 48 requirements have a screen; 7 listed; 3 screens trace to no requirement." |

## Process
1. **Extract requirements from Word** with python-docx: read both paragraphs and tables; recognise requirement IDs by a pattern limited to known prefixes (default `\b(?:REQ|FR|NFR|SysReq|StR|BRQ)(?:[-_][A-Z0-9]{1,10})*[-_]\d{1,4}\b`, which reads the whole of `REQ-001`, `FR-12`, `REQ-PAY-012`, `FR-PAY-HOM010-003`, `SysReq-PAY-004` and `StR-PAY-001`). Do not use an open pattern such as "letters, hyphen, digits" to collect requirements: it also takes `UTF-8`, `SHA-256`, `step-2`, `Jan-15`, references to standards, and the ScreenIDs themselves (`PAY-030`), so screens are counted as requirements. If the default finds nothing, or far fewer IDs than the document has numbered statements, list the candidate prefixes with their counts and three examples each, leave out every prefix that also names a frame in Figma, and ask the user which prefixes are requirements. Use the pattern as a whole match, never one of its groups, and check on the first ten IDs found that none has lost its prefix. In a review report of this library `NFR-01` to `NFR-09` are codes of checks and no requirements. For each REQ take: description, target (screen, sound or voice, state, email, log, system rule, interface; for an NFR what it applies to), ScreenIDs mentioned, obligation (shall/should/may or Mandatory/Recommended/Optional), status and priority if the document has them, conditions (online/offline, user role, device or product state), states and errors described.
   - If the document has no REQ-IDs: create temporary IDs `TMP-<section>-<number>` from the section headings, and say they are temporary.
2. **Figma inventory**: `get_metadata` lists pages → frames. Take the ScreenID from the frame name (default regex `^[A-Z]{2,5}-\d{2,4}`). `get_screenshot` for screens whose content must be compared.
3. **Join**:
   - BRQ and StR ↔ the requirements that serve them, never a screen.
   - REQ ↔ ScreenID: by the ScreenID named in the spec; where the spec names none, propose a join by content match (function name, button label) and mark it `Inferred`.
   - UX frame ↔ UI frame: by ScreenID; failing that, by closest name.
4. **Check** (below).
5. **Export** the Excel matrix + a report. Ask before writing anything to Figma.

## Every problem is a finding
- Every problem seen in the material is a row of the findings table, never a note, a remark or a list "worth improving".
- One fault, one row, also with several consequences: a field without a label has no name for a screen reader and no larger area to click. Two faults of one element are two rows.
- Leave out an observation when no user can be named for whom the fix changes anything.
- What breaks no requirement and no criterion of the standard has the level **Best practice**, is counted apart and never called a failure of the standard.
- Order: failures of the standard by level, Best practice last. An order the user prescribes comes first; the rows of one item then follow this one.
- "None found" stands for an item only when nothing about it appears anywhere else in the report.
- **To verify** is for material that is missing or cannot be read. The material is there and lacks the required element: report the gap with its level.
- A table the user prescribes takes every finding; a level or verification without a column goes into the text of the row.

## Checks
| Code | Check | Level |
|---|---|---|
| TRACE-01 | A mandatory REQ has no link to the target it needs. First class the target of each REQ: a screen, a spoken or sound response, a state with nothing shown, an email or other message sent, a log or data record, a system rule, an interface to another system, or, for a quality requirement, what it applies to (`quality`). Only a REQ whose target is a screen needs a ScreenID; the others need the turn of the dialogue, the state, the message, the record, the rule or the interface named. A REQ whose target is an email, a log or a system rule is never reported as missing a screen, and never gets the fix "add it to the screen list"; where the material does not hold its content, ask for it under the open questions, not in the findings. Report as missing only a target that is required and not linked | C |
| TRACE-02 | A UX screen has no UI version | M |
| TRACE-03 | A UI screen is not in the UX (added outside the flow) | m |
| TRACE-04 | A screen is tied to no REQ (missing spec or surplus design) | m |
| TRACE-05 | UI drifts from UX: missing/extra elements, changed order, changed primary action (compare screenshots of both) | M |
| TRACE-06 | A state named in the spec is not drawn: loading, empty, error, offline, disabled, permission denied, timeout | M; C for a safety / lock-out state |
| TRACE-07 | A display string in the spec differs from the text in the design, or a text the spec asks for is not among the texts of the screen | m; M when the text carries a required piece of information |
| TRACE-08 | The spec contradicts itself (two REQs rule differently for one screen) | M |
| TRACE-09 | A vague, untestable REQ ("friendly", "fast") → propose a rewrite with a measurable criterion | m |

## Exported matrix (Excel, with openpyxl)
Sheet `Matrix`: `REQ-ID | Description | Serves or duty | Obligation (Mandatory / Recommended / Optional) | Condition | Target | ScreenID (only for a screen target) | UX frame (node-id) | UI frame (node-id) | States required | States drawn | Tests or criteria | Result (OK / Missing / Drift / To verify) | Note`.
Sheet `Screens`: `ScreenID | UX node | UI node | Related REQs | Note`.
Sheet `Issues`: list of findings in the template below.
`To verify` stands only where the material is missing or cannot be read. Colour the result: green OK, amber To verify, red Missing/Drift. Never edit the original Word file.

## Report template
```
# Traceability – <feature> – <date>
REQs: <n> (mandatory <n>) · UX screens: <n> · UI: <n>
Mandatory REQ coverage: <x%> · UX↔UI joined: <x%> · Inferred joins: <n> (to confirm)
Summary: C · M · m · Best practice
## Critical gaps (TRACE-01, safety TRACE-06)
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## Open questions (content of an email, a log or a rule that the files do not hold)
## Proposed improvements to the spec and naming convention
```

## Principles
- Never guess a REQ ↔ screen join and then treat it as certain; every inferred join must be marked and listed for the user to confirm.
- If no ScreenID/REQ-ID convention exists, propose a specific one in the report.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
