---
name: xnm-interaction-flow-design
description: "Design the flow of one user task across screens: entry points, steps, decisions, exits and the unhappy paths, drawn as a screen flow; and how it behaves: where one lands after saving, whether the place, filter and entries are kept, popup or page, undo or confirm, slow, failed, broken off, changed by two people at once, work on a schedule, suggestions that adapt to the person. Also divides a feature into use cases with one short flow each. Use when a task needs a step-by-step design, for questions such as 'what happens after' or 'what happens if', or when a flow may have gaps. Not for site structure (use xnm-information-architecture) or for work across people and systems (use xnm-business-process-model)."
user-invocable: false
---

# Interaction Flow Design

Use when a task such as signing up, paying or sharing a file needs its steps designed before anyone draws screens. A flow is the shortest safe path from the user's intent to the outcome, plus every way the path can bend.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-interaction-flow-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Project research
If the project keeps research (this conversation, its instructions, its files), look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. No research: go on, without a question and without a word about it. How to look it up and word it: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- The task, who does it, how often, and what they have in hand when they start (data, documents, another device).
- Where the task can start: every entry point, including links from outside the product.
- Rules that constrain the flow: what must be confirmed, what cannot be undone, what needs another person.
- Existing flow and its numbers, if any: completion rate, where people leave, time to finish.

## How much
| Asked | Answer |
|---|---|
| One control, one question ("what if the connection is lost here?") | The behaviour in a few sentences: seen at once, at the end, when it fails, on return, and without sight or pointer. No report |
| A screen or an ordinary feature | The process below; the exceptions that can occur here, not all there are |
| Money, deletion, long jobs, several people or devices, a specification | Also `references/behaviour.md` and the record of `references/interaction-record.md`, checked by its script |

| The question | Read |
|---|---|
| After saving, deleting, approving: where to, how is it seen, what is kept, coming back later | `references/after-the-action.md` |
| Popup, side part, page, new tab; which kind of message; ask or undo; no right to it | `references/where-it-opens.md` |
| Schedules, jobs, approvals, logs, administration | `references/scheduled-work.md` |
| Personalised, suggested, filled in, automatic | `references/adaptive.md` |
| A rule of psychology is used as a reason, or principles are wanted | `references/how-people-decide.md` |
| Two ways to compare, "too many steps" | `references/effort.md` |
| A whole feature, a flow that gets long, a flow for those who decide, the team or the developers | `references/screen-flow-notation.md` |

One reference is enough for most questions. If two answers are right, say on what it hangs and recommend one.

What codes and errors of a service mean for the person: `responses.md` in the references of `xnm-technical-input-to-design`. Links from outside, back, two tabs, app ended in the background: `platforms.md` in the references of `xnm-abnormal-case-finder`. Unknown behaviour of a service is an open question with an owner, never a promise.

## Process
1. **State the outcome and the trigger.** A feature with several outcomes is divided first: one use case for each result a person comes for, one short flow for each, and what several of them share once by itself. One sentence each: what is true when the task is done, and what made the user start.
2. **List what the system must know** to produce the outcome. For each item decide: ask the user, infer it, use a default, or ask later. Everything asked is a cost.
3. **Order the steps** by these rules, in this priority: what the user expects first; what later steps depend on; easy before hard; commitment (payment, permissions, account creation) as late as the task allows.
4. **Choose the shape of the flow:**
   | Shape | Use when | Watch for |
   |---|---|---|
   | One screen | Few inputs, no dependencies between them | A long screen that hides its end |
   | Steps (wizard) | Inputs depend on earlier answers, or the task is rare and needs guidance | No way back; progress that lies |
   | Hub and spoke | Sections can be done in any order and saved | The user not knowing what is left |
   | Inline, in place | A small change to something visible | Losing the change on navigation |
5. **Design every exit.** For each step: back, cancel, close, timeout, loss of connection, leaving the product and returning. State what is kept and for how long.
6. **Add the unhappy paths** where they start: wrong input, a rule that refuses, a missing permission, an empty result, a failure of a service, the same action sent twice.
7. **Mark the moments that need care:** a decision that cannot be undone, a wait longer than a second, a handover to another product or device, the first success.
8. **Draw the flow** as a screen flow: one box per screen or state, one arrow per user action or system event, labelled with the action. Follow `references/screen-flow-notation.md`. With real screens in Figma: `flow-pages.md` in the references of `xnm-figma-production`.
9. **Count and cut.** Count screens, inputs and decisions on the main path. For each, ask whether the outcome is worse without it. Remove, merge or defer.

## Rules
| Code | Rule |
|---|---|
| IXF-01 | The flow starts from every real entry point, not only from the home screen |
| IXF-02 | Each step asks only for what the outcome needs now; the rest is inferred, defaulted or asked later |
| IXF-03 | The user can go back one step without losing what was entered |
| IXF-04 | Leaving and coming back resumes the task, or the flow says before leaving that it will not |
| IXF-05 | An action that cannot be undone is confirmed once, in words that name the consequence; routine actions are not confirmed |
| IXF-06 | A flow in steps shows where the user is and how much is left, and the count is true |
| IXF-07 | Every unhappy path ends in a next action for the user, never in a dead end |
| IXF-08 | Sending the same action twice has the effect of sending it once |
| IXF-10 | The text never says more than is known: sent, accepted and completed are different words |
| IXF-11 | After a lost answer to a heavy action one can look before trying again |
| IXF-12 | Back returns to the place before, with search, filter and position |
| IXF-13 | Where two people or devices can change the same thing, the rule for both at once is written down |
| IXF-14 | An assistant shows what it suggests, plans, does and has done as different things, and waits for a yes before a heavy step |
| IXF-15 | Whoever does not see the change or use a pointer gets it too: the main path works by keyboard, a change of state is announced in words, focus goes to where it goes on, nothing is told by colour alone |
| IXF-16 | How an action stands is seen where the person looks next, or the text says why it is not there and leads to it. It never says more than is confirmed: accepted or sent is not done |
| IXF-17 | Coming back from a detail or an edit keeps search, filter, order, page and position |
| IXF-18 | A suggestion never becomes an act without the person switching it on; what people find by place does not move |
| IXF-19 | A feature is drawn as one flow for each use case with an overview before them, never as one long flow |
| IXF-09 | The end of the flow confirms the outcome and offers the most likely next task |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Start | Flow begins at the home screen only | Begins at the home screen, the email link, the search result and the notification |
| Asking | Twelve fields on the first step, "just in case" | Three fields now; address asked at delivery; company inferred from the email domain |
| Commitment | Account required before the user sees a price | Price first; account created at the moment of paying, from data already entered |
| Exit | Closing the dialog discards everything silently | Draft kept for 30 days; "Continue your application" on return |
| Failure | "Something went wrong" and a closed flow | Says what failed, keeps the input, offers retry and another route |
| End | A blank "Done" | States what happened, what happens next and when, and links to the next likely task |

## Output
```
# Interaction flow – <task> – <date>
## Outcome, trigger, user, frequency
## What the system must know: item · source (ask / infer / default / later) · reason
## Flow shape and why
## Main path: step · screen or state · user action · system response
## Exits and what is kept
## Unhappy paths: where it starts · cause · what the user sees · next action
## Moments that need care
## Screen flow diagram
## Counts: screens, inputs, decisions (before and after cutting)
## Open questions and assumptions
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
