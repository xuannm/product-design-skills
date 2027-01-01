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

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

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

## File: `scripts/example-uat/no-message.svg`

<svg width="390" height="640" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650">Your booking</text><rect x="24" y="92" width="342" height="110" rx="8" fill="#f2f5f8"/><text x="40" y="126" font-size="14" fill="#5a6675" font-weight="400">Pick-up</text><text x="40" y="154" font-size="18" fill="#131c2b" font-weight="600">Tomorrow, 8 to 10</text><text x="40" y="182" font-size="14" fill="#5a6675" font-weight="400">Harbour Street 12</text><rect x="24" y="560" width="342" height="52" rx="8" fill="#0b6b57"/><text x="142" y="592" font-size="16" fill="#fff" font-weight="600">Book pick-up</text></svg>

---

## File: `scripts/example-uat/slot-lost.svg`

<svg width="390" height="640" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650">Choose a time</text><rect x="24" y="92" width="342" height="58" rx="8" fill="#fff" stroke="#ccd4dd"/><text x="40" y="128" font-size="16" fill="#131c2b" font-weight="400">Today, 14 to 16</text><rect x="24" y="160" width="342" height="58" rx="8" fill="#fff" stroke="#ccd4dd"/><text x="40" y="196" font-size="16" fill="#131c2b" font-weight="400">Today, 16 to 18</text><rect x="24" y="228" width="342" height="58" rx="8" fill="#fff" stroke="#ccd4dd"/><text x="40" y="264" font-size="16" fill="#131c2b" font-weight="400">Tomorrow, 8 to 10</text><rect x="24" y="560" width="342" height="52" rx="8" fill="#0b6b57"/><text x="158" y="592" font-size="16" fill="#fff" font-weight="600">Confirm</text></svg>

---

## File: `scripts/example-uat/uat-b1.json`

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

---

## File: `scripts/example-uat/uat-data.json`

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

---

## File: `scripts/qa_sheets.json`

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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
