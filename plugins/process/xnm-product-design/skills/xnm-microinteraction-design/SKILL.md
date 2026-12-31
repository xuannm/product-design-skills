---
name: xnm-microinteraction-design
description: "Design one small interaction in detail: its trigger, rules, feedback, and what changes on repeat use. Use for a toggle, a like, pull to refresh, a password field, a save indicator and similar single-purpose moments. Not for a whole task (xnm-interaction-flow-design) or for durations and easing alone (xnm-motion-design-spec)."
user-invocable: false
---

# Microinteraction Design

Use when one small moment (turning a setting on, saving, reacting, refreshing) deserves to be designed on purpose. A product is felt through these moments; each does one thing.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-microinteraction-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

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
   It works and still feels abrupt or made of parts, or it can be turned back, repeated or refused while it moves: `references/changing-state.md`.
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
| MIC-09 | Broken off, turned back or given a new target, a change goes on from where it is; the state is right at once, whatever the picture still does |
| MIC-08 | A system-started microinteraction has a frequency limit and a way to turn it off |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Job | "Favourite, share and add to list" in one control | "Save this item for later" |
| Toggle | Switch plus a separate Save button | Switch applies at once, label confirms "Notifications on"; reverts with a reason if it fails |
| Saving | Modal "Saved successfully! OK" each time | Quiet "Saved" beside the title; "Saving…" while in progress; a clear message only on failure |
| Password | Rules shown only after a failed submit | Rules listed, each ticks as it is met; show-password control |
| Smart default | Empty date field | Today preselected; last used account preselected |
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
