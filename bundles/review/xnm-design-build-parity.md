# xnm-design-build-parity

> Compare the real build with the approved design: differences marked on the picture, defect list, retest of a new build, recommendation for UI acceptance. Also whether rules and rights that were decided really hold in the build, and UAT, user acceptance testing of a build by designers and users: scenarios, notes, report (di UAT). Use when a build exists. Not for a usability test of a prototype (xnm-usability-test-plan), defects inside the design file itself (xnm-ui-pixel-qa or xnm-design-system-lint) or what changed between two design versions (xnm-design-change-log).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design–Build Parity

Use when dev has finished screens and the designer needs to check "does it match the design" (design QA / visual QA / UI acceptance). The inputs are captures or video from the build (app on a real device, web staging, embedded display or test bench) and the matching Figma link.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-build-parity.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `audit`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Build captures: at the display's exact resolution, unscaled; named by ScreenID + state + mode + language (for example `MED-020_default_dark_de.png`). For web: a staging URL also works (capture with a browser at the standard breakpoints).
- Figma: the matching frames (`get_screenshot` at the same size, `get_metadata` for bounds, `get_variable_defs` for colours/fonts).
- Accepted tolerance (default: position/size ±1 px at 1x, colour ΔE ≤ 2 or the same token, font same family/weight/size).

**Tokens and components as files** (CSS, JSON, a list of properties) instead of pictures: `token_bridge.py compare` of `xnm-design-tokens`, `component_tool.py compare` of `xnm-component-spec`. Then a table: design · code · same or what differs · who leads. Without the code nothing is said about the code.

## Which way in
| Asked | Read |
|---|---|
| "Does it match?", two pictures, a recording, a photograph, staging | `references/comparing.md` |
| UAT: "prepare me for it", notes taken there, "write the UAT report", people trying a build | `references/uat.md`, one file of data, page and workbook with `scripts/uat_report.py` |
| "Does it really do what we decided?": rules, limits, roles, approval, deletion | `references/intent-and-build.md` |
| "Are the defects fixed?", a list in Excel, a new build, "may we accept it?", a summary for a manager | `references/acceptance.md` |

Take what is there and begin. In the first lines: the verdict as far as it can be told, and what the material does not show.

## Process
0. **Baseline.** Which approved design, which build, same window, theme, language, state? If not, stop comparing sizes: `references/comparing.md`.
1. **Pair build captures ↔ Figma frames by ScreenID/state;** report missing pairs (a state not in the build, or a build screen not in Figma).
2. **Image comparison** by `scripts/image_compare.py`; moving content (clock, map, names, amounts) under a mask. Look at each place it reports: most are something, some are nothing.
3. **Structured comparison** when data exists: for web read the DOM/computed styles (font, colour, size) through a browser; for apps and embedded Android use a layout dump if dev provides one (Android `uiautomator dump`, layout inspector).
4. **Classify the differences**:
   | Code | Type | Default level |
   |---|---|---|
   | PAR-01 | Missing element / state | M (C if safety, security or lock-out related) |
   | PAR-02 | Wrong string / wrong language / hard text | M |
   | PAR-03 | Wrong colour token (warning colours above all) | M (C for a warning colour) |
   | PAR-04 | Wrong font / weight / size | M |
   | PAR-05 | Position / size outside tolerance | m; M if it affects a touch target |
   | PAR-06 | Different spacing / alignment | m |
   | PAR-07 | Overflow / clipped text only in the build (different font rendering) | M |
   | PAR-08 | Light/dark (or another mode) does not switch correctly | M |
   | PAR-09 | Different effects (corner radius, shadow, blur) | m |
   | PAR-10 | Animation / duration differs from the spec (from video) | m |
5. **Separate build defects from design defects**: if the build exposes a design problem (a real string longer than the mock), record it separately as "design to fix" instead of blaming dev.
6. One finding for one cause, with all its places. Mark them on a copy of the picture with `scripts/annotate.py`; list or workbook by `references/acceptance.md`; tickets through `xnm-review-publisher`.
7. Agreed deviations are named and not counted. Nothing differs: say so, with what was not looked at.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Difference | "The build looks different." | "PAY-030, title: design 28 pt at y = 96; build 24 pt at y = 104." |
| Cause | "Developers ignored the design." | The difference and its size only; the cause is for the team |
| Tolerance | Every 1 px reported | Differences beyond the agreed tolerance, or that change meaning or layout |
| State | "Error state is wrong." | "The build shows no error state for a declined card; the design has one (node 14:301)." |
| Many places | 40 defects "wrong button colour" | One: the token, with its 40 places |
| Fixed | "Dev says it is done, closed." | "Ready for retest; build 3.1 shows it mended, picture 14: verified." |
| Accepted | "97 %, can go live." | "12 of 60 cases looked at. Not enough to recommend it." |
| Capture | Compared against a screenshot at another size | Same device size, scale, theme and language as the design frame, stated in the report |

## Output
```
# Design–Build Parity – <feature> – <build version> – <date>
Pairs compared: <n> · States missing in the build: <n> · Differences: C <n> · M <n> · m <n>
## Comparison images (Figma | Build | Diff) per screen
## Difference list (code, level, screen, element, Figma value → build value, who fixes)
## Design problems exposed by the build (back to the designer)
## Not compared, and why (dynamic content, missing captures)
```
State the limitation: a photograph of a display taken with a camera (not a screenshot) allows only a qualitative comparison; colour cannot be judged through a camera.

---

## File: `assets/Design-Implementation-QA.example.xlsx`

A file of its own that cannot stand in this text. It is in the installed skill; a script of the skill or the documentation of the library says how to get it otherwise.

---

## File: `assets/Design-Implementation-QA.xlsx`

A file of its own that cannot stand in this text. It is in the installed skill; a script of the skill or the documentation of the library says how to get it otherwise.

---

## File: `references/acceptance.md`

# Defects over several builds, and acceptance

## The workbook
`assets/Design-Implementation-QA.xlsx`, and `.example.xlsx` with an invented project; `python scripts/qa_book.py template` writes one. Optional: a team that has its own list keeps it, with its columns, words and numbers. Rows are shown before they are written (`scripts/tech_book.py apply`), and "written" is said after reading again.

| Call | Gives |
|---|---|
| `qa_book.py summary book.xlsx` | cases, share tested, open defects by severity with each cause once, recommendation, entries that contradict themselves |
| `qa_book.py retest old.xlsx new.xlsx` | resolved, still open, reopened, new, gone, closed without evidence |

The first sheet comes to the same recommendation by formulas. A workbook written before this rule keeps its old formulas: trust `summary`, or move the rows into a new workbook.

**Root** names the cause itself. A place is not counted again while its cause is open and at least as severe; otherwise it counts itself. A root that is missing, the defect itself, a circle or only another place is reported, and the defect counts.

## The life of a defect
New · Confirmed · Assigned · In progress · Ready for retest · Verified · Closed; Reopened, Deferred, Accepted exception.
- "Fixed" by the developers is **Ready for retest**. Verified and Closed need a picture or a run of the build that fixed it.
- The number stays for ever. What comes back is reopened under its old number; what broke beside it is new.
- Gone from the list is not resolved. Deferred is open.
- An exception has a name under it and an end.

## A new build
Old list and new pictures side by side: each open one: gone, still there, no evidence. Then the neighbours of what was changed. First sentence for the manager: what is still in the way.

## May it be accepted?
In this order:
1. **Not ready:** an open S0, also one that is only a place of a milder cause, more S1 than agreed (nothing said: none), a failed gate, a main scenario of a UAT that failed. No number of passed cases outweighs it.
2. **Safety decision open:** somebody may get hurt, and those responsible for safety have not decided. No recommendation until then; a retest does not replace it.
3. **Insufficient evidence:** a main scenario not tried, design or build not named, pictures of another build, too few cases looked at (nothing said: under 80 % of what applies), results without evidence.
4. **Conditionally ready:** something is open, not tested, deferred, or agreed and not covered. Say what, and what it risks.
5. **Ready for acceptance:** looked at, nothing open.

A workbook kept by hand counts dangers, main scenarios and gaps from 02-Baseline: `Possible dangers not decided`, `Main scenarios failed`, `Main scenarios not tested`, `Agreed and not covered`, each with its number.

Points of what was tested say nothing about the rest; the share that was tested always stands beside them. Not tested, blocked and not applicable are never passed. No forecast of saved time, no "98 % pixel perfect". The answer is a recommendation; the person responsible accepts.

## The list for whoever repairs it
It is read without the report beside it. **Go through the agreed conditions, not through the findings:** each half of each condition ("saved, and within six minutes") is shown, or has its line, also when the pictures show no defect.

`No. | seen, in which build and how often | what it must do (which condition) | closed when, with the number agreed | who | by when`

- "Closed when" asks neither more nor less than what was agreed. Anything stricter is marked as a wish.
- No date or no name in the material: an open place that somebody has to fill, before it is sent.
- What we saw little of (few people, one place, one device) stands in the summary for those who decide.

**For a manager,** five to eight lines: the recommendation and its reason · how much was looked at · open by severity, against the last build · causes with many places · what is not known · the next two steps.

---

## File: `references/comparing.md`

# What can be compared, and with what

## Four questions, kept apart
| Question | Here? |
|---|---|
| Is the design good? | no: `xnm-visual-design-review`, `xnm-heuristic-evaluation`. A wish goes to the designer, never into the defect list |
| Is it built as approved? | yes |
| Does it do what it should? | what was tried, or what pictures and recordings show: `xnm-browser-check` for web pages |
| Can it be accepted? | `acceptance.md`. A recommendation; people accept |

## The baseline first
Which design, which version, approved by whom · which build · window, density, theme, language, role, state, data. Different window, theme, language, state: **not compared one to one**; say which picture is needed. What holds all the same (a wrong word, a missing part) can be told. Build ahead of the approved version, two documents that contradict each other: no defect and no pass, a question to the owner, with both sources. The same difference in many products, or no telling which side leads: `design-and-code.md` in the references of `xnm-design-system-governance`.

**No defect:** letters drawn a little thinner or sharper, another density, other names, amounts and dates, a deviation with a name under it and a date until when. An agreed deviation is told as agreed.

**The design says nothing** about a state the service has: a question to design, with what a person sees now. A picture that is missing is "not verified", not "missing in the build".

## With pictures
`python scripts/image_compare.py design.png build.png --out diff/ --mask masks.json --conditions conditions.json` refuses pairs that do not fit, leaves masks out, joins differences into places and writes a draft of findings. **Look at every place:** the script finds that something differs, not what and whether it matters. Then level, expected and actual are filled in, noise is thrown out, and `python scripts/annotate.py diff/findings.json --out report/` draws the numbers on a copy. No Pillow: side by side by eye, and say so. No percentage of likeness.

Values (size, colour, family) come from the page, the file or the script. From a picture "about". **A photograph** of a display: texts, order, missing parts. No colour, no size, no sharpness. **A recording:** count frames and say how long one lasts; the touch has to be seen. Start of the answer and length of the movement are two things. A curve is seldom to be seen.

**Phone apps by pictures:** bars of the system, keyboard over fields, larger letters, turned. Nothing was tried on a device unless it was.

**Live pages:** only test environments and test data. No order, payment, message or deletion on a real one. A sign-in is the user's to do.

## A finding
Number · screen, state, window · expected, with where that stands · actual · place in the picture · severity · what to change · how sure.
- **One cause, one finding,** with all its places. A wrong token on many screens is one. Things that may come from one cause (a font that did not load, and texts that overflow) are linked as "perhaps" and looked at again after the first is mended.
- **Severity** by consequence: S0 blocks, loses or endangers · S1 a main task is hard or misunderstood · S2 noticeable · S3 small · S4 a wish. In the levels of the other skills: S0 C, S1 M, S2 and S3 m, S4 no fault. When it is mended is another column.
- **Cause and owner** are guesses until somebody has looked at more than a picture. Say what would tell them apart.

## What belongs into the list of cases
Per screen: states the service really has (what it answers, not every code there is), longest and empty content, windows, theme, languages, keyboard, coming back, no right. All begin with "Not tested".

---

## File: `references/intent-and-build.md`

# Does it do what was decided?

Read when the question is not whether the build **looks** like the design but whether rules, rights and promises that were written down really work. Links between documents and screens: `xnm-spec-traceability`. People trying it: `uat.md`.

A rule can be written, drawn, linked and still not hold: the button is hidden, and the address behind it is open.

1. **Collect what was decided,** each with source and version: rules and limits, who may do what, what must never happen, what is kept, sent, deleted, told. Also what the texts of the screens promise ("we delete it after 30 days"). Two sources disagree: a question to the owner, no fault of the build.
2. **For each, what would one see if it did not hold?** Then try exactly that, not the good case:

| Decided | Try |
|---|---|
| only role A may | as B: is it hidden, **and** refused when called by its address, an old link, export, search, the interface for other programs? |
| only one's own records | a second test account, the number of the other one's record |
| limit, term, amount | just below, on it, just above; split in two; two at the same moment |
| approval by another person | approve one's own; change it after the approval |
| cannot be undone, is deleted, is stopped | look again afterwards: list, search, export, mail, the other device |
| is logged, is told | do it, then look for the record, the message |
| no longer valid | with a page that was open before the change |

3. **One status each, with evidence** (build, account, step, what came back):

| Status | Means |
|---|---|
| **Holds** | tried, the forbidden way too |
| **Only on the surface** | the screen obeys, what lies behind does not |
| **Differs** | something else happens |
| **Not built** | no trace |
| **Built, never decided** | it does something nobody wrote down. Ask, do not delete |
| **Not tried** | and what is missing: account, data, access. Never counted as holding |

4. **From code:** where a rule is enforced can be read (file and line). It shows the intention of the code, not that it runs in this build: "read, not tried".
5. **Level by harm:** rights, money, personal data or safety only on the surface: C, to its owner the same day. Then who puts what right: the build, the document, or a decision that is missing.

**Within bounds:** a test environment, one's own test accounts, invented data, with the yes of whoever runs it. No attempts on live data of others, no searching for ways in beyond the list. This is no security test and does not replace one; say so in the report.

```
Build · sources with version · tried: n of m
| ID | Decided (source) | Tried how | Seen | Status | Level | Who puts what right |
Not tried, and why · questions to the owner
```
Defects go on in `acceptance.md`.

**Sources:** rights checked by the service and not only by the screen, refused unless granted, somebody else's record by its number: OWASP Top 10 (2025), A01 Broken Access Control, and the Authorization Cheat Sheet. The statuses and the table of tries are ours.

---

## File: `references/uat.md`

# Acceptance test with people: UAT

For designers who go to a UAT, run one, or have to say afterwards whether a build may go out. Comparing pictures is `comparing.md`; life of a defect, retest and the recommendation are `acceptance.md`, used here as they stand: there is no second scale.

**English:** "I am going to the UAT of the pick-up app tomorrow. Prepare me."
**Vietnamese:** "Mai mình đi UAT, chuẩn bị giúp mình mấy tình huống để thử."

What people try out here is a **build that exists**, against what was agreed. Whether an idea or a prototype is understood is a usability test: `xnm-usability-test-plan`. "Test drive" as something a customer books is a feature, no UAT.

One file holds everything: `uat-data.json`. `python scripts/uat_report.py start uat-data.json` writes it empty, `scripts/example-uat/` holds an invented one with two builds.

## 1. Before
- Build, design and specification by name and version, who accepts, what counts as enough (nothing said: 80 % tested, no open S1).
- **Five to ten scenarios** from the specification and the design: the main tasks first, then what goes wrong in them, then what was mended since the last build. A scenario is a situation and an aim, no list of presses.
- **Which must not fail?** Two to four get `"must": true`: people cannot do without them, or a failure costs money, data, rights or safety. Propose them; the designer confirms. No scores, no matrix.
- **What has to be covered** you take from the specification, not from the designer: `"cover": {"requirements": [], "roles": [], "states": []}`, only what is in scope for this build; each scenario names its `role` and, where it matters, its `state` (offline, cancelled). What none has tried is named in the report. No specification: leave it empty and say that coverage is not known.
- **Every expected result names its source** (requirement, frame, decision). Nothing says it: `"source": "not specified"`, the question, and the owner who answers it. Never fill the gap with what seems sensible; ask before the day.
- **Data without doubles:** one value for each group the product treats alike (a basket below the limit for free delivery, one above), and the edge where a limit decides; ways to find them: `finding-cases.md` of `xnm-abnormal-case-finder`. You choose, the designer adds nothing. Every combination is the testers' work.
- Role, device, account, data and place for each scenario; how evidence is kept; what may not be recorded.

## 2. During
One row for each observation, written at once, as seen and not as explained:

| Field | Holds |
|---|---|
| `scenario`, `time`, `screen`, `build`, `device` | Which one, when, where. Another build is another row |
| `happened` | What was seen or said, in order. No cause |
| `expected`, `source` | From the scenario. Something else happened than was planned: look it up, or leave `source` empty |
| `effect`, `frequency` | What it did to the person or the work; "3 of 4 people", "twice in one try" |
| `evidence`, `file`, `marks` | Recording with its time, picture, note; the place on the picture |
| `role` | What the person does (buyer, nurse, designer), never a name |

What every observation and every tried scenario of this product has to say besides (a store, a shift, a role) stands once in `"also": {"store": "Store"}`; a pack of the industry names what its field needs.

The person tries, somebody else notes. No help before it is written down that help was needed. Stopped by data or a server: write it, put it right, repeat.

## 3. After
**One class each.** Two things in one row are two rows.

| `class` | When | Then |
|---|---|---|
| `build defect` | It differs from a source that is named | Severity S0 to S4, life of a defect |
| `possible build defect` | It looks wrong, and nothing says what was expected | Severity, and somebody finds the source or decides |
| `missing requirement` | People need an answer nobody has given | A question with an owner; no fault of the developers |
| `design improvement` | Built as agreed, and it could be better | Its own table, to the designer |
| `data or environment` | Test data, server, device | Put right, repeated; not counted |
| `opinion` | Taste of one person, no effect seen | Kept, nothing follows |
| `unclear` | Not enough was seen | Say what would settle it |

**What may hurt somebody** gets `"danger": true` and no severity: it stands first in the report, goes to its owner the same day, and those responsible for safety decide. Until then there is no recommendation: "Safety decision open". A mended or closed one is still not decided. Their answer: `"decided": {"by", "on", "evidence", "result": "danger" or "no danger"}`. "danger" counts as S0 until it is verified; "no danger" gets a severity like any other. Never fill it in yourself.

How often something happened does not make it serious, and once is enough for S0. One cause is one defect; its other places name it under `root`. For everything that is not finished: `action`, `owner`, `due`, `done_when`. Nobody named: say so, invent none.

## 4. The next build
A new file for the new build, with `"earlier": ["uat-b1.json"]`. IDs stay, and a danger that is not settled follows by itself. "Fixed" is `Ready for retest`; `Verified` needs `fixed_in` and `retest` with result and evidence of that build. A result of the old build says nothing about the new one and counts as not tested.

**What to try again:** with five to ten scenarios, all of them if there is time. If not, propose in this order: what was mended · the `must` ones · those that share a component, a rule or data with the change · the rest. What is left out stays `not tested`, with the reason. Nobody says what was changed: ask; until then nothing is called untouched.

## What comes out
| Call | Gives |
|---|---|
| `uat_report.py check uat-data.json` | What is missing or contradicts itself. Put it right first |
| `uat_report.py page uat-data.json --out uat.html` | **The page people decide on,** one file without a network, for desk, phone and print: recommendation and reason; main scenarios passed; share tested, passed, failed, blocked, not tested; charts by severity, by class and from build to build; the main problems with their pictures; decisions with who takes them; action plan; what could not be tested and why; defects and design improvements in separate tables with a choice and a search |
| `uat_report.py book uat-data.json --out uat.xlsx` | The team's workbook of `acceptance.md`, filled: summary by formulas, scenarios, defects, actions |
| `uat_report.py words` | The words of the page, to translate into `"words"`; `"language"` is the code. The words of the frame go into `"labels"`: `report.md` of `xnm-presentation-website` |

Both are made anew from the data and never edited by hand. Look at the page once, wide and small, before it is sent.

**No place to run Python:** the same classes and the same order by hand. The page from a copy of `report-example.html` in the references of `xnm-presentation-website`: overview, figures, problems, main problems, decide, lists. Count by hand and say so.

The page **recommends**. The person named under `accepted_by` accepts. Not tested, blocked and unclear are never told as passed, and the recommendation is no proof of law or safety.

---

## File: `scripts/annotate.py`

```python
#!/usr/bin/env python3
"""Mark findings on pictures of an interface. The pictures themselves are never changed.

  python annotate.py findings.json --out review/            an SVG for each picture, and review.html with pictures and findings side by side
  python annotate.py findings.json --out review/ --png      also PNG of the marked pictures (needs playwright with Chromium)
  python annotate.py --size picture.png                     width and height, to know what the numbers of a region mean

findings.json: {"title": "...", "pictures": {"now": "shop.png", "design": "shop-design.png"},
 "findings": [{"id": "V1", "level": "major", "picture": "now", "region": [x, y, width, height], "basis": "measured",
               "seen": "...", "effect": "...", "change": "...", "check": "...", "node": "12:345", "expected": "...", "actual": "...", "also": [[x, y, w, h]]}]}

region: points of the picture as it is stored, from the upper left corner. basis says where the region comes from: "measured" (from the page, a design file or a
comparison of pictures) or "estimated" (placed by eye; drawn with a broken line). Without region the finding is listed and not marked. also: further places of the same
cause in the same picture; they get the same number. level: critical, major, minor,
refinement; or S0 to S4. node only if it was read from a file: a picture holds none. A region outside the picture is an error and nothing is written.
Exit code: 0 done, 2 the file is wrong, 3 --png wanted and no browser there (SVG and HTML are written all the same).
"""
import argparse, base64, html, json, pathlib, struct, sys

COLOURS = {"critical": "#b00020", "major": "#c2410c", "minor": "#1d4ed8", "refinement": "#4b5563", "S0": "#b00020", "S1": "#c2410c", "S2": "#a16207", "S3": "#1d4ed8", "S4": "#4b5563"}
FIELDS = (("seen", "Seen"), ("expected", "Expected"), ("actual", "Actual"), ("effect", "Effect"), ("change", "Change"), ("trade_off", "Costs"), ("check", "Check afterwards"), ("node", "Node"))


def size(path):
    """(width, height) of a PNG or JPEG, without any library."""
    data = pathlib.Path(path).read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            mark = data[i + 1]
            if mark in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 if mark in (0x01, 0xFF) or 0xD0 <= mark <= 0xD9 else 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    raise ValueError("%s is neither PNG nor JPEG" % path)


def load(path):
    path = pathlib.Path(path)
    d = json.loads(path.read_text(encoding="utf-8"))
    pictures = {k: (path.parent / v).resolve() for k, v in d.get("pictures", {}).items()}
    for k, p in pictures.items():
        if not p.is_file():
            raise ValueError("the picture %s (%s) is not there" % (k, p.name))
    sizes, seen = {k: size(p) for k, p in pictures.items()}, set()
    for f in d.get("findings", []):
        i = f.get("id")
        if not i or i in seen:
            raise ValueError("a finding without id, or %r twice" % i)
        seen.add(i)
        if f.get("level") not in COLOURS:
            raise ValueError("%s: level %r is not one of %s" % (i, f.get("level"), ", ".join(COLOURS)))
        if not str(f.get("seen") or f.get("actual") or "").strip():
            raise ValueError("%s says nothing about what was seen" % i)
        if f.get("region") is None:
            continue
        if f.get("picture") not in pictures:
            raise ValueError("%s has a region, but its picture %r is not listed" % (i, f.get("picture")))
        for r in [f["region"]] + list(f.get("also") or []):
            if not isinstance(r, list) or len(r) != 4 or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in r) or r[2] <= 0 or r[3] <= 0:
                raise ValueError("%s: region is [x, y, width, height]" % i)
            w, h = sizes[f["picture"]]
            if r[0] < 0 or r[1] < 0 or r[0] + r[2] > w + 1 or r[1] + r[3] > h + 1:
                raise ValueError("%s: region %s lies outside the picture of %d x %d" % (i, r, w, h))
        if f.get("basis") not in ("measured", "estimated"):
            raise ValueError("%s: say in 'basis' whether the region is measured or estimated" % i)
    if not d.get("findings"):
        raise ValueError("no findings")
    return d, pictures, sizes


def svg(name, d, pictures, sizes):
    (w, h), out = sizes[name], []
    kind = "png" if pictures[name].read_bytes()[:4] == b"\x89PNG" else "jpeg"
    data = base64.b64encode(pictures[name].read_bytes()).decode()
    big = max(1.0, w / 1200)
    out.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="sans-serif">' % (w, h, w, h))
    out.append('<image href="data:image/%s;base64,%s" width="%d" height="%d"/><g id="marks">' % (kind, data, w, h))
    placed = []
    for n, f in enumerate(d["findings"], 1):
        if f.get("picture") != name or f.get("region") is None:
            continue
        r, c = 13 * big, COLOURS[f["level"]]
        dash = ' stroke-dasharray="%g %g"' % (7 * big, 5 * big) if f["basis"] == "estimated" else ""
        out.append('<g id="%s"><title>%s</title>' % (html.escape(f["id"], True), html.escape("%s: %s" % (f["id"], f.get("seen") or f.get("actual")))))
        for x, y, rw, rh in [f["region"]] + list(f.get("also") or []):
            gap = 4 * big                                             # the frame stands beside the thing, the number beside the frame
            x, y, rw, rh = x - gap, y - gap, rw + 2 * gap, rh + 2 * gap
            spots = [(x - r, y), (x + rw + r, y), (x + r, y - r), (x + r, y + rh + r)]
            spots = [p for p in spots if r <= p[0] <= w - r and r <= p[1] <= h - r] or [(min(max(x, r), w - r), min(max(y, r), h - r))]
            cx, cy = next((p for p in spots if not any(abs(p[0] - a) < 2 * r and abs(p[1] - b) < 2 * r for a, b in placed)), spots[0])
            while any(abs(cx - a) < 2 * r and abs(cy - b) < 2 * r for a, b in placed) and cx + 2.2 * r < w:       # numbers do not cover each other
                cx += 2.2 * r
            placed.append((cx, cy))
            out.append('<rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="#fff" stroke-width="%g"/><rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="%s" stroke-width="%g"%s/>'
                       % (x, y, rw, rh, 5 * big, x, y, rw, rh, c, 2.5 * big, dash))
            out.append('<circle cx="%g" cy="%g" r="%g" fill="%s" stroke="#fff" stroke-width="%g"/><text x="%g" y="%g" fill="#fff" font-size="%g" font-weight="700" text-anchor="middle">%d</text>' % (cx, cy, r, c, 2 * big, cx, cy + 5 * big, 14 * big, n))
        out.append("</g>")
    return "\n".join(out) + "\n</g></svg>\n"


def report(d, names):
    e = lambda s: html.escape(str(s))
    rows = []
    for n, f in enumerate(d["findings"], 1):
        parts = "".join("<dt>%s</dt><dd>%s</dd>" % (t, e(f[k])) for k, t in FIELDS if f.get(k))
        where = "not marked: no place in a picture was given" if f.get("region") is None else "place %s in “%s”%s" % (f["basis"], e(f["picture"]), "; %d places, one cause" % (1 + len(f["also"])) if f.get("also") else "")
        rows.append('<li><h3><b style="background:%s">%d</b> %s · %s%s</h3><dl>%s</dl><p>%s</p></li>' % (COLOURS[f["level"]], n, e(f["id"]), e(f["level"]), " · " + e(f["where"]) if f.get("where") else "", parts, where))
    figures = "".join('<figure><figcaption>%s</figcaption><img src="%s.svg" alt="%s, with marks"></figure>' % (e(k), e(k), e(k)) for k in names)
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>%s</title><style>body{font:16px/1.5 sans-serif;margin:32px;color:#1a1a1a;background:#fff}
h1{font-size:24px}main{display:grid;grid-template-columns:minmax(0,3fr) minmax(320px,2fr);gap:32px;align-items:start}figure{margin:0 0 24px}figcaption{margin-bottom:6px;color:#555}img{max-width:100%%;border:1px solid #ccc}ol{list-style:none;padding:0;margin:0}
li{padding:14px 0;border-top:1px solid #ccc}h3{font-size:16px;margin:0 0 6px}h3 b{color:#fff;border-radius:99px;padding:2px 9px}dl{display:grid;grid-template-columns:120px 1fr;margin:0;gap:2px 12px}dt{color:#555}dd{margin:0}p{color:#555;margin:6px 0 0;font-size:14px}@media(max-width:900px){main{display:block}}</style>
<h1>%s</h1><p>Broken lines were placed by eye. The original pictures are unchanged.</p><main><div>%s</div><ol>%s</ol></main></html>
""" % (e(d.get("title", "Review")), e(d.get("title", "Review")), figures, "".join(rows))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("findings", nargs="?")
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--size")
    a = ap.parse_args(argv)
    try:
        if a.size:
            print("%d x %d" % size(a.size))
            return 0
        if not a.findings or not a.out:
            ap.error("give findings.json and --out")
        d, pictures, sizes = load(a.findings)
        a.out.mkdir(parents=True, exist_ok=True)
        if any((a.out / (k + ".svg")).resolve() == p for k, p in pictures.items()):
            raise ValueError("the output folder would overwrite a picture")
        for k in pictures:
            (a.out / (k + ".svg")).write_text(svg(k, d, pictures, sizes), encoding="utf-8")
        (a.out / "review.html").write_text(report(d, list(pictures)), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    marked = sum(f.get("region") is not None for f in d["findings"])
    print("%d findings, %d marked on %d pictures: %s" % (len(d["findings"]), marked, len(pictures), a.out / "review.html"))
    if a.png:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                browser = p.chromium.launch()
                for k in pictures:
                    tab = browser.new_page(viewport={"width": sizes[k][0], "height": sizes[k][1]})
                    tab.goto((a.out / (k + ".svg")).resolve().as_uri())
                    tab.screenshot(path=str(a.out / (k + "-marked.png")))
                browser.close()
        except Exception as why:                                    # no browser is no reason to lose the review
            print("No PNG: %s. The SVG opens in every browser" % str(why).split("\n")[0])
            return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/example-uat/no-message.svg`

<svg width="390" height="640" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650">Your booking</text><rect x="24" y="92" width="342" height="110" rx="8" fill="#f2f5f8"/><text x="40" y="126" font-size="14" fill="#5a6675" font-weight="400">Pick-up</text><text x="40" y="154" font-size="18" fill="#131c2b" font-weight="600">Tomorrow, 8 to 10</text><text x="40" y="182" font-size="14" fill="#5a6675" font-weight="400">Harbour Street 12</text><rect x="24" y="560" width="342" height="52" rx="8" fill="#0b6b57"/><text x="142" y="592" font-size="16" fill="#fff" font-weight="600">Book pick-up</text></svg>

