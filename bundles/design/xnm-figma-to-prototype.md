# xnm-figma-to-prototype

> Build a working HTML prototype people can click through, from a brief, requirements, a screenshot, a technical description or a design in Figma, or change an existing one: real screens, task paths, wrong turns, states, realistic data. Use when something has to be tried, shown or tested with users. Not for deciding what to prototype (use xnm-prototype-plan), building the design inside Figma (use xnm-figma-production), installing it on devices (use xnm-prototype-device-packaging), finding out whether it works (use xnm-browser-check), a website that presents the strategy around it (use xnm-presentation-website) or production code.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Figma to Prototype

Use when an idea, a requirement or a design has to become something people can really operate: type into, scroll, make mistakes in. The result answers a question; it is no product.

**Two ways in.** For a user test follow the process below as it is written, with a design in Figma or without. For everything else (a first idea, a demonstration, a changed screen, a prototype from a PRD, a screenshot or an API) read `references/quick-prototype.md` first: it says what to leave out and how to get to something that can be clicked soon.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-figma-to-prototype.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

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

## File: `references/prototype-shell.md`

# Prototype shell

A starting point for a test prototype in one file. Copy it, replace the screens, keep the instruments. It uses nothing from the network.

How it works:
- Each screen is a `<section data-screen="name">`. `go('name')` shows it and records the change.
- Any element with `data-go="name"` navigates on tap. Any element with `data-out` shows the neutral out-of-scope message.
- `state` holds everything the participant enters. `reset()` clears it and returns to the first screen.
- Moderator controls: triple-tap the top left corner (or press `Shift+I`) to open the info screen, which has `Reset` and `Export log`; with a keyboard, `Shift+R` resets and `Shift+L` exports the log as a JSON file. Export the log before resetting: a reset starts a new log.
- The log records screen changes, taps on named elements, field changes (the field's name and length, never the text) and validation errors.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Prototype</title>
<style>
  :root { --color-surface:#fff; --color-text:#111827; --color-action:#2563eb; --space-4:16px; --radius:10px; }
  * { box-sizing:border-box; }
  html, body { margin:0; height:100%; font:16px/1.5 system-ui, sans-serif; color:var(--color-text); background:var(--color-surface);
               -webkit-tap-highlight-color:transparent; overscroll-behavior:none; }
  section[data-screen] { display:none; min-height:100%; padding:calc(var(--space-4) + env(safe-area-inset-top)) var(--space-4) var(--space-4); }
  section[data-screen].on { display:block; }
  button { font:inherit; min-height:48px; padding:0 20px; border:0; border-radius:var(--radius); background:var(--color-action); color:#fff; }
  input { font:inherit; width:100%; min-height:48px; padding:0 12px; border:1px solid #6b7280; border-radius:var(--radius); }
  .error { color:#b91c1c; }
  #toast { position:fixed; left:16px; right:16px; bottom:calc(16px + env(safe-area-inset-bottom)); padding:12px 16px; border-radius:var(--radius);
           background:#111827; color:#fff; display:none; }
  #corner { position:fixed; top:0; left:0; width:56px; height:56px; z-index:9; }
</style>
</head>
<body>
<div id="corner" aria-hidden="true"></div>

<section data-screen="start">
  <h1>Refund an order</h1>
  <button data-go="reason" data-name="start-refund">Start a refund</button>
  <p><a href="#" data-out data-name="help">Help</a></p>
</section>

<section data-screen="reason">
  <h1>Why are you returning it?</h1>
  <label for="reason">Reason</label>
  <input id="reason" name="reason" autocomplete="off">
  <p class="error" id="reason-error" role="alert"></p>
  <button id="send" data-name="send-refund">Send request</button>
  <p><a href="#" data-go="start" data-name="back">Back</a></p>
</section>

<section data-screen="done">
  <h1>Request sent</h1>
  <p>We will answer within 2 working days.</p>
</section>

<section data-screen="info">
  <h1>Prototype</h1>
  <p id="build"></p>
  <button id="export" data-name="export-log">Export log</button>
  <button id="reset" data-name="reset">Reset</button>
  <p><a href="#" data-go="start" data-name="close-info">Close</a></p>
</section>

<div id="toast" role="status"></div>

<script>
  var BUILD = 'refund-test-a · 2026-01-15';
  var FIRST = 'start';
  var state = {}, log = [], t0 = Date.now(), current = null;

  function record(type, detail) { log.push({ t: Date.now() - t0, screen: current, type: type, detail: detail || '' }); }
  function go(name) {
    var all = document.querySelectorAll('section[data-screen]');
    for (var i = 0; i < all.length; i++) all[i].classList.toggle('on', all[i].getAttribute('data-screen') === name);
    current = name; window.scrollTo(0, 0); record('screen', name);
  }
  function toast(text) {
    var el = document.getElementById('toast'); el.textContent = text; el.style.display = 'block';
    clearTimeout(toast.timer); toast.timer = setTimeout(function () { el.style.display = 'none'; }, 2500);
  }
  function reset() {
    state = {}; record('reset');
    var fields = document.querySelectorAll('input, textarea, select');
    for (var i = 0; i < fields.length; i++) fields[i].value = '';
    var errs = document.querySelectorAll('.error'); for (var j = 0; j < errs.length; j++) errs[j].textContent = '';
    log = []; t0 = Date.now(); go(FIRST);
  }
  function exportLog() {
    var blob = new Blob([JSON.stringify({ build: BUILD, exported: new Date().toISOString(), events: log }, null, 2)], { type: 'application/json' });
    var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'prototype-log-' + Date.now() + '.json';
    document.body.appendChild(a); a.click(); a.remove();
  }

  document.addEventListener('click', function (e) {
    var el = e.target.closest('[data-go], [data-out], [data-name]'); if (!el) return;
    if (el.hasAttribute('data-name')) record('tap', el.getAttribute('data-name'));
    if (el.hasAttribute('data-out')) { e.preventDefault(); toast('Not part of this test'); }
    if (el.hasAttribute('data-go')) { e.preventDefault(); go(el.getAttribute('data-go')); }
  });
  document.addEventListener('change', function (e) {
    if (e.target.name) { state[e.target.name] = e.target.value; record('input', e.target.name + ' · ' + e.target.value.length + ' characters'); }
  });
  document.addEventListener('keydown', function (e) {
    if (!e.shiftKey || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key === 'R') reset(); if (e.key === 'L') exportLog(); if (e.key === 'I') go('info');
  });
  var taps = [];
  document.getElementById('corner').addEventListener('click', function () {
    var now = Date.now(); taps = taps.filter(function (t) { return now - t < 800; }); taps.push(now);
    if (taps.length >= 3) { taps = []; go('info'); }
  });
  document.getElementById('export').addEventListener('click', exportLog);
  document.getElementById('reset').addEventListener('click', reset);

  // screen logic of this prototype
  document.getElementById('send').addEventListener('click', function () {
    var value = document.getElementById('reason').value.trim();
    if (!value) { document.getElementById('reason-error').textContent = 'Tell us why you are returning it'; record('error', 'reason empty'); return; }
    state.reason = value; go('done');
  });

  document.getElementById('build').textContent = 'Build ' + BUILD + ' · this is a prototype for a user test.';
  go(FIRST);
</script>
</body>
</html>
```

Notes:
- On the info screen, `Close` returns to the start without clearing anything; `Reset` clears the state and the log.
- Keep script to plain functions like these, so that anyone on the team can change a screen an hour before a session.
- Embed images as data URIs or inline SVG, so that the file still works when it is sent by itself.

---

## File: `references/quick-prototype.md`

# From an idea to something that can be clicked

Read this when the prototype is not an instrument for a user test. The aim is something people can try soon, and that can be changed later.

## What is asked for
| Word | What it is | Say so when it is handed over |
|---|---|---|
| Exploration | One idea made visible, to talk about | nothing in it is decided |
| Wireframe | Order and flow without a look | the look is no proposal |
| Visual prototype | The look of real screens, few paths | which controls do nothing |
| Interactive prototype | Paths, input, states | what is simulated |
| Demonstration | One story that works every time, with a reset | that it is a demonstration |
| Reference for the build | States and rules complete, with names of the project | what engineering still has to confirm. Never "ready for production" |

Take the smallest one that answers the question. Nothing said: interactive, main path, the states that decide.

## Way
1. **One sentence:** who does what here, and what is the prototype to show? Take it from the material. Ask only if two answers would give two different prototypes.
2. **List what is given:** requirements, limits, texts, tokens, an existing project. What cannot be opened is missing, whatever its name promises. Decisions that were made stay.
3. **The smallest path** that makes the main task work, with one way that goes wrong. Three to seven screens or states are usually enough.
4. **Build it now.** No long specification first. Fill gaps with assumptions that can be taken back, and keep a list of those that change the behaviour.
5. **Open it.** With `xnm-browser-check` if a browser can be driven; otherwise ask the user to open it once, and say that it was not run.
6. **Correct what is broken,** at most three rounds. Then hand over.

## Form
| Given | Build |
|---|---|
| Nothing technical | One HTML file: styles and script inside, no network, no framework |
| An existing project | In its framework, with its components, tokens, names and folders. No new framework, no new package without a yes |
| A changed wish for an existing prototype | In its file. Touch only the screens and states concerned; keep the rest working; run its scenarios again |
| No way to make files or run code | Screens as text or drawings, with what happens on each action. Say that nothing was run |

## From other material
- **A screenshot:** rebuild what can be seen. Behaviour, hidden states, exact sizes and fonts are assumptions.
- **An API, signals or state logic:** keep apart what was asked for and what was confirmed. Every request has: sent, waiting, confirmed, refused, no answer, not reachable. Show success only after it was reported. Mark simulated answers.
- **"Three alternatives":** three ideas of structure or emphasis for the same task and the same content, not three colours. Rules and a check for copies: `xnm-art-direction`.
- **"Nicer, but keep the flow":** steps, texts and rules stay; say what of the look changed and why.

## Work that looks made on purpose
Asked for a direction to choose or for real alternatives in look: `xnm-art-direction`. Asked for an independent critique with corrections: WF-11 of `xnm-design-workflows`. Otherwise build at once; this page is enough.

Start from the task and the design system of the project. Without one, decide a few things and keep to them: one family of type with clear steps, one spacing step, one accent colour, one kind of corner.
- The most important thing is the largest or the first. Everything else is quieter.
- Real content: names, amounts, dates and long words that could occur. Mark invented numbers as examples where somebody could take them for real ones. No "lorem ipsum".
- Habits that make every page look alike, to be used only with a reason: colour gradients, a card around everything, cards in cards, shadows everywhere, rows of numbers nobody asked for, small pictures from the emoji set as icons, explaining text above each part.
- Every control that looks usable does something. What is out of scope answers, or looks switched off and says why.
- Labels, headings and focus that work without a mouse. Text of at least 4.5:1 contrast.

## States and showing them
Include the states the feature can really be in, among: loading, empty, one, many, error, waiting, confirmed, refused, no answer, disabled, selected. Give each an address (`?state=error`) or an event, so that it can be shown and checked.

For a review meeting add a bar that switches states, and only with `?review` in the address. It lies outside the product, looks different from it, and is not in normal pictures. "Start again" always brings back the same beginning.

To try what goes wrong, let all requests go through one small function that reads the address: `?net=slow`, `?net=fail`, `?net=refuse`, `?net=lost` (done, but the answer never comes), `?net=conflict`, `?net=signedout`.
```js
const net = new URLSearchParams(location.search).get('net') || 'ok';
const ask = (what, answer) => new Promise((yes, no) => setTimeout(() => { if (net === 'lost') { done.add(what); return; } if (net === 'ok' || net === 'slow') { done.add(what); yes(answer); } else no(net); }, net === 'slow' ? 4000 : 400));
```
Say in the hand-over that these answers are simulated. A screen that waits needs its own limit for "no answer".

Keep `window.prototypeState` up to date with the state in plain names. Then a scenario can ask for it.

## Nothing real
Payments, orders, messages and saving are simulated. Nothing leaves the page. No real personal data.

## Hand over
The file; what can be tried, in one line; what is simulated or assumed; what was run and seen, and what was not; the next question. For engineering also: scenarios with their results, states that were checked and not checked, known limits. Do not paste a long account of the work.

To go on in another chat, bring the file and its scenarios. The session card of `xnm-design-workflows` names the version, the decisions, what is simulated and what is open.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
