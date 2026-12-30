# A flow as a specification for developers and testers

For "specs on the flow", "business rules on the screens", "test cases from the flow", "what does this rule touch", "is this ready to hand over", "what changed since the last version". The pages come from `flow-pages.md`; here is what is added when people build and test from them.

One file holds it all, so the pages, the test cases and the list of changes cannot say different things. Correct the file, not one of its copies.

## Rules
| Code | Rule |
|---|---|
| FLW-08 | **A rule stands once,** with an ID, one sentence and its source. The use case says at which step or branch it applies and what happens if it is broken. A rule nobody has agreed to is marked as proposed. Who may do what is a table: use cases by role |
| FLW-09 | **Every main path, branch and rule has a criterion:** given, when, then, and what it proves. One criterion, one result that can be seen. A limit gets two: just inside and just outside |
| FLW-10 | **What is not known is an open question** with the one who decides. It is never filled with a likely number. An object that lives longer than one screen (a booking, an order) has its states on one page |
| FLW-11 | Every button leads somewhere: used in a flow, or named under `exits` with its target. The last screen of a path has a way on |
| FLW-12 | Before the hand-over questions are answered and proposed rules agreed. Until then the cover says draft |
| FLW-13 | Screens of a hand-over are the design (`node`), not sketches |

**IDs never change and are never used again:** `UC-01`, `S-01` for a shared part, `A1` and `E1` in their use case, `BR-01`, a screen ID of the team (`BK-03`), `AC-01` in its use case. The test follows from the criterion: `UC-01` with `AC-02` is `TC-UC-01-02`. What goes keeps its number, and the number stays empty.

**What the files do not hold is not invented.** Requests to a server, their addresses and answers, measured times: only from the user's own documents. Without them the page says what the person sees, for example "no answer after 10 seconds", and the number has a source or is an open question.

## Where it stands
| On the page of | Tables |
|---|---|
| each use case, below the screens | rules with source, place and what happens if broken; fields with allowed values and the message; states; acceptance criteria |
| the overview | who may do what, and open questions; the states of the object with their moves; the look before the hand-over. Changes and history stand on the page before it |

The IDs of the rules stand above the step where they apply. No table stands between the screens.

## Fields
| Field | Holds |
|---|---|
| `spec` | `true`: the rules above are checked too |
| `roles`, and `rights` of a use case | names; role: `true` or a limit in words ("own bookings"). Where the state of a machine decides and not the person, use the states as columns and set the word `rights` to "When it can be used" |
| `rules` | `id`, `rule`, `source`, `proposed` |
| `rules` of a use case | `id`, `at` (steps or branches), `broken` |
| `data` of a use case | rows of four: field, needed, allowed values, message |
| `accept` of a use case | `id`, `given`, `when`, `then`, `proves` (`main`, a branch, a rule), `steps` if the way there is not the main path |
| `fail` of a use case | what holds if it does not end well |
| `open` | `question`, `who`, `cases`, `answer` |
| `object` | `name`, `states` (`name`, `final`), `moves` (`from`, `event`, `guard`, `to`, `case`) |
| `id`, `exits`, `buttons` of a screen | its ID; button: target; the buttons of a screen that comes from the design, so that they can be checked |
| `why` | ID: reason of the change with its source |

## Jobs
```
python scripts/flow_specs.py tests flows.json --out tests.xlsx --since old.json
python scripts/flow_specs.py trace flows.json BR-01
python scripts/flow_specs.py trace flows.json --out trace.json
python scripts/flow_specs.py handover flows.json
python scripts/flow_specs.py compare old.json flows.json
python scripts/flows.py build flows.json --out parts/
```
- **tests:** one test for each criterion, with the steps of the main path up to its branch, and one wrong value for each field. Sheets for tests, changes, trace, screens and what is open. Read every test once: steps are taken from the flow, so an unclear `does` gives an unclear step. Limits (59, 60, 61 letters) are criteria to write, the script does not find them.
- **trace:** what one ID touches. Ask it **before** a rule is changed, and say the answer: these screens, these tests. With `--out` it writes what `trace_check.py` of `xnm-spec-traceability` reads; use cases and rules are its requirements.
- **handover:** dead ends, buttons that lead nowhere, rules without a test, open points. It names the screens it could not look at. It says what is missing; ready or not is decided by a person. The full look at a design before the hand-over (accessibility, texts, consistency) is `xnm-review-orchestrator`.
- **compare**, and `build` of a new version: new and changed parts are marked on cover, overview, screens and tables; the list of changes shows the removed ones as well, with the tests to run again. A reason that is not in `why` is written as not recorded, never guessed. How `build` finds the version before and writes the history: `flow-pages.md`.

What changed in the drawn screens themselves (position, size, wording in the design) is not in this file: `xnm-design-baseline` and `xnm-design-change-log`.

## What feeds it
Rules with several conditions: `xnm-business-rules-decision-model`. The life of an object: `xnm-state-machine-model`. Use cases in full: `xnm-use-case-writer`. A long specification with requirement IDs: `xnm-spec-writer`; the flow then names them under `req`. Where one of them exists already, take its IDs and words, do not write a second version.

## Sources
Given, when, then, and a result that can be seen from outside, not a record in a database: [Cucumber, Gherkin reference](https://cucumber.io/docs/gherkin/reference/). A test on each side of a limit is boundary value analysis, one of the black-box techniques of the [ISTQB Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level). The IDs, the pages and the look before the hand-over are our own arrangement.