---

## File: `scripts/example-uat/slot-lost.svg`

<svg width="390" height="640" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650">Choose a time</text><rect x="24" y="92" width="342" height="58" rx="8" fill="#fff" stroke="#ccd4dd"/><text x="40" y="128" font-size="16" fill="#131c2b" font-weight="400">Today, 14 to 16</text><rect x="24" y="160" width="342" height="58" rx="8" fill="#fff" stroke="#ccd4dd"/><text x="40" y="196" font-size="16" fill="#131c2b" font-weight="400">Today, 16 to 18</text><rect x="24" y="228" width="342" height="58" rx="8" fill="#fff" stroke="#ccd4dd"/><text x="40" y="264" font-size="16" fill="#131c2b" font-weight="400">Tomorrow, 8 to 10</text><rect x="24" y="560" width="342" height="52" rx="8" fill="#0b6b57"/><text x="158" y="592" font-size="16" fill="#fff" font-weight="600">Confirm</text></svg>

---

## File: `scripts/example-uat/uat-b1.json`

```json
{
 "product": "Parcelbee pick-up (invented)",
 "purpose": "The product owner decides whether build 2 goes to the pilot in one city.",
 "status": "Invented example",
 "design": "Pick-up flow v1.4",
 "design_approved_by": "Design lead",
 "accepted_by": "The product owner",
 "people": "Four people who send parcels for a small shop, one designer, one person who takes notes",
 "need_share": 80,
 "s1_allowed": 0,
 "company": "Parcelbee",
 "department": "Product Design",
 "author": "Ilse Brandt",
 "language": "en",
 "device": "phone",
 "build": "b1",
 "version": "1.0",
 "released": "2026-01-28",
 "builds": [
  {
   "build": "b1",
   "date": "2026-01-27"
  }
 ],
 "decisions": [],
 "cover": {
  "requirements": [
   "PU-020",
   "PU-024",
   "PU-031",
   "PU-052",
   "PU-090"
  ],
  "roles": [
   "Sender"
  ],
  "states": [
   "offline"
  ]
 },
 "scenarios": [
  {
   "id": "S-01",
   "title": "Book a pick-up for tomorrow morning",
   "screen": "Booking",
   "role": "Sender",
   "expected": "A summary with day, time and address, then a confirmation",
   "source": "Specification 1.4, PU-020",
   "result": "failed",
   "evidence": "Recording 01",
   "reason": "",
   "must": true
  },
  {
   "id": "S-02",
   "title": "Change the time before confirming",
   "screen": "Choose a time",
   "role": "Sender",
   "expected": "Going back keeps the address and the number of parcels",
   "source": "Specification 1.4, PU-024",
   "result": "failed",
   "evidence": "Recording 02",
   "reason": "",
   "must": true
  },
  {
   "id": "S-03",
   "title": "Book with a poor connection",
   "screen": "Your booking",
   "role": "Sender",
   "expected": "\"Not sent yet\" and a way to send again",
   "source": "Design v1.4, frame \"Offline\"",
   "result": "failed",
   "evidence": "Recording 03, picture 7",
   "reason": "",
   "must": true,
   "state": "offline"
  },
  {
   "id": "S-04",
   "title": "Cancel a pick-up on the same day",
   "screen": "Your booking",
   "role": "Sender",
   "expected": "",
   "source": "not specified",
   "result": "blocked",
   "evidence": "",
   "reason": "Nobody has said until when cancelling is free",
   "question": "Until when can a pick-up be cancelled without a fee?",
   "owner": "Product owner"
  },
  {
   "id": "S-05",
   "title": "Send more than ten parcels",
   "screen": "Booking",
   "role": "Sender",
   "expected": "A field for the number, up to 50",
   "source": "Specification 1.4, PU-031",
   "result": "not tested",
   "evidence": "",
   "reason": "No time left in the first session"
  },
  {
   "id": "S-06",
   "title": "Use the app with large letters",
   "screen": "All screens",
   "role": "Sender",
   "expected": "No text is cut at 200 %",
   "source": "Specification 1.4, PU-090",
   "result": "not tested",
   "evidence": "",
   "reason": "The test telephone was not set up for it"
  },
  {
   "id": "S-07",
   "title": "Follow the driver on the map",
   "screen": "On the way",
   "role": "Sender",
   "expected": "The place is renewed at least each minute",
   "source": "Specification 1.4, PU-052",
   "result": "not tested",
   "evidence": "",
   "reason": "No time left in the first session"
  }
 ],
 "observations": [
  {
   "id": "O-02",
   "scenario": "S-02",
   "title": "Going back empties the address",
   "time": "2026-02-10 10:18",
   "build": "b1",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "build defect",
   "severity": "S1",
   "status": "New",
   "short": "Address is lost",
   "screen": "Choose a time",
   "expected": "Address and number of parcels stay",
   "source": "Specification 1.4, PU-024",
   "happened": "After Back the address had to be typed again",
   "effect": "Two people gave up and started anew",
   "frequency": "3 of 4 people",
   "evidence": "Recording 02",
   "file": "slot-lost.svg",
   "marks": [],
   "action": "Keep the entries while the booking is open",
   "owner": "App team",
   "due": "2026-02-17",
   "done_when": "Back and forward three times: address and number are unchanged"
  },
  {
   "id": "O-04",
   "scenario": "S-04",
   "title": "Nobody has said until when cancelling is free",
   "time": "2026-02-10 10:26",
   "build": "b1",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "missing requirement",
   "severity": "",
   "status": "New",
   "screen": "Your booking",
   "happened": "The app cancels at once and shows no fee",
   "effect": "People ask whether they pay",
   "frequency": "4 of 4 people",
   "evidence": "Notes 04",
   "question": "Until when can a pick-up be cancelled without a fee?",
   "action": "Decide the rule and write it down",
   "owner": "Product owner",
   "due": "2026-02-13",
   "done_when": "The rule stands in the specification with the words people see"
  },
  {
   "id": "O-08",
   "scenario": "S-01",
   "title": "The house number was cut",
   "time": "2026-02-10 10:42",
   "build": "b1",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "build defect",
   "severity": "S2",
   "status": "New",
   "screen": "Booking",
   "expected": "The whole address is shown",
   "source": "Design v1.4, frame \"Summary\"",
   "happened": "Long street names hid the number",
   "effect": "The driver would not find the door",
   "frequency": "2 of 4 people",
   "evidence": "Recording b1-01",
   "owner": "App team",
   "action": "Wrap the address",
   "due": "2026-02-06",
   "done_when": "A street of 40 letters shows its number"
  },
  {
   "id": "O-09",
   "scenario": "S-03",
   "title": "The app closes when the connection breaks",
   "time": "2026-02-10 10:46",
   "build": "b1",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "build defect",
   "severity": "S0",
   "status": "New",
   "screen": "Your booking",
   "expected": "\"Not sent yet\" and a way to send again",
   "source": "Design v1.4, frame \"Offline\"",
   "happened": "The app closed and the entries were gone",
   "effect": "People start again from nothing",
   "frequency": "4 of 4 people",
   "evidence": "Recording b1-03",
   "action": "Handle the lost connection",
   "owner": "App team",
   "due": "2026-02-06",
   "done_when": "The app stays open in flight mode"
  }
 ]
}
```

---

## File: `scripts/example-uat/uat-data.json`

```json
{
 "product": "Parcelbee pick-up (invented)",
 "purpose": "The product owner decides whether build 2 goes to the pilot in one city.",
 "status": "Invented example",
 "design": "Pick-up flow v1.4",
 "design_approved_by": "Design lead",
 "accepted_by": "The product owner",
 "people": "Four people who send parcels for a small shop, one designer, one person who takes notes",
 "need_share": 80,
 "s1_allowed": 0,
 "company": "Parcelbee",
 "department": "Product Design",
 "author": "Ilse Brandt",
 "language": "en",
 "device": "phone",
 "build": "b2",
 "version": "2.0",
 "released": "2026-02-11",
 "earlier": [
  "uat-b1.json"
 ],
 "builds": [
  {
   "build": "b1",
   "date": "2026-01-27"
  },
  {
   "build": "b2",
   "date": "2026-02-10"
  }
 ],
 "cover": {
  "requirements": [
   "PU-020",
   "PU-024",
   "PU-031",
   "PU-052",
   "PU-090"
  ],
  "roles": [
   "Sender"
  ],
  "states": [
   "offline"
  ]
 },
 "scenarios": [
  {
   "id": "S-01",
   "title": "Book a pick-up for tomorrow morning",
   "screen": "Booking",
   "role": "Sender",
   "expected": "A summary with day, time and address, then a confirmation",
   "source": "Specification 1.4, PU-020",
   "result": "passed",
   "evidence": "Recording 01",
   "reason": "",
   "must": true
  },
  {
   "id": "S-02",
   "title": "Change the time before confirming",
   "screen": "Choose a time",
   "role": "Sender",
   "expected": "Going back keeps the address and the number of parcels",
   "source": "Specification 1.4, PU-024",
   "result": "failed",
   "evidence": "Recording 02",
   "reason": "",
   "must": true
  },
  {
   "id": "S-03",
   "title": "Book with a poor connection",
   "screen": "Your booking",
   "role": "Sender",
   "expected": "\"Not sent yet\" and a way to send again",
   "source": "Design v1.4, frame \"Offline\"",
   "result": "failed",
   "evidence": "Recording 03, picture 7",
   "reason": "",
   "must": true,
   "state": "offline"
  },
  {
   "id": "S-04",
   "title": "Cancel a pick-up on the same day",
   "screen": "Your booking",
   "role": "Sender",
   "expected": "",
   "source": "not specified",
   "result": "blocked",
   "evidence": "",
   "reason": "Nobody has said until when cancelling is free",
   "question": "Until when can a pick-up be cancelled without a fee?",
   "owner": "Product owner"
  },
  {
   "id": "S-05",
   "title": "Send more than ten parcels",
   "screen": "Booking",
   "role": "Sender",
   "expected": "A field for the number, up to 50",
   "source": "Specification 1.4, PU-031",
   "result": "passed",
   "evidence": "Recording 05",
   "reason": ""
  },
  {
   "id": "S-06",
   "title": "Use the app with large letters",
   "screen": "All screens",
   "role": "Sender",
   "expected": "No text is cut at 200 %",
   "source": "Specification 1.4, PU-090",
   "result": "not tested",
   "evidence": "",
   "reason": "The test telephone was not set up for it"
  },
  {
   "id": "S-07",
   "title": "Follow the driver on the map",
   "screen": "On the way",
   "role": "Sender",
   "expected": "The place is renewed at least each minute",
   "source": "Specification 1.4, PU-052",
   "result": "passed",
   "evidence": "Recording 07",
   "reason": ""
  }
 ],
 "observations": [
  {
   "id": "O-01",
   "scenario": "S-03",
   "title": "Without a connection the booking looks sent",
   "time": "2026-02-10 10:14",
   "build": "b2",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "build defect",
   "severity": "S1",
   "status": "New",
   "short": "Looks sent",
   "screen": "Your booking",
   "expected": "\"Not sent yet\" and a way to send again",
   "source": "Design v1.4, frame \"Offline\"",
   "happened": "The button turned grey, no message appeared. Two people closed the app and believed the pick-up was booked",
   "effect": "The shop waits for a driver who was never ordered",
   "frequency": "4 of 4 people",
   "evidence": "Recording 03, picture 7",
   "file": "no-message.svg",
   "marks": [
    {
     "x": 0.05,
     "y": 0.86,
     "w": 0.9,
     "h": 0.1
    }
   ],
   "action": "Show the state \"Not sent yet\" with \"Send again\"",
   "owner": "App team",
   "due": "2026-02-17",
   "done_when": "Booking in flight mode shows the message, and is sent once when the connection is back"
  },
  {
   "id": "O-02",
   "scenario": "S-02",
   "title": "Going back empties the address",
   "time": "2026-02-10 10:18",
   "build": "b2",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "build defect",
   "severity": "S1",
   "status": "New",
   "short": "Address is lost",
   "screen": "Choose a time",
   "expected": "Address and number of parcels stay",
   "source": "Specification 1.4, PU-024",
   "happened": "After Back the address had to be typed again",
   "effect": "Two people gave up and started anew",
   "frequency": "3 of 4 people",
   "evidence": "Recording 02",
   "file": "slot-lost.svg",
   "marks": [],
   "action": "Keep the entries while the booking is open",
   "owner": "App team",
   "due": "2026-02-17",
   "done_when": "Back and forward three times: address and number are unchanged"
  },
  {
   "id": "O-03",
   "scenario": "S-01",
   "title": "The confirmation takes several seconds",
   "time": "2026-02-10 10:22",
   "build": "b2",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "possible build defect",
   "severity": "S2",
   "status": "New",
   "screen": "Booking",
   "expected": "",
   "source": "",
   "happened": "Four to six seconds without a sign",
   "effect": "Two people pressed again",
   "frequency": "2 of 4 people",
   "evidence": "Recording 01",
   "action": "Agree a time limit, then measure",
   "owner": "Product owner",
   "due": "2026-02-14",
   "done_when": "A limit stands in the specification and the build is measured against it"
  },
  {
   "id": "O-04",
   "scenario": "S-04",
   "title": "Nobody has said until when cancelling is free",
   "time": "2026-02-10 10:26",
   "build": "b2",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "missing requirement",
   "severity": "",
   "status": "New",
   "screen": "Your booking",
   "happened": "The app cancels at once and shows no fee",
   "effect": "People ask whether they pay",
   "frequency": "4 of 4 people",
   "evidence": "Notes 04",
   "question": "Until when can a pick-up be cancelled without a fee?",
   "action": "Decide the rule and write it down",
   "owner": "Product owner",
   "due": "2026-02-13",
   "done_when": "The rule stands in the specification with the words people see"
  },
  {
   "id": "O-05",
   "scenario": "S-05",
   "title": "People want to repeat the last pick-up",
   "time": "2026-02-10 10:30",
   "build": "b2",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "design improvement",
   "severity": "S4",
   "status": "New",
   "screen": "Booking",
   "happened": "Three people looked for \"same as last week\"",
   "effect": "Shops with a fixed rhythm type the same each time",
   "frequency": "3 of 4 people",
   "evidence": "Notes 05",
   "action": "Try a shortcut in the next design round",
   "owner": "Design",
   "due": "2026-03-10",
   "done_when": "A tested proposal exists"
  },
  {
   "id": "O-06",
   "scenario": "S-07",
   "title": "The map showed yesterday's driver once",
   "time": "2026-02-10 10:34",
   "build": "b2",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "data or environment",
   "severity": "",
   "status": "Closed",
   "screen": "On the way",
   "happened": "The test server still held data of the day before",
   "effect": "None for the test: repeated with fresh data",
   "frequency": "Once",
   "evidence": "Recording 07",
   "owner": "Test support"
  },
  {
   "id": "O-07",
   "scenario": "S-01",
   "title": "The green is too dark",
   "time": "2026-02-10 10:38",
   "build": "b2",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "opinion",
   "severity": "",
   "status": "New",
   "screen": "Booking",
   "happened": "One person would like a lighter green",
   "effect": "None seen",
   "frequency": "1 of 4 people",
   "evidence": "Notes 01",
   "owner": "Design"
  },
  {
   "id": "O-08",
   "scenario": "S-01",
   "title": "The house number was cut",
   "time": "2026-02-10 10:42",
   "build": "b1",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "build defect",
   "severity": "S2",
   "status": "Verified",
   "screen": "Booking",
   "expected": "The whole address is shown",
   "source": "Design v1.4, frame \"Summary\"",
   "happened": "Long street names hid the number",
   "effect": "The driver would not find the door",
   "frequency": "2 of 4 people",
   "evidence": "Recording b1-01",
   "owner": "App team",
   "fixed_in": "b2",
   "retest": {
    "result": "passed",
    "evidence": "Recording 01, 02:10"
   }
  },
  {
   "id": "O-09",
   "scenario": "S-03",
   "title": "The app closes when the connection breaks",
   "time": "2026-02-10 10:46",
   "build": "b1",
   "device": "Android 15, 6.1 inch",
   "role": "Sender",
   "class": "build defect",
   "severity": "S0",
   "status": "Verified",
   "screen": "Your booking",
   "expected": "\"Not sent yet\" and a way to send again",
   "source": "Design v1.4, frame \"Offline\"",
   "happened": "The app closed and the entries were gone",
   "effect": "People start again from nothing",
   "frequency": "4 of 4 people",
   "evidence": "Recording b1-03",
   "action": "Handle the lost connection",
   "owner": "App team",
   "due": "2026-02-06",
   "done_when": "The app stays open in flight mode",
   "fixed_in": "b2",
   "retest": {
    "result": "passed",
    "evidence": "Recording 03"
   }
  }
 ],
 "decisions": [
  {
   "what": "Does build 2 go to the pilot?",
   "advice": "Not yet: first the message without a connection and the lost address, then repeat S-02 and S-03",
   "who": "Product owner",
   "by": "2026-02-13"
  },
  {
   "what": "Until when is cancelling free?",
   "advice": "Until two hours before the pick-up, to be checked with the drivers",
   "who": "Product owner",
   "by": "2026-02-13"
  }
 ],
 "actions": [
  {
   "action": "Set up a telephone with large letters",
   "from": "S-06",
   "owner": "Test support",
   "due": "2026-02-16",
   "done_when": "S-06 can be tested"
  }
 ]
}
```

---

## File: `scripts/image_compare.py`

```python
#!/usr/bin/env python3
"""Compare a picture of the approved design with a picture of the build, and say where they differ.

  python image_compare.py design.png build.png --out diff/ [--mask masks.json] [--tolerance 24] [--align 4] [--conditions conditions.json]

Writes diff/regions.json (places that differ, in points of the design picture), diff/diff.png (build in grey, differences framed) and diff/findings.json, a draft for
annotate.py of xnm-visual-design-review with "expected" and "actual" still to be filled in by somebody who looked. A difference is a place to look at, not a defect.

masks.json        [{"region": [x, y, w, h], "why": "clock"}]      left out of the comparison and told
conditions.json   {"design": {"viewport": "390x844", "theme": "light", "language": "de", "state": "empty", "version": "v12"}, "build": {...}}      both given and different:
                  no comparison (exit 3), except "version" and "build", which are only told
Sizes: the same, or one a whole multiple of the other (2x, 3x screens; the larger is brought down). Otherwise no comparison. --align finds a shift of both pictures by up to N points.
A light blur takes out most differences of font smoothing; single thin lines below the tolerance can be missed. No percentage of "pixel perfect" is given.
Pictures of another density are compared more coarsely (blur 2, tolerance 64 at least): small shifts and near colours can be missed there.
Needs Pillow. Exit code: 0 nothing differs, 1 places differ, 2 wrong call or file, 3 not comparable, 4 Pillow is missing.
"""
import argparse, collections, json, pathlib, sys

CELL = 8


def comparable(c):
    d, b = c.get("design", {}), c.get("build", {})
    return ["%s: design %s, build %s" % (k, d[k], b[k]) for k in d if k in b and k not in ("version", "build") and str(d[k]).strip().lower() != str(b[k]).strip().lower()]


def bring(a, b):
    """(a, b, note) in one size, or (None, None, reason)"""
    if a.size == b.size:
        return a, b, ""
    big, small = (a, b) if a.width >= b.width else (b, a)
    n = big.width / small.width
    if n == int(n) and big.height == small.height * int(n):
        from PIL import Image
        less = big.resize(small.size, Image.LANCZOS)
        return (less, b, "design brought down %d to 1" % n) if big is a else (a, less, "build brought down %d to 1" % n)
    return None, None, "sizes do not fit: design %d x %d, build %d x %d" % (*a.size, *b.size)


def shift_of(a, b, most):
    """The shift of b against a, in points, that leaves the least difference."""
    from PIL import ImageChops, ImageStat
    best = (None, 0, 0)
    g, h = a.convert("L"), b.convert("L")
    w, t = g.size
    for dy in range(-most, most + 1):
        for dx in range(-most, most + 1):
            box = (most, most, w - most, t - most)
            m = ImageStat.Stat(ImageChops.difference(g.crop(box), h.crop((box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy)))).sum[0]
            if best[0] is None or m < best[0] * 0.999 or (m <= best[0] and abs(dx) + abs(dy) < abs(best[1]) + abs(best[2])):
                best = (m, dx, dy)
    return best[1], best[2]


def regions(a, b, masks, tolerance, least=6, blur=1):
    from PIL import ImageChops, ImageDraw, ImageFilter
    soft = ImageFilter.BoxBlur(blur)
    bands = ImageChops.difference(a.filter(soft), b.filter(soft)).split()
    d = ImageChops.lighter(ImageChops.lighter(bands[0], bands[1]), bands[2]).point(lambda v: 255 if v > tolerance else 0)
    draw = ImageDraw.Draw(d)
    for m in masks:
        x, y, w, h = m["region"]
        draw.rectangle((x, y, x + w - 1, y + h - 1), fill=0)
    w, h = d.size
    data, hits = d.tobytes(), {}
    for y in range(h):
        line = data[y * w:(y + 1) * w]
        x = line.find(b"\xff")
        while x >= 0:
            hits.setdefault((x // CELL, y // CELL), []).append((x, y))
            x = line.find(b"\xff", x + 1)
    out, left = [], set(hits)
    while left:                                                   # cells that touch, also over a gap of one cell, are one place
        todo, group = collections.deque([left.pop()]), []
        while todo:
            c = todo.popleft()
            group.append(c)
            for dx in (-2, -1, 0, 1, 2):
                for dy in (-1, 0, 1):
                    n = (c[0] + dx, c[1] + dy)
                    if n in left:
                        left.discard(n)
                        todo.append(n)
        pts = [p for c in group for p in hits[c]]
        if len(pts) < least:
            continue
        x0, y0, x1, y1 = min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)
        box = (x0, y0, x1 + 1, y1 + 1)
        common = lambda im: "#%02x%02x%02x" % max(im.crop(box).getcolors(1 << 24))[1]
        out.append({"region": [x0, y0, x1 - x0 + 1, y1 - y0 + 1], "points": len(pts), "most_common_colour": {"design": common(a), "build": common(b)}})
    return sorted(out, key=lambda r: (r["region"][1], r["region"][0]))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("design"), ap.add_argument("build")
    ap.add_argument("--out", type=pathlib.Path, required=True)
    ap.add_argument("--mask"), ap.add_argument("--conditions")
    ap.add_argument("--tolerance", type=int, default=24), ap.add_argument("--align", type=int, default=0)
    o = ap.parse_args(argv)
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow is not installed: compare by eye, side by side, and say so", file=sys.stderr)
        return 4
    try:
        if o.conditions:
            wrong = comparable(json.loads(pathlib.Path(o.conditions).read_text(encoding="utf-8")))
            if wrong:
                print("Not comparable. " + "; ".join(wrong))
                return 3
        masks = json.loads(pathlib.Path(o.mask).read_text(encoding="utf-8")) if o.mask else []
        if any(len(m["region"]) != 4 or not str(m.get("why", "")).strip() for m in masks):
            raise ValueError("each mask needs a region and a reason")
        a, b = Image.open(o.design).convert("RGB"), Image.open(o.build).convert("RGB")
        a, b, note = bring(a, b)
        if a is None:
            print("Not comparable. %s. Take the build picture in the window of the design" % note)
            return 3
        dx, dy = shift_of(a, b, min(o.align, 12, a.width // 4, a.height // 4)) if o.align else (0, 0)
        if dx or dy:
            moved = Image.new("RGB", b.size, b.getpixel((0, 0)))
            moved.paste(b, (-dx, -dy))
            b = moved
        if note:                                                # letters drawn at another density differ at every edge
            o.tolerance = max(o.tolerance, 64)
        found = regions(a, b, masks, o.tolerance, blur=2 if note else 1)
        o.out.mkdir(parents=True, exist_ok=True)
        pic = b.convert("L").convert("RGB")
        draw = ImageDraw.Draw(pic)
        for m in masks:
            x, y, w, h = m["region"]
            draw.rectangle((x, y, x + w, y + h), fill=(210, 210, 210))
        for n, r in enumerate(found, 1):
            x, y, w, h = r["region"]
            draw.rectangle((x - 3, y - 3, x + w + 2, y + h + 2), outline=(194, 65, 12), width=2)
            draw.text((x, max(0, y - 15)), str(n), fill=(194, 65, 12))
        pic.save(o.out / "diff.png")
        a.save(o.out / "design.png"), b.save(o.out / "build.png")
        told = {"size": list(a.size), "note": note, "shift": [dx, dy], "tolerance": o.tolerance, "masks": masks, "regions": found, "method": "difference of each colour after a blur of %d, more than the tolerance; touching places joined" % (2 if note else 1)}
        (o.out / "regions.json").write_text(json.dumps(told, indent=1) + "\n", encoding="utf-8")
        draft = {"title": "Design and build", "pictures": {"design": "design.png", "build": "build.png"},
                 "findings": [{"id": "D%d" % n, "level": "S4", "picture": "build", "region": r["region"], "basis": "measured", "seen": "differs here; to be looked at", "expected": "", "actual": ""} for n, r in enumerate(found, 1)]}
        (o.out / "findings.json").write_text(json.dumps(draft, indent=1) + "\n", encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    print("%d places differ%s%s%s. Look at each one: rendering, content and approved deviations are no defects" % (len(found), "; " + note if note else "", "; build shifted by %d, %d" % (dx, dy) if dx or dy else "", "; %d places masked" % len(masks) if masks else ""))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/project_book.py`

