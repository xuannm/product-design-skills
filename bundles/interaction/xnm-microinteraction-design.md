# xnm-microinteraction-design

> Design one small interaction in detail: its trigger, rules, feedback, and what changes on repeat use. Use for a toggle, a like, pull to refresh, a password field, a save indicator and similar single-purpose moments. Not for a whole task (use xnm-interaction-flow-design) or for durations and easing alone (use xnm-motion-design-spec).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Microinteraction Design

Use when one small moment (turning a setting on, saving, reacting, refreshing) deserves to be designed on purpose. A product is felt through these moments; each does one thing.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-microinteraction-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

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
