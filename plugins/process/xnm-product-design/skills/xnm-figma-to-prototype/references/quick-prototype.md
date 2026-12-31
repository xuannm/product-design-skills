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
4. **Build it now.** No long specification first, only the three lines of part 2 in `visual-gate.md` of `xnm-visual-design-review` (Quick: they are enough). Fill gaps with assumptions that can be taken back, and keep a list of those that change the behaviour.
5. **Open it.** With `xnm-browser-check` if a browser can be driven; otherwise ask the user to open it once, and say that it was not run.
6. **Correct what is broken,** at most three rounds.
7. **Look at it:** the gate, part 3 of the same page, one round. That it works does not say that it looks right. Then hand over.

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
How every page works (purpose, room, windows, controls; its house look is for reports, not for the product): `html-page.md` in the references of `xnm-presentation-website`. A demonstration for others, or anything that will be tried with people: take the shell, `prototype-shell.md`.

How much direction and critique the job needs: part 1 of `visual-gate.md` of `xnm-visual-design-review`.

Start from the task and the design system of the project. Without one, decide a few things and keep to them: one family of type with clear steps, one spacing step, one accent colour, one kind of corner.
- The most important thing is the largest or the first. Everything else is quieter.
- Real content: names, amounts, dates and long words that could occur. Mark invented numbers as examples where somebody could take them for real ones. No "lorem ipsum".
- Habits that make every page look alike, to be used only with a reason: colour gradients, a card around everything, cards in cards, shadows everywhere, rows of numbers nobody asked for, small pictures from the emoji set as icons, explaining text above each part.
- Every control that looks usable does something. What is out of scope answers, or looks switched off and says why.
- Labels, headings and focus that work without a mouse. Text of at least 4.5:1 contrast.
- What the browser draws belongs to the page: `color-scheme` for its theme, `accent-color` from its main colour, fields in its typeface. Selection, scrollbar, underline: "What the browser draws" in `finish.md` of `xnm-visual-hierarchy-design`.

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
The file; what can be tried, in one line; what is simulated or assumed; what was run and seen, the gate in one line, and what was not checked; the next question. For engineering also: scenarios with their results, states that were checked and not checked, known limits. Do not paste a long account of the work.

To go on in another chat, bring the file and its scenarios. The session card of `xnm-design-workflows` names the version, the decisions, what is simulated and what is open.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