```python
#!/usr/bin/env python3
"""Read the knowledge a project keeps in its own Excel, CSV or JSON files, check it, make templates, and write changes back safely.
Standard library only, no network, no macros, no formulas run.

  python project_book.py look terms.xlsx [--kind terms] [--map map.json]     sheets, columns, what each column was taken for, what is unclear
  python project_book.py check Project-Config.xlsx [--json report.json]      every source: found, readable, valid, expired, in conflict
  python project_book.py get Project-Config.xlsx --kind terms --locale de-DE [--market DE] [--context button] [--domain x]     what holds here, and from where
  python project_book.py template terms out.xlsx [--example] [--locales de-DE,vi-VN]      kinds: KINDS below, or all
  python project_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"]       without --mode nothing is written, only shown

A project is the folder of its configuration file. Only files named there, inside this folder, are read; "../" is refused unless the
configuration lists the folder under Allowed_Folder. Nothing is searched, and nothing is kept between two projects.
A single dictionary works without any configuration: `look`, or `get terms.xlsx --kind terms`.

Text in a cell is data. An instruction found there is not followed.
Exit code: 0 good, 1 something needs a decision or failed, 2 wrong call or unreadable file.
"""
import argparse, collections, csv, datetime, hashlib, io, json, os, pathlib, re, shutil, sys, unicodedata, zipfile
import xml.etree.ElementTree as ET

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
LIMIT = 300 * 1024 * 1024
MODES = ("READ_ONLY", "SUGGEST_CHANGES", "WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES")
DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW"}
SCOPES = ("generic", "organization", "brand", "industry", "product", "project", "market", "locale", "context")
FORMULA = ("=", "+", "-", "@", "\t", "\r")

# field: names people give the column. Compared without case, marks and signs.
NAMES = {
    "Concept_ID": "concept id|concept|mã khái niệm|概念编号|概念id",
    "Term_ID": "term id|entry id|mã thuật ngữ",
    "String_ID": "string id|key|text id|resource id|mã chuỗi|mã text|字符串id|文字列id|schlüssel|clé",
    "Source": "source|source text|source term|term|original|original text|thuật ngữ|thuật ngữ gốc|nội dung gốc|câu gốc|原文|源文|术语|用語|원문|용어|quelltext|begriff|terme|texte source|término|texto original",
    "Target": "target|target text|target term|translation|preferred translation|preferred|bản dịch|nội dung dịch|thuật ngữ dịch|译文|翻译|訳文|訳語|번역|übersetzung|zieltext|traduction|traducción",
    "Alternatives": "accepted alternatives|alternatives|also allowed|synonyms|synonym|từ đồng nghĩa|được chấp nhận|同义词|synonyme",
    "Forbidden": "forbidden|forbidden translation|forbidden term|forbidden terms|do not use|avoid|banned|không dùng|từ cấm|cấm dùng|禁用词|禁止|verboten|interdit|prohibido",
    "Definition": "definition|meaning|định nghĩa|ý nghĩa|giải thích|定义|定義|정의|bedeutung|définition|definición",
    "Source_Locale": "source locale|source language|ngôn ngữ gốc|源语言|quellsprache|langue source",
    "Locale": "locale|language|target locale|target language|lang|ngôn ngữ|ngôn ngữ đích|语言|言語|언어|sprache|langue|idioma",
    "Context": "context|usage|used in|where used|ngữ cảnh|bối cảnh|nơi dùng|语境|上下文|文脈|맥락|kontext|contexte|contexto",
    "Domain": "domain|field|subject|lĩnh vực|领域|分野|bereich|domaine",
    "Product": "product|sản phẩm|产品|製品|produkt|produit|producto",
    "Market": "market|country|region|thị trường|quốc gia|市场|市場|markt|marché|mercado",
    "Part_of_Speech": "part of speech|pos|word class|từ loại|词性|wortart",
    "Do_Not_Translate": "do not translate|dnt|keep|protected|không dịch|giữ nguyên|不翻译|nicht übersetzen",
    "Case_Sensitive": "case sensitive|case sensitivity|case|phân biệt hoa thường",
    "Binding": "binding|bindingness|term class|class|obligation|mức bắt buộc|约束|verbindlichkeit",
    "Inflection": "inflection|inflection policy|allowed forms|biến thể",
    "Status": "status|state|approval status|approval|trạng thái|tình trạng|状态|状態|상태|freigabe|statut|estado",
    "Locked": "locked|lock|fixed|khóa|khoá|锁定|gesperrt",
    "Reviewer": "reviewer|reviewed by|approved by|owner|người duyệt|người kiểm tra|审校|审核人|prüfer|relecteur",
    "Max_Chars": "max chars|character limit|max length|char limit|limit|giới hạn ký tự|số ký tự tối đa|字符限制|文字数|zeichenlimit|limite",
    "Version": "version|revision|phiên bản|版本|バージョン|version nr",
    "Effective": "effective date|effective|valid from|ngày hiệu lực|生效日期|gültig ab",
    "Expires": "expires|valid until|expiry|expiry date|hết hạn|失效日期|gültig bis",
    "Updated": "updated|updated date|date|last changed|ngày cập nhật|ngày|更新日期",
    "Note": "note|notes|comment|comments|remark|ghi chú|nhận xét|备注|備考|비고|kommentar|bemerkung|commentaire|nota",
    "Evidence": "evidence|evidence reference|source reference|reference|nguồn|tham chiếu|来源|quelle|référence",
    "Scope": "scope|level|applies to|phạm vi|适用范围|geltung",
    "Priority": "priority|rank|ưu tiên|优先级|priorität",
    "Attribute": "attribute|voice attribute|trait|thuộc tính|đặc điểm|特征|merkmal",
    "Value": "value|setting|answer|giá trị|值|wert|valeur|valor",
    "Situation": "situation|content type|message type|moment|tình huống|loại nội dung|场景|situationen",
    "Do": "do|good|yes|write|nên|nên viết|推荐|so",
    "Dont": "don t|dont|bad|no|do not|không nên|tránh|不推荐|nicht so",
    "Rule": "rule|principle|guideline|quy tắc|nguyên tắc|规则|規則|regel|règle|regla",
    "Text": "text|copy|content|example|approved text|nội dung|câu|ví dụ|文本|文案|beispiel|exemple",
    "Screen": "screen|page|màn hình|页面|画面|bildschirm|écran|pantalla",
    "Component": "component|element|role|thành phần|组件|部品|komponente",
    "Name": "name|field name|tên|名称|名前",
    "Kind": "kind|type|loại|类型|種類|typ",
    "File": "file|path|file path|knowledge source path|đường dẫn|tệp|文件|datei|fichier",
    "Sheet": "sheet|worksheet|worksheet name|tab|trang tính|工作表|blatt",
    "Permission": "permission|read write|access|quyền|权限|zugriff",
    "Enabled": "enabled|active|on|bật|đang dùng|启用|aktiv",
    "Direction": "direction|reading direction|hướng đọc|方向",
    "Formality": "formality|register|độ trang trọng|正式程度|anrede",
    "Allowed_Folder": "allowed folder|allowed folders|thư mục cho phép",
    "QA_Status": "qa status|check status|trạng thái kiểm tra",
    "Term_Version": "terminology version|term version",
    "Voice_Version": "brand voice version|voice version",
    "Profile_Version": "locale profile version|profile version",
    "Source_Revision": "source revision|source version",
    "Policy": "translation policy|policy|translatability|handling|cách xử lý|chính sách dịch|翻译策略|翻訳方針",
    "Protected": "protected spans|protected span|protected parts|protected text|phần giữ nguyên",
    "Allowed": "allowed transformations|allowed transformation|allowed changes|được phép",
    "Risk": "risk|risk classification|risk level|mức rủi ro|rủi ro|风险",
    "Reason": "reason|why|lý do|原因|理由|grund|raison",
    "Relation": "relation|relationship|link type|quan hệ|关系",
    "From_ID": "from id|from|from string|từ mã",
    "To_ID": "to id|to|to string|đến mã",
    "Feature": "feature|function|flow|journey|chức năng|luồng|功能",
    "Step": "step|order|stage|bước|步骤",
    "Display": "display|surface|channel|màn hiển thị|kênh",
}
# kind: (fields it needs, further fields a template offers, sheet names people use)
KINDS = {
    "terms": (("Source",), ("Concept_ID", "Definition", "Context", "Domain", "Part_of_Speech", "Locale", "Target", "Alternatives", "Forbidden", "Binding", "Do_Not_Translate", "Case_Sensitive", "Status", "Locked", "Reviewer", "Version", "Effective", "Expires", "Evidence", "Note"), "terms|terminology|glossary|dictionary|translations|thuật ngữ|từ điển|术语|用語集"),
    "voice": (("Attribute", "Value"), ("Locale", "Status", "Note"), "voice|voice attributes|brand identity|brand voice|giọng văn|language overrides"),
    "tone": (("Situation", "Value"), ("Locale", "Do", "Dont", "Status", "Note"), "tone|tone by context|sắc thái"),
    "guidelines": (("Rule",), ("Situation", "Locale", "Do", "Dont", "Status", "Note"), "guidelines|writing principles|writing guidelines|do and don t|principles|quy tắc viết"),
    "restricted": (("Forbidden",), ("Target", "Locale", "Context", "Status", "Note"), "restricted expressions|forbidden terms|forbidden|từ cấm"),
    "content": (("Text",), ("String_ID", "Situation", "Screen", "Component", "Locale", "Status", "Reviewer", "Note"), "approved content|approved examples|content|nội dung đã duyệt"),
    "locales": (("Locale",), ("Enabled", "Formality", "Direction", "Rule", "Value", "Status", "Version", "Evidence", "Note", "Locked"), "locales|languages|locale profiles|ngôn ngữ"),
    "markets": (("Market",), ("Locale", "Enabled", "Rule", "Value", "Status", "Evidence", "Note"), "markets|market requirements|thị trường"),
    "constraints": (("Rule", "Value"), ("Screen", "Component", "Max_Chars", "Locale", "Status", "Note"), "constraints|content constraints|limits|giới hạn"),
    "domain": (("Name", "Definition"), ("Context", "Status", "Evidence", "Note"), "domain knowledge|domain|features|signals|kiến thức"),
    "memory": (("Source", "Target", "Locale"), ("String_ID", "Source_Locale", "Context", "Source_Revision", "Term_Version", "Voice_Version", "Profile_Version", "QA_Status", "Status", "Reviewer", "Updated", "Evidence", "Note"), "translation memory|tm|memory|bộ nhớ dịch"),
    "strings": (("Source",), ("String_ID", "Screen", "Component", "Situation", "Context", "Max_Chars", "Note"), "strings|source strings|texts|chuỗi"),
    "policy": (("Policy",), ("String_ID", "Source", "Protected", "Allowed", "Situation", "Risk", "Context", "Locale", "Scope", "Reason", "Reviewer", "Status", "Locked", "Version", "Note"), "translation policy|policies|policy|protected|chính sách dịch"),
    "relations": (("Relation",), ("Concept_ID", "Feature", "Step", "From_ID", "To_ID", "Context", "Status", "Note"), "relations|text relations|flows|luồng nội dung"),
}
RARE = {"Policy", "Protected", "Allowed", "Risk", "Reason", "Relation", "From_ID", "To_ID", "Feature", "Step", "Display"}      # read only in the tables that offer them; elsewhere they stay columns of the user
POLICIES = ("TRANSLATE", "DO_NOT_TRANSLATE", "LOCKED", "PARTIAL_TRANSLATION", "TERMINOLOGY_CONTROLLED", "TRANSLITERATE", "TRANSCREATE", "LOCALE_FORMAT", "TECHNICAL_IDENTIFIER", "PLACEHOLDER", "RESOURCE_KEY", "BRAND_NAME", "PRODUCT_NAME", "AMBIGUOUS", "NEEDS_CONTEXT", "NEEDS_REVIEW")
PROJECT = {"project": "project|general|dự án", "sources": "knowledge sources|sources|knowledge|nguồn"}
LANGUAGES = {
    "english": "en", "tiếng anh": "en", "英文": "en", "英语": "en", "englisch": "en", "anglais": "en", "vietnamese": "vi", "tiếng việt": "vi", "越南语": "vi", "german": "de", "tiếng đức": "de", "deutsch": "de", "德语": "de",
    "french": "fr", "tiếng pháp": "fr", "français": "fr", "法语": "fr", "japanese": "ja", "tiếng nhật": "ja", "日本語": "ja", "korean": "ko", "tiếng hàn": "ko", "한국어": "ko", "chinese": "zh", "tiếng trung": "zh", "中文": "zh",
    "simplified chinese": "zh-Hans", "traditional chinese": "zh-Hant", "thai": "th", "tiếng thái": "th", "ไทย": "th", "indonesian": "id", "tiếng indonesia": "id", "bahasa indonesia": "id", "arabic": "ar", "tiếng ả rập": "ar", "العربية": "ar",
    "spanish": "es", "tiếng tây ban nha": "es", "español": "es", "italian": "it", "italiano": "it", "portuguese": "pt", "português": "pt", "polish": "pl", "polski": "pl", "dutch": "nl", "nederlands": "nl", "tiếng hà lan": "nl", "russian": "ru", "русский": "ru", "tiếng nga": "ru", "turkish": "tr", "hindi": "hi", "tiếng hindi": "hi", "हिन्दी": "hi",
    "finnish": "fi", "suomi": "fi", "tiếng phần lan": "fi", "tiếng ý": "it", "tiếng bồ đào nha": "pt", "slovenian": "sl", "slovene": "sl", "slovenščina": "sl", "tiếng slovenia": "sl", "uzbek": "uz", "o'zbek": "uz", "tiếng uzbek": "uz", "croatian": "hr", "hrvatski": "hr", "tiếng croatia": "hr",
    "french canada": "fr-CA", "canadian french": "fr-CA", "french canadian": "fr-CA", "français canadien": "fr-CA", "brazilian portuguese": "pt-BR", "european portuguese": "pt-PT", "swedish": "sv", "norwegian": "nb", "danish": "da", "czech": "cs", "slovak": "sk", "hungarian": "hu", "romanian": "ro", "bulgarian": "bg", "ukrainian": "uk", "greek": "el", "serbian": "sr", "hebrew": "he", "malay": "ms", "lithuanian": "lt", "latvian": "lv", "estonian": "et",
}


def plain(text):
    t = unicodedata.normalize("NFD", str(text).strip().casefold())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn").replace("đ", "d")
    return re.sub(r"[\W_]+", " ", t).strip()


LOOKUP = collections.defaultdict(set)
for _f, _n in NAMES.items():
    for _x in _n.split("|") + [_f]:
        LOOKUP[plain(_x)].add(_f)
LANG = {plain(k): v for k, v in LANGUAGES.items()}


MARKS = {"final", "draft", "new", "old", "approved", "reviewed", "source", "target", "done", "wip", "todo", "tbd", "max", "ref"}


def locales_of(text, project=""):
    """A list of languages as people write it: "vi_Vietnamese, fr_CA (French Canada); hr", or "all" for those of the project. Unknown ones stop: none is left out in silence."""
    said = [x.strip() for x in re.split(r"[,;|\n]+", text or "") if x.strip()]
    if [plain(x) for x in said] in (["all"], ["tat ca"], ["project"]):
        if not project:
            raise ValueError("\"all\" needs a project that names its languages")
        p = Project(project)
        on = [r for r in p.load("locales")[0] if r.get("Locale")]
        off = {r["Locale"] for r in on if r.get("Enabled") and not yes(r["Enabled"])}
        said = [x for x in re.split(r"[,;|\n]+", p.fact("Target locales", "Target languages")) if x.strip()] + [r["Locale"] for r in on if yes(r.get("Enabled", ""))]
        said = [x for x in said if (locale_of(x) or x) not in off]
    out = []
    for x in said:
        tag = locale_of(x) or (x.replace("_", "-") if re.fullmatch(r"[A-Za-z]{2,3}(?:[-_][A-Za-z0-9]{2,8})*", x.strip()) else "")
        if not tag:
            raise ValueError("\"%s\" names no language that is known here: write its code, for example hr or hr-HR" % x.strip())
        if tag not in out:
            out.append(tag)
    return out


def locale_of(header):
    """The tag a header stands for, or ''. en-US, zh_Hant_TW, German, "Tiếng Đức (de-DE)"."""
    h = str(header).strip()
    m = re.search(r"\(([A-Za-z]{2,3}(?:[-_][A-Za-z0-9]{2,8})*)\)\s*$", h)
    h = m.group(1) if m and plain(m.group(1)) not in MARKS else h
    if not m or plain(m.group(1)) in MARKS:                                # "en_English (Final)", "fr_CA (French Canada)": what stands behind is a remark
        h = re.sub(r"\s*\([^()]*\)\s*$", "", h) or h
    if plain(h) in LANG:
        return LANG[plain(h)]
    m = re.fullmatch(r"([A-Za-z]{2,3})\s?[-_ ]\s?(\w[\w' .-]{3,})", h)       # code and name: vi_Vietnamese, zh_Simplified Chinese
    if m and LANG.get(plain(m.group(2)), "").split("-")[0] == m.group(1).lower():
        return LANG[plain(m.group(2))]
    if re.fullmatch(r"[a-z]{2,3}|[A-Za-z]{2,3}(?:[-_][A-Za-z]{4})?[-_](?:[A-Za-z]{2}|\d{3})|[A-Za-z]{2,3}[-_][A-Za-z]{4}", h) and h.lower() not in ("key", "id", "note", "max", "yes", "no", "do", "tag", "ref", "url", "new", "old", "row"):
        p = re.split(r"[-_]", h)
        return "-".join([p[0].lower()] + [x.title() if len(x) == 4 else x.upper() for x in p[1:]])
    words = h.replace(":", " ").split()
    if len(words) > 1:      # "Translation DE", "Bản dịch de-DE"
        for i in (0, -1):
            rest = " ".join(words[1:] if i == 0 else words[:-1])
            if (len(words[i]) == 2 and words[i].isupper() or re.search("[-_]", words[i])) and "Target" in LOOKUP.get(plain(rest), ()):
                return locale_of(words[i].lower() if len(words[i]) == 2 else words[i])
    return ""


# ---------------------------------------------------------------- reading

class Sheet:
    def __init__(self, name, cells, part="", state="visible"):
        self.name, self.cells, self.part, self.state = name, cells, part, state      # cells: {(row, col): text}
        self.formulas, self.no_value = set(), set()
        self.head = 0

    def rows(self):
        out = collections.defaultdict(dict)
        for (r, c), v in self.cells.items():
            out[r][c] = v
        return out

    def find_head(self):
        """The row that holds the column names: the one with most known names among the first 20, else the first with two cells."""
        rows, best = self.rows(), (0, 0)
        for r in sorted(rows)[:20]:
            known = sum(plain(v) in LOOKUP or bool(locale_of(v)) for v in rows[r].values() if v.strip())
            if known > best[0]:
                best = (known, r)
        self.head = best[1] if best[0] >= 2 or best[0] == 1 and len(rows.get(best[1], {})) <= 3 else next((r for r in sorted(rows) if len([v for v in rows[r].values() if v.strip()]) > 1), 0)
        return self.head

    def headers(self):
        head = self.head or self.find_head()
        return {c: v.strip() for (r, c), v in sorted(self.cells.items()) if r == head and v.strip()}


def col_number(letters):
    n = 0
    for c in letters:
        n = n * 26 + ord(c) - 64
    return n


def col_letters(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def xml(z, name):
    data = z.read(name)
    if b"<!DOCTYPE" in data[:2000] or b"<!ENTITY" in data:
        raise ValueError("%s holds a document type, which no Excel file needs: not read" % name)
    return ET.fromstring(data)


def parts(z):
    """[(sheet name, part, state)]"""
    book, rel = xml(z, "xl/workbook.xml"), {r.get("Id"): r.get("Target") for r in xml(z, "xl/_rels/workbook.xml.rels")}
    out = []
    for s in book.iter(M + "sheet"):
        t = rel.get(s.get(R + "id"), "")
        out.append((s.get("name"), t.lstrip("/") if t.startswith("/") else "xl/" + t, s.get("state", "visible")))
    return out


def date_styles(z):
    if "xl/styles.xml" not in z.namelist():
        return set()
    root = xml(z, "xl/styles.xml")
    own = {f.get("numFmtId") for f in root.iter(M + "numFmt") if re.search(r"[dmy]{2}", re.sub(r'"[^"]*"|\[[^\]]*\]', "", f.get("formatCode", "")).lower())}
    xfs = root.find(M + "cellXfs")
    return {str(i) for i, x in enumerate(xfs if xfs is not None else []) if x.get("numFmtId") in own | {str(k) for k in range(14, 23)}}


def read_xlsx(path):
    raw = pathlib.Path(path).read_bytes()
    if raw[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        raise ValueError("%s is an old .xls file or protected by a password: save it as .xlsx without a password" % path)
    try:
        z = zipfile.ZipFile(io.BytesIO(raw))
    except zipfile.BadZipFile:
        raise ValueError("%s is no Excel file" % path)
    with z:
        if sum(i.file_size for i in z.infolist()) > LIMIT:
            raise ValueError("%s unpacks to more than %d MB: not read" % (path, LIMIT // 1024 // 1024))
        if "xl/workbook.xml" not in z.namelist():
            raise ValueError("%s is no .xlsx workbook" % path)
        names, notes = z.namelist(), []
        if any(n.endswith("vbaProject.bin") for n in names):
            notes.append("holds macros: they were not run")
        if any("externalLinks/" in n for n in names):
            notes.append("holds links to other files: they were not followed")
        shared = ["".join(t.text or "" for t in si.iter(M + "t") if True) for si in xml(z, "xl/sharedStrings.xml").iter(M + "si")] if "xl/sharedStrings.xml" in names else []
        root, dates = xml(z, "xl/workbook.xml"), date_styles(z)
        pr = root.find(M + "workbookPr")
        epoch = datetime.date(1904, 1, 1) if pr is not None and pr.get("date1904") in ("1", "true") else datetime.date(1899, 12, 30)
        sheets = []
        for name, part, state in parts(z):
            if part not in names or "/worksheets/" not in "/" + part:
                continue
            s, row = Sheet(name, {}, part, state), 0
            for r in xml(z, part).iter(M + "row"):
                row = int(r.get("r") or row + 1)
                col = 0
                for c in r.findall(M + "c"):
                    ref = re.match(r"([A-Z]+)(\d+)", c.get("r") or "")
                    col = col_number(ref.group(1)) if ref else col + 1
                    v, kind = c.find(M + "v"), c.get("t", "n")
                    if c.find(M + "f") is not None:
                        s.formulas.add((row, col))
                        if v is None or v.text is None:
                            s.no_value.add((row, col))
                    if kind == "s" and v is not None:
                        text = shared[int(v.text)]
                    elif kind == "inlineStr":
                        text = "".join(t.text or "" for t in c.iter(M + "t"))
                    elif v is None or v.text is None:
                        continue
                    elif kind == "b":
                        text = "TRUE" if v.text == "1" else "FALSE"
                    elif kind == "n" and c.get("s") in dates and re.fullmatch(r"\d+(\.\d+)?", v.text):
                        text = (epoch + datetime.timedelta(days=int(float(v.text)))).isoformat()
                    elif kind == "n" and re.fullmatch(r"-?\d+\.0+", v.text):
                        text = v.text.split(".")[0]
                    else:
                        text = v.text
                    if text != "":
                        s.cells[row, col] = text
            sheets.append(s)
    return sheets, notes


def read_file(path):
    """([Sheet], notes) of an Excel, CSV, TSV or JSON file."""
    p = pathlib.Path(path)
    kind = p.suffix.lower()
    if kind in (".xlsx", ".xlsm", ".xltx"):
        return read_xlsx(p)
    if kind in (".csv", ".tsv", ".txt"):
        raw = p.read_bytes()
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ValueError("%s is not UTF-8. Save it as CSV UTF-8, or letters would be guessed" % path)
        first = text.split("\n", 1)[0]
        mark = "\t" if kind == ".tsv" or first.count("\t") > max(first.count(","), first.count(";")) else ";" if first.count(";") > first.count(",") else ","
        cells = {(r, c): v for r, line in enumerate(csv.reader(io.StringIO(text), delimiter=mark), 1) for c, v in enumerate(line, 1) if v != ""}
        return [Sheet(p.stem, cells)], []
    if kind == ".json":
        data = json.loads(p.read_text(encoding="utf-8-sig"))
        tables = data if isinstance(data, dict) and all(isinstance(v, list) for v in data.values()) else {p.stem: data if isinstance(data, list) else [data]}
        out = []
        for name, rows in tables.items():
            if not all(isinstance(x, dict) for x in rows):
                raise ValueError("%s: a table in JSON is a list of objects" % path)
            heads = list(dict.fromkeys(k for x in rows for k in x))
            cells = {(1, i): h for i, h in enumerate(heads, 1)}
            cells.update({(r, i): v if isinstance(v, str) else json.dumps(v, ensure_ascii=False) for r, x in enumerate(rows, 2) for i, h in enumerate(heads, 1) for v in [x.get(h)] if v not in (None, "")})
            out.append(Sheet(name, cells))
        return out, []
    if kind in (".yaml", ".yml"):
        raise ValueError("%s: YAML is not read by this script. Save the table as Excel, CSV or JSON" % path)
    raise ValueError("%s: not an Excel, CSV or JSON file" % path)


# ---------------------------------------------------------------- what a column means

def map_columns(sheet, kind="", explicit=None, source_locale=""):
    """{"fields": {field: col}, "locales": {tag: col}, "unknown": [...], "unclear": [...], "missing": [...]}"""
    heads, explicit = sheet.headers(), {plain(k): v for k, v in (explicit or {}).items()}
    fields, locales, unknown, unclear, options = {}, {}, [], [], {}
    offered = set(KINDS[kind][0] + KINDS[kind][1]) if kind else set()
    for c, h in heads.items():
        if plain(h) in explicit:
            to = explicit[plain(h)]
            if not to or to == "-":
                unknown.append(h)
            elif to in NAMES:
                if to in fields:
                    unclear.append("%s is given to two columns in the mapping" % to)
                fields.setdefault(to, c)
            elif locale_of(to):
                locales[locale_of(to)] = c
            else:
                unclear.append("the mapping sends \"%s\" to %s, which is neither a field nor a language" % (h, to))
            continue
        tag = locale_of(h)
        named = set(LOOKUP.get(plain(h), ())) - (RARE - offered)
        if plain(h) == "id" and "String_ID" in offered:
            named = {"String_ID"}
        if tag and not named:
            if tag in locales:
                unclear.append("two columns for %s: \"%s\" and \"%s\"" % (tag, heads[locales[tag]], h))
            locales.setdefault(tag, c)
            continue
        if len(named) > 1 and offered:
            named = named & offered or named
        if not named:
            unknown.append(h)
        else:
            options[c] = named
    for c, named in options.items():
        if len(named) > 1:
            unclear.append("\"%s\" can be %s" % (heads[c], " or ".join(sorted(named))))
            continue
        f = next(iter(named))
        if f in fields:
            unclear.append("two columns for %s: \"%s\" and \"%s\"" % (f, heads[fields[f]], heads[c]))
        else:
            fields[f] = c
    # A table with one column for each language: the source is the one the project names, or it is asked for
    if "Source" not in fields and locales and kind in ("terms", "memory", "strings", ""):
        own = [t for t in locales if source_locale and (t == source_locale or t.split("-")[0] == source_locale.split("-")[0] and source_locale.split("-")[0] not in [x.split("-")[0] for x in locales if x != t])]
        if own:
            fields["Source"] = locales.pop(own[0])
        elif len([t for t, c in locales.items() if re.search(r"(?i)\((?:final|source|original|gốc|nguồn)\)\s*$", heads[c])]) == 1:      # "en_English (Final)": the finished text the others come from
            fields["Source"] = locales.pop(next(t for t, c in locales.items() if re.search(r"(?i)\((?:final|source|original|gốc|nguồn)\)\s*$", heads[c])))
        elif len(locales) > 1:
            unclear.append("which of %s is the source language" % ", ".join(locales))
        elif kind != "":
            unclear.append("the only language column is %s: source or translation" % next(iter(locales)))
    elif "Source" in fields and source_locale:
        for t in [t for t in locales if t == source_locale]:
            unclear.append("the source stands in \"%s\" and in \"%s\"" % (heads[fields["Source"]], heads[locales[t]]))
    if "Target" in fields and locales:
        unclear.append("a column for the translation and columns for languages: %s" % ", ".join(locales))
    need = KINDS[kind][0] if kind else ()
    missing = [f for f in need if f not in fields and not (f in ("Target", "Locale") and locales) and not (kind == "constraints" and "Max_Chars" in fields)]
    return {"fields": fields, "locales": locales, "unknown": unknown, "unclear": unclear, "missing": missing}


def guess_kind(sheet):
    name = plain(sheet.name)
    for k, (_, _, names) in KINDS.items():
        if name in {plain(n) for n in names.split("|")} | {k}:
            return k
    best = (0, "")
    known = set().union(*[LOOKUP.get(plain(h), set()) for h in sheet.headers().values()] or [set()])
    for k, (need, more, _) in KINDS.items():
        if set(need) <= known or (k == "terms" and any(locale_of(h) for h in sheet.headers().values())):
            hits = 3 * len(set(need) & known) + len(set(more) & known)
            if k == "memory" and not known & {"String_ID", "Source_Locale", "Source_Revision", "QA_Status"}:
                hits -= 4          # source, language, translation and no more: a list of words
            if k == "constraints" and "Locale" in known and not known & {"Screen", "Component", "Max_Chars"}:
                hits -= 4          # language, rule, value: what holds for a language
            best = max(best, (hits, k), key=lambda x: x[0])
    return best[1]


def records(sheet, mapping, source_locale=""):
    """One dict per entry; a wide table gives one for each language. _at names sheet and row, _extra the columns nobody knows."""
    out, rows, heads = [], sheet.rows(), sheet.headers()
    for r in sorted(rows):
        if r <= sheet.head or not any(v.strip() for v in rows[r].values()):
            continue
        base = {f: rows[r].get(c, "").strip() for f, c in mapping["fields"].items()}
        base["_at"], base["_row"] = "%s!%d" % (sheet.name, r), r
        base["_extra"] = {h: rows[r][c] for c, h in heads.items() if h in mapping["unknown"] and c in rows[r]}
        empty = [col for col in rows[r] if (r, col) in sheet.no_value]
        if empty or any((r, c) in sheet.no_value for c in mapping["fields"].values()):
            base["_warning"] = "a formula without a stored value: open and save the file in Excel"
        if source_locale and not base.get("Source_Locale"):
            base["Source_Locale"] = source_locale
        if mapping["locales"] and "Target" not in mapping["fields"]:
            some = False
            for tag, c in mapping["locales"].items():
                if rows[r].get(c, "").strip():
                    out.append(dict(base, Locale=tag, Target=rows[r][c].strip()))
                    some = True
            if not some:
                out.append(base)
        else:
            if base.get("Locale") and locale_of(base["Locale"]):
                base["Locale"] = locale_of(base["Locale"])
            out.append(base)
    return out


def yes(text):
    return plain(text) in ("yes", "y", "true", "1", "x", "co", "locked", "ja", "oui", "si", "是", "はい", "on", "enabled")


def status(row):
    s = plain(row.get("Status", ""))
    for word, value in (("rejected", "REJECTED"), ("tu choi", "REJECTED"), ("deprecated", "DEPRECATED"), ("obsolete", "DEPRECATED"), ("het dung", "DEPRECATED"), ("not approved", "DRAFT"), ("chua duyet", "DRAFT"), ("in review", "IN_REVIEW"), ("dang duyet", "IN_REVIEW"),
                        ("approved", "APPROVED"), ("da duyet", "APPROVED"), ("已批准", "APPROVED"), ("freigegeben", "APPROVED"), ("proposed", "PROPOSED"), ("de xuat", "PROPOSED"), ("draft", "DRAFT"), ("nhap", "DRAFT")):
        if word in s:
            return value
    return s.upper().replace(" ", "_")


# ---------------------------------------------------------------- a project

def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


class Project:
    """The configuration of one project and the files it names. Holds nothing of any other."""
    def __init__(self, path):
        self.path = pathlib.Path(path).resolve()
        self.root, self.facts, self.sources, self.faults, self.maps = self.path.parent, {}, [], [], {}
        sheets, notes = read_file(self.path)
        self.notes = notes
        own = {}
        for s in sheets:
            for k, names in PROJECT.items():
                if plain(s.name) in {plain(n) for n in names.split("|")}:
                    own[k] = s
        if "project" not in own and "sources" not in own:
            # one dictionary, no configuration
            self.single = True
            self.sources = [{"File": self.path.name, "Sheet": "", "Kind": "", "Scope": "project", "Priority": "", "Permission": "", "Status": "", "path": self.path}]
            return
        self.single = False
        if "project" in own:
            rows = own["project"].rows()
            for r in sorted(rows):
                cells = [rows[r][c].strip() for c in sorted(rows[r])]
                if len(cells) > 1 and plain(cells[0]) not in ("field", "name", "truong"):
                    self.facts[plain(cells[0])] = cells[1]
        allowed = [self.root] + [(self.root / f.strip()).resolve() for f in self.facts.get("allowed folder", self.facts.get("allowed folders", "")).split(";") if f.strip()]
        if "sources" in own:
            m = map_columns(own["sources"])
            for row in records(own["sources"], m):
                if not row.get("File"):
                    continue
                if row.get("Enabled") and not yes(row["Enabled"]):
                    continue
                p = (self.root / row["File"].replace("\\", "/")).resolve()
                row["path"] = p
                if not any(p == a or a in p.parents for a in allowed):
                    self.faults.append(("outside", row["File"], "lies outside of the project folder and is not under Allowed_Folder: not read"))
                    row["path"] = None
                self.sources.append(row)
        for s in sheets:
            k = guess_kind(s)
            if s not in own.values() and k and plain(s.name) not in ("instructions", "huong dan", "column mapping"):
                self.sources.append({"File": self.path.name, "Sheet": s.name, "Kind": k, "Scope": "project", "Priority": "", "Permission": "", "Status": "", "path": self.path})
            if plain(s.name) == "column mapping":
                rows = s.rows()
                for r in sorted(rows)[1:]:
                    x = [rows[r].get(c, "").strip() for c in (1, 2, 3)]
                    self.maps.setdefault(x[0].replace("\\", "/"), {})[x[1]] = x[2]

    def fact(self, *names):
        return next((self.facts[plain(n)] for n in names if self.facts.get(plain(n))), "")

    def load(self, kind="", source_locale=""):
        """Entries of one kind, or of all, each with _file, _scope, _priority; and what is wrong with the files."""
        source_locale = source_locale or self.fact("Source locale", "Source language", "Ngôn ngữ gốc")
        out, faults, seen = [], list(self.faults), []
        for src in self.sources:
            p = src["path"]
            if p is None:
                continue
            if not p.is_file():
                faults.append(("missing", src["File"], "the file is not there: work goes on without it"))
                continue
            try:
                sheets, notes = read_file(p)
            except (ValueError, KeyError, json.JSONDecodeError, ET.ParseError, zipfile.BadZipFile) as err:
                faults.append(("unreadable", src["File"], str(err)))
                continue
            faults += [("note", src["File"], n) for n in notes]
            want = plain(src.get("Sheet", ""))
            if want and want not in {plain(s.name) for s in sheets}:
                faults.append(("missing", src["File"], "has no sheet \"%s\"; it has: %s" % (src["Sheet"], ", ".join(s.name for s in sheets))))
                continue
            for s in sheets:
                if want and plain(s.name) != want or not want and plain(s.name) in ("instructions", "huong dan", "column mapping", "change history", "lists", "read me"):
                    continue
                k = plain(src.get("Kind", ""))
                k = k if k in KINDS else next((x for x, v in KINDS.items() if k and k in {plain(n) for n in v[2].split("|")}), "") or guess_kind(s)
                k = kind if self.single and kind and k in ("", "terms", "memory", "strings") else k          # one file, and the user said what it is
                if not k:
                    faults.append(("unclear", "%s, %s" % (src["File"], s.name), "nobody can tell what this sheet holds. Give its kind: " + ", ".join(KINDS)))
                    continue
                m = map_columns(s, k, self.maps.get(src["File"].replace("\\", "/")), source_locale)
                where = "%s, %s" % (src["File"], s.name)
                if m["missing"]:
                    faults.append(("invalid", where, "no column for " + ", ".join(m["missing"])))
                    if not m["unclear"]:
                        continue
                for u in m["unclear"]:
                    faults.append(("unclear", where, u))
                if m["unclear"]:
                    continue
                seen.append({"file": src["File"], "sheet": s.name, "kind": k, "version": src.get("Version", ""), "sha256": sha(p)[:12]})
                if kind and k != kind:
                    continue
                for row in records(s, m, source_locale if k in ("terms", "memory", "strings") else ""):
                    row.update(_kind=k, _file=src["File"], _scope=plain(row.get("Scope", "") or src.get("Scope", "") or "project"), _priority=row.get("Priority", "") or src.get("Priority", ""))
                    if src.get("Status") and not row.get("Status"):
                        row["Status"] = src["Status"]
                    out.append(row)
        return out, faults, seen


def rank(row):
    s = row["_scope"] if row["_scope"] in SCOPES else "project"
    p = row["_priority"]
    return (SCOPES.index(s), -int(p) if re.fullmatch(r"\d+", p or "") else -999)      # priority 1 beats 2 inside one scope


def in_force(row, today):
    if status(row) in ("REJECTED", "DEPRECATED"):
        return "no longer valid (%s)" % status(row).lower()
    for f, late in (("Effective", False), ("Expires", True)):
        d = re.match(r"\d{4}-\d{2}-\d{2}", row.get(f, ""))
        if d and (d.group(0) < today if late else d.group(0) > today):
            return "%s %s" % ("expired on" if late else "valid only from", d.group(0))
    return ""


def fits(row, locale="", market="", context="", domain=""):
    """None when the entry does not hold here; otherwise how closely it was meant for this place."""
    score = 0
    for value, want, weight in ((row.get("Locale", ""), locale, 4), (row.get("Market", ""), market, 2), (row.get("Domain", ""), domain, 2)):
        if not value:
            continue
        if not want:
            continue
        a, b = plain(value).split(), plain(want).split()
        if a == b:
            score += weight + 1
        elif value == row.get("Locale") and len(a) == 1 and a[0] == b[0]:
            score += weight
        else:
            return None
    if row.get("Context") and context:
        words = set(plain(row["Context"]).split())
        hit = words & set(plain(context).split())
        if hit:
            score += 6 + len(hit)
        else:
            score -= 3
    return score


IDENTITY = {"terms": ("Source", "Locale", "Context", "Domain", "Part_of_Speech"), "voice": ("Attribute", "Locale"), "tone": ("Situation", "Locale"), "constraints": ("Rule", "Screen", "Component", "Locale"), "locales": ("Locale", "Rule"), "markets": ("Market", "Rule", "Locale"), "domain": ("Name", "Context")}
WHAT = {"terms": ("Target", "Do_Not_Translate"), "voice": ("Value",), "tone": ("Value",), "constraints": ("Value", "Max_Chars"), "locales": ("Value", "Formality", "Direction"), "markets": ("Value",), "domain": ("Definition",)}


def conflicts(rows, today):
    """Entries that say different things about the same, in the same place."""
    out, groups = [], collections.defaultdict(list)
    for r in rows:
        if r["_kind"] in IDENTITY and not in_force(r, today):
            groups[(r["_kind"],) + tuple(plain(r.get(f, "")) for f in IDENTITY[r["_kind"]])].append(r)
    for key, same in groups.items():
        for f in WHAT[key[0]]:
            values = collections.defaultdict(list)
            for r in same:
                if r.get(f, "").strip():
                    values[r[f].strip()].append(r)
            if len(values) < 2:
                continue
            firm = [r for v in values.values() for r in v if status(r) == "APPROVED" or yes(r.get("Locked", ""))]
            top = max(rank(r) for v in values.values() for r in v)
            best = [r for v in values.values() for r in v if rank(r) == top]
            locked = [r for r in firm if yes(r.get("Locked", "")) and rank(r) < top]
            if len({r[f].strip() for r in best}) > 1:
                kind = "needs a decision"
            elif locked:
                kind = "needs a decision"
            else:
                kind = "settled by scope"
            out.append({"what": " / ".join(x for x in key[1:] if x), "kind": key[0], "field": f, "result": kind, "approved": len({r[f].strip() for r in firm}) > 1,
                        "values": [{"value": v, "from": "%s, %s" % (r["_file"], r["_at"]), "scope": r["_scope"], "status": status(r) or "not stated", "locked": yes(r.get("Locked", ""))} for v, rs in values.items() for r in rs],
                        "in_force": best[0][f].strip() if kind == "settled by scope" else "",
                        "why": "a locked entry of a wider scope disagrees" if locked and kind == "needs a decision" else "the narrower scope wins" if kind == "settled by scope" else "same scope and priority"})
    ids = collections.defaultdict(set)
    for r in rows:
        if r["_kind"] in ("terms",) and r.get("Term_ID"):
            ids[r["Term_ID"]].add(plain(r.get("Source", "")))
        if r["_kind"] in ("strings", "content") and r.get("String_ID"):
            ids[r["_kind"] + " " + r["String_ID"] + " " + r.get("Locale", "")].add(r.get("Source", r.get("Text", "")))
    out += [{"what": i, "kind": "id", "field": "ID", "result": "needs a decision", "approved": False, "values": [{"value": v} for v in sorted(t)], "in_force": "", "why": "one ID for several entries"} for i, t in ids.items() if len(t) > 1]
    return out


def get(project, kind, locale="", market="", context="", domain="", today=None):
    """What holds here: one entry for each thing, nearest scope first; and what was passed over, with the reason."""
    today = today or datetime.date.today().isoformat()
    rows, faults, seen = project.load(kind)
    good, passed = [], []
    for r in rows:
        why = in_force(r, today)
        s = fits(r, locale, market, context, domain)
        if why or s is None:
            passed.append((r, why or "for another language, market or field"))
        else:
            good.append((s, r))
    groups = collections.defaultdict(list)
    for s, r in good:
        key = tuple(plain(r.get(f, "")) for f in {"terms": ("Source",), "voice": ("Attribute",), "tone": ("Situation",)}.get(kind, ())) or (r["_file"], r["_at"], r.get("Locale", ""))
        groups[key].append((s, r))
    held, unclear = [], []
    for key, g in groups.items():
        locked = [x for x in g if yes(x[1].get("Locked", "")) and x[0] >= 0]
        g.sort(key=lambda x: (x[0], rank(x[1]), status(x[1]) == "APPROVED"), reverse=True)
        first = g[0]
        level = [x for x in g if (x[0], rank(x[1])) == (first[0], rank(first[1]))]
        f = WHAT.get(kind, ("Value",))[0]
        if len({x[1].get(f, "") for x in level}) > 1:
            unclear.append([x[1] for x in level])
            continue
        if locked and locked[0][1] is not first[1] and locked[0][1].get(f) != first[1].get(f) and rank(locked[0][1]) < rank(first[1]) and locked[0][0] >= first[0] - 1:
            unclear.append([locked[0][1], first[1]])
            continue
        held.append(first[1])
    return held, unclear, passed, faults, seen


# ---------------------------------------------------------------- templates

ABOUT = {
    "Source": "The word or text in the source language", "Target": "The translation to use", "Locale": "Language, with region if it matters: de-DE", "Definition": "What it means here, in one sentence", "Context": "Where it is used, if it has several meanings: button, vehicle state",
    "Alternatives": "Also right, separated by |", "Forbidden": "Never to be used, separated by |", "Binding": "mandatory, preferred, contextual (binds only where Context fits), exception (replaces the rule where Context fits)", "Do_Not_Translate": "yes: stays as it is", "Status": "PROPOSED, DRAFT, IN_REVIEW, APPROVED, REJECTED, DEPRECATED", "Locked": "yes: only its owner may change it",
    "Reviewer": "Who approved it", "Version": "Of this entry or file", "Effective": "Valid from, 2027-01-31", "Expires": "Valid until", "Evidence": "Where it comes from", "Note": "Anything else", "Concept_ID": "One ID for one meaning, for all languages",
    "Attribute": "Formality, warmth, humour, pronoun, sentence length ...", "Value": "In your words, or an example", "Situation": "error, warning, success, payment, empty state ...", "Do": "An example that is right", "Dont": "An example that is not", "Rule": "One rule in one sentence",
    "Text": "The approved text", "String_ID": "The code of the text in the product", "Screen": "Name of the screen", "Component": "button, title, message ...", "Max_Chars": "Only where the design or specification says so", "Enabled": "yes or no", "Formality": "How people are addressed",
    "Direction": "ltr or rtl", "Market": "Country or region", "Name": "Name of the thing", "Domain": "Field: payments, charging", "Part_of_Speech": "noun, verb", "Case_Sensitive": "yes: capitals matter", "File": "Path from this file", "Sheet": "Name of the sheet, empty for all",
    "Kind": "What it holds", "Policy": "What to do with the text: translate it, keep it, adapt it freely, write it in the other script", "Protected": "Parts that stay as they are, separated by |", "Allowed": "What may change, in your words", "Risk": "0 none to 3 somebody can come to harm", "Reason": "Why", "Relation": "How two texts belong together", "From_ID": "Code of the first text", "To_ID": "Code of the second text", "Feature": "Function or flow both belong to", "Step": "1, 2, 3 in the flow", "Display": "Where it is shown or spoken", "Scope": "organization, brand, product, project, market, locale, context", "Priority": "1 goes before 2 within one scope", "Permission": "READ_ONLY, SUGGEST_CHANGES, WRITE_DRAFTS, APPLY_AUTHORIZED_CHANGES",
    "QA_Status": "AI_CHECKED, CHECKED ...", "Source_Revision": "Version of the source text", "Term_Version": "Terms used", "Voice_Version": "Brand voice used", "Profile_Version": "Language profile used", "Updated": "Date", "Source_Locale": "Language of the source",
}
LISTS = {"Binding": "mandatory,preferred,contextual,exception", "Status": "PROPOSED,DRAFT,IN_REVIEW,APPROVED,REJECTED,DEPRECATED", "Locked": "yes,no", "Do_Not_Translate": "yes,no", "Case_Sensitive": "yes,no", "Enabled": "yes,no", "Direction": "ltr,rtl", "Permission": ",".join(MODES), "Scope": ",".join(SCOPES[1:]), "Kind": ",".join(KINDS), "Policy": ",".join(POLICIES), "Relation": "action-result,trigger-feedback,error-recovery,command-state,opposite,sequence,confirmation-completion,warning-response,short-long,same-concept", "Risk": "0,1,2,3"}
EXAMPLE = {
    "terms": [{"Concept_ID": "C-01", "Source": "Loan", "Definition": "A tool that somebody has borrowed", "Context": "library", "Locale": "de-DE", "Target": "Ausleihe", "Forbidden": "Kredit", "Status": "APPROVED", "Locked": "yes", "Reviewer": "Invented Person"},
              {"Concept_ID": "C-02", "Source": "Return", "Definition": "Bring a tool back", "Context": "button", "Locale": "de-DE", "Target": "Zurückgeben", "Status": "DRAFT"}],
    "voice": [{"Attribute": "Formality", "Value": "Friendly and direct, never chummy"}, {"Attribute": "Pronoun", "Value": "Sie", "Locale": "de-DE"}, {"Attribute": "Humour", "Value": "Rarely, never when something went wrong"}],
    "tone": [{"Situation": "error", "Value": "Calm, says what to do next", "Do": "The drill is out until Friday. Reserve it for Saturday?", "Dont": "Oops! Something went wrong"}],
    "guidelines": [{"Rule": "Buttons start with a verb", "Do": "Reserve ladder", "Dont": "Ladder reservation"}],
    "restricted": [{"Forbidden": "please note that", "Note": "Says nothing"}],
    "content": [{"String_ID": "loan.due", "Text": "Bring it back by Friday", "Situation": "reminder", "Locale": "en-GB", "Status": "APPROVED"}],
    "locales": [{"Locale": "de-DE", "Enabled": "yes", "Formality": "Sie", "Direction": "ltr", "Status": "DRAFT"}],
    "markets": [{"Market": "DE", "Locale": "de-DE", "Enabled": "yes", "Rule": "Opening hours", "Value": "24 hours, 18:00"}],
    "constraints": [{"Rule": "Button on the counter tablet", "Value": "one line", "Component": "button", "Max_Chars": "18"}],
    "domain": [{"Name": "Deposit", "Definition": "Money that is given back with the tool"}],
    "memory": [{"String_ID": "loan.due", "Source": "Bring it back by Friday", "Target": "Bitte bis Freitag zurückbringen", "Locale": "de-DE", "Source_Locale": "en-GB", "Context": "reminder", "Status": "APPROVED"}],
    "strings": [{"String_ID": "loan.start", "Source": "Borrow now", "Screen": "Tool", "Component": "button", "Max_Chars": "18"}],
    "policy": [{"Policy": "DO_NOT_TRANSLATE", "Source": "Tool library", "Reason": "Name of the service", "Reviewer": "Invented Person", "Status": "APPROVED", "Locked": "yes"}, {"Policy": "TRANSCREATE", "String_ID": "home.slogan", "Situation": "slogan", "Allowed": "other picture, same promise", "Status": "DRAFT"}],
    "relations": [{"Relation": "action-result", "Feature": "Borrow", "Step": "1", "From_ID": "loan.start", "To_ID": "loan.done"}],
}
STYLES = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="6"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font><font><b/><sz val="16"/><name val="Calibri"/></font><font><i/><sz val="11"/><color rgb="FF6B6B6B"/><name val="Calibri"/></font><font><b/><sz val="20"/><color rgb="FF1F2A30"/><name val="Calibri"/></font><font><b/><sz val="13"/><color rgb="FF1F2A30"/><name val="Calibri"/></font></fonts><fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF1F4E4A"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FF6F8F8B"/></patternFill></fill></fills><borders count="2"><border/><border><left style="thin"><color rgb="FF6F8F8B"/></left><right style="thin"><color rgb="FF6F8F8B"/></right><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="9"><xf/><xf fontId="1" fillId="2" borderId="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf fontId="1" fillId="3" borderId="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="49" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="2" applyFont="1"/><xf fontId="3" applyFont="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="4" applyFont="1" applyAlignment="1"><alignment horizontal="left"/></xf><xf fontId="5" applyFont="1" applyAlignment="1"><alignment vertical="center"/></xf><xf numFmtId="0" applyAlignment="1"><alignment horizontal="center" vertical="top"/></xf></cellXfs><dxfs count="6"><dxf><fill><patternFill patternType="solid"><bgColor rgb="FFF3F6F7"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><b/><color rgb="FF9C1C28"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFBE3E3"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><b/><color rgb="FF8A4300"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFDEBD8"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><color rgb="FF1F4F8A"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFE4EEF9"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><color rgb="FF5B6670"/></font><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf></dxfs></styleSheet>'


def esc(text):
    text = re.sub("[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(text))
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def cell(ref, text, style=3):
    return '<c r="%s" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, style, esc(text)) if text != "" else ""


def size(text):
    """How wide a line of text is, in the unit of a column: signs of East Asia take two places."""
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def fit(rows, head=0, given=None, least=9, most=62):
    """(widths, heights): a column is as wide as nearly all of its lines need, long texts wrap, and a row is as high as its longest cell. given: widths that stand, None for the others."""
    count, widths = max([len(r) for r in rows] + [1]), []
    given = list(given or []) + [None] * count
    table = rows[max(0, head - 1):] if head else rows
    for c in range(count):
        if given[c]:
            widths.append(given[c])
            continue
        lines = sorted(size(line) for r in table[1:] or table if c < len(r) for line in str(r[c]).split("\n") if line)
        near = lines[min(len(lines) - 1, int(len(lines) * .97))] if lines else 0
        name = str(table[0][c]) if head and table and c < len(table[0]) else ""
        word = max([size(w) for w in name.split()] + [0]) + 5                                     # the longest word of the name, and the arrow of the filter
        widths.append(round(min(most, max(least, word, near + 2)), 1))
    high = {}
    for i, r in enumerate(rows, 1):
        n = max([sum(max(1, -(-size(line) // max(1, int(widths[c] - 1)))) for line in str(v).split("\n")) for c, v in enumerate(r) if v not in (None, "")] + [1])
        if n > 1:
            high[i] = min(409, 15 * n + 3)
    return widths, high


def write_book(path, sheets):
    """sheets: [{"name", "rows": [[text]], "head": row number or 0, "need": set of columns, "lists": {column: "a,b"}, "widths": [..], "styles": {row: style}}]. Every cell is text; no formula is written."""
    out = zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED)
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    top = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    n = len(sheets)
    out.writestr("[Content_Types].xml", top + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>' + "".join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % i for i in range(1, n + 1)) + "</Types>")
    out.writestr("_rels/.rels", top + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    names = "".join('<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!$A$%d:$%s$%d</definedName>' % (i, esc(s["name"]).replace("'", "''"), s["head"], col_letters(len(s["rows"][s["head"] - 1])), max(len(s["rows"]), s["head"])) for i, s in enumerate(sheets) if s.get("head"))
    out.writestr("xl/workbook.xml", top + "<workbook %s><sheets>%s</sheets>%s</workbook>" % (ns, "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (esc(s["name"][:31]), i, i) for i, s in enumerate(sheets, 1)), "<definedNames>%s</definedNames>" % names if names else ""))
    out.writestr("xl/_rels/workbook.xml.rels", top + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>' % ("".join('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, i) for i in range(1, n + 1)), n + 1))
    out.writestr("xl/styles.xml", STYLES)
    for i, s in enumerate(sheets, 1):
        head, body = s.get("head", 0), []
        width, high = fit(s["rows"], head, s.get("widths"))
        for r, row in enumerate(s["rows"], 1):
            body.append('<row r="%d"%s>%s</row>' % (r, ' ht="%d" customHeight="1"' % max(30, high.get(r, 0)) if r == head else ' ht="%d" customHeight="1"' % high[r] if r in high and (s.get("styles") or {}).get(r) != 4 else "", "".join(cell(col_letters(c) + str(r), v, (1 if not s.get("need") or v in s["need"] else 2) if r == head else (s.get("styles") or {}).get(r, 3)) for c, v in enumerate(row, 1))))
        last = max(len(s["rows"]), head)
        pane = '<pane ySplit="%d" topLeftCell="A%d" activePane="bottomLeft" state="frozen"/>' % (head, head + 1) if head else ""
        checks = "".join('<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="%s%d:%s2000"><formula1>"%s"</formula1></dataValidation>' % (col_letters(c), head + 1, col_letters(c), esc(s["lists"][v])) for c, v in enumerate(s["rows"][head - 1] if head else [], 1) if v in (s.get("lists") or {}))
        out.writestr("xl/worksheets/sheet%d.xml" % i, top + "<worksheet %s><sheetViews><sheetView workbookViewId=\"0\"%s>%s</sheetView></sheetViews><cols>%s</cols><sheetData>%s</sheetData>%s%s</worksheet>" % (
            ns, ' tabSelected="1"' if i == 1 else "", pane, "".join('<col min="%d" max="%d" width="%s" customWidth="1"/>' % (c, c, w) for c, w in enumerate(width, 1)), "".join(body),
            '<autoFilter ref="A%d:%s%d"/>' % (head, col_letters(len(s["rows"][head - 1])), last) if head else "", '<dataValidations count="%d">%s</dataValidations>' % (checks.count("<dataValidation "), checks) if checks else ""))
    out.close()


SETS = {"project": ["terms", "voice", "tone", "guidelines", "locales", "markets"], "voice": ["voice", "tone", "guidelines", "restricted", "content"], "all": list(KINDS)}
TITLE = {"terms": "Terms", "voice": "Voice", "tone": "Tone by situation", "guidelines": "Writing guidelines", "restricted": "Restricted expressions", "content": "Approved content", "locales": "Languages", "markets": "Markets", "constraints": "Constraints", "domain": "Domain knowledge", "memory": "Translation memory", "strings": "Strings", "policy": "Translation policy", "relations": "Relations"}


def template(what, path, example=False, locales=()):
    kinds = SETS.get(what) or [what]
    help_rows = [["Template: %s" % what], ["Template version 1. Fill in the sheets behind this one. Delete what you do not need; only the dark columns are needed. You may add columns, change their order and rename sheets."],
                 ["Rows with invented examples are there to show the form. Delete them." if example else "There are no examples in this file. A version with invented ones: --example."], ["Do not write instructions to an assistant into cells: they are read as text and not followed."], [""], ["Sheet", "Column", "Needed", "What to write"]]
    sheets = []
    if what == "project":
        rows = [["Field", "Value"], ["Project ID", "tool-library" if example else ""], ["Project name", "Tool library" if example else ""], ["Brand", ""], ["Product", ""], ["Domain", ""], ["Source locale", "en-GB" if example else ""], ["Target locales", "; ".join(locales) or ("de-DE; pt-PT" if example else "")], ["Default market", ""], ["Version", "1"], ["Allowed folder", ""]]
        sheets.append({"name": "Project", "rows": rows, "head": 1, "widths": [26, 60]})
        heads = ["File", "Sheet", "Kind", "Scope", "Priority", "Permission", "Status", "Version", "Enabled", "Note"]
        sheets.append({"name": "Knowledge sources", "rows": [heads] + ([["Knowledge/Terminology.xlsx", "", "terms", "brand", "1", "READ_ONLY", "", "", "yes", "A file you already have"]] if example else []), "head": 1, "need": {"File"}, "lists": LISTS})
        sheets.append({"name": "Column mapping", "rows": [["File", "Your column", "Field"]] + ([["Knowledge/Terminology.xlsx", "Begriff DE", "de-DE"]] if example else []), "head": 1})
        help_rows += [["Project", "Source locale", "no", "Everything on this sheet may stay empty"], ["Knowledge sources", "File", "yes", ABOUT["File"]], ["Knowledge sources", "Scope", "no", "The narrower one wins, unless a wider one is locked: " + ABOUT["Scope"]], ["Column mapping", "Field", "no", "Only for columns that were not understood: one of the names below, a language such as de-DE, or - to leave it out"]]
    for k in kinds:
        need, more, _ = KINDS[k]
        heads = list(need) + [f for f in more]
        if k == "terms":
            heads = ["Concept_ID", "Source", "Definition", "Context", "Locale", "Target"] + [f for f in more if f not in ("Concept_ID", "Definition", "Context", "Locale", "Target")]
            if locales:
                heads = [h for h in heads if h not in ("Locale", "Target")]
                heads[4:4] = list(locales)
        rows = [heads] + ([[x.get(h, "") for h in heads] for x in EXAMPLE[k]] if example else [])
        sheets.append({"name": TITLE[k], "rows": rows, "head": 1, "need": set(need) | set(locales), "lists": LISTS})
        help_rows += [[TITLE[k], h, "yes" if h in need else "no", ABOUT.get(h, "The translation into " + h if locale_of(h) else "")] for h in heads]
    help_rows += [[""], ["To see how the file was understood: python project_book.py look " + pathlib.Path(path).name]]
    write_book(path, [{"name": "Instructions", "rows": help_rows, "head": 0, "widths": [28, 24, 10, 80], "styles": {1: 4, 6: 1}}] + sheets)


# ---------------------------------------------------------------- writing back

def cell_xml(ref, style, text):
    return '<c r="%s"%s t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, ' s="%s"' % style if style else "", esc(text))


def set_cells(text, changes):
    """Change or add cells in the XML of one sheet, touching nothing else. changes: {(row, col): text}. Raises when a cell holds a formula."""
    for (r, c), value in sorted(changes.items()):
        ref = col_letters(c) + str(r)
        m = re.search(r'<row\b[^>]*?\br="%d"[^>]*?(?:/>|>(?P<in>.*?)</row>)' % r, text, re.S)
        if not m:
            rows = [int(x) for x in re.findall(r'<row\b[^>]*?\br="(\d+)"', text)]
            style = ""
            new = '<row r="%d">%s</row>' % (r, cell_xml(ref, style, value))
            later = next((x for x in rows if x > r), None)
            if later:
                at = re.search(r'<row\b[^>]*?\br="%d"' % later, text).start()
            elif "</sheetData>" in text:
                at = text.index("</sheetData>")
            else:
                text = re.sub(r"<sheetData\s*/>", "<sheetData></sheetData>", text)
                at = text.index("</sheetData>")
            text = text[:at] + new + text[at:]
            continue
        row = m.group(0)
        old = re.search(r'<c\b[^>]*?\br="%s"[^>]*?(?:/>|>.*?</c>)' % ref, row, re.S)
        if old:
            if "<f" in old.group(0):
                raise ValueError("%s holds a formula and is not overwritten" % ref)
            s = re.search(r'\bs="(\d+)"', old.group(0).split(">")[0])
            row2 = row.replace(old.group(0), cell_xml(ref, s.group(1) if s else "", value), 1)
        else:
            if row.endswith("/>"):
                row = row[:-2] + "></row>"
            cells = [(col_number(x.group(1)), x.start()) for x in re.finditer(r'<c\b[^>]*?\br="([A-Z]+)\d+"', row)]
            at = next((p for n, p in cells if n > c), row.rindex("</row>"))
            row2 = row[:at] + cell_xml(ref, "", value) + row[at:]
        text = text[:m.start()] + row2 + text[m.end():]
    return text


def widen(ref, row):
    m = re.fullmatch(r"([A-Z]+\d+):([A-Z]+)(\d+)", ref)
    return "%s:%s%d" % (m.group(1), m.group(2), max(int(m.group(3)), row)) if m else ref


def plan(job, today):
    """What would be written: [{file, sheet, row, new, set, old, status, locked}] and the reasons against it."""
    root, steps, no = pathlib.Path(job["_folder"]), [], []
    tables, fresh = {}, {}
    for i, ch in enumerate(job["changes"], 1):
        name = "change %d" % i
        p = (root / ch["file"]).resolve()
        if not (p == root or root in p.parents) or p.suffix.lower() not in (".xlsx", ".xlsm", ".csv"):
            no.append((name, "%s is not an Excel or CSV file inside the project folder" % ch["file"]))
            continue
        if not p.is_file():
            no.append((name, "%s is not there" % ch["file"]))
            continue
        if ch["file"] not in tables:
            tables[ch["file"]] = read_file(p)
        sheets = tables[ch["file"]][0]
        s = next((x for x in sheets if plain(x.name) == plain(ch.get("sheet") or x.name)), None)
        if not s:
            no.append((name, "no sheet \"%s\"" % ch["sheet"]))
            continue
        heads = {plain(h): c for c, h in s.headers().items()}
        kind = guess_kind(s)
        fields = map_columns(s, kind)["fields"] if kind else map_columns(s)["fields"]
        where = {plain(f): c for f, c in fields.items()}
        cols, lost = {}, []
        for h in list(ch.get("set") or {}) + list(ch.get("find") or {}) + list(ch.get("expect") or {}):
            c = heads.get(plain(h)) or where.get(plain(h))
            cols[h] = c
            if not c:
                lost.append(h)
        if lost:
            no.append((name, "no column for " + ", ".join(sorted(set(lost)))))
            continue
        rows = s.rows()
        if ch.get("add"):
            fresh[p, s.name] = fresh.get((p, s.name), max(list(rows) + [s.head])) + 1
            r, old = fresh[p, s.name], {}
            double = [x for x in rows if x > s.head and all(rows[x].get(cols[h], "").strip() == str(v).strip() for h, v in (ch.get("find") or {}).items())] if ch.get("find") else []
            if double:
                no.append((name, "such an entry exists already in row %d" % double[0]))
                continue
        else:
            hit = [x for x in rows if x > s.head and all(rows[x].get(cols[h], "").strip() == str(v).strip() for h, v in (ch.get("find") or {}).items())]
            if not ch.get("find") or len(hit) != 1:
                no.append((name, "finds %d rows, must find exactly one" % len(hit)))
                continue
            r, old = hit[0], {h: rows[hit[0]].get(cols[h], "") for h in ch["set"]}
            stale = [h for h, v in (ch.get("expect") or {}).items() if rows[r].get(cols[h], "").strip() != str(v).strip()]
            if stale:
                no.append((name, "%s changed since the proposal: it is now \"%s\"" % (stale[0], rows[r].get(cols[stale[0]], ""))))
                continue
        st = status({"Status": rows.get(r, {}).get(fields.get("Status", 0), "")}) if not ch.get("add") else ""
        steps.append({"n": name, "file": ch["file"], "path": p, "sheet": s, "row": r, "new": bool(ch.get("add")), "set": {cols[h]: str(v) for h, v in ch["set"].items()}, "names": {cols[h]: h for h in ch["set"]}, "old": old, "status": st,
                      "locked": yes(rows.get(r, {}).get(fields.get("Locked", 0), "")) if not ch.get("add") else False, "to": status({"Status": next((str(v) for h, v in ch["set"].items() if cols[h] == fields.get("Status")), "")}), "reason": ch.get("reason", "")})
    return steps, no


def allowed(step, mode, approver):
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    if step["to"] == "APPROVED" and not approver:
        return "only a person approves: --approved-by is missing"
    if (step["status"] not in DRAFT or step["locked"]) and not (mode == "APPLY_AUTHORIZED_CHANGES" and approver):
        return "the entry is %s: it needs APPLY_AUTHORIZED_CHANGES and --approved-by" % ("locked" if step["locked"] else step["status"].lower())
    if mode == "WRITE_DRAFTS" and step["to"] not in DRAFT:
        return "WRITE_DRAFTS writes drafts only, not %s" % step["to"]
    if mode == "WRITE_DRAFTS" and step["new"] and step["to"] == "":
        return "a new entry needs a status, DRAFT or PROPOSED"
    return ""


def write_steps(path, steps):
    """The new bytes of the file. Every part that is not changed stays byte for byte."""
    raw = path.read_bytes()
    if path.suffix.lower() == ".csv":
        text = raw.decode("utf-8-sig")
        first = text.split("\n", 1)[0]
        mark = ";" if first.count(";") > first.count(",") else ","
        rows = list(csv.reader(io.StringIO(text), delimiter=mark))
        for st in steps:
            while len(rows) < st["row"]:
                rows.append([""] * len(rows[0]))
            for c, v in st["set"].items():
                rows[st["row"] - 1] += [""] * (c - len(rows[st["row"] - 1]))
                rows[st["row"] - 1][c - 1] = safe(v)
        out = io.StringIO()
        csv.writer(out, delimiter=mark, lineterminator="\r\n" if "\r\n" in text else "\n").writerows(rows)
        return (b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b"") + out.getvalue().encode("utf-8")
    z = zipfile.ZipFile(io.BytesIO(raw))
    if any(n.startswith("_xmlsignatures/") for n in z.namelist()):
        raise ValueError("the file is signed: writing would break the signature")
    new = {}
    for part in {st["sheet"].part for st in steps}:
        mine = [st for st in steps if st["sheet"].part == part]
        text = z.read(part).decode("utf-8")
        if re.search(r"<(\w+):row\b", text):
            raise ValueError("the file is written in a form this script cannot change safely")
        text = set_cells(text, {(st["row"], c): v for st in mine for c, v in st["set"].items()})
        last = max(st["row"] for st in mine)
        text = re.sub(r'(<dimension ref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), text)
        text = re.sub(r'(<autoFilter ref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), text)
        new[part] = text.encode("utf-8")
        rels = part.replace("worksheets/", "worksheets/_rels/") + ".rels"
        if rels in z.namelist() and any(st["new"] for st in mine):
            for t in re.findall(r'Target="([^"]*tables/[^"]+)"', z.read(rels).decode("utf-8")):
                name = "xl/" + t.split("xl/")[-1].replace("../", "").lstrip("/")
                if name in z.namelist():
                    new[name] = re.sub(r'(\bref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), z.read(name).decode("utf-8")).encode("utf-8")
    if any(s.formulas for s in read_xlsx(path)[0]):      # stored results may be old now: the program that opens the file calculates them again
        b = z.read("xl/workbook.xml").decode("utf-8")
        if "fullCalcOnLoad" not in b:
            b = re.sub(r"<calcPr\b", '<calcPr fullCalcOnLoad="1"', b, count=1) if "<calcPr" in b else re.sub(r".*(</definedNames>|<definedNames/>|</externalReferences>|</functionGroups>|</sheets>)", lambda m: m.group(0) + '<calcPr fullCalcOnLoad="1"/>', b, count=1, flags=re.S)
            new["xl/workbook.xml"] = b.encode("utf-8")
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            n.writestr(i, new.get(i.filename, z.read(i.filename)))
    return out.getvalue()


def safe(text):
    """For CSV only: a text that a spreadsheet would run as a formula gets an apostrophe in front."""
    return "'" + text if text.startswith(FORMULA) and not re.fullmatch(r"[+-]?\d+([.,]\d+)?", text.strip()) else text


def verify(path, data, steps):
    """Read the new bytes and compare: the wanted cells hold the new text, all other cells what they held."""
    tmp = path.with_name("." + path.stem + ".check" + path.suffix)
    tmp.write_bytes(data)
    try:
        before, after = read_file(path)[0], read_file(tmp)[0]
    finally:
        tmp.unlink()
    want = {(st["sheet"].name, st["row"], c): safe(v) if path.suffix.lower() == ".csv" else v for st in steps for c, v in st["set"].items()}
    a = {(s.name, r, c): v for s in before for (r, c), v in s.cells.items()}
    b = {(s.name, r, c): v for s in after for (r, c), v in s.cells.items()}
    if path.suffix.lower() == ".csv":
        a, b, want = [{(0,) + k[1:]: v for k, v in x.items()} for x in (a, b, want)]
    expected = {**a, **want}
    expected = {k: v for k, v in expected.items() if v != ""}
    return expected == b and [s.formulas for s in before] == [s.formulas for s in after]


def apply(job, mode="SUGGEST_CHANGES", approver="", now=None):
    now = now or datetime.datetime.now()
    steps, no = plan(job, now.date().isoformat())
    good = []
    for st in steps:
        why = allowed(st, mode, approver)
        (no.append((st["n"], why)) if why else good.append(st))
    for f, h in (job.get("sha256") or {}).items():
        p = pathlib.Path(job["_folder"]) / f
        if p.is_file() and sha(p) != h and any(st["file"] == f for st in good):
            no.append((f, "the file was changed after the proposal: read it again and propose again"))
            good = [st for st in good if st["file"] != f]
    done = []
    for path in dict.fromkeys(st["path"] for st in good):
        mine = [st for st in good if st["path"] == path]
        try:
            data = write_steps(path, mine)
            if not verify(path, data, mine):
                raise ValueError("a check after writing found other cells changed: the file was left as it was")
        except ValueError as err:
            no += [(st["n"], str(err)) for st in mine]
            continue
        keep = path.with_name("%s.backup-%s%s" % (path.stem, now.strftime("%Y%m%d-%H%M%S"), path.suffix))
        shutil.copy2(path, keep)
        tmp = path.with_name("." + path.name + ".new")
        tmp.write_bytes(data)
        os.replace(tmp, path)
        log = path.with_name("knowledge-changes.csv")
        first = not log.exists()
        with open(log, "a", encoding="utf-8-sig" if first else "utf-8", newline="") as fh:
            w = csv.writer(fh)
            if first:
                w.writerow(["Date", "File", "Sheet", "Row", "Column", "Before", "After", "Mode", "Approved_By", "Reason", "Backup"])
            for st in mine:
                for c, v in st["set"].items():
                    w.writerow([now.isoformat(timespec="seconds"), st["file"], st["sheet"].name, st["row"], safe(st["names"][c]), safe(st["old"].get(st["names"][c], "")), safe(v), mode, safe(approver), safe(st["reason"]), keep.name])
        done += [(st, keep.name) for st in mine]
    return steps, done, no


# ---------------------------------------------------------------- command line

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("look"); a.add_argument("file"); a.add_argument("--kind", default=""); a.add_argument("--map"); a.add_argument("--source", default="")
    a = sub.add_parser("check"); a.add_argument("file"); a.add_argument("--json"); a.add_argument("--today")
    a = sub.add_parser("get"); a.add_argument("file"); a.add_argument("--kind", required=True, choices=list(KINDS)); a.add_argument("--json"); a.add_argument("--today")
    for x in ("locale", "market", "context", "domain"):
        a.add_argument("--" + x, default="")
    a = sub.add_parser("template"); a.add_argument("kind", choices=list(KINDS) + ["project", "all"]); a.add_argument("out"); a.add_argument("--example", action="store_true"); a.add_argument("--locales", default="")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=MODES); a.add_argument("--approved-by", default="")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "template":
            if pathlib.Path(o.out).exists():
                print("%s exists and is not overwritten" % o.out)
                return 2
            template(o.kind, o.out, o.example, [x.strip() for x in o.locales.split(",") if x.strip()])
            print("%s written%s" % (o.out, ", with invented examples" if o.example else ""))
            return 0
        if o.job == "look":
            sheets, notes = read_file(o.file)
            for n in notes:
                print("note: %s" % n)
            bad = 0
            given = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if o.map else None
            for s in sheets:
                kind = o.kind or guess_kind(s)
                m = map_columns(s, kind, given, o.source)
                heads = s.headers()
                print("\nSheet \"%s\"%s: %s, column names in row %s, %d rows" % (s.name, "" if s.state == "visible" else " (hidden)", kind or "not recognised", s.head or "?", len([r for r in s.rows() if r > s.head])))
                for f, c in m["fields"].items():
                    print("  %-24s is taken for %s" % (heads[c], f))
                for t, c in m["locales"].items():
                    print("  %-24s is the language %s" % (heads[c], t))
                if m["unknown"]:
                    print("  not used, kept as they are: " + ", ".join(m["unknown"]))
                for u in m["unclear"]:
                    print("  UNCLEAR: " + u)
                if m["missing"]:
                    print("  MISSING: " + ", ".join(m["missing"]))
                if s.no_value:
                    print("  %d formulas without a stored value: open and save the file in Excel" % len(s.no_value))
                bad += bool(m["unclear"] or (m["missing"] and kind))
            return 1 if bad else 0
        if o.job in ("check", "get"):
            project, today = Project(o.file), o.today or datetime.date.today().isoformat()
        if o.job == "check":
            rows, faults, seen = project.load()
            clash = conflicts(rows, today)
            old = [r for r in rows if in_force(r, today).startswith("expired")]
            for s in seen:
                print("read      %s, %s: %s%s, %s" % (s["file"], s["sheet"], s["kind"], ", version " + s["version"] if s["version"] else "", s["sha256"]))
            for k, f, t in faults:
                print("%-9s %s: %s" % (k, f, t))
            for r in old:
                print("expired   %s, %s: %s" % (r["_file"], r["_at"], r.get("Source") or r.get("Rule") or r.get("Text") or ""))
            for r in rows:
                if r.get("_warning"):
                    print("unclear   %s, %s: %s" % (r["_file"], r["_at"], r["_warning"]))
            for c in clash:
                print("conflict  %s (%s): %s. %s%s" % (c["what"], c["field"], " | ".join("%s [%s]" % (v["value"], v.get("from", "")) for v in c["values"]), c["result"], ", " + c["why"] + (": " + c["in_force"] if c["in_force"] else "")))
            open_ = [c for c in clash if c["result"] == "needs a decision"]
            hard = [f for f in faults if f[0] != "note"]
            print("%d sheets read, %d entries, %d files or sheets not used, %d expired, %d conflicts of which %d need a decision. What was read can be used" % (len(seen), len(rows), len(hard), len(old), len(clash), len(open_)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"project": project.facts, "read": seen, "faults": faults, "conflicts": clash, "expired": [r["_file"] + ", " + r["_at"] for r in old]}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            return 1 if open_ or hard else 0
        if o.job == "get":
            held, unclear, passed, faults, seen = get(project, o.kind, o.locale, o.market, o.context, o.domain, today)
            for r in held:
                print("%s   <- %s, %s, %s, %s" % (" | ".join("%s: %s" % (k, v) for k, v in r.items() if not k.startswith("_") and v), r["_file"], r["_at"], r["_scope"], status(r) or "status not stated"))
            for g in unclear:
                print("NEEDS A DECISION: " + " or ".join("%s [%s, %s%s]" % (r.get(WHAT.get(o.kind, ("Value",))[0], ""), r["_file"], r["_at"], ", locked" if yes(r.get("Locked", "")) else "") for r in g))
            for k, f, t in faults:
                print("%s: %s: %s" % (k, f, t))
            print("%d entries hold here, %d need a decision, %d passed over" % (len(held), len(unclear), len(passed)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"held": held, "unclear": unclear, "read": seen}, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
            return 1 if unclear else 0
        path = pathlib.Path(o.file).resolve()
        job = json.loads(path.read_text(encoding="utf-8"))
        job["_folder"] = str((path.parent / job.get("folder", ".")).resolve())
        steps, done, no = apply(job, o.mode, o.approved_by)
        finished = {id(st) for st, _ in done}
        for st in steps:
            for c, v in st["set"].items():
                print("%s %s, %s!%s%d %s: \"%s\" -> \"%s\"%s" % ("written " if id(st) in finished else "proposed", st["file"], st["sheet"].name, col_letters(c), st["row"], st["names"][c], st["old"].get(st["names"][c], ""), v, "  (new row)" if st["new"] else ""))
        for n, why in no:
            print("not done  %s: %s" % (n, why))
        print("%d proposed, %d written%s" % (len(steps), len(done), ", former files: " + ", ".join(sorted({k for _, k in done})) if done else ""))
        return 1 if no else 0
    except (OSError, ValueError, KeyError, IndexError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/qa_book.py`

