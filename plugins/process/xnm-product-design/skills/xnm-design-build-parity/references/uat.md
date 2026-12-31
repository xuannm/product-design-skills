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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
