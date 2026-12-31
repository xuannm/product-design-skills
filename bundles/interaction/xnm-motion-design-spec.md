# xnm-motion-design-spec

> Specify motion in an interface: what moves, why, duration, easing, order, and the reduced-motion version, as tokens and a table developers can build from. Use when a product needs motion rules or a transition needs a spec. Not for the logic of a small interaction (xnm-microinteraction-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Motion Design Spec

Use when motion must be designed and handed over, not improvised. Motion earns its place when it explains: where something came from, where it went, what changed, what is related. Motion that explains nothing is delay.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-motion-design-spec.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Inputs
- The transitions or components concerned; recordings or prototypes if they exist.
- Platforms and their conventions; performance limits of the weakest target device.
- The agreed direction for motion, if there is one. Whether something should move at all, and in which manner for this brand and beside these pictures: `imagery-and-motion.md` in the references of `xnm-art-direction`.

## Process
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
3. **Choose easing** by what the element does:
   | Movement | Easing | Typical curve |
   |---|---|---|
   | Enters the screen | Decelerate (ease-out) | `cubic-bezier(0, 0, 0.2, 1)` |
   | Leaves the screen | Accelerate (ease-in) | `cubic-bezier(0.4, 0, 1, 1)` |
   | Moves within the screen | Standard (ease-in-out) | `cubic-bezier(0.4, 0, 0.2, 1)` |
   | Opacity or colour only | Linear | `linear` |
   Use springs where the platform offers them and the element follows a finger. Bounce and overshoot only where the brand character asks for it, never on error or on anything urgent.
4. **Choreograph.** One focal movement at a time. Related elements move together; a list may stagger by 20 to 40 ms per item, capped so that the whole takes no longer than `slow`. Outgoing content leaves before incoming content arrives, or they cross-fade.
   Say for each movement what happens when it is broken off, turned round half-way or started again: from where it is, never from the beginning; the control answers during the movement. The cases, and what to build them with: `changing-state.md` in the references of `xnm-microinteraction-design`. Values are recommendations until they ran on a device.
5. **Design the reduced-motion version** for people who ask their system for less motion: replace movement, scaling and parallax with a short fade or an instant change; keep feedback and state changes visible. Anything that moves for more than 5 seconds on its own can be paused.
6. **Protect performance.** Animate position, scale, rotation and opacity; avoid animating layout. A motion that cannot hold the display's frame rate on the weakest target device is simplified.
7. **Write the spec table** and name tokens, so that the same values are used everywhere.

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

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study, with author, year and link), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). A Judgement value is a starting point to adjust; a Standard value is not.

| Number | Label | Source |
|---|---|---|
| Feedback to a press within 100 ms | Research | Miller, R. B. (1968), Response time in man-computer conversational transactions, https://doi.org/10.1145/1476589.1476628; Card, S. K., Robertson, G. G., Mackinlay, J. D. (1991), The information visualizer, an information workspace, https://doi.org/10.1145/108844.108874 (the 0.1 s limit) |
| Duration scale: 0 to 100, 100 to 200, 200 to 300, 300 to 500 ms; leaving about three quarters of entering; nothing awaited over 500 ms | Judgement | Design experience, in line with the duration ranges of platform motion guidance (Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value)) |
| Easing curves `cubic-bezier(0, 0, 0.2, 1)`, `(0.4, 0, 1, 1)`, `(0.4, 0, 0.2, 1)` | Platform | Standard easing set of Material Design; Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value) |
| Stagger 20 to 40 ms per item | Judgement | Design experience |
| No more than three flashes in one second | Standard | WCAG 2.2, 2.3.2 Three Flashes, level AAA (stricter than 2.3.1, level A), https://www.w3.org/TR/WCAG22/ |
| Motion that starts on its own and lasts over 5 seconds can be paused, stopped or hidden | Standard | WCAG 2.2, 2.2.2 Pause, Stop, Hide, level A |
| A reduced-motion version for every movement | Standard | WCAG 2.2, 2.3.3 Animation from Interactions, level AAA; treated here as required |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Purpose | Everything fades and slides "to feel modern" | The sheet rises from the button that opened it and returns to it |
| Duration | 800 ms dialog on every open | 250 ms in, 200 ms out |
| Easing | Linear slide that looks mechanical | Decelerate in, accelerate out |
| Choreography | Twelve list items each bounce in turn for 2 s | Items fade up with a 30 ms stagger, done in 300 ms |
| Reduced motion | Not considered; parallax still runs | Movement replaced by a 150 ms fade; state changes remain visible |
| Spec | "Make it smooth" | Table with element, property, from, to, duration token, easing token, delay, reduced-motion value |

## Output
```
# Motion spec – <product or flow> – <date>
## Motion character (three words) and where motion is not used
## Tokens: durations · easings · stagger
## Spec table: element · trigger · purpose · property · from → to · duration · easing · delay · reduced-motion version
## Choreography notes per transition
## Performance notes and the weakest target device
## Open questions
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