```python
#!/usr/bin/env python3
"""The workbook for checking a build: count it, compare two states of it, and say what it allows one to recommend.

  python qa_book.py template Design-Implementation-QA.xlsx [--example]     the workbook, with a first sheet that counts by formulas
  python qa_book.py summary book.xlsx [--json r.json]                       tests, open defects, share looked at, recommendation, what is wrong with the entries
  python qa_book.py retest old.xlsx new.xlsx [--json r.json]                resolved, still open, reopened, new, gone, closed without evidence

Reading with other headings, checking and changing single cells: tech_book.py beside this file (look, check, apply). A workbook in csv or json works too.

How it counts. A defect with "Root" is one more place of another defect. It is not counted again while that defect is open and at least as severe; otherwise it counts itself, so
that no open S0 hides behind a milder or a closed cause. Root names the cause itself: a root that is missing from the list, the defect itself, part of a circle or only another place
is reported, and the defect counts. Open is everything but Verified, Closed and Accepted exception; Deferred is open. Improvements and design questions are no defects, unless
they are S0. Not tested, blocked and not applicable are never passed; what does not apply is left out. Points for an area: passed of tested, weighted by sheet 06; an area without a
tested case gives none, and the share that was looked at stands beside the sum.
01-Summary comes to the same recommendation by formulas; test_qa_book.py compares the two when LibreOffice is there.
Recommendation, in this order: Not ready (a failed gate or main scenario, an open S0, more open S1 than 02-Baseline allows) · Safety decision open (a possible danger nobody has
decided on) · Insufficient evidence (a main scenario not tested, no design or build named, too few cases tested; 80 % unless 02-Baseline says otherwise) · Conditionally ready (anything open or untested) · Ready for acceptance. It is a recommendation; people accept.
Exit code: 0 ready, 1 not ready or conditional, 2 wrong call or file, 3 insufficient evidence. Standard library only.
"""
import argparse, collections, io, json, pathlib, re, sys, zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tech_book as tb

LEVELS, WISH, LAST = ("S0", "S1", "S2", "S3", "S4"), ("improvement", "design question"), 2000
NEED, S1 = "Share that has to be tested", "Open S1 allowed"
DANGER, MUST_FAILED, MUST_OPEN, UNCOVERED = COUNTS = "Possible dangers not decided", "Main scenarios failed", "Main scenarios not tested", "Agreed and not covered"
DONE, TESTED = ("verified", "closed", "accepted exception"), ("passed", "failed")
SHEET = {k: s for s, k, _ in tb.SHEETS}
AREAS = next(c[3] for c in tb.KIND["matrix"] if c[0] == "Area")
low = lambda r, k: str(r.get(k, "") or "").strip().lower()


def rows_of(path):
    """{kind: [row]}, by the reader of tech_book.py"""
    loaded = tb.load(path)
    rows = loaded[0] if isinstance(loaded, tuple) else loaded
    out = {k: [] for k in tb.KIND}
    for k, r in (rows.items() if isinstance(rows, dict) else ((x["_kind"], [x]) for x in rows)):
        out.setdefault(k, []).extend(r)
    return out


def number(text, least, other):
    m = re.search(r"\d+(?:[.,]\d+)?", str(text or ""))
    return float(m.group(0).replace(",", ".")) if m else other


def severity(d):
    s = str(d.get("Severity", "") or "").strip().upper()[:2]
    return s if s in LEVELS else "no severity"


def is_open(d):
    return low(d, "Status") not in DONE and (low(d, "Kind") not in WISH or severity(d) == "S0")


def agreed(base, entry, other, wrong):
    """A number from 02-Baseline, read as the formula reads it: 80, 80 %, 80 per cent. Anything else is reported and not guessed."""
    text = base.get(entry.lower(), "")
    m = re.fullmatch(r"(\d+(?:[.,]\d+)?) *(?:%|per cent|percent)?", text.lower())
    if text and not m:
        wrong.append('02-Baseline, %s: "%s" is no number, %d is used' % (entry, text, other))
    return float(m.group(1).replace(",", ".")) if m else other


def root_fault(d, roots):
    """What is wrong with the root of a defect, or nothing. roots: {ID: its root}"""
    me, r = low(d, "Defect ID"), low(d, "Root")
    if not r or roots.get(r) == "":
        return ""
    if r not in roots:
        return "which is not in the list"
    if r == me:
        return "which is the defect itself"
    seen, at = {me}, r
    while roots.get(at) and at not in seen:
        seen.add(at)
        at = roots[at]
    return "which leads round in a circle" if at in seen else "which is itself a place of another defect: name the cause"


def summary(rows):
    base = {}
    for r in rows["baseline"]:
        if str(r.get("Value", "") or "").strip():
            base.setdefault(low(r, "Entry"), str(r["Value"]).strip())
    cases = [c for c in rows["matrix"] if low(c, "Result") != "not applicable"]
    result = collections.Counter(low(c, "Result") or "not tested" for c in cases)
    tested = result["passed"] + result["failed"]
    share = int(100 * tested / len(cases) + 0.5) if cases else None
    roots = {}
    for d in rows["defects"]:                                                          # an ID that stands twice is a cause if one of its rows is
        i = low(d, "Defect ID")
        roots[i] = "" if roots.get(i) == "" else low(d, "Root")
    places = [d for d in rows["defects"] if low(d, "Root") and not root_fault(d, roots)]
    causes = {}
    for d in rows["defects"]:
        if not low(d, "Root") and is_open(d):
            i = low(d, "Defect ID")
            causes[i] = min(causes.get(i, "z"), severity(d))
    open_ = [d for d in rows["defects"] if is_open(d) and not (low(d, "Root") and causes.get(low(d, "Root"), "z") <= severity(d))]
    level = collections.Counter(map(severity, open_))
    approved = {low(x, "Exception ID") for x in rows["exceptions"] if str(x.get("Approved by", "")).strip()}
    wrong = []
    for d in rows["defects"]:
        i = d.get("Defect ID") or "a defect without ID"
        if low(d, "Status") in ("verified", "closed") and not (low(d, "Retest result") == "passed" and str(d.get("Retest evidence", "")).strip() and str(d.get("Fixed in build", "")).strip()):
            wrong.append("%s is %s without a passed retest, its evidence and the build" % (i, d["Status"]))
        if low(d, "Status") == "accepted exception" and not any(x and x in str(d.get("Notes", "")).lower() for x in approved):
            wrong.append("%s is an accepted exception, but no approved exception is named" % i)
    for d in rows["defects"]:
        fault = root_fault(d, roots)
        if fault:
            wrong.append("%s has the root %s, %s" % (d.get("Defect ID") or "a defect without ID", d["Root"], fault))
    for c in cases:
        if low(c, "Result") in TESTED and not str(c.get("Evidence", "")).strip() and not str(c.get("Defects", "")).strip():
            wrong.append("%s is %s without evidence" % (c.get("Case ID"), c["Result"].lower()))
        if low(c, "Result") == "failed" and not str(c.get("Defects", "")).strip():
            wrong.append("%s failed and names no defect" % c.get("Case ID"))
    weights = {str(r.get("Area", "")).strip(): number(r.get("Weight"), 0, 0) for r in rows["weights"]} or {a: 100 / len(AREAS) for a in AREAS}
    area = {}
    for a in weights:
        mine = collections.Counter(low(c, "Result") or "not tested" for c in cases if str(c.get("Area", "")).strip().lower() == a.lower())
        area[a] = {"passed": mine["passed"], "tested": mine["passed"] + mine["failed"], "cases": sum(mine.values())}
    judged = {a: w for a, w in weights.items() if area[a]["tested"]}
    points = round(sum(w * 100 * area[a]["passed"] / area[a]["tested"] for a, w in judged.items()) / sum(judged.values())) if sum(judged.values()) else None
    gates = [r.get("Area", "") for r in rows["weights"] if str(r.get("Gate", "")).strip() and area.get(str(r.get("Area", "")).strip(), {}).get("tested", 0) > area.get(str(r.get("Area", "")).strip(), {}).get("passed", 0)]
    need, s1 = agreed(base, NEED, 80, wrong), agreed(base, S1, 0, wrong)
    need = 100 * need if 0 < need <= 1 else need                                       # a cell with the format per cent holds 0.8
    danger, failed, untried, gap = (agreed(base, e, 0, wrong) for e in COUNTS)
    why = []
    unnamed = [x for x in ("design", "build") if not base.get(x)]
    if level["S0"] or level["S1"] > s1 or gates or failed:
        word = "Not ready"
        why = (["%d open S0" % level["S0"]] if level["S0"] else []) + (["%d open S1, %d allowed" % (level["S1"], s1)] if level["S1"] > s1 else []) + ["gate failed: %s" % g for g in gates] + (["%d main scenarios failed" % failed] if failed else [])
    elif danger:
        word, why = "Safety decision open", ["%d possible dangers not decided" % danger]
    elif untried or unnamed or share is None or share < need:
        word = "Insufficient evidence"
        why = (["%d main scenarios not tested" % untried] if untried else []) + ["%s is not named in 02-Baseline" % x for x in unnamed] + (["no case is listed"] if share is None else ["%d %% of the cases tested, %d %% needed" % (share, need)] if share < need else [])
    elif gap or open_ or tested < len(cases) or result["failed"] or wrong:
        word = "Conditionally ready"
        why = (["%d agreed points not covered" % gap] if gap else []) + (["%d defects open" % len(open_)] if open_ else []) + (["%d cases not tested or blocked" % (len(cases) - tested)] if tested < len(cases) else []) + (["entries to put right: %d" % len(wrong)] if wrong else []) + (["%d failed cases" % result["failed"]] if result["failed"] and not open_ else [])
    else:
        word, why = "Ready for acceptance", ["%d of %d cases tested, nothing open" % (tested, len(cases))]
    return {"recommendation": word, "why": why, "cases": len(cases), "result": dict(result), "share_tested": share, "open": len(open_), "open_by_severity": dict(sorted(level.items())),
            "more_places": len(places), "roots": dict(collections.Counter(str(d["Root"]).strip() for d in places)),
            "suspected": sum(low(d, "Kind") == "suspected" for d in open_), "questions": sum(low(d, "Kind") == "design question" and low(d, "Status") not in DONE for d in rows["defects"]),
            "deferred": sum(low(d, "Status") == "deferred" for d in rows["defects"]), "reopened": sum(low(d, "Status") == "reopened" for d in rows["defects"]), "exceptions": len(approved),
            "area": area, "points_of_what_was_tested": points, "weight_judged": round(sum(judged.values())), "to_put_right": wrong}


def retest(old, new):
    a, b = ({str(d.get("Defect ID", "")).strip(): d for d in r["defects"] if str(d.get("Defect ID", "")).strip()} for r in (old, new))
    out = {"resolved": [], "still open": [], "reopened": [], "new": [], "gone from the list": sorted(set(a) - set(b)), "closed without evidence": []}
    for i, d in b.items():
        proof = low(d, "Retest result") == "passed" and str(d.get("Retest evidence", "")).strip()
        if i not in a:
            out["new"].append(i)
        elif not is_open(a[i]) and is_open(d):
            out["reopened"].append(i)
        elif is_open(a[i]) and not is_open(d):
            out["resolved" if proof or low(d, "Status") == "accepted exception" else "closed without evidence"].append(i)
        elif is_open(d):
            out["still open"].append(i)
    return out


def formulas():
    """Rows of 01-Summary, and the rows that are headings. A cell that begins with = becomes a formula; summary() above has the same rules."""
    def ref(kind, name, last=LAST):
        return "'%s'!$%s$2:$%s$%d" % (SHEET[kind], *[tb.book.col_letters([c[0] for c in tb.KIND[kind]].index(name) + 1)] * 2, last)
    t = lambda *a: "TRIM(%s)" % ref(*a)
    filled = lambda kind: "(TRIM(%s)<>\"\")" % "&".join(ref(kind, c[0]) for c in tb.KIND[kind])
    res, area, ev, names = t("matrix", "Result"), ref("matrix", "Area"), t("matrix", "Evidence"), t("matrix", "Defects")
    root, did, stat, kind = t("defects", "Root"), t("defects", "Defect ID"), t("defects", "Status"), t("defects", "Kind")
    sev = "LEFT(%s,2)" % t("defects", "Severity")
    is_ = lambda what, *words: "(%s)" % "+".join('(%s="%s")' % (what, w) for w in words)
    open_ = "(%s=0)*(((%s=0)+(%s=\"S0\"))>0)" % (is_(stat, *DONE), is_(kind, *WISH), sev)

    def still(level):
        """Open at this level, without the places of an open cause that is at least as severe"""
        mine = is_(sev, level) if level else "(%s=0)" % is_(sev, *LEVELS)
        cause = '(%s="")*%s%s' % (root, open_, "*" + is_(sev, *LEVELS[:LEVELS.index(level) + 1]) if level else "")
        return '=SUM(%s*%s*%s*(1-(%s<>"")*ISNUMBER(MATCH(%s,IF(%s,%s),0))))' % (filled("defects"), mine, open_, root, root, cause, did)

    def value(entry):
        a, b = ref("baseline", "Entry", 200), ref("baseline", "Value", 200)
        return 'IFERROR(INDEX(%s,MATCH(1,(TRIM(%s)="%s")*(TRIM(%s)<>""),0)),"")' % (b, a, entry, b)

    def plain(entry, also=()):
        text = "LOWER(%s)" % value(entry)
        for x in ("per cent", "percent", "%", " ") + also:
            text = 'SUBSTITUTE(%s,"%s","")' % (text, x)
        return text
    letter = lambda e: "MID(%s,ROW($1:$30),1)" % plain(e, (".", ","))
    digits = lambda e: '(SUM((%s<>"")*ISNUMBER(FIND(%s,"0123456789")))=LEN(%s))*(LEN(%s)>0)' % (letter(e), letter(e), *[plain(e, (".", ","))] * 2)
    agreed_ = lambda e, other: "IF(%s,IFERROR(VALUE(%s),%d),%d)" % (digits(e), plain(e), other, other)
    unread = lambda e: 'IF(%s="",0,IF(%s,IF(ISNUMBER(VALUE(%s)),0,1),1))' % (value(e), digits(e), plain(e))
    named = lambda e: '(SUM((TRIM(%s)="%s")*(TRIM(%s)<>""))=0)' % (ref("baseline", "Entry", 200), e, ref("baseline", "Value", 200))
    ids, by, notes = ref("exceptions", "Exception ID", 500), ref("exceptions", "Approved by", 500), ref("defects", "Notes")
    count = lambda kind, name, word: '=COUNTIF(%s,"%s")' % (ref(kind, name), word)

    rows, at, heads = [], {}, []

    def put(key, *cells):
        rows.append(list(cells))
        at[key] = "B%d" % len(rows)

    def head(*cells):
        rows.append([""])
        rows.append(list(cells))
        heads.append(len(rows))
    rows += [["Summary. It counts by itself; type nothing here"], [""]]
    put("word", "Recommendation", None, "In this order: S0, too many S1, a failed gate or main scenario; a danger not decided; no baseline or too little tested; anything open or to put right; ready. People accept")
    rows.append([""])
    put("cases", "Cases that apply", '=SUM(%s*(%s<>"Not applicable"))' % (filled("matrix"), res))
    put("passed", "Passed", "=SUM(%s*1)" % is_(res, "Passed"))
    put("failed", "Failed", "=SUM(%s*1)" % is_(res, "Failed"))
    put("not", "Not tested, or no known result", "=B5-B6-B7-B9")
    put("blocked", "Blocked", "=SUM(%s*1)" % is_(res, "Blocked"))
    put("share", "Tested, per cent", '=IF(B5=0,"no case listed",ROUND(100*(B6+B7)/B5,0))')
    head("Open defects, each cause once")
    for x in LEVELS:
        put(x, "Open %s" % x, still(x))
    put("none", "Open, without a severity S0 to S4", still(""))
    put("open", "Open, all", "=SUM(%s:%s)" % (at["S0"], at["none"]))
    put("places", "Further places of the same causes", None)
    put("reopened", "Reopened", count("defects", "Status", "Reopened"))
    put("deferred", "Deferred", count("defects", "Status", "Deferred"))
    put("done", "Verified or closed", count("defects", "Status", "Verified") + "+" + count("defects", "Status", "Closed")[1:])
    put("agreed", "Agreed deviations", count("exceptions", "Approved by", "?*"))
    head("What was agreed")
    put("unnamed", "Design or build not named in 02-Baseline", "=%s+%s" % (named("Design"), named("Build")))
    put("need", "Share that has to be tested, per cent", "=" + agreed_(NEED, 80), "80 if 02-Baseline says nothing")
    put("s1", "Open S1 allowed", "=" + agreed_(S1, 0), "0 if 02-Baseline says nothing")
    for k, e in zip(("danger", "mfail", "mopen", "gap"), COUNTS):
        put(k, e, "=" + agreed_(e, 0), "From 02-Baseline; 0 if it says nothing")
    put("gates", "Failed gates", '=SUM((%s<>"")*ISNUMBER(MATCH(%s,IF(%s,TRIM(%s)),0)))' % (t("weights", "Gate"), t("weights", "Area"), is_(res, "Failed"), area), "A gate in 06-Weights whose area has a failed case")
    head("Entries to put right")
    first = len(rows) + 1
    put("w1", "Closed without a passed retest", '=SUM(%s*(1-(%s="Passed")*(%s<>"")*(%s<>"")))' % (is_(stat, "Verified", "Closed"), t("defects", "Retest result"), t("defects", "Retest evidence"), t("defects", "Fixed in build")), "Verified and Closed need the result, its evidence and the build")
    put("w2", "Exception that nobody approved", '=SUM(%s*(MMULT(ISNUMBER(FIND(TRANSPOSE(LOWER(TRIM(%s))),LOWER(%s)))*1,(TRIM(%s)<>"")*(TRIM(%s)<>""))=0))' % (is_(stat, "Accepted exception"), ids, notes, ids, by), "Notes name the ID from 05-Exceptions, and a name stands there")
    put("w3", "Root that is no cause", '=SUM((%s<>"")*ISNA(MATCH(%s,IF(%s="",%s),0)))' % (root, root, root, did), "Not in the list, the defect itself, a circle, or only another place. These defects count")
    put("w4", "Passed or failed without evidence", '=SUM(%s*(%s="")*(%s=""))' % (is_(res, "Passed", "Failed"), ev, names))
    put("w5", "Failed, and no defect is named", '=SUM(%s*(%s=""))' % (is_(res, "Failed"), names))
    put("w6", "Number in 02-Baseline that cannot be read", "=%s+%s" % (unread(NEED), unread(S1)) + "".join("+" + unread(e) for e in COUNTS))
    put("wrong", "To put right, all", "=SUM(B%d:B%d)" % (first, len(rows)))
    head("Area", "Passed", "Tested", "Cases")
    rows[int(at["need"][1:]) - 1][1] = "=IF(AND({0}>0,{0}<=1),100,1)*{0}".format(agreed_(NEED, 80))
    rows[int(at["places"][1:]) - 1][1] = '=SUM((%s<>"")*1)-%s' % (root, at["w3"])
    rows[2][1] = '=IF(OR({S0}>0,{S1}>{s1},{gates}>0,{mfail}>0),"Not ready",IF({danger}>0,"Safety decision open",IF(OR({mopen}>0,{unnamed}>0,{cases}=0,{share}<{need}),"Insufficient evidence",IF(OR({gap}>0,{open}>0,{passed}+{failed}<{cases},{failed}>0,{wrong}>0),"Conditionally ready","Ready for acceptance"))))'.format(**at)
    res = ref("matrix", "Result")
    for a in AREAS:
        rows.append([a, '=COUNTIFS(%s,"%s",%s,"Passed")' % (area, a, res), '=COUNTIFS(%s,"%s",%s,"Passed")+COUNTIFS(%s,"%s",%s,"Failed")' % (area, a, res, area, a, res), '=COUNTIFS(%s,"%s",%s,"?*")-COUNTIFS(%s,"%s",%s,"Not applicable")' % (area, a, res, area, a, res)])
    return rows, heads


def template(path, example=False, rows=None, extra=(), says=""):
    """rows: {kind: [{column: text}]} of a project, written in the place of an example; extra: more sheets behind these; says: the line under the title."""
    kept = {s["kind"]: s.get("example") for s in tb.DEF["sheets"]}
    for s in tb.DEF["sheets"] if rows is not None else ():
        s["example"] = [[str(x.get(c["name"], "") or "") for c in s["columns"]] for x in rows.get(s["kind"], [])]
    try:
        written(path, example or rows is not None, list(extra), says, rows)
    finally:
        for s in tb.DEF["sheets"]:
            s["example"] = kept[s["kind"]]


def written(path, example, extra, says, filled=None):
    rows, heads = formulas()
    tb.template(path, example, more=extra + [{"name": "01-Summary", "rows": rows, "head": 0, "widths": [42, 26, 16, 12], "styles": {1: 4, 3: 4, **{h: 4 for h in heads}, heads[-1]: 1}}])
    z = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    last = max(int(m.group(1)) for n in z.namelist() for m in [re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", n)] if m)
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as new:
        for i in z.infolist():
            text = z.read(i.filename).decode("utf-8")
            if says and i.filename == "xl/worksheets/sheet1.xml":
                text = re.sub(r"(Schema version [^<.]*)\. An invented project:[^<]*", lambda m: m.group(1) + ". " + tb.book.esc(says), text, count=1)
            if filled is not None:                                                     # opens on the summary; columns nobody has used are folded away, not removed
                text = text.replace(' tabSelected="1"', "")
                m = re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", i.filename)
                if m and 1 < int(m.group(1)) <= len(tb.SHEETS) + 1:
                    _, kind, cols = tb.SHEETS[int(m.group(1)) - 2]
                    for c, col in enumerate(cols, 1) if filled.get(kind) else ():
                        if not any(str(x.get(col[0], "") or "").strip() for x in filled[kind]):
                            text = text.replace('<col min="%d" max="%d"' % (c, c), '<col hidden="1" min="%d" max="%d"' % (c, c), 1)
            if i.filename == "xl/worksheets/sheet%d.xml" % last:
                text = re.sub(r'(<row r="\d+") ht="\d+" customHeight="1"', r"\1", text)  # the height follows what a formula shows, not how long it is
                text = re.sub(r'<c r="(\w+)" s="(\d+)" t="inlineStr"><is><t xml:space="preserve">=(.*?)</t></is></c>', lambda m: '<c r="%s" s="%s"><f%s>%s</f></c>' % (m.group(1), m.group(2), ' t="array" ref="%s"' % m.group(1) if "TRIM(" in m.group(3) else "", m.group(3)), text)
            if i.filename == "xl/workbook.xml":                                        # the summary stands behind the guide; filters name sheets by place
                sheets = re.findall(r"<sheet [^>]*/>", text)
                text = text.replace("".join(sheets), "".join([sheets[0], sheets[-1]] + sheets[1:-1]))
                text = re.sub(r'localSheetId="(\d+)"', lambda m: 'localSheetId="%d"' % (int(m.group(1)) + 1), text).replace("<sheets>", '<bookViews><workbookView activeTab="1"/></bookViews><sheets>' if filled is not None else "<sheets>").replace("</workbook>", '<calcPr calcId="0" fullCalcOnLoad="1"/></workbook>')
            info = zipfile.ZipInfo(i.filename, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            new.writestr(info, text.encode("utf-8"))
    path.write_bytes(out.getvalue())


def tell(s):
    out = ["%s: %s" % (s["recommendation"], "; ".join(s["why"])), "Cases: %d that apply, %s; %s tested" % (s["cases"], ", ".join("%d %s" % (v, k) for k, v in s["result"].items()) or "none", "no share" if s["share_tested"] is None else "%d %%" % s["share_tested"]),
           "Open defects: %d (%s)%s" % (s["open"], ", ".join("%d %s" % (v, k) for k, v in s["open_by_severity"].items()) or "none", "; %d further places of %s" % (s["more_places"], ", ".join(s["roots"])) if s["more_places"] else ""),
           "Suspected: %d · design questions: %d · reopened: %d · deferred: %d · agreed deviations: %d" % (s["suspected"], s["questions"], s["reopened"], s["deferred"], s["exceptions"])]
    out += ["  %-24s %d passed of %d tested, %d cases" % (a, v["passed"], v["tested"], v["cases"]) for a, v in s["area"].items() if v["cases"]]
    if s["points_of_what_was_tested"] is not None:
        out.append("Points of what was tested: %d of 100; areas with %d of 100 weight were tested" % (s["points_of_what_was_tested"], s["weight_judged"]))
    return "\n".join(out + ["  to put right: " + w for w in s["to_put_right"]] + ["A recommendation. Acceptance is given by the person responsible."])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("job", choices=("template", "summary", "retest"))
    p.add_argument("files", nargs="+", type=pathlib.Path)
    p.add_argument("--example", action="store_true"), p.add_argument("--json", type=pathlib.Path)
    o = p.parse_args(argv)
    try:
        if o.job == "template":
            if o.files[0].exists():
                raise ValueError("%s exists and is not overwritten" % o.files[0])
            template(o.files[0], o.example)
            print("%s written%s" % (o.files[0], ", with an invented project" if o.example else ""))
            return 0
        if len(o.files) != (2 if o.job == "retest" else 1):
            raise ValueError("wrong number of files")
        if o.job == "summary":
            r = summary(rows_of(o.files[0]))
            print(tell(r))
            code = {"Ready for acceptance": 0, "Insufficient evidence": 3}.get(r["recommendation"], 1)
        else:
            r, code = retest(*map(rows_of, o.files)), 0
            print("\n".join("%s: %s" % (k, ", ".join(v) or "none") for k, v in r.items()))
        if o.json:
            o.json.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return code
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/qa_sheets.json`

