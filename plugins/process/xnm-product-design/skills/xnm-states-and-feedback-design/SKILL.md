---
name: xnm-states-and-feedback-design
description: "Design every state of a screen or component and the feedback for each action: empty, loading, partial, error pages such as 404 and 500, success, offline, no permission, long jobs, and the way back. Also which loading pattern fits. Use when a design shows only the ideal state. Not for finding missing cases in a spec (xnm-abnormal-case-finder) or for animation timing (xnm-motion-design-spec)."
user-invocable: false
---

# States and Feedback Design

Use when a screen or component has been designed with perfect data and must now work with none, too much, slow, wrong or forbidden data. Users spend much of their time in the states nobody drew.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-states-and-feedback-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## References, only what the task needs
| Question | Read |
|---|---|
| Skeleton or spinner, pages or endless scrolling, lazy loading, refreshing, live values | `references/loading.md` |
| Which "nothing" is it, null or zero, no permission, session over, files, long jobs, offline, ways back | `references/data-and-recovery.md` |
| States that look like another product or a kit, how loud each may be, what a disabled one keeps | `references/how-states-look.md` |
| One failure touches several screens or roles; what still works, what shows that it is over | `failure-spread.md` in the references of `xnm-abnormal-case-finder` |
| What does 404, 409, 501 or an error of the business mean here | `responses.md` in the references of `xnm-technical-input-to-design` |

Draw what differs. A state that changes one part is a variant or a note beside the screen, not another screen.

## Inputs
- The screen or component and the data it shows; where the data comes from and how long it can take.
- The actions on it, and which can fail, take time or be undone.
- Who may see or do what (roles, plans, permissions).

## Process
1. **List the states** of each data region with this matrix, and cross out only what truly cannot happen:
   | State | Question | Design answers |
   |---|---|---|
   | First use, empty | Nothing yet because the user has not started | What this is for, one action to start, an example |
   | Empty by choice | The user cleared or filtered everything | Says why it is empty, offers to clear the filter |
   | Loading, first time | No data to show yet | Skeleton of the layout; nothing that jumps when data arrives |
   | Loading, refresh | Old data exists | Keep old data visible, show quiet progress |
   | Partial | Some parts loaded, some failed or are still coming | Show what there is; mark and retry the rest in place |
   | Ideal | Typical data | The design everyone drew |
   | Too much | Long text, hundreds of items, large numbers | Truncation, wrapping, paging, grouping |
   | Error | The request failed | What failed, what is still safe, retry, another route |
   | Offline | No connection | What still works, what will be sent later |
   | No permission | Not allowed | Why, and who can grant it; no dead controls without a reason |
   | Waiting to be sent, out of date, in conflict | What is shown is not what the service holds | Since when; what will happen; which version, and who chooses |
   | Done | The task is complete | Confirmation, next step |
2. **Design feedback for every action** by how long the system takes:
   | System takes | Feedback |
   |---|---|
   | Under 0.1 s | The result itself; a pressed state on the control |
   | 0.1 to 1 s | The control shows it is working; no spinner over the page |
   | 1 to 10 s | A progress indicator near the action; skeleton for content; the rest of the screen stays usable |
   | Over 10 s | Determinate progress or steps, an estimate, a way to cancel, and permission to leave and be told when it is done |
3. **Choose optimistic or confirmed updates.** Show the result at once and undo on failure only when failure is rare and the action is easy to reverse (like, reorder, mark as read). Wait for confirmation when money, messages to others or deletion are involved.
   Tell sent, accepted, completed and "no answer yet" apart, and let an older answer never overwrite a newer state; table in `xnm-interaction-flow-design`.
4. **Choose the channel for each message:**
   | Message | Channel |
   |---|---|
   | Result of the user's own action, low stakes | Inline change, or a brief toast with Undo |
   | Problem with a field or item | Inline, at the item |
   | Problem that blocks the page | Banner at the top of the content, stays until solved |
   | Decision needed before going on | Dialog |
   | Something that happened while away | Notification centre or badge |
   A toast never carries the only copy of an error or of anything the user must read.
5. **Prefer undo to confirmation.** For reversible actions, do it and offer Undo for several seconds. Confirm only what cannot be reversed.
6. **Write the state copy** with the structure: what happened, why if it helps, what to do next.
7. **Lay the states side by side** for each region and check that the layout does not jump between them. They are drawn, not only described: `references/how-states-look.md`.

## Rules
| Code | Rule |
|---|---|
| STF-01 | Every data region has designs for empty, loading, error and too-much states, or a written reason why one cannot occur |
| STF-02 | A first-use empty state says what the area is for and offers the action that fills it |
| STF-03 | Loading keeps the layout: content does not shift when data arrives |
| STF-04 | Every action gives feedback within 0.1 s, and visible progress when it takes over 1 s |
| STF-05 | A wait over 10 s shows progress, can be cancelled or left, and reports its result |
| STF-06 | An error says what failed and offers a next action; the user's input and context are kept |
| STF-07 | A failure of one part does not blank the whole screen |
| STF-08 | A disabled or hidden control has a discoverable reason |
| STF-09 | Status messages are exposed to assistive technology without moving focus |
| STF-10 | A message the user must read does not disappear on its own |
| STF-11 | A failure never looks like "nothing found", and a missing value never like zero |
| STF-12 | Progress in numbers only where something is counted; uploaded, processed and done are different words |
| STF-13 | "Try again" is offered only where it can help and does no harm. After a change without an answer: look first |

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study, with author, year and link), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). A Judgement value is a starting point to adjust; a Standard value is not.

| Number | Label | Source |
|---|---|---|
| Response-time limits of about 0.1 s (feels instant), 1 s (flow of thought kept), 10 s (attention kept) | Research | Miller, R. B. (1968), Response time in man-computer conversational transactions, https://doi.org/10.1145/1476589.1476628; Card, S. K., Robertson, G. G., Mackinlay, J. D. (1991), The information visualizer, an information workspace, https://doi.org/10.1145/108844.108874 |
| Status messages announced without moving focus | Standard | WCAG 2.2, 4.1.3 Status Messages, level AA, https://www.w3.org/TR/WCAG22/ |
| A message the user must read does not disappear on its own | Standard | WCAG 2.2, 2.2.1 Timing Adjustable, level A, for content with a time limit |
| Undo offered for several seconds (8 s in the example) | Judgement | Long enough to notice and act; lengthen for users who need more time |
| Optimistic update only when failure is rare and the action is easy to reverse | Judgement | Design experience |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Empty | A blank table with headers | "No invoices yet. Create your first invoice", a button, a sample row |
| Filtered to nothing | "No results" | "No invoices match Overdue + March. Clear filters" |
| Loading | Full-page spinner, then the layout jumps | Skeleton rows the height of real rows; header and filters usable |
| Partial failure | The whole dashboard replaced by an error page | Three cards shown; the fourth says "Could not load sales. Retry" |
| Delete | "Are you sure?" on every delete | Item removed, "Invoice deleted · Undo" for 8 seconds |
| Long action | Frozen button for 40 seconds | "Importing 1,240 of 5,000 rows · about 1 minute left · Cancel"; safe to leave |
| Error toast | "Error 500" for 3 seconds | Banner: "We could not save your changes. They are kept on this device. Try again" |

## Output
```
# States and feedback – <screen or component> – <date>
## Regions and their data sources
## State matrix: region · state · what the user sees · copy · action offered
## Action feedback: action · expected duration · feedback · optimistic or confirmed · undo or confirm
## Message channels used
## States that cannot occur, with the reason
## Open questions for engineering (timings, failure modes)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
