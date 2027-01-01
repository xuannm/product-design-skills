---
name: xnm-motion-design-spec
description: "Specify motion in an interface: what moves, why, duration, easing, order, and the reduced-motion version, as tokens and a table developers can build from. Use when a product needs motion rules or a transition needs a spec. Not for the logic of a small interaction (xnm-microinteraction-design)."
user-invocable: false
---

# Motion Design Spec

Use when motion must be designed and handed over, not improvised. Motion earns its place when it explains: where something came from, where it went, what changed, what is related. Motion that explains nothing is delay.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-motion-design-spec.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## Inputs
- The transitions or components concerned; recordings or prototypes if they exist.
- Platforms and their conventions; performance limits of the weakest target device.
- The agreed direction for motion, if there is one. Whether something should move at all, and in which manner for this brand and beside these pictures: `imagery-and-motion.md` in the references of `xnm-art-direction`.

## Process
Told that something is slow, jumps or feels wrong: the cause comes first, as likely until seen, with the check that shows it (film it at a tenth of the speed; the platform's frame tool).
   | They say | Look for |
   |---|---|
   | sluggish | work or a request before the first frame; a curve that starts slowly; too long; content that waits for the movement to end |
   | jumps | starts from the beginning when turned round or caught; two animations on one value; text, pictures or the keyboard arrive and change the height on the way |
   | stutters | place or size moved by left, width, height or margin instead of transform; shadow or blur animated; the page behind drawn anew with every step; only on weak devices |
1. **Give each motion a purpose** from this list, or remove it:
   | Purpose | Example |
   |---|---|
   | Orientation | A panel slides in from the side it will leave by |
   | Continuity | A card grows into its detail view |
   | Feedback | A button responds to press |
   | Attention | A new item appears in a list with a short highlight |
   | State change | A switch moves; a loader becomes a tick |
   | Relationship | Children move with their parent; items reorder to show the new rank |
2. **Set durations** by the distance travelled and the size of the element, from a small scale of tokens:
   | Token | Duration | Use |
   |---|---|---|
   | `instant` | 0 to 100 ms | Press, hover, colour change |
   | `fast` | 100 to 200 ms | Small elements: switch, checkbox, tooltip, fade |
   | `base` | 200 to 300 ms | Menus, dialogs, cards expanding |
   | `slow` | 300 to 500 ms | Full-screen transitions, large panels |
   Leaving is faster than entering (about three quarters). Larger screens and longer distances take the upper end. Nothing a user must wait for exceeds 500 ms.
3. **Spring or curve,** for each movement, by this question: can a finger hold it, or can its target change on the way? Yes: a spring, which goes on with the speed it has. No, or the web without a motion library: a curve with a duration. The product's own system first; the platform's second; the values here last.
   **Spring:** stiffness and damping ratio, never a duration; beside them the time it takes, as reckoned. Movement and size may have a little bounce, colour and opacity none. Values of Material 3, how they read on iOS and as CSS, letting go of a drag: `references/springs.md`.
   **Curve** by what the element does:
   | Movement | Easing | Typical curve |
   |---|---|---|
   | Enters the screen | Decelerate (ease-out) | `cubic-bezier(0, 0, 0, 1)` |
   | Leaves the screen | Accelerate (ease-in) | `cubic-bezier(0.3, 0, 1, 1)` |
   | Moves within the screen | Standard (ease-in-out) | `cubic-bezier(0.2, 0, 0, 1)` |
   | Opacity or colour only | Linear | `linear` |
   These are the standard set of Material 3. `(0, 0, 0.2, 1)`, `(0.4, 0, 1, 1)` and `(0.4, 0, 0.2, 1)` are its older set, now named legacy: keep them in a product that has them, choose them for nothing new. Overshoot only where the brand character asks for it, never on error or on anything urgent.
4. **Choreograph.** One focal movement at a time. Related elements move together; a list may stagger by 20 to 40 ms per item, capped so that the whole takes no longer than `slow`. Outgoing content leaves before incoming content arrives, or they cross-fade.
   What belongs to a moving thing is tied to its place, not to a clock of its own: the dimming follows how far the sheet is open, also under the finger.
   Say for each movement what happens when it is broken off, turned round or started again: from where it is, never from the beginning; the control answers meanwhile (`changing-state.md` of `xnm-microinteraction-design`). Values are recommendations until they ran on a device.
5. **Design the reduced-motion version** for people who ask their system for less motion: replace movement, scaling and parallax with a short fade or an instant change; keep feedback and state changes visible. Anything that moves for more than 5 seconds on its own can be paused.
6. **Protect performance.** Animate position, scale, rotation and opacity; avoid animating layout. A motion that cannot hold the display's frame rate on the weakest target device is simplified.
7. **Write the spec table** and name tokens, so that the same values are used everywhere. Developers asked: each value also as the line they type on their platform. Where a part of the system (sheet, dialog, page change) already moves, say "keep it" and give values only for what is built. A whole one, from the trigger to the way back: `references/example.md`.

## Rules
| Code | Rule |
|---|---|
| MTN-01 | Every motion has a stated purpose from the list; decorative motion on a task path is removed |
| MTN-02 | Durations and easings come from the token scale; no one-off values |
| MTN-03 | No transition the user must wait through exceeds 500 ms; feedback to a press starts within 100 ms |
| MTN-04 | Motion never blocks input: the user can act or interrupt before it ends |
| MTN-05 | A reduced-motion version exists for every movement and is specified, not left to chance (WCAG 2.2, 2.3.3 Animation from Interactions, level AAA; treated here as required) |
| MTN-06 | Nothing flashes more than three times in one second, whatever its size or brightness (WCAG 2.2, 2.3.2 Three Flashes, level AAA). This is stricter than 2.3.1 at level A, which still allows flashing below the general and red flash thresholds |
| MTN-07 | Motion that starts on its own, lasts over 5 seconds and runs beside other content can be paused, stopped or hidden (WCAG 2.2, 2.2.2 Pause, Stop, Hide, level A) |
| MTN-08 | Entering and leaving follow one spatial model, so that things return where they came from |
| MTN-09 | Meaning carried by motion is also carried without it (text, state, position) |
| MTN-10 | What a finger can hold says: what it follows one to one, from which distance or speed letting go decides, which speed the spring takes over, and how the same is done without the gesture |

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study, with author, year and link), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). A Judgement value is a starting point to adjust; a Standard value is not.

