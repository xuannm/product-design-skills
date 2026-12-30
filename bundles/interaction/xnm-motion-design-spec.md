# xnm-motion-design-spec

> Specify motion in an interface: what moves, why, duration, easing, order, and the reduced-motion version, as tokens and a table developers can build from. Use when a product needs motion rules or a transition needs a spec. Not for the logic of a small interaction (use xnm-microinteraction-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Motion Design Spec

Use when motion must be designed and handed over, not improvised. Motion earns its place when it explains: where something came from, where it went, what changed, what is related. Motion that explains nothing is delay.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-motion-design-spec.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Inputs
- The transitions or components concerned; recordings or prototypes if they exist.
- Platforms and their conventions; performance limits of the weakest target device.
- Brand character in a few words (calm, precise, lively), if motion should express it.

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
   Say for each movement what happens when it is broken off, turned round half-way or started again: from where it is, never from the beginning; the control answers during the movement. Values are recommendations until they ran on a device.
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
