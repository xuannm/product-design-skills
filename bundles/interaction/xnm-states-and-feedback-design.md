# xnm-states-and-feedback-design

> Design every state of a screen or component and the feedback for each action: empty, loading, partial, error pages such as 404 and 500, success, offline, no permission, long jobs, and the way back. Also which loading pattern fits. Use when a design shows only the ideal state. Not for finding missing cases in a spec (xnm-abnormal-case-finder) or for animation timing (xnm-motion-design-spec).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/data-and-recovery.md`

# Nothing, not everything, not allowed, not finished

Read the part that the task needs.

## Nothing to show: which nothing?
| Reason | Say | Offer |
|---|---|---|
| never used | what it is for | the first step |
| all done, or deleted by the person | that it is done | undo while it is possible |
| search or filter too narrow | what was looked for | change or clear the filter, count without it |
| not allowed to see | that access is missing, as far as it may be said | who can give it |
| not set up | what is missing | set it up, or who can |
| **could not be loaded** | that it could not be loaded | try again |
| not loaded yet | loading | |

A failure never looks like "no results", a missing right never like "nothing there" - unless the project wants to hide that something exists.

## Values
| Is | Show | Not |
|---|---|---|
| zero | 0 with its unit | empty |
| not entered | "Not entered", or a dash explained once | 0 |
| does not apply | "Not applicable", or leave the line out | a dash like the one above |
| not known, not measured | "Not known" | 0, the last value as if it were new |
| not allowed to see | "Hidden", with a reason where possible | empty |
| not loaded, failed | its own state | empty |
| out of date | value with its time | the value alone |
| value the product does not know | neutral, with the raw name if it helps | the nearest known one |

## The edges
Take those that can occur: none, one, very many · smallest, largest, negative · many decimals · very long name, address or word without a space · no picture · emoji, signs, several scripts in one line, right to left · longer in another language · several currencies in one column (no sum) · midnight, last of the month, 29 February, the hour that happens twice or never, people in two time zones · expired · double · gone while one is looking.

## Who is it, and may they?
| State | Mind |
|---|---|
| signed out, session over | come back to the same place; what was entered; no surprise in the middle of a payment |
| code by text or mail | how long it is valid, when a new one can be sent, another way if none arrives |
| account locked, suspended, password to be renewed | what helps now. Say nothing that tells a stranger that the account exists |
| waiting to be verified | what works already, how long, where the result comes |
| face or fingerprint not available | the other way at once |
| permission of the device not asked | ask when it is needed, with the use |
| refused | go on without it; the way to the settings when the system will not ask again |
| read only | visible from the start, not after the entry |
| role changed or access taken away during the task | say it, save what may be saved, nothing half done |
| signed in elsewhere | which device, end it |

Only what the product's sign-in really offers. Never a way around a right.

## Files and long jobs
**Before choosing:** formats, size, number. **Chosen:** wrong format, too large, empty, the same once more, damaged, locked with a password: said for each file, the good ones go on. **Under way:** progress for each; stop; broken off. *Uploaded* and *processed* are two steps with two results.

`queued` → `running` (progress known, or not) → `done` · `done in part` · `failed` · `stopped` · `expired`

Each has: what is seen, where one finds it after leaving, who is told. Pause, go on, stop, repeat exist only if the service has them. Stopping: what happens to the half that is done. A finished file: how long it can be fetched, who may, what comes after.

## No connection, weak connection
Ask: what still works · what is shown with its time · what is kept here and would be lost how · what is sent later, in what order, and seen where · what must not be done without a connection · what if the other side changed meanwhile. Working offline exists only if it was built. "Saved on this device" and "sent" are different words.

## The way back
For each fault: what happened, what is touched, what still works, what one must know, what one can do, what is kept, whether the product mends itself, whether somebody has to help.

| Way | When |
|---|---|
| try again | it may pass, and doing it twice does no harm |
| look, then try again | a change without an answer |
| correct the entry | the cause is there |
| sign in and go on | session over |
| restore the draft, undo | something would be lost |
| choose between versions, or join them | two have changed the same thing |
| go on without it | an extra is missing |
| wait, with a time if one is known | maintenance, too many requests |
| ask for access, get help | nobody here can solve it; hand over what help will ask for |

One main way, one other. No dialog where a line is enough, no message that asks for nothing and explains nothing.

---

## File: `references/how-states-look.md`

# How states look

For states that are complete and correct and still look like another product, or like a kit. Which states there are and what they say stands in `SKILL.md`; waiting in `loading.md`.

## One product in every state
A state is the same screen at another moment. Heading, grid, edges, type and grounds stay; only what the state changes, changes. Draw it from the finished screen, by taking away or replacing, never from an empty page. The thing by which the product is known (a line, a way to set numbers, a form) is there too, mostly quieter.

## How loud
Loudness follows what it means for the person, not how dramatic the event is for the system.

| | Quiet: in its place, text and a small sign | Middle: a ground or line of its own, still in the flow | Loud: takes the view |
|---|---|---|---|
| Error | one value, one row; retry is enough | a part is missing, or an entry is refused | work, money or access is stopped |
| Success | saved, sent, done many times a day | a step others wait for | rare and wanted: first order, exam passed, home bought |
| Empty | a small list among others | the main list of a screen | the first visit |

One step too loud costs trust in the next real alarm. Two at once: the one that asks for an act leads, the other goes quiet.

## Each one
- **Loading.** The placeholder is a sketch of this content: real line heights, uneven widths, the number of rows that fit, the edge where text will begin. Every block that will come has its place, first the one unlike the others (the large value, the chart); a sketch of the list alone lets the page jump. It is one step from the ground, without lines or shadow. Only what is unknown is a placeholder; headings and labels are there already. One slow movement for the whole area, none with less motion. If the sketch would fit any product, it is too rough; if one tries to read it, too exact. It is there for calm and a steady layout; that it makes a wait feel shorter is not certain (in one test with 136 people it felt longer than a spinner).
- **Empty.** It uses the room and the edge of the content that will come, and begins where that begins; a small block in the middle of a large blank area looks broken. Best filling: the thing itself, faintly, as an example marked as such, or the first step at its real place. A picture only with a job. Searched and found nothing is no occasion for a picture: the search stays in view and leads.
- **Error.** Colour of alarm on the sign and the edge, the words in the usual text colour; a whole red ground only for the loudest. What still holds keeps its normal look: this calms more than a friendly drawing. No jokes where something was lost.
- **Success.** The result itself is the picture: the ticket, the date, the new row in its place. A tick is enough for the small, once. A celebration is short, does not cover the result, and is worth it only when seen rarely.
- **Disabled.** Off, and still readable: people have to know what they cannot do yet. Take away what says "press me" (fill, shadow, strong colour) and keep the words clear; do not fade the whole thing. Our aim is 4.5 : 1 for a label one needs; WCAG exempts inactive controls. The reason stands beside it. Often better: leave it on and answer the press with what is missing. If most of the screen would be off, show the condition instead.
- **Busy** is not disabled: the control keeps its full colour, width and name and shows that it works. Dimmed, it says "you cannot".
- **Selected** keeps size and place: a thicker letter or line must not push the neighbours.

## Look
All states of one region side by side, at the same size, then in grey and in dark. Three questions: Is it the same product each time? Does the loudness rise in the right order? Do edges and heights stand still from one to the next? Then the worst real case: three regions in three states on one screen. If that looks like an accident, the quiet forms are too loud.

Sources: WCAG 2.2, 1.4.3 (inactive components are exempt), https://www.w3.org/TR/WCAG22/; Viget 2017, https://viget.com/articles/a-bone-to-pick-with-skeleton-screens (recorded loading, one short test); U.S. Web Design System, Disabled states 2023, https://github.com/uswds/uswds/wiki/Disabled-States-Research-Findings-2023 (a review of literature: better to keep a control on and answer the press). The rest is our own judgement.

---

## File: `references/loading.md`

# Loading, and getting more

Read when data arrives late, in parts, or in quantity.

## Five decisions, not one
| Decision | Choices |
|---|---|
| **When is it fetched?** | at the start · when needed · ahead · a part at a time |
| **How does one reach more?** | pages · "load more" · by scrolling · search and filter first |
| **How much is drawn?** | everything · only what is in view (virtualised) |
| **What is shown meanwhile?** | what was there · skeleton · spinner · progress · nothing |
| **How fresh is it?** | always asked anew · kept with its time · renewed quietly · live |

They combine: numbered pages whose pictures load when they come into view; endless scrolling that draws only what is seen. "Lazy loading or pages?" compares two different rows: answer both.

## Reaching more
| The task | Fits | Because |
|---|---|---|
| find a certain record, come back to it, compare, report on | pages, with filter and search | a place that stays, can be named and linked |
| look through without a goal | scrolling on, or "load more" | nobody needs a position |
| look through, and the foot of the page or the keyboard matters | "load more" | the end can be reached, new things come when asked for |
| work through a long list and act on many | pages or a virtualised grid | selection and position have to hold |
| know how many there are | needs a total from the service | without it: "more than", no page numbers |
| always the newest | time order; new ones announced, not pushed in | reading position |

- The interface of the service decides too. **Offset** allows jumping to page 7, but slips when something is added or deleted meanwhile. A **cursor** stays exact and allows next, mostly previous, no jump, often no total. Promise only what it gives.
- Must a page be found by search engines or shared: real addresses for each page.
- **Virtualising** saves drawing, not fetching. Before proposing it: searching in the page by the browser, printing, screen readers (position and total have to be told), focus on a row that is taken away, rows of different height. Worth it when drawing has been measured as slow. Until then pages are the simpler cure.
- No thresholds from memory ("from 1,000 rows on ..."). The project's requirement, or a trial with real data on the slowest device.

## What is shown meanwhile
| Situation | Show |
|---|---|
| first time, form of the content known | skeleton in that form; heading and controls already there |
| first time, short or form unknown | small sign in the place of the content |
| something is there already | leave it; a quiet sign that it is being renewed; its time |
| pressed a button | the button itself is busy, keeps its width and its name |
| length known | progress in things that are counted: "3 of 12 files" |
| length not known | say what is being done; **no invented per cent** |
| it takes long | go on elsewhere, and where the result will be |
| parts arrive one after the other | each in its reserved place; nothing jumps |

Do not hide content that is there in order to show a loading picture. A very short wait needs no sign.

## Renewed while somebody looks or works
| What do they do there? | Renewing |
|---|---|
| nobody touches it (screen on a wall, a state that is watched) | by itself, with the time of the data |
| reads | new things announced and put in on pressing; values may change in place, order does not |
| selects, writes, compares | never replace the whole. Only the changed records, not the one in work; mark what changed; order and rows wait |
| decides on money or on others | show the change before the act, check again at the act |

Selection, entries, focus, open parts and position survive each renewal. The record in work was changed elsewhere: say it there, before saving. Needs from the service: which records changed since when. Without that: a button "Renew" and the time are better than a table that jumps. Always a way to renew by hand; no connection: the time stands still and is seen.

## The moments that are forgotten
| Moment | Behaviour |
|---|---|
| first part fails | the area says so, with another try; not the picture for "nothing found" |
| a later part fails | keep all that is there; the message stands at the end of the list |
| end reached | say it once |
| new ones arrive while reading | "4 new" to press; position stays |
| filter or order changes while loading | stop the old request; its late answer is thrown away; begin at the first page |
| two requests under way | the answer to the newest question counts, whichever comes last |
| back from a detail | the same place, the same filter; where the record is gone, its neighbour |
| last record of the last page deleted | go to the page before |
| shown at once, then refused | take it back visibly at the place, say why |
| pulled to renew, nothing new | the new time |
| live values stop | "as of 14:05", no longer looking live |
| text that streams in | can be stopped; what is there stays; not announced letter by letter |

For assistive technology: say "loading" once if it takes noticeable time, then the result ("24 more, 72 in all"); focus stays where it is.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
