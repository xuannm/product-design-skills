# xnm-prototype-test-readiness

> Check a prototype before a user test: every task completable, wrong turns recoverable, content realistic, reset and logging working, nothing private exposed, with a go or no-go. Use the day before sessions start. Not for a first look whether a prototype runs (xnm-browser-check), planning the study (xnm-usability-test-plan) or for reviewing the design itself (xnm-heuristic-evaluation).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Prototype Test Readiness

Use when a prototype is about to meet participants. A prototype that breaks in session one costs a participant, a day and the team's confidence; this check finds what would break while there is still time to fix it or to change the tasks.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-prototype-test-readiness.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The prototype, on the device it will be tested on.
- The test plan: tasks, start state and success criterion of each, and what is measured.
- The list of what the prototype fakes, if there is one.

## Process
1. **Walk every task as the plan says,** on the test device, from the stated start state to success. Record time and any hesitation of your own: if the checker stumbles, the task wording or the prototype needs a look.
2. **Walk the wrong turns.** For each task, take the three most likely wrong first taps and a wrong entry in each field. Each must lead somewhere sensible and back.
   Where a browser can be driven, let `xnm-browser-check` run the tasks and wrong turns as scenarios first: it finds what is broken in minutes and leaves you the questions only a person can judge. It does not replace the walk on the test device.
3. **Tap everything visible** on the screens the tasks reach. Out-of-scope controls must answer, not stay silent.
4. **Run the checklist:**
   | # | Check | Pass when |
   |---|---|---|
   | 1 | Tasks | Every task reaches its success state without help |
   | 2 | Start states | The moderator can put the prototype in the start state of each task in seconds |
   | 3 | Wrong turns | No dead end; Back works everywhere it is shown |
   | 4 | Dead taps | Every visible control responds |
   | 5 | Content | Realistic, consistent between screens (names, amounts, dates), no placeholder text |
   | 6 | Leading cues | Nothing in the prototype gives a task away: no highlighted hot-spots, no label that repeats the task wording |
   | 7 | Fidelity | Even across the screens of a task; no rough screen in a polished path |
   | 8 | Input | Fields accept typing with the right keyboard; the keyboard does not cover the field or the main button |
   | 9 | States | Loading, empty and error states the tasks can reach are present |
   | 10 | Reset | One action returns to a clean state; nothing of the last participant remains |
   | 11 | Log and recording | Events are logged with times; the log exports; the recording captures screen and, if planned, voice |
   | 12 | Measures | Everything the plan measures can be observed or is logged (success, time, errors, path) |
   | 13 | Offline | Works with the network off, unless the plan needs the network |
   | 14 | Interruptions | No notification, update, browser bar or system dialog appears |
   | 15 | Privacy | No real personal data, credentials or internal addresses; nothing confidential beyond what participants may see |
   | 16 | Accessibility of the session | Text size, contrast and target size are usable for the recruited participants, including any who use assistive settings |
   | 17 | Version | Build name visible to the moderator and written in the plan |
   | 18 | Fallback | A second device or a link is ready if this one fails |
5. **Grade each failure:**
   | Grade | Meaning | Action |
   |---|---|---|
   | Blocker | A task cannot be done, data would be lost, or something private is exposed | Fix before any session |
   | Workaround | The moderator can step in with a prepared line | Write the line into the guide; fix if time allows |
   | Note | Cosmetic, off the task paths | Record; tell observers |
6. **Decide:** go, go with the listed workarounds, or no-go. When the prototype cannot be fixed in time, change or drop the task, never the honesty of the result.
7. **Brief the moderator:** what is faked, the prepared lines for known gaps, how to reset and export, what to do if it crashes.
8. **Run one pilot session** with a person outside the team and repeat the checks it touches.

## Rules
| Code | Rule |
|---|---|
| PTR-01 | The check is done on the test device, in the delivery form participants will use |
| PTR-02 | Every task in the plan is walked from its start state to its success state |
| PTR-03 | Likely wrong turns are walked, and none ends in a dead end |
| PTR-04 | The prototype holds no real personal data and nothing participants may not see |
| PTR-05 | Reset leaves no trace of the previous participant |
| PTR-06 | Everything the plan measures is observable or logged |
| PTR-07 | Known gaps have a prepared, neutral moderator line that does not lead the participant |
| PTR-08 | A blocker stops the sessions or removes the task; it is never hidden from the findings |
| PTR-09 | A pilot session takes place before the first real session |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Where | Checked in a desktop browser | Checked on the lab tablet, installed, network off |
| Paths | Only the happy path clicked | Each task, three wrong first taps, one wrong entry per field |
| Leading | The only tappable button glows | Every visible control responds; none is highlighted |
| Content | "John Doe" pays 0.00 on one screen and 49.00 on the next | One invented customer and order, consistent throughout |
| Gap | The moderator improvises "oh, that does not work" | Guide line: "That part is not built yet. What would you expect to happen?" |
| Decision | "It mostly works" | "Go with 2 workarounds; task 4 dropped because checkout cannot be completed" |
| Pilot | First participant is the pilot | A colleague outside the team the day before |

## Output
```
# Prototype readiness – <build> – <date> – checked on <device>
## Decision: go / go with workarounds / no-go
## Task walk: task · start state · reached success? · time · remarks
## Wrong turns tried and results
## Checklist: # · check · pass / fail · grade · remark
## Blockers and who fixes them by when
## Workarounds and the moderator's lines
## What is faked (for moderator and observers)
## Reset, export and crash procedure
## Pilot: when, with whom, what changed
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
