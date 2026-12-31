# xnm-design-build-parity

> Compare the real build (captures from a device, staging site or test bench) with the approved design: differences marked on the picture, defect list or workbook, retest of a new build, states nobody checked, recommendation for UI acceptance. Use when a build exists. Not for defects inside the design file itself (xnm-ui-pixel-qa or xnm-design-system-lint) or what changed between two design versions (xnm-design-change-log).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design–Build Parity

Use when dev has finished screens and the designer needs to check "does it match the design" (design QA / visual QA / UI acceptance). The inputs are captures or video from the build (app on a real device, web staging, embedded display or test bench) and the matching Figma link.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-build-parity.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `audit`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Build captures: at the display's exact resolution, unscaled; named by ScreenID + state + mode + language (for example `MED-020_default_dark_de.png`). For web: a staging URL also works (capture with a browser at the standard breakpoints).
- Figma: the matching frames (`get_screenshot` at the same size, `get_metadata` for bounds, `get_variable_defs` for colours/fonts).
- Accepted tolerance (default: position/size ±1 px at 1x, colour ΔE ≤ 2 or the same token, font same family/weight/size).

**Tokens and components as files** (CSS, JSON, a list of properties) instead of pictures: `token_bridge.py compare` of `xnm-design-tokens`, `component_tool.py compare` of `xnm-component-spec`. Then a table: design · code · same or what differs · who leads. Without the code nothing is said about the code.

## Which way in
| Asked | Read |
|---|---|
| "Does it match?", two pictures, a recording, a photograph, staging | `references/comparing.md` |
| "Are the defects fixed?", a list in Excel, a new build, "may we accept it?", a summary for a manager | `references/acceptance.md` |

Take what is there and begin. In the first lines: the verdict as far as it can be told, and what the material does not show.

## Process
0. **Baseline.** Which approved design, which build, same window, theme, language, state? If not, stop comparing sizes: `references/comparing.md`.
1. **Pair build captures ↔ Figma frames by ScreenID/state; report missing pairs (a state not in the build, or a build screen not in Figma).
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
1. **Not ready:** an open S0, also one that is only a place of a milder cause, more S1 than agreed (nothing said: none), a failed gate. No number of passed cases outweighs it.
2. **Insufficient evidence:** design or build not named, pictures of another build, too few cases looked at (nothing said: under 80 % of what applies), results without evidence.
3. **Conditionally ready:** something is open, not tested or deferred. Say what, and what it risks.
4. **Ready for acceptance:** looked at, nothing open.

Points of what was tested say nothing about the rest; the share that was tested always stands beside them. Not tested, blocked and not applicable are never passed. No forecast of saved time, no "98 % pixel perfect". The answer is a recommendation; the person responsible accepts.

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
Which design, which version, approved by whom · which build · window, density, theme, language, role, state, data. Different window, theme, language, state: **not compared one to one**; say which picture is needed. What holds all the same (a wrong word, a missing part) can be told. Build ahead of the approved version, two documents that contradict each other: no defect and no pass, a question to the owner, with both sources.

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
- **Severity** by consequence: S0 blocks, loses or endangers · S1 a main task is hard or misunderstood · S2 noticeable · S3 small · S4 a wish. When it is mended is another column.
- **Cause and owner** are guesses until somebody has looked at more than a picture. Say what would tell them apart.

## What belongs into the list of cases
Per screen: states the service really has (what it answers, not every code there is), longest and empty content, windows, theme, languages, keyboard, coming back, no right. All begin with "Not tested".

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
