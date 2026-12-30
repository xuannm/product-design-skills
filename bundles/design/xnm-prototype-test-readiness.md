# xnm-prototype-test-readiness

> Check a prototype before a user test: every task completable, wrong turns recoverable, content realistic, reset and logging working, nothing private exposed, with a go or no-go. Use the day before sessions start. Not for a first look whether a prototype runs (use xnm-browser-check), planning the study (use xnm-usability-test-plan) or for reviewing the design itself (use xnm-heuristic-evaluation).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Prototype Test Readiness

Use when a prototype is about to meet participants. A prototype that breaks in session one costs a participant, a day and the team's confidence; this check finds what would break while there is still time to fix it or to change the tasks.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-prototype-test-readiness.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