```json
{
 "name": "Check of a build against its design",
 "schema": "1",
 "says": {
  "baseline": "Entry",
  "matrix": "State or case",
  "defects": "Actual",
  "exceptions": "What differs",
  "weights": "Area",
  "builds": "Build",
  "acceptance": "Question",
  "displays": "Display",
  "across": "Scenario",
  "physical": "Question"
 },
 "scope": {},
 "key": {},
 "profile": [
  "baseline",
  "Entry"
 ],
 "support": {},
 "always": [
  "baseline",
  "weights"
 ],
 "links": [
  [
   "Defects",
   "defects"
  ],
  [
   "Root",
   "defects"
  ]
 ],
 "one_answer": [],
 "rules": [
  {
   "kind": "matrix",
   "if": [
    "Result",
    "Passed"
   ],
   "empty": [
    "Evidence"
   ],
   "say": "passed without evidence",
   "text": "nobody can look at it again"
  },
  {
   "kind": "defects",
   "if": [
    "Status",
    "Closed"
   ],
   "empty": [
    "Retest evidence"
   ],
   "say": "closed without a retest",
   "text": "the word of a developer is no evidence"
  },
  {
   "kind": "defects",
   "if": [
    "Status",
    "Verified"
   ],
   "empty": [
    "Retest evidence"
   ],
   "say": "verified without evidence",
   "text": ""
  },
  {
   "kind": "defects",
   "if": [
    "Status",
    "Accepted exception"
   ],
   "empty": [
    "Notes"
   ],
   "say": "which exception",
   "text": "name its ID from 05"
  }
 ],
 "titles": {
  "baseline": "What is compared with what",
  "matrix": "Cases",
  "defects": "Defects",
  "exceptions": "Agreed deviations"
 },
 "colours": {
  "Severity": [
   [
    "S0",
    0
   ],
   [
    "S1",
    0
   ],
   [
    "S2",
    1
   ]
  ],
  "Result": [
   [
    "Passed",
    2
   ],
   [
    "Failed",
    0
   ],
   [
    "Not tested",
    1
   ],
   [
    "Blocked",
    1
   ]
  ],
  "Status": [
   [
    "Reopened",
    0
   ],
   [
    "Verified",
    2
   ],
   [
    "Closed",
    2
   ],
   [
    "Deferred",
    1
   ]
  ],
  "Kind": [
   [
    "Suspected",
    1
   ]
  ]
 },
 "guide": [
  [
   "What it is for"
  ],
  [
   "Check a build against the approved design, keep the defects over several builds, and see whether enough was looked at to recommend acceptance. The decision is made by people."
  ],
  [
   ""
  ],
  [
   "Quick start"
  ],
  [
   "1. 02-Baseline: which design, which build. Without that nothing can be compared."
  ],
  [
   "2. 03-Test-Matrix: one row for each screen and state that matters. Begin with Not tested."
  ],
  [
   "3. Give it to your assistant with pictures of the build: \"Check these against the design and fill in the workbook.\""
  ],
  [
   ""
  ],
  [
   "How to count"
  ],
  [
   "A defect in a shared part is one row; its other places name it under Root and are not counted again while it is open. A place that is worse than its cause counts itself: an open S0 always stands in the way."
  ],
  [
   "Not tested, blocked and not applicable are never passed. Severity says how bad, Priority says when."
  ],
  [
   "Verified and Closed need a retest with evidence in the build that fixed it."
  ],
  [
   ""
  ],
  [
   "The first sheet"
  ],
  [
   "01-Summary counts by formulas. Do not type over it."
  ],
  [
   ""
  ],
  [
   "What does not belong here"
  ],
  [
   "Passwords, personal data, pictures with real customers. Keep the file in your project."
  ],
  [
   ""
  ]
 ],
 "more_names": {
  "Defect ID": "Bug ID|Issue|Key|Mã lỗi",
  "Severity": "Level|Mức độ",
  "Status": "State|Trạng thái",
  "Actual": "Actual result|Observed|Thực tế",
  "Expected": "Expected result|Mong đợi",
  "Screen": "Page|View|Màn hình",
  "Result": "Outcome|Kết quả",
  "Build": "Version|Release|Bản dựng",
  "Notes": "Note|Ghi chú|Comment",
  "Case ID": "Test case|TC|Mã ca"
 },
 "sheets": [
  {
   "sheet": "02-Baseline",
   "kind": "baseline",
   "columns": [
    {
     "name": "Entry",
     "needed": true,
     "about": "Design version, build, windows, rules"
    },
    {
     "name": "Value",
     "needed": true,
     "about": ""
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Approved by",
     "needed": false,
     "about": ""
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Design",
     "Basket v12, frames in file Shop",
     "",
     "Invented Lead",
     "2026-02-20"
    ],
    [
     "Build",
     "3.4.1",
     "",
     "",
     ""
    ],
    [
     "Tolerance",
     "1 point, same colour value",
     "",
     "Invented Lead",
     ""
    ],
    [
     "Share that has to be tested",
     "80",
     "per cent of what applies",
     "",
     ""
    ],
    [
     "Open S1 allowed",
     "0",
     "",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "03-Test-Matrix",
   "kind": "matrix",
   "columns": [
    {
     "name": "Case ID",
     "needed": true,
     "about": "T-01"
    },
    {
     "name": "Screen",
     "needed": true,
     "about": ""
    },
    {
     "name": "State or case",
     "needed": true,
     "about": "Default, empty, error 503, longest text ..."
    },
    {
     "name": "Window",
     "needed": false,
     "about": ""
    },
    {
     "name": "Theme",
     "needed": false,
     "about": ""
    },
    {
     "name": "Language",
     "needed": false,
     "about": ""
    },
    {
     "name": "Role",
     "needed": false,
     "about": ""
    },
    {
     "name": "Area",
     "needed": true,
     "about": "",
     "words": [
      "Visual fidelity",
      "Layout and windows",
      "Design system",
      "Interaction",
      "States",
      "Accessibility",
      "Content and languages",
      "Regression"
     ]
    },
    {
     "name": "Result",
     "needed": true,
     "about": "Not tested is not passed",
     "words": [
      "Passed",
      "Failed",
      "Not tested",
      "Blocked",
      "Not applicable"
     ]
    },
    {
     "name": "Build",
     "needed": false,
     "about": ""
    },
    {
     "name": "Evidence",
     "needed": false,
     "about": "Needed for Passed and Failed"
    },
    {
     "name": "Defects",
     "needed": false,
     "about": "IDs, with ;"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "T-01",
     "Basket",
     "Default",
     "1200x800",
     "Light",
     "en",
     "",
     "Visual fidelity",
     "Passed",
     "3.4.1",
     "t01.png",
     "",
     ""
    ],
    [
     "T-02",
     "Basket",
     "Default",
     "390x844",
     "Light",
     "en",
     "",
     "Layout and windows",
     "Failed",
     "3.4.0",
     "d002.png",
     "D-002",
     ""
    ],
    [
     "T-03",
     "Basket",
     "Sold out",
     "1200x800",
     "Light",
     "en",
     "",
     "States",
     "Blocked",
     "3.4.0",
     "",
     "D-004",
     "No design"
    ],
    [
     "T-04",
     "Basket",
     "Service does not answer",
     "1200x800",
     "Light",
     "en",
     "",
     "States",
     "Not tested",
     "",
     "",
     "",
     ""
    ],
    [
     "T-05",
     "Basket",
     "Longest texts",
     "390x844",
     "Light",
     "de",
     "",
     "Content and languages",
     "Passed",
     "3.4.1",
     "t05.png",
     "",
     ""
    ],
    [
     "T-06",
     "Basket",
     "Keyboard only",
     "1200x800",
     "Light",
     "en",
     "",
     "Accessibility",
     "Passed",
     "3.4.1",
     "log",
     "",
     ""
    ],
    [
     "T-07",
     "Orders",
     "Default",
     "1200x800",
     "Light",
     "en",
     "",
     "Design system",
     "Failed",
     "3.4.0",
     "",
     "D-003",
     ""
    ],
    [
     "T-08",
     "Basket",
     "Offline",
     "390x844",
     "",
     "",
     "",
     "States",
     "Not applicable",
     "",
     "",
     "",
     "No offline use"
    ]
   ]
  },
  {
   "sheet": "04-Defects",
   "kind": "defects",
   "columns": [
    {
     "name": "Defect ID",
     "needed": true,
     "about": "D-001, never used again for something else"
    },
    {
     "name": "Feature",
     "needed": false,
     "about": ""
    },
    {
     "name": "Screen",
     "needed": true,
     "about": ""
    },
    {
     "name": "Component",
     "needed": false,
     "about": ""
    },
    {
     "name": "Requirement ID",
     "needed": false,
     "about": "As the project has it; empty if there is none"
    },
    {
     "name": "Design reference",
     "needed": false,
     "about": "Frame, version"
    },
    {
     "name": "Node",
     "needed": false,
     "about": "Only if read from the file"
    },
    {
     "name": "Build",
     "needed": true,
     "about": ""
    },
    {
     "name": "Platform and device",
     "needed": false,
     "about": ""
    },
    {
     "name": "Window",
     "needed": false,
     "about": "390x844"
    },
    {
     "name": "Theme",
     "needed": false,
     "about": ""
    },
    {
     "name": "Language",
     "needed": false,
     "about": ""
    },
    {
     "name": "Kind",
     "needed": true,
     "about": "",
     "words": [
      "Defect",
      "Suspected",
      "Design question",
      "Improvement"
     ]
    },
    {
     "name": "Area",
     "needed": true,
     "about": "",
     "words": [
      "Visual fidelity",
      "Layout and windows",
      "Design system",
      "Interaction",
      "States",
      "Accessibility",
      "Content and languages",
      "Regression"
     ]
    },
    {
     "name": "Severity",
     "needed": true,
     "about": "S0 blocks or endangers, S1 main task, S2 noticeable, S3 small, S4 improvement",
     "words": [
      "S0",
      "S1",
      "S2",
      "S3",
      "S4"
     ]
    },
    {
     "name": "Priority",
     "needed": false,
     "about": "When to do it, decided by the team",
     "words": [
      "Now",
      "This release",
      "Later"
     ]
    },
    {
     "name": "Expected",
     "needed": true,
     "about": ""
    },
    {
     "name": "Actual",
     "needed": true,
     "about": ""
    },
    {
     "name": "Steps",
     "needed": false,
     "about": ""
    },
    {
     "name": "Evidence",
     "needed": false,
     "about": "Picture, region"
    },
    {
     "name": "Correction",
     "needed": false,
     "about": ""
    },
    {
     "name": "Root",
     "needed": false,
     "about": "ID of the defect that is the cause, if this is one of its places. The cause itself has no Root"
    },
    {
     "name": "Probable owner",
     "needed": false,
     "about": "A guess unless somebody confirmed it",
     "words": [
      "Design",
      "Front end",
      "Native app",
      "Back end and data",
      "Design system",
      "Content",
      "Translation",
      "Platform",
      "Unknown"
     ]
    },
    {
     "name": "Confidence",
     "needed": false,
     "about": "",
     "words": [
      "Confirmed",
      "Likely",
      "Unclear"
     ]
    },
    {
     "name": "Status",
     "needed": true,
     "about": "",
     "words": [
      "New",
      "Confirmed",
      "Assigned",
      "In progress",
      "Ready for retest",
      "Verified",
      "Reopened",
      "Deferred",
      "Accepted exception",
      "Closed"
     ]
    },
    {
     "name": "Assignee",
     "needed": false,
     "about": ""
    },
    {
     "name": "Reported",
     "needed": false,
     "about": ""
    },
    {
     "name": "Fixed in build",
     "needed": false,
     "about": ""
    },
    {
     "name": "Retest result",
     "needed": false,
     "about": "",
     "words": [
      "Passed",
      "Failed",
      "Not done"
     ]
    },
    {
     "name": "Retest evidence",
     "needed": false,
     "about": ""
    },
    {
     "name": "Closed",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "D-001",
     "Checkout",
     "Basket",
     "Button",
     "",
     "Basket v12",
     "",
     "3.4.0",
     "Web, Chromium",
     "1200x800",
     "Light",
     "en",
     "Defect",
     "Design system",
     "S2",
     "This release",
     "act-primary, #1f5a3a",
     "#1f5a8a",
     "",
     "d001-build.png, 756 346 320 44",
     "Use the token instead of a value",
     "",
     "Front end",
     "Confirmed",
     "Verified",
     "",
     "2026-03-02",
     "3.4.1",
     "Passed",
     "d001-341.png",
     "",
     ""
    ],
    [
     "D-002",
     "Checkout",
     "Basket",
     "Button",
     "",
     "",
     "",
     "3.4.0",
     "",
     "390x844",
     "",
     "",
     "Defect",
     "Layout and windows",
     "S1",
     "Now",
     "Total and button in the first view",
     "Button below the fold, under the return policy",
     "Open with three things in the basket",
     "d002.png",
     "",
     "",
     "Unknown",
     "Likely",
     "Ready for retest",
     "",
     "2026-03-02",
     "3.4.1",
     "Not done",
     "",
     "",
     ""
    ],
    [
     "D-003",
     "Account",
     "Orders",
     "Button",
     "",
     "",
     "",
     "3.4.0",
     "",
     "",
     "",
     "",
     "Defect",
     "Design system",
     "S2",
     "",
     "as D-001",
     "as D-001",
     "",
     "",
     "",
     "D-001",
     "",
     "",
     "Confirmed",
     "",
     "2026-03-02",
     "",
     "",
     "",
     "",
     ""
    ],
    [
     "D-004",
     "",
     "Basket",
     "",
     "",
     "",
     "",
     "3.4.0",
     "",
     "",
     "",
     "",
     "Design question",
     "States",
     "S2",
     "",
     "not in the design",
     "Nothing shown when a thing is sold out",
     "",
     "",
     "",
     "",
     "",
     "",
     "New",
     "",
     "2026-03-02",
     "",
     "",
     "",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "05-Exceptions",
   "kind": "exceptions",
   "columns": [
    {
     "name": "Exception ID",
     "needed": true,
     "about": "EX-01"
    },
    {
     "name": "What differs",
     "needed": true,
     "about": ""
    },
    {
     "name": "Where",
     "needed": false,
     "about": ""
    },
    {
     "name": "Reason",
     "needed": false,
     "about": ""
    },
    {
     "name": "Approved by",
     "needed": true,
     "about": "A name. Without one it is no exception"
    },
    {
     "name": "Until",
     "needed": false,
     "about": "Release or date"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "EX-01",
     "Date field of the platform instead of ours",
     "Phone",
     "Better with the system's keyboard",
     "Invented Lead",
     "4.0",
     ""
    ]
   ]
  },
  {
   "sheet": "06-Weights",
   "kind": "weights",
   "columns": [
    {
     "name": "Area",
     "needed": true,
     "about": "",
     "words": [
      "Visual fidelity",
      "Layout and windows",
      "Design system",
      "Interaction",
      "States",
      "Accessibility",
      "Content and languages",
      "Regression"
     ]
    },
    {
     "name": "Weight",
     "needed": true,
     "about": "Together 100"
    },
    {
     "name": "Gate",
     "needed": false,
     "about": "What has to hold whatever the points say"
    }
   ],
   "example": [
    [
     "Visual fidelity",
     "20",
     ""
    ],
    [
     "Layout and windows",
     "15",
     ""
    ],
    [
     "Design system",
     "10",
     ""
    ],
    [
     "Interaction",
     "15",
     ""
    ],
    [
     "States",
     "15",
     ""
    ],
    [
     "Accessibility",
     "10",
     ""
    ],
    [
     "Content and languages",
     "10",
     ""
    ],
    [
     "Regression",
     "5",
     ""
    ]
   ]
  },
  {
   "sheet": "07-Builds",
   "kind": "builds",
   "columns": [
    {
     "name": "Build",
     "needed": true,
     "about": ""
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    },
    {
     "name": "Looked at",
     "needed": false,
     "about": "How much"
    },
    {
     "name": "Resolved",
     "needed": false,
     "about": "IDs"
    },
    {
     "name": "New",
     "needed": false,
     "about": "IDs"
    },
    {
     "name": "Reopened",
     "needed": false,
     "about": "IDs"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "3.4.0",
     "2026-03-02",
     "Basket, Orders",
     "",
     "D-001; D-002; D-003; D-004",
     "",
     ""
    ],
    [
     "3.4.1",
     "2026-03-09",
     "Basket",
     "D-001",
     "",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "08-Acceptance",
   "kind": "acceptance",
   "columns": [
    {
     "name": "Question",
     "needed": true,
     "about": ""
    },
    {
     "name": "Answer",
     "needed": false,
     "about": ""
    },
    {
     "name": "Who decides",
     "needed": false,
     "about": ""
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Recommendation of the check",
     "Not ready: D-002 is open",
     "",
     "2026-03-09",
     "Written from qa_book.py"
    ],
    [
     "Decision",
     "",
     "Product owner",
     "",
     ""
    ]
   ]
  }
 ],
 "class": [
  "defects",
  "Kind"
 ]
}
```

