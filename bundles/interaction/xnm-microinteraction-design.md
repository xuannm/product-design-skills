# xnm-microinteraction-design

> Design one small interaction in detail: its trigger, rules, feedback, and what changes on repeat use. Use for a toggle, a like, pull to refresh, a password field, a save indicator and similar single-purpose moments. Not for a whole task (use xnm-interaction-flow-design) or for durations and easing alone (use xnm-motion-design-spec).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Microinteraction Design

Use when one small moment (turning a setting on, saving, reacting, refreshing) deserves to be designed on purpose. A product is felt through these moments; each does one thing.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-microinteraction-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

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