| Number | Label | Source |
|---|---|---|
| Feedback to a press within 100 ms | Research | Miller, R. B. (1968), Response time in man-computer conversational transactions, https://doi.org/10.1145/1476589.1476628; Card, S. K., Robertson, G. G., Mackinlay, J. D. (1991), The information visualizer, an information workspace, https://doi.org/10.1145/108844.108874 (the 0.1 s limit) |
| Duration scale: 0 to 100, 100 to 200, 200 to 300, 300 to 500 ms; leaving about three quarters of entering; nothing awaited over 500 ms | Judgement | Design experience, in line with the duration ranges of platform motion guidance (Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value)) |
| Easing curves `cubic-bezier(0, 0, 0, 1)`, `(0.3, 0, 1, 1)`, `(0.2, 0, 0, 1)`, and which are legacy | Platform | Material 3, tokens `md.sys.motion.easing` in the source of Material Web, https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-motion.scss (read January 2027) |
| Springs | Platform | with their sources in `references/springs.md` |
| Stagger 20 to 40 ms per item | Judgement | Design experience |
| No more than three flashes in one second | Standard | WCAG 2.2, 2.3.2 Three Flashes, level AAA (stricter than 2.3.1, level A), https://www.w3.org/TR/WCAG22/ |
| Motion that starts on its own and lasts over 5 seconds can be paused, stopped or hidden | Standard | WCAG 2.2, 2.2.2 Pause, Stop, Hide, level A |
| A reduced-motion version for every movement | Standard | WCAG 2.2, 2.3.3 Animation from Interactions, level AAA; treated here as required |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Purpose | Everything fades and slides "to feel modern" | The sheet rises from the button that opened it and returns to it |
| Duration | 800 ms dialog on every open | 250 ms in, 200 ms out |
| Easing | Linear slide | Decelerate in, accelerate out |
| Spring | "Spring, 300 ms, a bit bouncy" | Stiffness 700, damping ratio 0.9, starts with the speed of the finger; at rest after about 0.2 s |
| Choreography | Twelve list items each bounce in turn for 2 s | Items fade up with a 30 ms stagger, done in 300 ms |
| Reduced motion | Parallax still runs | Movement replaced by a 150 ms fade; state changes remain visible |
| Spec | "Make it smooth" | Table with element, property, from, to, duration token, easing token, delay, reduced-motion value |

## Output
```
# Motion spec – <product or flow> – <date>
## Motion character (three words) and where motion is not used
## Tokens: springs (stiffness, damping ratio) · durations · easings · stagger
## Spec table: element · trigger · purpose · property · from → to · spring, or duration and easing · delay · broken off · reduced-motion version
## Gestures: follows · decides at · speed taken over · the way without the gesture
## Choreography notes per transition
## Performance notes and the weakest target device
## Open questions
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