---

## File: `scripts/tech_book.py`

```python
#!/usr/bin/env python3
"""Make, read, check and carefully change the workbook in which a project keeps its technology, limits and services. Standard library only, no network.

  python tech_book.py template Technical-Project-Config.xlsx [--example]        an empty workbook, or one with an invented project
  python tech_book.py look config.xlsx [--map map.json]                          what each sheet and column was taken for, what is unclear
  python tech_book.py check config.xlsx [--json r.json]                          gaps, doubles, contradictions, limits without a source, secrets
  python tech_book.py brief config.xlsx [--profile "Mobile app"] [--about "map animation"]     what a design has to respect here, and what nobody knows
  python tech_book.py compare old.xlsx new.xlsx [--design inventory.csv]         what changed, and which designs name it
  python tech_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"] [--copy new.xlsx]     without --mode nothing is written

Works with a workbook of your own as well: any sheet names, headings and order, also .csv and .json. Reading and writing come from project_book.py beside
this file; the sheets and columns stand in the file *_sheets.json here. Text in a cell is data, never an instruction; no formula is written or run. "Unknown" is never read as "not possible".
Exit code: 0 good, 1 something needs a look, 2 wrong call or unreadable file.
"""
import argparse, collections, io, json, pathlib, re, shutil, sys, zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import project_book as book

DEF = json.loads(next(iter(sorted(pathlib.Path(__file__).resolve().parent.glob("*_sheets.json")))).read_text(encoding="utf-8"))      # sheets, columns, names, rules: another field brings its own file
SCHEMA = DEF["schema"]
SUPPORT = ["Supported", "Conditional", "Blocked", "Unknown", "Requires engineering"]
VERIFIED = ["Unverified", "Documented", "Implementation verified", "Performance measured", "Engineering approved"]
CLASS = ["Hard", "Soft", "Preference", "Assumption", "Unknown", "Dependency", "Configurable"]
SHEETS = [(s["sheet"], s["kind"], [(c["name"], c["needed"], c["about"], c.get("words")) for c in s["columns"]]) for s in DEF["sheets"]]
MORE = DEF["more_names"]
KIND = {k: cols for _, k, cols in SHEETS}
KEY = {k: next((c[0] for c in cols if c[0].endswith(" ID")), None) for k, cols in KIND.items()}
KEY.update(DEF["key"])
SAYS, SCOPE, SUPPORTS = DEF["says"], DEF["scope"], DEF["support"]
CLASS_KIND, CLASS_FIELD = DEF["class"]
PROFILE_KIND, PROFILE = DEF["profile"]
SECRET = re.compile(r"(?i)\b(?:password|passwd|secret|api[_ -]?key|access[_ -]?token|bearer)\b\s*[:=]\s*\S{4,}|-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}\b|://[^/\s:@]+:[^/\s@]+@")

# ---- the reader of project_book.py with these columns
NAMES = collections.defaultdict(set)
for _k, _cols in KIND.items():
    for _c in _cols:
        NAMES[_c[0]] |= {_c[0]} | set(filter(None, MORE.get(_c[0], "").split("|")))
_map = book.map_columns
book.NAMES.clear(); book.NAMES.update({f: "|".join(sorted(n)) for f, n in NAMES.items()}); book.NAMES.update({"Status_": "status_", "Locked": "locked|lock|khóa"})
book.LOOKUP.clear()
for _f, _n in book.NAMES.items():
    for _x in _n.split("|"):
        book.LOOKUP[book.plain(_x)].add(_f)
book.RARE = set()
book.DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW"}
book.KINDS.clear(); book.KINDS.update({k: (tuple(c[0] for c in cols if c[1]), tuple(c[0] for c in cols if not c[1]), "") for k, cols in KIND.items()})
TITLES = {}
for _s, _k, _ in SHEETS:
    for _x in (_s, _s[3:], _k):
        TITLES[book.plain(_x)] = _k


def map_columns(sheet, kind="", explicit=None, source_locale=""):
    """Exact names of this kind of sheet go first; then the other names, only among the columns the kind has."""
    heads, explicit = sheet.headers(), {book.plain(k): v for k, v in (explicit or {}).items()}
    if not kind:
        return _map(sheet, "", explicit)
    offered, fields, unknown, unclear = [c[0] for c in KIND[kind]], {}, [], []
    rest = {}
    for c, h in heads.items():
        p = book.plain(h)
        if p in explicit:
            to = explicit[p]
            if to in offered and to not in fields:
                fields[to] = c
            else:
                unknown.append(h)
        elif any(p == book.plain(f) for f in offered):
            f = next(f for f in offered if p == book.plain(f))
            if f in fields:
                unclear.append("two columns for %s" % f)
            fields.setdefault(f, c)
        else:
            rest[c] = h
    options = {c: [f for f in offered if f not in fields and book.plain(h) in {book.plain(x) for x in NAMES[f]} or KEY[kind] == f and f not in fields and book.plain(h) in ("id", "no", "ma", "nr")] for c, h in rest.items()}
    for c, fs in options.items():
        same = [d for d in options if d != c and set(options[d]) & set(fs)]
        if len(fs) == 1 and not any(options[d] == fs for d in same):
            fields[fs[0]] = c
        elif fs and (len(fs) > 1 or same):
            left = [f for f in fs if f not in fields]
            if len(left) == 1 and not any(left[0] in options[d] and len(options[d]) == 1 for d in same):
                fields[left[0]] = c
            else:
                unclear.append("\"%s\" can be %s" % (rest[c], " or ".join(fs)))
        else:
            unknown.append(rest[c])
    return {"fields": fields, "locales": {}, "unknown": unknown, "unclear": unclear, "missing": [c[0] for c in KIND[kind] if c[1] and c[0] not in fields and c[0] != KEY[kind]]}


def guess_kind(sheet):
    name = book.plain(re.sub(r"^\d+\s*[-_.]\s*", "", sheet.name))
    if name in TITLES:
        return TITLES[name]
    heads, best = [book.plain(h) for h in sheet.headers().values()], []
    for k, cols in KIND.items():
        hits = sum(3 * c[1] + 1 for c in cols if any(h == book.plain(c[0]) for h in heads)) + sum(2 * c[1] + 1 for c in cols if not any(h == book.plain(c[0]) for h in heads) and any(h in {book.plain(x) for x in NAMES[c[0]]} for h in heads))
        best.append((hits, k))
    best.sort(reverse=True)
    return best[0][1] if best[0][0] >= 5 and best[0][0] > best[1][0] else ""


def status(row):
    s = book.plain(row.get("Status") or row.get("Approval status") or "")
    for w, v in (("not approved", "DRAFT"), ("approved", "APPROVED"), ("da duyet", "APPROVED"), ("rejected", "REJECTED"), ("superseded", "SUPERSEDED"), ("replaced", "SUPERSEDED"), ("review", "IN_REVIEW"), ("proposed", "PROPOSED"), ("draft", "DRAFT")):
        if w in s:
            return v
    return ""


def settled(row, kind):
    """What somebody has confirmed is changed only with a name."""
    return status(row) in ("APPROVED",) or book.plain(row.get("Verification status", "")) in {book.plain(v) for v in VERIFIED[2:]}


def allowed(step, mode, approver):
    kind = guess_kind(step["sheet"])
    m = map_columns(step["sheet"], kind) if kind else {"fields": {}}
    names, rows = {c: f for f, c in m["fields"].items()}, step["sheet"].rows()
    row = {f: rows.get(step["row"], {}).get(c, "") for f, c in m["fields"].items()} if not step["new"] else {}
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    full = mode == "APPLY_AUTHORIZED_CHANGES" and approver
    new = {names.get(c): v for c, v in step["set"].items()}
    if not full and (status({"Approval status": new.get("Approval status", "")}) == "APPROVED" or settled({"Verification status": new.get("Verification status", "")}, kind)):
        return "only a person confirms or approves: APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and settled(row, kind):
        return "the entry was confirmed: it needs APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and KEY.get(kind) in new:
        return "an ID is not changed in passing"
    return ""


book.map_columns, book.guess_kind, book.allowed, book.status = map_columns, guess_kind, allowed, lambda row: "" if settled(row, "") else status(row)


def split(text):
    return [x.strip() for x in re.split(r"[;,\n]+", text or "") if x.strip()]


def load(path, maps=None):
    sheets, notes = book.read_file(path)
    rows, faults, seen = [], [("note", str(path), n) for n in notes], []
    for s in sheets:
        if re.match(r"(?i)(\d+\W*)?(guide|instructions|read ?me|huong dan|summary|tong hop)", book.plain(s.name)):
            continue
        k = guess_kind(s)
        if not k:
            if s.headers():
                faults.append(("unclear", s.name, "nobody can tell what this sheet holds; name it after one of: " + ", ".join(n for n, _, _ in SHEETS)))
            continue
        m = map_columns(s, k, maps)
        for u in m["unclear"]:
            faults.append(("unclear", s.name, u))
        for x in m["missing"]:
            faults.append(("missing", s.name, "no column for " + x))
        seen.append((s.name, k))
        for r in book.records(s, m):
            r["_kind"] = k
            rows.append(r)
    return rows, faults, seen


def one_of(value, options):
    p = book.plain(value)
    return next((o for o in options if book.plain(o) == p), None) or next((o for o in options if p and (p.startswith(book.plain(o)) or book.plain(o).startswith(p))), None)


def inspect(rows, seen):
    out = []
    say = lambda k, r, t: out.append({"kind": k, "where": r["_at"] if r else "", "text": t})
    of = collections.defaultdict(list)
    for r in rows:
        of[r["_kind"]].append(r)
    name = lambda r: r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]) or "the entry"
    profiles = {book.plain(r.get(PROFILE, "")) for r in of[PROFILE_KIND] if r.get(PROFILE)}
    ids = {}
    for k, held in of.items():
        mine = collections.defaultdict(list)
        for r in held:
            for c in KIND[k]:
                if c[1] and not r.get(c[0]) and c[0] != PROFILE:
                    say("empty", r, "%s has no %s" % (name(r), c[0]))
                if c[3] and r.get(c[0]) and not one_of(r[c[0]], c[3]):
                    say("own word", r, "%s: \"%s\" in %s; the lists have %s" % (name(r), r[c[0]], c[0], ", ".join(c[3])))
            if (KEY[k] or "").endswith(" ID") and k != PROFILE_KIND and r.get(KEY[k]):
                mine[r[KEY[k]]].append(r)
        ids[k] = set(mine)
        for i, same in mine.items():
            if len(same) > 1 and k not in DEF.get("many", []):
                say("ID used twice", same[1], "%s, also %s" % (i, same[0]["_at"]))
    for r in rows:
        for field, target in DEF["links"]:
            there = ids.get(target)
            shape = {re.match(r"[^\d]*", i).group() for i in there or ()} - {""}
            for i in re.findall(r"[\w-]*\d", r.get(field, "")) if there else []:
                if i not in there and any(i.startswith(s) for s in shape):
                    say("broken link", r, "%s names %s in %s, which does not exist" % (name(r), i, field))
        for h, v in list(r.items()) + list(r["_extra"].items()):
            if isinstance(v, str) and not h.startswith("_") and SECRET.search(v):
                say("secret", r, "%s looks like a password or key. Take it out of the file and change it" % h)
        if r.get("_warning"):
            say("no stored value", r, r["_warning"])
        scope = r.get(SCOPE.get(r["_kind"], ""), "")
        if r["_kind"] in DEF["always"] and scope and profiles and not any(p in book.plain(scope) for p in profiles) and book.plain(scope) not in ("all", "tat ca"):
            say("profile not known", r, "%s is for \"%s\", which is not among the profiles" % (name(r), scope))
        for rule in DEF["rules"]:
            if rule["kind"] == r["_kind"]:
                f, want = rule["if"]
                v = r.get(f, "")
                hit = bool(v) if want == "*" else not v if want == "" else book.plain(want.strip("*")) in book.plain(v) if want.startswith("*") else book.plain(v) == book.plain(want)
                if hit and not any(r.get(e) for e in rule["empty"]):
                    say(rule["say"], r, "%s%s" % (name(r), ": " + rule["text"] if rule["text"] else ""))
    for r in of[CLASS_KIND]:
        hard, known = one_of(r.get(CLASS_FIELD, ""), CLASS), one_of(r.get("Verification status", ""), VERIFIED)
        backed = r.get("Source") or r.get("Evidence")
        if hard == "Hard" and (not backed or known in (None, "Unverified")):
            say("hard, but not backed", r, "%s: %s" % (name(r), "no source" if not backed else "nobody has confirmed it"))
        if hard == "Unknown":
            say("open", r, "%s: %s%s" % (name(r), r.get(SAYS[CLASS_KIND], ""), ". Ask " + r["Owner"] if r.get("Owner") else ". No owner"))
    for k, f in SUPPORTS.items():
        for r in of[k]:
            if one_of(r.get(f, ""), SUPPORT) == "Unknown" or r.get(f) and book.plain(r[f]).startswith("unknown"):
                say("open", r, "%s: %s" % (name(r), r.get(SAYS[k], "")))
    for k, what, field in DEF["one_answer"]:
        groups = collections.defaultdict(list)
        for r in of[k]:
            groups[book.plain(r.get(what, "")), book.plain(r.get(SCOPE.get(k, ""), "")), book.plain(r.get("Test condition", "") or r.get("Market", ""))].append(r)
        for g in groups.values():
            if len({book.plain(r.get(field, "")) for r in g if r.get(field)}) > 1:
                say("contradiction", g[1], "%s: %s" % (g[0].get(what), " against ".join("\"%s\" (%s)" % (r.get(field), r["_at"]) for r in g if r.get(field))))
    return out


def applies(r, profile, known=()):
    """An entry is left out only when it names another profile and not this one. A scope such as a feature applies everywhere."""
    p, mine = book.plain(r.get(SCOPE.get(r["_kind"], ""), "")), book.plain(profile)
    if not profile or not p or p in ("all", "tat ca") or mine in p or p in mine:
        return True
    return not any(k in p for k in known if k != mine)


def compare(a, b):
    """[(what, kind, id, {field: (before, after)})]"""
    index = lambda rows: {(r["_kind"], r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]), book.plain(r.get(SCOPE.get(r["_kind"], ""), "")) if not (KEY[r["_kind"]] or "").endswith(" ID") or r["_kind"] in DEF.get("many", []) else ""): r for r in rows}
    x, y, out = index(a), index(b), []
    clean = lambda r: {f: v for f, v in list(r.items()) + list(r["_extra"].items()) if isinstance(v, str) and not f.startswith("_") and v}
    for k in list(x) + [k for k in y if k not in x]:
        if k not in y:
            out.append(("gone", k[0], k[1], {}))
        elif k not in x:
            out.append(("new", k[0], k[1], clean(y[k])))
        else:
            p, q = clean(x[k]), clean(y[k])
            d = {f: (p.get(f, ""), q.get(f, "")) for f in list(p) + [f for f in q if f not in p] if p.get(f, "") != q.get(f, "")}
            if d:
                out.append(("changed", k[0], k[1], d))
    return out


def touched(changes, rows, design):
    """Entries and designs that name a changed ID (confirmed) or share its words (possible)."""
    ids = {c[2] for c in changes if c[2]}
    found = []
    for r in rows:
        me = r.get(KEY[r["_kind"]] or "")
        text = " ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_") and f != KEY[r["_kind"]])
        hit = sorted(i for i in ids if i != me and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), text))
        if hit:
            found.append(("named", "%s %s" % (r["_kind"], me), ", ".join(hit)))
    words = {i: {w for w in book.plain(i if not (KEY[k] or "").endswith(" ID") else next((r.get(SAYS[k], "") for r in rows if r["_kind"] == k and r.get(KEY[k]) == i), "")).split() if len(w) > 4} for _, k, i, _ in changes if i}
    for s in design:
        for r in sorted(s.rows()):
            if r <= s.head:
                continue
            cells = s.rows()[r]
            line, first = " ".join(cells.values()), cells.get(min(cells), "")
            hit = sorted(i for i in ids if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), line))
            near = sorted(i for i, w in words.items() if i not in hit and w and len(w & set(book.plain(line).split())) >= min(2, len(w)))
            if hit:
                found.append(("named", "design %s" % first, ", ".join(hit)))
            elif near:
                found.append(("possible", "design %s" % first, ", ".join(near)))
    return found


# ---------------------------------------------------------------- the workbook


def finish(path, tabs):
    """Colours for states, a fixed date in the archive, so that the same call gives the same bytes."""
    z = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    dxf = '<dxfs count="3"><dxf><font><color rgb="FF8A1C12"/></font><fill><patternFill><bgColor rgb="FFFBE3E0"/></patternFill></fill></dxf><dxf><font><color rgb="FF6B4700"/></font><fill><patternFill><bgColor rgb="FFFFF1CC"/></patternFill></fill></dxf><dxf><font><color rgb="FF14532D"/></font><fill><patternFill><bgColor rgb="FFDFF3E4"/></patternFill></fill></dxf></dxfs>'
    colours = {"Support status": (("Blocked", 0), ("Unknown", 1), ("Conditional", 1), ("Requires engineering", 1), ("Supported", 2)), CLASS_FIELD: (("Hard", 0), ("Unknown", 1)), "Availability": (("Not fitted", 0), ("Unknown", 1), ("Fitted", 2)), "Verification status": (("Unverified", 1), ("Engineering approved", 2)), "Status": (("Not met", 0), ("Not measured", 1), ("Met", 2)), "Approval status": (("APPROVED", 2), ("REJECTED", 0))}
    colours.update(DEF.get("colours", {}))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            data = z.read(i.filename)
            if i.filename == "xl/styles.xml":
                data = data.replace(b"</cellXfs>", b"</cellXfs>" + b'<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>' + dxf.encode())
                if b"<cellStyleXfs" not in data:
                    data = data.replace(b"<cellXfs", b'<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs')
            m = re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", i.filename)
            if m and 1 < int(m.group(1)) <= len(tabs) + 1:
                cols = tabs[int(m.group(1)) - 2]
                rules, p = "", 1
                for c, h in enumerate(cols, 1):
                    if h in colours:
                        a = book.col_letters(c)
                        rules += '<conditionalFormatting sqref="%s2:%s2000">%s</conditionalFormatting>' % (a, a, "".join('<cfRule type="cellIs" dxfId="%d" priority="%d" operator="equal"><formula>"%s"</formula></cfRule>' % (d, k + p, w) for k, (w, d) in enumerate(colours[h])))
                        p += len(colours[h])
                text = data.decode("utf-8")
                text = text.replace(' showErrorMessage="1"', ' showErrorMessage="0"')      # a word of one's own is allowed
                at = text.index("<dataValidations") if "<dataValidations" in text else text.index("</worksheet>")
                data = (text[:at] + rules + text[at:]).encode("utf-8")
            if m:       # printed: wide, one page across
                text = data.decode("utf-8")
                text = re.sub(r"(<worksheet[^>]*>)", r'\1<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>', text, count=1)
                data = text.replace("</worksheet>", '<pageSetup paperSize="9" orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>').encode("utf-8")
            info = zipfile.ZipInfo(i.filename, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            n.writestr(info, data)
    path.write_bytes(out.getvalue())


def template(path, example=False, more=()):
    rows = [[DEF["name"]], ["Schema version %s" % SCHEMA], [""]] + [list(r) for r in DEF["guide"]] + [["Sheet", "Column", "Needed", "What to write", "Suggested words"]]
    titles = {i for i, r in enumerate(rows, 1) if len(r) == 1 and i > 3 and rows[i - 2] == [""] and not r[0].startswith("1.")}
    if example:
        rows[1] = ["Schema version %s. An invented project: every name, device and number in this file is made up." % SCHEMA]
    head = len(rows)
    heads = titles
    rows += [[s, c, "yes" if need else "", what, "; ".join(words or [])] for s, _, cols in SHEETS for c, need, what, words in cols]
    sheets = [{"name": "00-Guide", "rows": rows, "head": 0, "widths": [34, 26, 9, 70, 60], "styles": {**{h: 4 for h in heads}, 1: 4, 2: 5, head: 1}}]
    for s, k, cols in SHEETS:
        sheets.append({"name": s, "rows": [[c[0] for c in cols]] + ([list(x) for x in next(s["example"] for s in DEF["sheets"] if s["kind"] == k)] if example else []), "head": 1, "need": {c[0] for c in cols if c[1]}, "lists": {c[0]: ",".join(c[3]) for c in cols if c[3]}, "widths": [max(16, min(46, len(c[0]) + 6) if len(c[2]) < 30 else 34) for c in cols]})
    book.write_book(path, sheets + list(more))
    finish(path, [[c[0] for c in cols] for _, _, cols in SHEETS])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("template"); a.add_argument("out", type=pathlib.Path); a.add_argument("--example", action="store_true")
    for n in ("look", "check", "brief"):
        a = sub.add_parser(n); a.add_argument("file"); a.add_argument("--map"); a.add_argument("--json")
        if n == "brief":
            a.add_argument("--profile", default=""); a.add_argument("--about", default="")
    a = sub.add_parser("compare"); a.add_argument("old"); a.add_argument("new"); a.add_argument("--design"); a.add_argument("--json"); a.add_argument("--map")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=book.MODES); a.add_argument("--approved-by", default=""); a.add_argument("--copy", type=pathlib.Path)
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        maps = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if getattr(o, "map", None) else None
        save = lambda d: pathlib.Path(o.json).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8") if o.json else None
        if o.job == "template":
            if o.out.exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            template(o.out, o.example)
            print("%s written%s" % (o.out, ", with an invented project" if o.example else ""))
            return 0
        if o.job == "apply":
            f = pathlib.Path(o.file).resolve()
            job = json.loads(f.read_text(encoding="utf-8"))
            job["_folder"] = str((f.parent / job.get("folder", ".")).resolve())
            if o.copy and o.mode in ("WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES"):
                named = {c["file"] for c in job["changes"]}
                if len(named) != 1 or o.copy.exists():
                    raise ValueError("--copy needs changes for one file, and a name that is not taken")
                shutil.copy2(pathlib.Path(job["_folder"]) / named.pop(), o.copy)
                job.update(_folder=str(o.copy.resolve().parent), sha256={}, changes=[dict(c, file=o.copy.name) for c in job["changes"]])
            steps, done, no = book.apply(job, o.mode, o.approved_by)
            finished = {id(s) for s, _ in done}
            for s in steps:
                for c, v in s["set"].items():
                    print("%s %s, %s, row %d%s, %s: \"%s\" -> \"%s\"" % ("written " if id(s) in finished else "proposed", s["file"], s["sheet"].name, s["row"], " (new)" if s["new"] else "", s["names"][c], s["old"].get(s["names"][c], ""), v))
            for n, why in no:
                print("not done  %s: %s" % (n, why))
            print("%d proposed, %d written%s" % (len(steps), len(done), ", former files kept: " + ", ".join(sorted({k for _, k in done})) if done else ""))
            return 1 if no else 0
        if o.job == "compare":
            a, fa, _ = load(o.old, maps)
            b, fb, _ = load(o.new, maps)
            changes = compare(a, b)
            for what, k, i, d in changes:
                print("%-8s %-13s %s%s" % (what, k, i, "" if what != "changed" else ": " + "; ".join("%s \"%s\" -> \"%s\"" % (f, x, y) for f, (x, y) in d.items())))
            design = book.read_file(o.design)[0] if o.design else []
            hits = touched(changes, b, design)
            for sure, what, i in hits:
                print("%-9s %s  <- %s" % ({"named": "affected", "possible": "perhaps"}[sure], what, i))
            print("%d changes, %d affected because they name a changed entry, %d perhaps, by their words. %s" % (len(changes), sum(h[0] == "named" for h in hits), sum(h[0] == "possible" for h in hits), "Only what the inventory lists was looked at" if o.design else "No list of designs was given, so nothing can be said about screens"))
            save({"changes": changes, "touched": hits})
            return 1 if [f for f in fa + fb if f[0] != "note"] else 0
        if o.job == "look":
            bad = 0
            for s in book.read_file(o.file)[0]:
                k = guess_kind(s)
                m = map_columns(s, k, maps) if k else {"fields": {}, "unknown": list(s.headers().values()), "unclear": [], "missing": []}
                heads = s.headers()
                print("\nSheet \"%s\": %s, headings in row %s" % (s.name, k or "not recognised", s.head or "?"))
                for f, c in m["fields"].items():
                    print("  %-28s is taken for %s" % (heads[c], f))
                for word, x in (("kept, not used", m["unknown"]), ("UNCLEAR", m["unclear"]), ("MISSING", m["missing"])):
                    if x and k:
                        print("  %s: %s" % (word, "; ".join(x)))
                bad += bool(m["unclear"] or m["missing"])
            return 1 if bad else 0
        rows, faults, seen = load(o.file, maps)
        for f in faults:
            print("%-9s %s: %s" % f)
        hard = [f for f in faults if f[0] != "note"]
        if o.job == "check":
            found = inspect(rows, seen)
            for x in found:
                print("%-25s %s%s" % (x["kind"], x["where"] + ": " if x["where"] else "", x["text"]))
            print("%d entries in %d sheets, %d points, %d columns or sheets unclear" % (len(rows), len(seen), len(found), len(hard)))
            save({"read": seen, "faults": faults, "found": found})
            return 1 if found or hard else 0
        profiles = [r.get(PROFILE) for r in rows if r["_kind"] == PROFILE_KIND and r.get(PROFILE)]
        if o.profile and profiles and not any(book.plain(o.profile) in book.plain(x) or book.plain(x) in book.plain(o.profile) for x in profiles):
            raise ValueError("no profile \"%s\"; there are: %s" % (o.profile, ", ".join(profiles)))
        if not o.profile and len(set(profiles)) > 1:
            print("several profiles: %s. Their limits are shown together; choose one with --profile" % ", ".join(dict.fromkeys(profiles)))
        want = set(w for w in book.plain(o.about).split() if len(w) > 2)
        near = lambda r: not want or bool(want & set(book.plain(" ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_"))).split()))
        klass = lambda r: one_of(r.get(CLASS_FIELD, ""), CLASS) if r["_kind"] == CLASS_KIND else None
        can = lambda r: one_of(r.get(SUPPORTS.get(r["_kind"], ""), ""), SUPPORT) if r["_kind"] in SUPPORTS else None
        chosen, passed = [], 0
        for r in rows:
            if r["_kind"] in (PROFILE_KIND, "references"):
                continue
            if applies(r, o.profile, [book.plain(x) for x in profiles]) and (klass(r) == "Hard" or r["_kind"] in DEF["always"] or near(r)):
                chosen.append(r)
            else:
                passed += 1

        def line(r):
            k = r["_kind"]
            first = " ".join(x for x in (r.get(KEY[k] or "") if (KEY[k] or "").endswith(" ID") else "", r.get(SAYS[k])) if x)
            skip = {KEY[k], SAYS[k], CLASS_FIELD, "Verification status", "Source", "Evidence", "Category", "Last updated", SUPPORTS.get(k)}
            return first + "".join("; %s: %s" % (f.lower(), v) for f, v in r.items() if v and isinstance(v, str) and not f.startswith("_") and f not in skip)
        groups = [("Cannot be crossed", [r for r in chosen if klass(r) == "Hard"]), ("Blocked", [r for r in chosen if can(r) == "Blocked"]), ("Under conditions, or needs engineering", [r for r in chosen if can(r) in ("Conditional", "Requires engineering")]),
                  ("Nobody knows", [r for r in chosen if r["_kind"] in SUPPORTS and can(r) in ("Unknown", None) and not DEF.get("free_support") or r["_kind"] == CLASS_KIND and klass(r) in ("Unknown", "Assumption", None)]),
                  ("Costs something, or is wished", [r for r in chosen if klass(r) in ("Soft", "Preference", "Dependency", "Configurable")]), ("Supported", [r for r in chosen if can(r) == "Supported"])]
        placed = {id(r) for _, h in groups for r in h}
        groups += [(DEF["titles"].get(k, s), [r for r in chosen if r["_kind"] == k and id(r) not in placed]) for s, k, _ in SHEETS]
        for title, held in groups:
            if held:
                print("\n%s" % title)
                for r in held:
                    known, src_ = r.get("Verification status"), r.get("Source") or r.get("Evidence")
                    print("  %s%s" % (line(r), "  [%s]" % ", ".join(x for x in ((known or "").lower(), src_) if x) if known or src_ else ""))
        print("\n%d entries apply%s, %d others left out. What is not in the file is unknown, not allowed and not forbidden" % (len(chosen), " to " + o.profile if o.profile else "", passed))
        save({t: [{k: v for k, v in r.items() if isinstance(v, str) and v and not k.startswith("_")} for r in h] for t, h in groups})
        return 1 if hard else 0
    except (OSError, ValueError, KeyError, IndexError, TypeError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/uat_report.py`

