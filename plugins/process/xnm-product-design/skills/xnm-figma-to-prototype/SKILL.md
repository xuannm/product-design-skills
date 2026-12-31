---
name: xnm-figma-to-prototype
description: "Build a working HTML prototype people can click through, from a brief, requirements, a screenshot, a technical description or a Figma design, or change an existing one: real screens, task paths, wrong turns, states, realistic data. Use when something has to be tried, shown or tested with users. Not for what to prototype (xnm-prototype-plan), building inside Figma (xnm-figma-production), installing it on devices (xnm-prototype-device-packaging), whether it works (xnm-browser-check), a website that presents a strategy (xnm-presentation-website) or production code."
user-invocable: false
---

# Figma to Prototype

Use when an idea, a requirement or a design has to become something people can really operate: type into, scroll, make mistakes in. The result answers a question; it is no product.

**Two ways in.** For a user test follow the process below as it is written, with a design in Figma or without. For everything else (a first idea, a demonstration, a changed screen, a prototype from a PRD, a screenshot or an API) read `references/quick-prototype.md` first: it says what to leave out and how to get to something that can be clicked soon.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-figma-to-prototype.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Must be loaded, and shown
Naming a skill is not loading it, and a script of one's own does not replace it. Load each at its moment, **before** the action, and hand over this table filled in. A line that did not run says "not run" with the reason; without the table the work is not called done.

| Load | When | Ran? | What came out |
|---|---|---|---|
| `html-page.md` in the references of `xnm-presentation-website` | before the first line of HTML | | the purpose in one sentence |
| `xnm-visual-hierarchy-design` | before a screen that no design shows, or that is arranged anew | | what is seen first |
| `xnm-browser-check` | before the first test in a browser | | scenarios passed of all, sizes |
| `critique.md` of `xnm-visual-design-review` | before it goes out, on pictures of a wide, a middle and a small window | | what was corrected |
| `xnm-prototype-test-readiness` | for a study, before the hand-over | | go, go with workarounds, no-go |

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
5. **Build one self-contained file,** from a copy of `references/prototype-shell.html`, by `references/prototype-shell.md`: HTML, styles and script in one file, images embedded, no network requests, no framework needed. Design variables become CSS custom properties with the same names. Screens are sections shown one at a time; state is held in memory.
6. **Make it behave like the real thing where the question depends on it:** real text entry with the right keyboard, validation with the designed messages, scrolling and fixed bars, the designed loading delay where waiting is part of the experience, and the platform's back behaviour. The design names a sound or a vibration: read `references/sound-haptic.md` and build it. It names none: leave it out without a word.
7. **Fill in the study, not only the screens.** The shell opens with the plan: topic, why, what is decided and by whom, questions, method and its reason, who takes part, measures with their aim, words before and after, limits. Take it from `xnm-usability-test-plan` or from the user; what is not known stays empty and is named, never invented. Each situation is a switch that shows all its values, the present one, and what will be seen.
   **The instruments are in the shell;** keep them, and keep them off the participant's screen:
   | Instrument | Behaviour |
   |---|---|
   | Reset | A gesture or key the moderator knows returns to the start and clears all state |
   | Task start | The moderator can jump to the start state of each task |
   | Log | Every screen change, tap, input and error with a timestamp, kept on the device and exportable as a file |
   | Version | Build name and date shown on a hidden info screen |
   The log records what was done, not who did it: no names, no typed personal data.
8. **Check against the design** frame by frame at the test device's size: layout, text, colour, states. List every deliberate difference. Where a picture of the page can be taken, look at it once as a critic, large and small window (`critique.md` in the references of `xnm-visual-design-review`): correct what is serious, look again, at most two rounds, and keep the better version, not the later one. A screen that no design shows is composed with `xnm-visual-hierarchy-design` first.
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
| FTP-11 | The study can be read from the page itself: why, what is decided, questions, method, people, measures, limits; gaps are shown as gaps |
| FTP-12 | With room, tasks, prototype and controls stand side by side and stay open; nothing covers the prototype |
| FTP-13 | The researcher sees which task, screen and situation hold now, and what a press will do |
| FTP-15 | Sound and vibration are there if and only if the design asks for them; then each named moment has its cue, is also seen, and stands in the log: `references/sound-haptic.md` |
| FTP-14 | One theme through the flow, chosen from the scene (a breakfast order is no night screen); the other theme only as marked pairs |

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
## Skills loaded: table above, filled in
## Study: why · decision · questions · method · people · measures · limits, or what is not decided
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
