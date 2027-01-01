# xnm-spec-traceability

> Build a traceability matrix between specs (REQ-IDs), Figma UX and Figma UI. Use to check coverage between documents and designs. Not for writing the spec (xnm-spec-writer), and not for comparing a build with the design (xnm-design-build-parity).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Spec Traceability

Use when the user wants to check requirement documents (Word specs) against UX and UI designs, build a traceability matrix, or find dropped requirements / designs with no requirement. Applies to any app, web or embedded UI. This is the TRACE group among the audit skills.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-spec-traceability.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and nothing nobody asked for. The template is for a report asked for or shared, without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `audit`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
- **Each fault stands once,** in the list of the person who repairs it, in the order in which the work can be done: what others wait for first. The summary gives counts and what blocks, and repeats no rows; no appendix with the same rows. Row numbers do not look like the IDs of the tests or requirements.
- What the files already decide is not asked again: nobody waits for a confirmation the requirements list has given. After a repair, tests that passed on the old build are run again on the new one: name them.
- Never guess a REQ ↔ screen join and then treat it as certain; every inferred join must be marked and listed for the user to confirm.
- If no ScreenID/REQ-ID convention exists, propose a specific one in the report.

---

## File: `scripts/trace_check.py`

```python
#!/usr/bin/env python3
"""Check the trace between requirements, screens, tests and design changes.

Usage:  python trace_check.py trace.json            (exit code 1 when a gap is found)

The JSON file lists what exists and what points to what:
{
  "requirements": [{"id": "REQ-001", "title": "Save a card"}],
  "screens":      [{"id": "12:34", "name": "Payment", "requirements": ["REQ-001"]}],
  "tests":        [{"id": "TC-01", "requirements": ["REQ-001"], "screens": ["12:34"], "changes": ["CHG-014"]}],
  "changes":      [{"id": "CHG-014", "screens": ["12:34"], "requirements": ["REQ-001"]}]
}
A requirement that names no "targets" needs a screen. One that is met by something else says by what, and needs no screen:
  {"id": "REQ-007", "title": "Tell the user aloud", "targets": [{"kind": "voice", "id": "PROMPT-12"}]}
Kinds: screen, sound, voice, state, email, log, rule, interface, quality. Every target listed is needed: a sound and a screen are two targets.
For kind "screen" the link is the one in "screens"; for the others "id" names the sound, the turn of the dialogue, the state,
the email, the log record, the system rule, the interface, or for a quality (speed, availability) what it applies to.
Business and stakeholder requirements are met by other requirements, not by a screen. They stand in a list of their own:
  "goals": [{"id": "BRQ-01"}, {"id": "StR-001", "serves": ["BRQ-01"]}]
and a requirement says "serves": ["StR-001"], or "duty": "tax law, keeping invoices" when a law or contract asks for it.
A requirement or goal may carry "status" and "priority". One that is Deprecated, or Won't this time, is left out of the gaps and the coverage
and is named under "Left out".
Screens can come from a baseline inventory (the frame IDs and names), changes from a design change log.

What it reports:
  no requirements                  the file lists none, so nothing was traced
  requirement without a screen     it needs a screen and no screen names it
  requirement without its target   it is met by one of the other kinds, and none is named
  unknown target kind              the kind is none of the nine
  goal without a requirement       nothing serves the goal (only when "goals" is there)
  requirement without a goal       it serves no goal and names no duty (only when "goals" is there)
  requirement without a test       no test names the requirement; an empty or missing list of tests means every one
  screen without a requirement     the screen names no requirement: unrequested design, or a missing requirement
  change without a test            no test names the change
  test that checks nothing         the test names no requirement, screen or change
  unknown reference                something points to an ID that is not in the file (IDs are compared exactly)
  points to a dropped requirement  a screen or a test still names a requirement that is Deprecated
  duplicate ID                     the same ID is used twice in one list
A check that could not run is listed under "Not checked", with the reason.
The script checks that links exist. It cannot tell whether a screen really satisfies its requirement, or whether a
test really tests it: that is for a person to judge.
Only the Python standard library is used.
"""
import json
import sys

KINDS = ("screen", "sound", "voice", "state", "email", "log", "rule", "interface", "quality")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    reqs, screens = data.get("requirements") or [], data.get("screens") or []
    tests, changes = data.get("tests") or [], data.get("changes") or []
    goals = data.get("goals") or []
    found, unchecked = [], []
    if data.get("screens") is None:
        unchecked.append("requirements against screens: the file has no list of screens")
    if data.get("tests") is None:
        unchecked.append("what the tests cover: the file has no list of tests; every requirement and change is reported as untested")
    if data.get("changes") is None:
        unchecked.append("design changes against tests: the file has no list of changes")
    if data.get("goals") is None and any(r.get("serves") for r in reqs):
        unchecked.append("requirements against goals: requirements name what they serve, but the file has no list of goals")
    add = lambda kind, where, text: found.append((kind, where, text))
    for label, items in (("requirements", reqs), ("screens", screens), ("tests", tests), ("changes", changes), ("goals", goals)):
        seen = set()
        for x in items:
            if x["id"] in seen:
                add("duplicate ID", x["id"], "Used more than once in %s." % label)
            seen.add(x["id"])
    def left_out(x):
        status, priority = (str(x.get(k) or "").strip().lower().replace("\u2019", "'") for k in ("status", "priority"))
        return "Deprecated" if status.startswith("deprecated") else "Won't this time" if priority.startswith(("won't", "wont", "will not")) else ""
    aside = [(x, left_out(x)) for x in goals + reqs if left_out(x)]
    dropped = {x["id"] for x in reqs if left_out(x) == "Deprecated"}
    req_ids, screen_ids, change_ids = {r["id"] for r in reqs}, {s["id"] for s in screens}, {c["id"] for c in changes}
    name = lambda s: "%s (%s)" % (s.get("name", ""), s["id"]) if s.get("name") else s["id"]
    known = {"requirements": req_ids, "screens": screen_ids, "changes": change_ids}
    for kind_items, who in ((screens, name), (tests, lambda t: t["id"]), (changes, lambda c: c["id"])):
        for x in kind_items:
            for field, ids in known.items():
                for ref in x.get(field, []) or []:
                    if ref not in ids:
                        add("unknown reference", who(x), "Points to '%s', which is not in the list of %s." % (ref, field))
    with_screen = {r for s in screens for r in s.get("requirements", []) or [] if r in req_ids}
    for items, who in ((screens, name), (tests, lambda t: t["id"])):
        for x in items:
            for ref in x.get("requirements", []) or []:
                if ref in dropped:
                    add("points to a dropped requirement", who(x), "Still names %s, which is Deprecated." % ref)
    if not reqs:
        add("no requirements", "requirements", "The file lists no requirement: nothing was traced.")
    elif all(left_out(r) for r in reqs):
        add("no requirements", "requirements", "Every requirement in the file is left out: nothing was traced.")
    reqs = [r for r in reqs if not left_out(r)]
    if data.get("goals") is not None:
        goal_ids, served = {g["id"] for g in goals}, set()
        for x in goals + reqs:
            serves = x.get("serves") or []
            if isinstance(serves, str):
                serves = [serves]
            for ref in serves:
                if ref not in goal_ids or ref == x["id"]:
                    add("unknown reference", x["id"], "Serves '%s', which is not another entry in the list of goals." % ref)
                elif not left_out(x):
                    served.add(ref)
        for g in goals:
            if g["id"] not in served and not left_out(g):
                add("goal without a requirement", g["id"], "%s: nothing serves it." % (g.get("title") or "No title"))
        for r in reqs:
            if not r.get("serves") and not str(r.get("duty") or "").strip():
                add("requirement without a goal", r["id"], "%s: it serves no goal and names no duty: its reason is missing, or it is not needed." % (r.get("title") or "No title"))
    has_target = set()
    for r in reqs:
        targets = r.get("targets") or [{"kind": "screen"}]
        met = True
        for t in targets:
            kind = str(t.get("kind", "")).strip().lower()
            if kind not in KINDS:
                met = False
                add("unknown target kind", r["id"], "'%s' is not one of: %s." % (t.get("kind", ""), ", ".join(KINDS)))
            elif kind == "screen":
                if r["id"] not in with_screen:
                    met = False
                    if data.get("screens") is not None:
                        add("requirement without a screen", r["id"], "%s: no screen names it." % (r.get("title") or "No title"))
            elif not str(t.get("id") or "").strip():
                met = False
                add("requirement without its target", r["id"], "%s: its target is of kind %s, and none is named." % (r.get("title") or "No title", kind))
        if met:
            has_target.add(r["id"])
    with_test = {r for t in tests for r in t.get("requirements", []) or [] if r in req_ids}
    for r in reqs:
        if r["id"] not in with_test:
            add("requirement without a test", r["id"], "%s: no test names it." % (r.get("title") or "No title"))
    for s in screens:
        if not [r for r in s.get("requirements", []) or [] if r in req_ids]:
            add("screen without a requirement", name(s), "It names no known requirement: unrequested design, or a requirement nobody wrote.")
    tested_changes = {c for t in tests for c in t.get("changes", []) or []}
    for c in changes:
        if c["id"] not in tested_changes:
            add("change without a test", c["id"], "No test names this change.")
    for t in tests:
        if not any(t.get(f) for f in ("requirements", "screens", "changes")):
            add("test that checks nothing", t["id"], "It names no requirement, screen or change.")
    covered = len([r for r in reqs if r["id"] in has_target & with_test])
    what = "a screen or other target" if any(r.get("targets") for r in reqs) else "a screen"
    print("# Trace check\n")
    print("%d requirements, %d screens, %d tests, %d changes: %d gaps. %d of %d requirements have %s and a test.\n"
          % (len(reqs), len(screens), len(tests), len(changes), len(found), covered, len(reqs), what))
    if found:
        print("| # | Kind | Where | Finding |\n|---|---|---|---|")
        for n, (kind, where, text) in enumerate(found, 1):
            print("| %d | %s | %s | %s |" % (n, kind, where, text))
    if aside:
        print("\n## Left out\n")
        for x, why in aside:
            print("- %s: %s" % (x["id"], why))
    if unchecked:
        print("\n## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    return 1 if found else 0


if __name__ == "__main__":
    if {"-h", "--help"} & set(sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    try:
        sys.exit(main())
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as why:
        print("The file cannot be read: %s" % why)
        sys.exit(2)
    except (KeyError, TypeError, AttributeError) as why:
        print("The file does not have the expected form: %r" % why)
        sys.exit(2)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