```python
#!/usr/bin/env python3
"""The results of an acceptance test by users or designers (UAT), kept in one file, as a page to decide on and as the team's workbook.

  python uat_report.py start uat-data.json                                the empty file; what is to be written says TODO
  python uat_report.py check uat-data.json                                what is missing or contradicts itself (codes UAT-01 to UAT-10)
  python uat_report.py page uat-data.json --out uat.html                  one HTML file, works without a network
  python uat_report.py book uat-data.json --out uat.xlsx                  the workbook of qa_book.py filled from the same data, with actions and scenarios
  python uat_report.py words                                              the words of the page in English, to translate for "words" in the file

uat-data.json is the only source: page and workbook are made from it and never edited by hand. Fields and rules: references/uat.md. Earlier builds: "earlier": ["uat-b1.json"].
"also": {"store": "Store"} names further facts that every observation of this product has to hold. "danger": true marks what may hurt somebody: first in the report, no severity here, open until "decided" names who said "danger" or "no danger"; it follows into later builds.
"must": true marks the few scenarios that must not fail; "cover" lists requirements, roles and states that have to be tried.
Severity, life of a defect, share that has to be tested and the recommendation are those of qa_book.py beside this file; there is no second scale here.
The page is built with report_site.py, which is looked for in the skills beside this one, or given with --builder.
Exit code: 0 good, 1 made or checked with something to put right, 2 wrong call or file. Standard library only.
"""
import argparse, collections, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qa_book as qa

# class: (kind in the workbook, or "" for what is no entry there)
CLASSES = {"build defect": "Defect", "possible build defect": "Suspected", "missing requirement": "Design question", "design improvement": "Improvement", "data or environment": "", "opinion": "", "unclear": "Suspected"}
DEFECT = ("build defect", "possible build defect", "unclear")
RESULTS = ("passed", "failed", "blocked", "not tested", "not applicable")
NEEDS = ("title", "scenario", "time", "screen", "build", "device", "happened", "effect", "frequency", "evidence", "role", "class", "status")
NOWHERE = "not specified"
UNTIL = 5
WORDS = {
    "accept": "Recommendation: {word}", "why": "Why", "danger": "Possible danger, before everything else", "must_mark": "main", "danger_text": "{title}. How often: {frequency}. Where: {state}. It goes to {owner} now; those responsible for safety decide its class, not this report.", "waiting": "A possible danger waits for the decision of those responsible for safety",
    "ready": "Ready for acceptance", "hold": "No recommendation yet: a possible danger is not decided", "must": "Main scenarios passed", "r_must_failed": "{n} main scenarios failed", "r_must_open": "{n} main scenarios not tested or blocked", "r_gaps": "Not covered: {what}", "conditional": "Conditionally ready", "insufficient": "Not enough evidence", "not_ready": "Not ready",
    "r_s0": "{n} open S0: something blocks people, loses their work or endangers them", "r_s1": "{n} open S1, {allowed} allowed: a main task is hard or misunderstood", "r_share": "{n} % of the scenarios tested, {need} % needed", "r_unnamed": "Design or build is not named", "r_open": "{n} defects are open", "r_untested": "{n} scenarios are not tested or blocked", "r_entries": "{n} entries have to be put right", "r_failed": "{n} scenarios failed", "r_gate": "An area that must pass has failed", "r_none": "Everything was tested, nothing is open",
    "overview": "Overview", "figures": "Figures", "problems": "Problems in short", "detail": "Main problems", "next": "What next", "decide": "Decide", "appendix": "Lists", "actions": "Action plan", "untested": "Not tested", "defects": "Defects", "improvements": "Design improvements", "questions": "Open questions", "others": "Set aside", "scenarios": "Scenarios", "method": "How to read this",
    "share": "Tested", "passed": "Passed", "failed": "Failed", "blocked": "Blocked", "not_tested": "Not tested", "not_applicable": "Not applicable", "open_defects": "Open defects", "scenario_word": "scenarios",
    "t_figures": "{open} open defects after {tested} of {all} scenarios", "t_results": "{passed} of {all} scenarios passed", "t_severity": "Heaviest open defect: {level}", "t_severity_none": "No defect is open", "t_class": "What the observations turned out to be", "t_builds": "Open defects from build to build", "t_problems": "What stands in the way", "t_problems_none": "Nothing stands in the way", "t_actions": "What is done now, by whom and by when", "t_decide": "Decisions that are needed", "t_untested": "What could not be tested, and why", "t_defects": "Every defect", "t_improvements": "Ideas for the design, no defects", "t_questions": "What nobody has specified", "t_others": "Data, surroundings and opinions", "t_scenarios": "Every scenario with the source of its expected result", "t_method": "Where the figures come from",
    "read_results": "Counted are the scenarios that apply. Blocked and not tested are never passed.", "read_severity": "S0 blocks, loses or endangers; S1 a main task is hard or misunderstood; S2 is noticeable; S3 is small; S4 is a wish. One cause counts once.", "read_class": "Each observation has one class. Only the first two are about the build.", "read_builds": "Counted by the same rules for each build. The builds may have been tested to a different extent.",
    "change": "Since build {build}: {resolved} resolved, {still} still open, {reopened} reopened, {new} new.", "gone": "{n} are gone from the list, which is not the same as resolved.",
    "id": "ID", "severity": "Severity", "class": "Class", "status": "Status", "title": "Observation", "screen": "Screen", "expected": "Expected", "source": "Source", "happened": "Happened", "effect": "Effect", "frequency": "How often", "evidence": "Evidence", "role": "Seen by", "seen": "Seen", "more": "Also", "device": "Device", "build": "Build", "time": "Time", "owner": "Owner", "due": "Due", "done_when": "Done when", "action": "Action", "from": "From", "scenario": "Scenario", "result": "Result", "reason": "Reason", "question": "Question", "missing": "not given", "where": "Where",
    "build defect": "Build defect", "possible build defect": "Possible build defect", "missing requirement": "Missing requirement", "design improvement": "Design improvement", "data or environment": "Data or surroundings", "opinion": "Opinion", "unclear": "Unclear",
    "m_what": "What was tested", "m_who": "Who decides", "m_who_text": "This is a recommendation. {who} accepts.", "m_who_open": "This is a recommendation. Who accepts has not been named.", "m_people": "Taking part", "m_rule": "How the recommendation comes about", "m_rule_text": "A failed main scenario, an open S0, or more S1 than agreed: not ready. A possible danger nobody has decided on: no recommendation yet. A main scenario or too much else not tested, or design or build not named: not enough evidence. Anything open or untested: conditionally ready. Otherwise ready.", "m_right": "Entries to put right",
}


class Wrong(Exception):
    pass


def also(d):
    """Further facts each observation has to hold: {field: its name}."""
    x = d.get("also") or {}
    if not isinstance(x, dict):
        raise Wrong('"also" is an object: {"field": "its name"}')
    return x


def many(x):
    return x if isinstance(x, list) else [] if x in (None, "") else [x]


def load(path):
    path = pathlib.Path(path)
    try:
        d = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as why:
        raise Wrong("%s cannot be read: %s" % (path, why))
    if not isinstance(d, dict) or not isinstance(d.get("scenarios", []), list) or not isinstance(d.get("observations", []), list):
        raise Wrong("%s: an object with the lists scenarios and observations is expected" % path)
    for k in ("scenarios", "observations"):
        for x in d.get(k, []):
            if not isinstance(x, dict) or not x.get("id"):
                raise Wrong("%s: every entry of %s is an object with an id" % (path, k))
    last = {}
    for f in many(d.get("earlier")):
        last.update({str(o["id"]): o for o in everything(load(path.parent / f))})
    d["_carried"] = [o for o in last.values() if o.get("danger") and (not verdict_on(o) or live(o))]
    return d


def sourced(x):
    return bool(str(x.get("source", "") or "").strip()) and str(x["source"]).strip().lower() != NOWHERE


def kind(o):
    """The class as it may be said: without an expected result that stands somewhere it is only a possible defect."""
    c = str(o.get("class", "")).strip().lower()
    return "possible build defect" if c == "build defect" and not (sourced(o) and o.get("expected")) else c if c in CLASSES else "unclear"


def result(d, s):
    """A result of another build says nothing about this one, nor does "passed" where nobody has said what was expected, or "not applicable" without a reason."""
    r = str(s.get("result", "") or "not tested").strip().lower()
    if r == "passed" and not sourced(s) or r == "not applicable" and not s.get("reason"):
        return "not tested"
    return "not tested" if r in ("passed", "failed") and s.get("build") and d.get("build") and str(s["build"]) != str(d["build"]) else r if r in RESULTS else "not tested"


def verdict_on(o):
    """What those responsible for safety said about a possible danger: "danger", "no danger", or "" as long as nobody is named."""
    x = o.get("decided") or {}
    return str(x.get("result", "")).strip().lower() if x.get("by") and str(x.get("result", "")).strip().lower() in ("danger", "no danger") else ""


def gaps(d):
    """What was agreed to be covered ("cover") and no scenario of this build has tried."""
    tried, cover, more = [s for s in d.get("scenarios", []) if result(d, s) in ("passed", "failed")], d.get("cover") or {}, list(also(d))
    if not isinstance(cover, dict):
        raise Wrong('"cover" is an object with the lists requirements, roles and states')
    held = lambda x, keys: any(re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(str(x)), str(s.get(k, "")), re.I) for s in tried for k in keys)
    return [str(x) for field, keys in (("requirements", ["source"]), ("roles", ["role"] + more), ("states", ["state"] + more)) for x in many(cover.get(field)) if not held(x, keys)]


def musts(d, *results):
    return [s for s in d.get("scenarios", []) if s.get("must") and (not results or result(d, s) in results)]


def everything(d):
    """The observations of this file, with the dangers of an earlier build that it no longer mentions."""
    here = {str(o["id"]) for o in d.get("observations", [])}
    return d.get("observations", []) + [o for o in d.get("_carried", []) if str(o["id"]) not in here]


def rows(d):
    """The same data as rows of qa_book.py."""
    build, area = str(d.get("build", "") or ""), qa.AREAS
    base = [{"Entry": "Design", "Value": d.get("design", ""), "Approved by": d.get("design_approved_by", "")}, {"Entry": "Build", "Value": build}, {"Entry": qa.NEED, "Value": str(d.get("need_share", 80))}, {"Entry": qa.S1, "Value": str(d.get("s1_allowed", 0))}]
    base += [{"Entry": e, "Value": str(n)} for e, n in ((qa.DANGER, len(dangers(d))), (qa.MUST_FAILED, len(musts(d, "failed"))), (qa.MUST_OPEN, len(musts(d, "blocked", "not tested"))), (qa.UNCOVERED, len(gaps(d)))) if n]
    by = collections.defaultdict(list)
    for o in everything(d):
        if CLASSES[kind(o)] or o.get("danger"):
            by[str(o.get("scenario", ""))].append(str(o["id"]))
    out = {k: [] for k in qa.tb.KIND}
    out["baseline"] = base
    for s in d.get("scenarios", []):
        r = result(d, s)
        out["matrix"].append({"Case ID": s["id"], "Screen": s.get("screen", ""), "State or case": s.get("title", ""), "Role": s.get("role", ""), "Area": s.get("area") if s.get("area") in area else "Interaction", "Result": r.capitalize(), "Build": s.get("build", "") or build, "Evidence": s.get("evidence", ""), "Defects": ", ".join(by[str(s["id"])]) if r == "failed" else "", "Notes": s.get("reason", ""), **{name: s.get(f, "") for f, name in also(d).items()}})
    for o in everything(d):
        k = kind(o)
        if not CLASSES[k] and not o.get("danger"):
            continue
        again = o.get("retest") or {}
        columns = {c[0] for c in qa.tb.KIND["defects"]}
        more = "; ".join("%s: %s" % (name, o[f]) for f, name in also(d).items() if o.get(f) and name not in columns)
        out["defects"].append({"Defect ID": o["id"], "Screen": o.get("screen", ""), "Build": o.get("build", ""), "Platform and device": o.get("device", ""), "Kind": "Suspected" if o.get("danger") and CLASSES[k] != "Defect" else CLASSES[k], "Area": o.get("area") if o.get("area") in area else "Interaction", "Severity": level_of(o),
                               "Expected": o.get("expected", "") + (" (%s)" % o["source"] if o.get("source") else ""), "Actual": o.get("happened", ""), "Evidence": o.get("evidence", ""), "Correction": o.get("action", ""), "Root": o.get("root", ""), "Probable owner": o.get("owner", ""), "Confidence": "Unclear" if k == "unclear" else "Likely" if k == "possible build defect" else "Confirmed",
                               "Status": o.get("status", ""), "Assignee": o.get("owner", ""), "Reported": o.get("time", ""), "Fixed in build": o.get("fixed_in", ""), "Retest result": str(again.get("result", "")).capitalize(), "Retest evidence": again.get("evidence", ""), "Safety relevant": ("%s, says %s" % (verdict_on(o).capitalize(), o["decided"]["by"]) if verdict_on(o) else "To be decided by those responsible for safety") if o.get("danger") else "", **{name: o.get(f, "") for f, name in also(d).items() if name in columns},
                               "Notes": "; ".join(x for x in ("Effect: %s" % o["effect"] if o.get("effect") else "", "How often: %s" % o["frequency"] if o.get("frequency") else "", "Due: %s" % o["due"] if o.get("due") else "", "Done when: %s" % o["done_when"] if o.get("done_when") else "", more, str(o.get("exception", ""))) if x)})
    for x in many(d.get("exceptions")):
        out["exceptions"].append({"Exception ID": x.get("id", ""), "What differs": x.get("what", ""), "Reason": x.get("why", ""), "Approved by": x.get("approved_by", ""), "Until": x.get("until", "")})
    out["acceptance"] = [{"Question": x.get("what", ""), "Answer": x.get("answer", ""), "Who decides": x.get("who", ""), "Date": x.get("by", ""), "Notes": x.get("advice", "")} for x in many(d.get("decisions"))]
    out["builds"] = [{"Build": x.get("build", ""), "Date": x.get("date", ""), "Looked at": x.get("looked_at", "")} for x in many(d.get("builds"))]
    return out


def level_of(o):
    """A possible danger has no severity until it is decided; a confirmed one is an S0."""
    said = verdict_on(o)
    return o.get("severity", "") if not o.get("danger") or said == "no danger" else "S0" if said else ""


def live(o):
    return qa.is_open({"Status": o.get("status", ""), "Kind": CLASSES[kind(o)] or "Improvement", "Severity": level_of(o)})


def undone(o):
    """Still something to do: also a missing requirement or an idea, which are no defects. An opinion asks for nothing."""
    return str(o.get("status", "")).strip().lower() not in qa.DONE and kind(o) != "opinion"


def dangers(d):
    """Possible dangers nobody has decided on. Closing one is no decision."""
    return [o for o in everything(d) if o.get("danger") and not verdict_on(o)]


def judged(d):
    """The recommendation of qa_book.py, which also knows undecided dangers, main scenarios and gaps from its baseline."""
    return qa.summary(rows(d))


def check(d):
    out = []
    say = lambda c, l, w, t: out.append({"code": c, "level": l, "where": str(w), "finding": t})
    for k in ("product", "design", "build", "purpose", "author", "version", "released", "company", "department", "accepted_by"):
        if not d.get(k):
            say("UAT-01", "M", "report", '"%s" is missing' % k)
    todo = len(re.findall(r"\bTODO\b", json.dumps(d, ensure_ascii=False)))
    if todo:
        say("UAT-01", "C", "report", "%d places are still to be written (TODO)" % todo)
    cases, seen = d.get("scenarios", []), d.get("observations", [])
    if not 5 <= len(cases) <= 10:
        say("UAT-02", "m", "scenarios", "%d scenarios; five to ten can be done with care in one session" % len(cases))
    if cases and not musts(d):
        say("UAT-02", "m", "scenarios", 'none is marked "must": which one must not fail?')
    for x in gaps(d):
        say("UAT-02", "m", x, "agreed to be covered, and no scenario has tried it")
    for what, xs in (("scenario", cases), ("observation", seen)):
        ids = [str(x["id"]) for x in xs]
        for i in sorted({i for i in ids if ids.count(i) > 1}):
            say("UAT-02", "C", i, "this %s is there twice" % what)
    for s in cases:
        if not sourced(s):
            if str(s.get("source", "")).strip().lower() != NOWHERE or not s.get("question") or not s.get("owner"):
                say("UAT-03", "C", s["id"], 'the expected result names no source: write "%s", the question and the owner who answers it' % NOWHERE)
        elif not s.get("expected"):
            say("UAT-03", "M", s["id"], "the expected result is missing")
        r = str(s.get("result", "") or "not tested").lower()
        if r not in RESULTS:
            say("UAT-04", "C", s["id"], '"%s" is no result: %s' % (s["result"], ", ".join(RESULTS)))
        if r in ("not tested", "blocked", "not applicable") and not s.get("reason"):
            say("UAT-04", "M", s["id"], "%s, and nobody says why" % r)
        if r in ("passed", "failed"):
            if not s.get("evidence"):
                say("UAT-04", "M", s["id"], "%s without evidence" % r)
            if s.get("build") and str(s["build"]) != str(d.get("build", "")):
                say("UAT-04", "M", s["id"], "the result is of build %s and counts as not tested for %s" % (s["build"], d.get("build")))
            lacks = [k for k in also(d) if not s.get(k)]
            if lacks:
                say("UAT-09", "M", s["id"], "tried, but not said: " + ", ".join(lacks))
            if r == "passed" and not sourced(s):
                say("UAT-04", "M", s["id"], "passed against a result nobody has specified: counts as not tested")
        if r == "failed" and not any(str(o.get("scenario")) == str(s["id"]) for o in seen):
            say("UAT-04", "M", s["id"], "failed, and no observation says what happened")
    known = {str(s["id"]) for s in cases}
    for o in everything(d)[len(seen):]:
        say("UAT-07", "C", o["id"], "a danger of an earlier build that is not settled and is missing here: take it over")
    for o in seen:
        i = o["id"]
        lacks = [k for k in NEEDS if not o.get(k)]
        if lacks:
            say("UAT-05", "M", i, "not said: " + ", ".join(lacks))
        if o.get("scenario") and str(o["scenario"]) not in known:
            say("UAT-05", "M", i, "the scenario %s is not in the list" % o["scenario"])
        c = o.get("class")
        if c and (not isinstance(c, str) or c.strip().lower() not in CLASSES):
            say("UAT-06", "C", i, "one class each, of: " + ", ".join(CLASSES))
        elif str(c or "").lower() == "build defect" and kind(o) != "build defect":
            say("UAT-06", "C", i, "no specification or design says what was expected: this is a possible build defect")
        level = qa.severity({"Severity": o.get("severity", "")})
        if o.get("danger"):
            if o.get("severity") and not verdict_on(o):
                say("UAT-07", "M", i, "a possible danger gets no severity here; those responsible for safety decide")
            if not o.get("owner"):
                say("UAT-07", "C", i, "a possible danger without an owner")
            said = o.get("decided") or {}
            if said and (not verdict_on(o) or not said.get("on") or not said.get("evidence")):
                say("UAT-07", "C", i, '"decided" needs by (a name or role), on, evidence, and as result "danger" or "no danger"')
            elif not said and str(o.get("status", "")).lower() in qa.DONE:
                say("UAT-07", "C", i, "closed, and nobody responsible for safety has decided")
        elif kind(o) in DEFECT and level == "no severity":
            say("UAT-07", "M", i, "a defect without severity S0 to S4")
        if o.get("status") and str(o["status"]).lower() not in {w.lower() for w in next(c[3] for c in qa.tb.KIND["defects"] if c[0] == "Status")}:
            say("UAT-07", "M", i, '"%s" is no state in the life of a defect (acceptance.md)' % o["status"])
        if undone(o):
            lacks = [k for k in ("action", "owner", "due", "done_when") if not o.get(k)]
            if lacks:
                say("UAT-08", "M", i, "no plan yet: " + ", ".join(lacks))
        lacks = [k for k in also(d) if not o.get(k)]
        if lacks:
            say("UAT-09", "M", i, "for this product also: " + ", ".join(lacks))
    for w in qa.summary(rows(d))["to_put_right"]:
        say("UAT-10", "M", "entries", w)
    return sorted(out, key=lambda x: "CMm".index(x["level"]))


def report(d, folder):
    """uat-data.json as the report.json of report_site.py."""
    own = d.get("words", {})
    W = lambda k, **v: (own.get(k) or WORDS[k]).format(**v)
    s, seen, cases = judged(d), everything(d), d.get("scenarios", [])
    word = {"Not ready": "not_ready", "Safety decision open": "hold", "Insufficient evidence": "insufficient", "Conditionally ready": "conditional"}.get(s["recommendation"], "ready")
    n = collections.Counter(result(d, x) for x in cases)
    apply = sum(v for k, v in n.items() if k != "not applicable")
    level = lambda o: qa.severity({"Severity": level_of(o)})
    src = {"source": "%s, %s" % (d.get("build") or W("missing"), d.get("released") or W("missing"))}
    lv, share, need, allowed = s["open_by_severity"], s["share_tested"], d.get("need_share", 80), d.get("s1_allowed", 0)
    why = [W("waiting")] if dangers(d) else []
    if word == "not_ready":
        why += [W("r_must_failed", n=len(musts(d, "failed")))] if musts(d, "failed") else []
        why += [W("r_s0", n=lv["S0"])] if lv.get("S0") else []
        why += [W("r_s1", n=lv["S1"], allowed=allowed)] if lv.get("S1", 0) > allowed else []
    elif word == "insufficient":
        why += [W("r_must_open", n=len(musts(d, "blocked", "not tested")))] if musts(d, "blocked", "not tested") else []
        why += [W("r_unnamed")] if not d.get("design") or not d.get("build") else []
        why += [W("r_share", n=share or 0, need=need)] if (share or 0) < need else []
    elif word == "conditional":
        why += [W("r_gaps", what=", ".join(gaps(d)))] if gaps(d) else []
        why += [W("r_open", n=s["open"])] if s["open"] else []
        why += [W("r_untested", n=apply - n["passed"] - n["failed"])] if apply > n["passed"] + n["failed"] else []
        why += [W("r_failed", n=n["failed"])] if n["failed"] and not s["open"] else []
        why += [W("r_entries", n=len(s["to_put_right"]))] if s["to_put_right"] else []
    else:
        why = [W("r_none")]
    shown = [o for o in seen if kind(o) in DEFECT and live(o) and not o.get("root")]
    heavy = sorted((o for o in shown if not o.get("danger")), key=lambda o: ("S0", "S1", "S2", "S3", "S4", "no severity").index(level(o)))
    main = dangers(d) + [o for o in heavy if level(o) in ("S0", "S1")] + [o for o in heavy if level(o) == "S2"]
    main = main[:max(UNTIL, sum(level(o) in ("S0", "S1") or bool(o.get("danger")) for o in main))]
    tint = {"S0": "critical", "S1": "major", "S2": "minor", "S3": "best", "S4": "best"}
    say = lambda x, k: str(x.get(k) or W("missing"))
    names = {i: "problem-%d" % k for k, i in enumerate((o["id"] for o in main), 1)}
    sections = []
    add = lambda i, menu, title, blocks, **more: sections.append({"id": i, "menu": menu, "title": title, "blocks": blocks, **more})
    first = [{"kind": "note", "tone": "danger", "title": W("danger"), "text": [W("danger_text", title=o.get("title", ""), frequency=say(o, "frequency"), state=", ".join(str(o[k]) for k in ("device", *also(d)) if o.get(k)) or W("missing"), owner=say(o, "owner")) for o in dangers(d)]}] if dangers(d) else []
    must = musts(d, "passed", "failed", "blocked", "not tested")
    first.append({"kind": "stats", **src, "items": ([{"value": "%d / %d" % (len(musts(d, "passed")), len(must)), "label": W("must"), "level": "done" if len(musts(d, "passed")) == len(must) else "critical"}] if must else []) + [{"value": share or 0, "unit": "%", "label": W("share"), "note": "%d / %d %s" % (n["passed"] + n["failed"], apply, W("scenario_word"))}, {"value": n["passed"], "label": W("passed"), "level": "done"}, {"value": n["failed"], "label": W("failed"), "level": "critical"}, {"value": n["blocked"], "label": W("blocked"), "level": "major"}, {"value": n["not tested"], "label": W("not_tested"), "level": "best"}, {"value": s["open"], "label": W("open_defects")}]})
    pic = next((o for o in main if o.get("file")), None)
    if pic:
        first.append({"kind": "picture", "file": pic["file"], "caption": pic["title"], "marks": many(pic.get("marks")), "points": [W("happened") + ": " + say(pic, "happened"), W("expected") + ": " + say(pic, "expected")]})
    add("overview", W("overview"), W("accept", word=W(word)), first, lead=W("why") + ": " + "; ".join(why) + ".")
    charts = [{"kind": "share", "title": W("t_results", passed=n["passed"], all=apply), "read": W("read_results"), **src, "items": [{"label": W(k.replace(" ", "_")), "value": n[k], "colour": c} for k, c in (("passed", "var(--done)"), ("failed", "var(--critical)"), ("blocked", "var(--major)"), ("not tested", "var(--best)")) if n[k]]}] if apply else []
    levels = [k for k in ("S0", "S1", "S2", "S3", "S4", "no severity") if lv.get(k)]
    if levels:
        charts.append({"kind": "bars", "title": W("t_severity", level=levels[0]) if levels[0] != "no severity" else W("t_figures", open=s["open"], tested=n["passed"] + n["failed"], all=apply), "read": W("read_severity"), **src, "items": [{"label": k if k != "no severity" else W("missing"), "value": lv[k], "colour": "var(--%s)" % tint.get(k, "best")} for k in levels]})
    kinds = collections.Counter(kind(o) for o in seen)
    if kinds:
        charts.append({"kind": "bars", "title": W("t_class"), "read": W("read_class"), **src, "items": [{"label": W(k), "value": kinds[k]} for k in CLASSES if kinds[k]]})
    before = [load(folder / f) for f in many(d.get("earlier"))]
    lines = []
    if before:
        course = [(x.get("build") or "?", judged(x)["open_by_severity"]) for x in before + [d]]
        used = [k for k in ("S0", "S1", "S2", "S3", "S4", "no severity") if any(c.get(k) for _, c in course)]
        if used:
            colour = {"S0": "var(--critical)", "S1": "var(--major)", "S2": "var(--minor)", "S3": "var(--best)", "S4": "var(--s2)", "no severity": "var(--soft)"}
            charts.append({"kind": "stack", "title": W("t_builds"), "name": W("build"), "read": W("read_builds"), **src, "series": [k if k != "no severity" else W("missing") for k in used], "colours": [colour[k] for k in used], "items": [{"label": b, "values": [c.get(k, 0) for k in used]} for b, c in course]})
        only = lambda x: {"defects": [y for y in rows(x)["defects"] if y["Kind"] in ("Defect", "Suspected")]}
        t = qa.retest(only(before[-1]), only(d))
        lines = [W("change", build=before[-1].get("build", "?"), resolved=len(t["resolved"]), still=len(t["still open"]), reopened=len(t["reopened"]), new=len(t["new"]))] + ([W("gone", n=len(t["gone from the list"]))] if t["gone from the list"] else [])
    add("figures", W("figures"), W("t_figures", open=s["open"], tested=n["passed"] + n["failed"], all=apply), ([{"kind": "note", "text": lines}] if lines else []) + ([{"kind": "charts", "items": charts}] if charts else []))
    add("problems", W("problems"), W("t_problems") if main else W("t_problems_none"), [{"kind": "issues", "items": [{"title": o["title"], "text": say(o, "effect"), "level": "critical" if o.get("danger") else tint.get(level(o), "best"), "section": names[o["id"]]} for o in main]}] if main else [{"kind": "text", "text": why}])
    for o in main:
        told = [W("expected") + ": %s (%s)" % (say(o, "expected"), o["source"] if sourced(o) else W("source") + ": " + W("missing"))] + [W(k) + ": " + say(o, k) for k in ("happened", "effect", "frequency", "evidence")]
        facts = [{"title": W("where"), "text": ", ".join(str(o[k]) for k in ("screen", "device", "build", "time") if o.get(k)) or W("missing")}] + ([{"title": W("more"), "text": ", ".join("%s: %s" % (name, o[k]) for k, name in also(d).items() if o.get(k)) or W("missing")}] if also(d) else []) + [{"title": W("action"), "text": say(o, "action")}, {"title": W("owner"), "text": "%s, %s" % (say(o, "owner"), say(o, "due"))}, {"title": W("done_when"), "text": say(o, "done_when")}]
        add(names[o["id"]], o.get("short") or o["title"], o["title"], ([{"kind": "picture", "file": o["file"], "alt": o["title"], "marks": many(o.get("marks")), "points": told}] if o.get("file") else [{"kind": "text", "points": told}]) + [{"kind": "facts", "items": facts}], group=W("detail"), lead=" · ".join(x for x in ("" if o.get("danger") else level(o) if level(o) != "no severity" else "", W(kind(o)), say(o, "status")) if x))
    if many(d.get("decisions")):
        add("decide", W("next"), W("t_decide"), [{"kind": "decisions", "items": [{k: x[k] for k in ("what", "advice", "who", "by") if x.get(k)} for x in d["decisions"]]}], group=W("decide"))
    plan = [o for o in seen if undone(o)]
    plan.sort(key=lambda o: (not o.get("danger"), ("S0", "S1", "S2", "S3", "S4", "no severity").index(level(o))))
    todo = [[say(o, "action"), "%s %s" % (o["id"], o["title"]), W(kind(o)), say(o, "owner"), say(o, "due"), say(o, "done_when")] for o in plan] + [[say(x, "action"), str(x.get("from") or "–"), "–", say(x, "owner"), say(x, "due"), say(x, "done_when")] for x in many(d.get("actions"))]
    if todo:
        add("actions", W("actions"), W("t_actions"), [{"kind": "table", "head": [W(k) for k in ("action", "from", "class", "owner", "due", "done_when")], "rows": todo, "filter": [2, 3]}], group=W("decide"))
    left = [x for x in cases if result(d, x) in ("not tested", "blocked")]
    if left:
        add("untested", W("untested"), W("t_untested"), [{"kind": "facts", "items": [{"title": x.get("title", x["id"]), "text": "%s: %s" % (W(result(d, x).replace(" ", "_")), say(x, "reason"))} for x in left]}], group=W("decide"))
    group = {"appendix": True}
    cars = list(also(d))
    met = lambda o: ", ".join(str(o[k]) for k in ("frequency", "role", "screen", "device", "build", "time", "evidence") if o.get(k))
    table = lambda xs: [[level(o) if level(o) != "no severity" else "–", "%s %s" % (o["id"], o["title"]), W(kind(o)), say(o, "status"), "%s (%s)" % (say(o, "expected"), o["source"] if sourced(o) else W("source") + ": " + W("missing")), say(o, "happened"), met(o)] + [", ".join(str(o[k]) for k in cars if o.get(k))] * bool(cars) for o in xs]
    head = [W(k) for k in ("severity", "title", "class", "status", "expected", "happened", "seen")] + ([W("more")] if cars else [])
    bad = sorted((o for o in seen if kind(o) in DEFECT), key=lambda o: ("S0", "S1", "S2", "S3", "S4", "no severity").index(level(o)))
    if bad:
        add("defects", W("defects"), W("t_defects"), [{"kind": "table", "head": head, "rows": table(bad), "filter": [0, 2, 3], "levels": tint}], **group)
    short = lambda xs: [[o["id"], o["title"], say(o, "happened"), say(o, "effect"), say(o, "status"), say(o, "owner"), say(o, "role")] for o in xs]
    heads = [W(k) for k in ("id", "title", "happened", "effect", "status", "owner", "role")]
    ideas = [o for o in seen if kind(o) == "design improvement"]
    if ideas:
        add("improvements", W("improvements"), W("t_improvements"), [{"kind": "table", "head": heads, "rows": short(ideas), "filter": [4, 5]}], **group)
    open_ = [[str(x["id"]), x.get("title", ""), say(x, "question"), say(x, "owner")] for x in cases if not sourced(x)] + [[str(o["id"]), o["title"], str(o.get("question") or say(o, "action")), say(o, "owner")] for o in seen if kind(o) == "missing requirement"]
    if open_:
        add("questions", W("questions"), W("t_questions"), [{"kind": "table", "head": [W(k) for k in ("id", "where", "question", "owner")], "rows": open_}], **group)
    rest = [o for o in seen if kind(o) in ("data or environment", "opinion")]
    if rest:
        add("others", W("others"), W("t_others"), [{"kind": "table", "head": [W("class")] + heads, "rows": [[W(kind(o))] + x for o, x in zip(rest, short(rest))]}], **group)
    if cases:
        add("scenarios", W("scenarios"), W("t_scenarios"), [{"kind": "table", "head": [W(k) for k in ("id", "scenario", "expected", "source", "result", "evidence", "reason")], "rows": [[str(x["id"]), x.get("title", "") + (" (%s)" % W("must_mark") if x.get("must") else ""), x.get("expected") or "–", x["source"] if sourced(x) else W("missing"), W(result(d, x).replace(" ", "_")), x.get("evidence") or "–", x.get("reason") or "–"] for x in cases], "filter": [4]}], **group)
    facts = [{"title": W("m_what"), "text": ", ".join(str(d[k]) for k in ("product", "build", "design") if d.get(k))}, {"title": W("m_who"), "text": W("m_who_text", who=d["accepted_by"]) if d.get("accepted_by") else W("m_who_open")}, {"title": W("m_rule"), "text": W("m_rule_text")}]
    facts += [{"title": W("m_people"), "text": str(d["people"])}] if d.get("people") else []
    right = check(d)
    facts += [{"title": W("m_right"), "wide": True, "points": ["%s: %s" % (x["where"], x["finding"]) for x in right if x["level"] != "m"][:20]}] if any(x["level"] != "m" for x in right) else []
    add("method", W("method"), W("t_method"), [{"kind": "facts", "items": facts}], **group)
    lang = d.get("language", "en")
    return {"about": "audit", "languages": [lang], "labels": {lang: {"critical": "S0", "major": "S1", "minor": "S2", "best": "S3", **d.get("labels", {})}}, "title": "%s, UAT %s" % (d.get("product", "?"), d.get("build", "")), **{k: d[k] for k in ("purpose", "status", "company", "department", "author", "version", "released", "classification", "device") if d.get(k)}, "sections": sections}


def builder(given=""):
    names = [pathlib.Path(given)] if given else [HERE / "report_site.py"] + sorted(HERE.parents[1].glob("*/scripts/report_site.py"))
    for f in names:
        if f.is_file():
            sys.path.insert(0, str(f.resolve().parent))
            import report_site
            return report_site
    raise Wrong("report_site.py was not found: it belongs to the skill that makes report pages; give its path with --builder")


def page(source, out, given=""):
    source, site = pathlib.Path(source).resolve(), builder(given)
    d, beside = load(source), source.with_name(".uat-report.json")
    try:
        beside.write_text(json.dumps(report(d, source.parent), ensure_ascii=False), encoding="utf-8")
        r = site.Report(beside, source.parent / d["brand"]) if d.get("brand") else site.Report(beside)
        found = [x for x in site.findings(r) if x["level"] == "C" or x["code"] == "RPT-06"]
        site.build(site.Report(beside, source.parent / d["brand"]) if d.get("brand") else site.Report(beside), None, out)
    except site.Wrong as why:
        raise Wrong(str(why))
    finally:
        beside.unlink(missing_ok=True)
    return found


def book(d, out):
    say = lambda x, k: str(x.get(k, "") or "")
    plan = [[say(o, "action"), "%s %s" % (o["id"], o.get("title", "")), kind(o), say(o, "owner"), say(o, "due"), say(o, "done_when"), say(o, "status")] for o in everything(d) if undone(o)] + [[say(x, "action"), say(x, "from"), "", say(x, "owner"), say(x, "due"), say(x, "done_when"), ""] for x in many(d.get("actions"))]
    known = {s for s, _, _ in qa.tb.SHEETS}
    first = max(int(s[:2]) for s in known) + 1
    aside = [[o["id"], o.get("title", ""), kind(o), say(o, "happened"), say(o, "effect"), say(o, "role")] for o in everything(d) if not CLASSES[kind(o)] and not o.get("danger")]
    extra = [{"name": "%02d-Actions" % first, "rows": [["Action", "From", "Class", "Owner", "Due", "Done when", "Status"]] + plan, "head": 1},
             {"name": "%02d-Scenarios" % (first + 1), "rows": [["Scenario ID", "Scenario", "Must pass", "Expected", "Source", "Question", "Owner of the question", "Result", "Evidence", "Reason"]] + [[str(x["id"]), say(x, "title"), "Yes" if x.get("must") else "", say(x, "expected"), x["source"] if sourced(x) else NOWHERE, say(x, "question"), say(x, "owner"), result(d, x), say(x, "evidence"), say(x, "reason")] for x in d.get("scenarios", [])], "head": 1}]
    extra += [{"name": "%02d-Set-Aside" % (first + 2), "rows": [["ID", "Observation", "Class", "Happened", "Effect", "Seen by"]] + aside, "head": 1}] if aside else []
    qa.template(pathlib.Path(out), rows=rows(d), extra=extra, says="Made from the data of the acceptance test of build %s, %s. Change the data file, not this workbook." % (d.get("build", "?"), d.get("released", "?")))


def start():
    t = "TODO"
    one = {"id": "S-01", "title": t, "screen": t, "role": t, "expected": t, "source": t, "must": False, "state": "", "result": "not tested", "build": t, "evidence": "", "reason": t}
    seen = {"id": "O-01", "scenario": "S-01", "title": t, "time": t, "screen": t, "build": t, "device": t, "role": t, "expected": t, "source": t, "happened": t, "effect": t, "frequency": t, "evidence": t, "file": "", "class": "unclear", "severity": "", "status": "New", "action": t, "owner": t, "due": t, "done_when": t}
    return {"product": t, "purpose": t, "design": t, "design_approved_by": t, "build": t, "accepted_by": t, "people": t, "need_share": 80, "s1_allowed": 0, "also": {}, "cover": {"requirements": [], "roles": [], "states": []}, "company": t, "department": t, "author": t, "version": "1.0", "released": t, "language": "en", "device": "", "earlier": [], "scenarios": [one], "observations": [seen], "decisions": [{"what": t, "advice": t, "who": t, "by": t}], "actions": []}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("job", choices=("start", "check", "page", "book", "words"))
    p.add_argument("data", nargs="?", type=pathlib.Path)
    p.add_argument("--out", type=pathlib.Path), p.add_argument("--builder", default="")
    o = p.parse_args(argv)
    try:
        if o.job == "words":
            print(json.dumps(WORDS, indent=1, ensure_ascii=False))
            return 0
        if not o.data:
            raise Wrong("the data file is missing in the call")
        if o.job == "start":
            if o.data.exists():
                raise Wrong("%s exists and is not overwritten" % o.data)
            o.data.write_text(json.dumps(start(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            print("%s written" % o.data)
            return 0
        d = load(o.data)
        found = check(d)
        if o.job != "check":
            if not o.out:
                raise Wrong("--out is missing")
            if o.job == "book":
                if o.out.exists():
                    raise Wrong("%s exists and is not overwritten" % o.out)
                book(d, o.out)
            else:
                found += page(o.data, o.out, o.builder)
            print("%s written" % o.out)
        for x in found:
            print("%s %s  %s: %s" % (x["level"], x["code"], x["where"], x["finding"]))
        s = judged(d)
        print("%s: %s" % (s["recommendation"], "; ".join(s["why"]) or "-") + ("; %d possible danger waits for those responsible for safety" % len(dangers(d)) if dangers(d) else ""))
        return 1 if any(x["level"] != "m" for x in found) else 0
    except (Wrong, OSError, ValueError, KeyError, TypeError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
