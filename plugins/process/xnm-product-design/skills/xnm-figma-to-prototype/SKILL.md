---
name: xnm-figma-to-prototype
description: "Build a working HTML prototype people can click through, from a brief, requirements, a screenshot, a technical description or a design in Figma, or change an existing one: real screens, task paths, wrong turns, states, realistic data. Use when something has to be tried, shown or tested with users. Not for deciding what to prototype (use xnm-prototype-plan), building the design inside Figma (use xnm-figma-production), installing it on devices (use xnm-prototype-device-packaging), finding out whether it works (use xnm-browser-check), a website that presents the strategy around it (use xnm-presentation-website) or production code."
user-invocable: false
---

# Figma to Prototype

Use when an idea, a requirement or a design has to become something people can really operate: type into, scroll, make mistakes in. The result answers a question; it is no product.

**Two ways in.** For a user test follow the process below as it is written, with a design in Figma or without. For everything else (a first idea, a demonstration, a changed screen, a prototype from a PRD, a screenshot or an API) read `references/quick-prototype.md` first: it says what to leave out and how to get to something that can be clicked soon.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-figma-to-prototype.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending a person lands somewhere and sees there how it stands, as far as that is confirmed: on its way, done, refused, not known. The earlier place is as it was, and there is a way on. That a request was accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. Nobody has to ask for this, nor for the unusual cases. If what is entered or recorded tells something about a person that others must not learn, the design itself answers it (who can see or hear it, what stays on the device, who gets it), not only a note at the end. Before the result goes out, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the few that matter here, usually three to seven, into the result: as a variant, a working state or a short note, not as another screen for each. Say what a service would have to offer for it, and invent nothing it does not. A first idea gets the most important two or three in one line. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- What it is built from: the Figma file or frames (a link with a Figma connection, or exported images), requirements, a brief, a technical description, or an existing prototype or project.
- The prototype plan and the test tasks: which question the prototype answers and what each task's success looks like. Without them, ask for the tasks first; see `xnm-prototype-plan` and `xnm-usability-test-plan`.
- The device and browser of the test, and whether there will be a network connection.
- Realistic content and data; never real personal data.

## Process
1. **Decide whether to build at all.**
   | The test needs | Use |
   |---|---|
   | Tapping through fixed screens | Figma's own prototype; stop here |
   | Typing, validation, lists that filter or scroll with real data, conditional paths, timing, device features | An HTML prototype, this skill |
   | Real back-end behaviour or performance | A coded build by engineers; out of scope |
2. **Read the design.** From Figma collect, for the frames in scope: the frame list and sizes, the flow connections, components and their variants, text, colour, type and spacing variables, images and icons. Record the node ID of every frame, so that each prototype screen can be traced to its source.
3. **Write the screen map** before any code: every screen and state the tasks can reach, what moves between them, and which design frame each comes from. Mark what the design does not show (error, empty, loading, keyboard open) and ask the designer or state the assumption.
4. **Set the scope from the tasks:**
   | Part | Build |
   |---|---|
   | The main path of each task | Fully, with real content |
   | Likely wrong turns | Enough that the participant can go wrong and recover |
   | Everything else visible | Present, and answering with a neutral "Not part of this test" message, never a dead tap |
5. **Build one self-contained file,** starting from `references/prototype-shell.md`: HTML, styles and script in one file, images embedded, no network requests, no framework needed. Design variables become CSS custom properties with the same names. Screens are sections shown one at a time; state is held in memory.
6. **Make it behave like the real thing where the question depends on it:** real text entry with the right keyboard, validation with the designed messages, scrolling and fixed bars, the designed loading delay where waiting is part of the experience, and the platform's back behaviour.
7. **Add the test instruments,** hidden from the participant:
   | Instrument | Behaviour |
   |---|---|
   | Reset | A gesture or key the moderator knows returns to the start and clears all state |
   | Task start | The moderator can jump to the start state of each task |
   | Log | Every screen change, tap, input and error with a timestamp, kept on the device and exportable as a file |
   | Version | Build name and date shown on a hidden info screen |
   The log records what was done, not who did it: no names, no typed personal data.
8. **Check against the design** frame by frame at the test device's size: layout, text, colour, states. List every deliberate difference. Where a picture of the page can be taken, look at it once as a critic, large and small window (`critique.md` in the references of `xnm-visual-design-review`): correct what is serious, look again, at most two rounds, and keep the better version, not the later one.
9. **Walk every task** from start to success and through each wrong turn, on the target device. Where a browser can be driven, write the walks as scenarios and let `xnm-browser-check` run them at the sizes of the test. Then run `xnm-prototype-test-readiness`.
10. **Hand over** the file, the screen map, the list of what is faked and how, and the known limits to tell participants.

## Rules
| Code | Rule |
|---|---|
| FTP-01 | Every prototype screen is traced to a design frame, or marked as an assumption that the designer has seen |
| FTP-02 | The prototype is one file that works with no network connection |
| FTP-03 | Every task can be completed, and each likely wrong turn has a way back |
| FTP-04 | No visible control is a dead tap: out-of-scope controls answer with a neutral message |
| FTP-05 | Content is realistic and consistent across screens; no placeholder text, no real personal data |
| FTP-06 | A moderator can reset to a clean state in one action, without reloading or reinstalling |
| FTP-07 | Interactions are logged with timestamps and can be exported; the log holds no personal data |
| FTP-08 | Faked behaviour is listed, so that nobody mistakes the prototype's behaviour for a decision |
| FTP-09 | Differences from the design are deliberate and listed |
| FTP-10 | The prototype is labelled as a prototype inside its info screen and is not reused as production code |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Choice | Coding a prototype for a test of five fixed screens | Figma's prototype for that; code only where typing and data matter |
| Scope | Every screen of the app, half finished | Three tasks complete, with their wrong turns; the rest answers "Not part of this test" |
| Content | "Lorem ipsum", "User Name", 0.00 | A consistent invented customer, order and prices across all screens |
| Dead ends | A wrong tap does nothing and the participant is stuck | The wrong screen opens and Back works |
| Between sessions | The moderator clears the browser and reloads | Triple-tap in a corner returns to the start with clean state |
| Evidence | Notes from memory | A log: screen, action, time, errors, exported after each session |
| Honesty | Stakeholders assume the search really works | Hand-over lists: search returns a fixed set for three queries |

## Output
```
# Prototype – <concept> – build <name> – <date>
## Question and tasks it supports
## Screen map: screen or state · design frame (node ID) · how it is reached · assumption?
## Scope: built fully · wrong turns · out of scope
## What is faked, and how
## Differences from the design, with reasons
## Test instruments: reset · task start · log export · info screen
## Checked on: device, browser, size
## Known limits to tell participants
## Files
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
