# xnm-microinteraction-design

> Design one small interaction in detail: its trigger, rules, feedback, and what changes on repeat use. Use for a toggle, a like, pull to refresh, a password field, a save indicator and similar single-purpose moments. Not for a whole task (xnm-interaction-flow-design) or for durations and easing alone (xnm-motion-design-spec).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Microinteraction Design

Use when one small moment (turning a setting on, saving, reacting, refreshing) deserves to be designed on purpose. A product is felt through these moments; each does one thing.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-microinteraction-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and nothing nobody asked for. The template is for a report asked for or shared, without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Inputs
- The moment: what the user wants to do, and how often they do it (once, daily, hundreds of times a day).
- The component it lives in and the platform conventions for it.
- What the system knows at that moment (state, history, context) that could save the user effort.

## Process
1. **Name the single job** in one sentence. If it needs "and", split it.
2. **Design the trigger.**
   | Kind | Design |
   |---|---|
   | Started by the user | A control that looks operable, placed where the need arises; the more frequent, the more visible |
   | Started by the system | The condition that starts it, how often at most, and how the user stops it |
   Show information in the trigger itself when it saves a step (an unread count on the icon).
3. **Write the rules.** What happens, in what order; what is allowed; limits; what happens at the limits; what happens when it is interrupted or repeated quickly. Use what is already known to remove choices: last value, time, location, the most likely option.
4. **Design the feedback** so that the user knows what happened without reading more than they must:
   | Feedback tells | Example |
   |---|---|
   | The action was received | Pressed state within 0.1 s |
   | What state it is in now | Switch position plus label; "Saved" beside the title |
   | A rule was hit | Character counter turning to a warning at the limit |
   | It failed | Reverts, says why, offers retry |
   Use the least intrusive channel that works: visual first, then haptic, then sound. Never sound alone.
5. **Design for repetition.** The first time may explain; the hundredth must be fast and quiet. Decide what shortens, what is remembered, and whether an advanced shortcut appears.
6. **Check the edges:** double activation, activation during loading, loss of connection midway, the opposite action sent immediately after, use with keyboard and with a screen reader.
   It feels abrupt, or can be turned back or refused while it moves: `references/changing-state.md`.
7. **Specify** in a state table, so that it can be built and tested.

## Rules
| Code | Rule |
|---|---|
| MIC-01 | The microinteraction does one job, stated in one sentence |
| MIC-02 | A control that takes effect immediately shows its new state immediately and in more than colour |
| MIC-03 | The system does not ask for what it already knows or can sensibly default |
| MIC-04 | Feedback is proportionate: routine success is quiet, failure is clear |
| MIC-05 | Rapid repeats and the opposite action in quick succession leave the state the user last chose |
| MIC-06 | Anything delightful on first use does not slow the hundredth use |
| MIC-07 | Every state is reachable and announced with keyboard and assistive technology |
| MIC-08 | A system-started microinteraction has a frequency limit and a way to turn it off |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Job | "Favourite, share and add to list" in one control | "Save this item for later" |
| Toggle | Switch plus a separate Save button | Switch applies at once, label confirms "Notifications on"; reverts with a reason if it fails |
| Saving | Modal "Saved! OK" each time | Quiet "Saved" beside the title; "Saving…" while in progress; a clear message only on failure |
| Password | Rules shown only after a failed submit | Rules listed, each ticks as it is met; show-password control |
| Repetition | Celebration animation of 2 s on every completed item | Small tick at once; a fuller moment only at a milestone |

## Output
```
# Microinteraction – <name> – <date>
## Job (one sentence) and frequency
## Trigger: kind · control or condition · what it shows before use
## Rules: sequence · limits · defaults taken from context
## State table: state · what the user sees / hears / feels · how it is announced · transitions out
## Repeat use: what changes after the first time
## Edge cases and their behaviour
```

---

## File: `references/changing-state.md`

# When a change is broken off

Settle these for every change one can see running. Durations and curves: `xnm-motion-design-spec`.

| Meanwhile | Right |
|---|---|
| turned back half-way | goes back from where it stands, in less time |
| another target is chosen | goes on from place and speed, no jump to the end first |
| pressed again, many times | the last choice wins; steps are not queued |
| released from a drag | keeps the speed of the hand, then settles, or returns if short of the threshold |
| refused by the service | returns the same way, the reason stands at the control |
| new data under the finger | nothing moves that is about to be pressed |

- The state, and what assistive technology is told, changes at once and once; the picture catches up.
- What is the same before and after keeps place and size: "Save", "Saving", "Saved" have one width.
- Building: CSS transitions go on from the present value, keyframes begin again; a spring keeps the speed, a fixed curve does not.
- Look at it running: turn it back at a third, press five times fast, let it fail.

Sources: https://www.w3.org/TR/css-transitions, part 3; Apple, "Animate with springs", https://developer.apple.com/wwdc23/10158. The rest is our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
