# xnm-interaction-flow-design

> Design the flow of one user task across screens: entry points, steps, decisions, exits and the unhappy paths, drawn as a screen flow; and how it behaves: where one lands after saving, whether the place, filter and entries are kept, popup or page, undo or confirm, slow, failed, broken off, changed by two people at once, work on a schedule, suggestions that adapt to the person. Also divides a feature into use cases with one short flow each. Use when a task needs a step-by-step design, for questions such as 'what happens after' or 'what happens if', or when a flow may have gaps. Not for site structure (use xnm-information-architecture) or for work across people and systems (use xnm-business-process-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/adaptive.md`

# Interfaces that adapt, suggest or act by themselves

For: should this be personalised, "for you", next best action, smart defaults, shortcuts by use, automation. A feature that writes or talks: also `xnm-ai-experience-review`.

## First: is it needed?
Leave it out when the main task is already short, when nearly everybody does the same, or when plain means do it: the last value, recent things, a favourite the person sets, a good order. Name the gain in seconds, steps or errors **against that plain way**. Data that would have to be collected and time to build are the price.

## Four things with one name
| | The system | Person does | A wrong guess costs |
|---|---|---|---|
| **personalised** | shows other content or order | nothing | something not seen |
| **suggested** | puts forward one thing | takes it or not | a glance |
| **filled in** | enters a value | corrects it | a mistake not noticed |
| **automatic** | does it | hears of it | whatever the act does |

**No step down this table without being asked for.** A suggestion that is often taken does not become an act; the person switches it on, for this act, in words that say what happens ("Water the balcony each evening for 5 minutes"), not "Smart mode".

## Decide
| Ask | Then |
|---|---|
| What happens when it is wrong, to whom? | a glance: go on. Money, message to others, access, safety, deletion: a person confirms each time, or a rule the person has set |
| How often is it wrong, measured where? | turn it into cases: 90 % right is one wrong in ten. No measurement: a question, and nothing automatic |
| Which data, are they there, may they be used? | the least that does it; tell where it is used; what must be asked is for the responsible person to confirm |
| What does it look like without data, at the first visit, after a no? | a full version for everybody, chosen by people or by popularity; not an empty shelf |
| Can one see why, and change it? | "Because you saved …", not this, less of it, start anew, off. One accidental visit must not stick |
| Whose device? | shared: nothing personal without sign-in |
| Does it work without it? | the way by hand always stays and is not hidden |

## Do not move what people have learned
Menus, tabs and lists that people find by place stay in their place. Put the guess into **one fixed spot of its own** and leave the original where it is. Studies of desktop menus and toolbars found that moving entries often can make people slower and less content, that copies in a separate area were faster and preferred, and that more accurate guesses helped speed and use more than predictable ones (Findlater and Gajos 2009, AI Magazine 30, a survey; Gajos and others 2008; *Research*). Change rarely, not in the middle of work, and never while a finger is on its way.

## Filled in beforehand
Good: likely, visible, easy to change, harmless if overlooked. Not: consent, money, an amount or an answer that somebody else relies on, a guess about a person's body, family, religion or means.

## Does it help?
Against the version without it: task done, time, corrections, "not this", switched off, wrong acts noticed late, people for whom it is worse. "Clicked" alone also counts mistakes. Decide beforehand at which rate of wrong guesses it is taken back.

## Hand over
Trigger and data · which of the four · what is shown and why-line · without data, after a no · dismiss, correct, undo, off · when it is wrong · limit per day · by hand · measure and stop rule · open questions for engineering and privacy.

---

## File: `references/after-the-action.md`

# After the action: where am I, how does it stand, where is it now?

For creating, editing, deleting, copying, moving, approving, assigning, publishing, importing. What may be said when ("sent" is not "done"): `behaviour.md`. Many at once: `data-tables.md` in the references of `xnm-data-visualization-design`.

## Four questions for each action
1. **What does the person do next?** The same again, something with this one, or back to what they were doing. This decides where they land, not the kind of action.
2. **Do they see how it stands, at the place where they look?** Only what is confirmed: on its way, done, partly done, refused, not known. If the result is not visible there, say so and why.
3. **What of the place before must still be there?** Search, filter, order, page, position, open parts, selection.
4. **How do they get it back?** Undo, a bin, a version, or a question before.

## What is confirmed decides the words
| The service has | Say | Do not say |
|---|---|---|
| confirmed it, with the result | "Saved", "Room added". Plainly, no waiting state for an answer that is there at once | "Your request is being processed" |
| only taken it over | "Received. Is checked by tomorrow noon; you see it under Requests" | "Done", a tick |
| done a part | how many, which not, why, and a way on for only those | "Done" or "Failed" for all |
| refused it | what holds now, the reason, the way on; what was changed on screen in advance goes back, also when the person has moved on | nothing |
| not answered | "Not known yet whether …", look it up, no second attempt before that | "Failed", "Try again" |

The sections below say where people land when it is confirmed. As long as it is not, the same place shows it as on its way.

## Created
| Next they will | Land on | Because |
|---|---|---|
| enter the next one | the empty form, what repeats is kept and seen, focus in the first field; the last one shown with "correct" | rhythm |
| fill in or use the new one | the new thing | the work goes on there |
| go on with the list | the list, **as it was**, the new one marked | they came from there |
| go on with something larger that needed it | back there, the new one chosen | it was only a means |
| nobody knows | the list or the new thing with a link to the other; say which was assumed | |

**The new one is not to be seen in the list.** Reasons: filter, search, order, another page, not yet processed. Do not clear the filter in silence and do not jump to page 1. Leave the view and say: "Room 204 added. It opens in May, so the list 'open now' does not show it. Go to room 204." A direct way to the thing always works. If it happens at every creation, the filter that is set at the start is wrong for this work.

**A mark** (background, sign, "new") stays until the next action or for some seconds, is also announced, and does not rest on colour alone.

## Changed
| Case | Behaviour |
|---|---|
| no longer fits the order | stays where it is while people work; "order has changed" to press, or on the next load |
| no longer fits the filter | stays for now, marked "no longer matches", gone on the next load; or goes with a line and undo. Never vanishes without a word |
| from a list to the detail and back | same place; the changed value is seen |
| one after the other through a list | "save and next", position in the row ("12 of 35") |
| somebody else changed or deleted it | `behaviour.md`, two people |

**Stay or go back after saving?** Works on one: stay, "Saved" beside the title once it is confirmed. Works through many: next, or back to the place. Both exist: the more frequent one is the default, the other a second button. Without knowledge, name both conditions and what was assumed.

## Deleted, moved, archived
- The focus goes to the next one; if there is none to the one before; if the list is empty to its heading or first action.
- Last one on a page: the page before. Last one at all: the picture for "all done" or "nothing yet", with undo.
- On the page of the deleted thing: back to where one came from. Old links say "deleted on …", as far as it may be said.
- What hangs on it (parts, links, rights, planned messages) is said **before**.
- Moved: say where, with a link. Undo brings it back to its old place.
- Undo exists only if the service can. If only the interface lacks it, propose it.

## Approved, rejected, assigned, published
Decide what one saw: if it changed since, show the change and ask anew. Somebody was faster: say who and what. Who learns of it, with which words, is said before sending, above all for a reason that the other will read. After it the next case, if there is a queue. Taking back: until when, by whom.

## A thing that is missing in the middle of a form
Search first, also close matches ("Is it one of these?"); then "Create ‘Oak table’", name taken over, only what is needed now, at the place or in a side part. Confirmed: chosen in the form at once. Cancelled or failed: the form as before. The rest of the new record: marked as open for later.

## Kept or not when one comes back
| | After seconds or minutes | After hours or days |
|---|---|---|
| place, tab, filter, order, open parts | yes | the view if it was chosen on purpose; position hardly |
| entries, drafts | yes | as a draft: "from last week", go on or delete |
| selection | yes, checked again | no |
| what can be gone (a slot, a price, a stock) | check again | check again, say what changed |
| sensitive: health, money, messages, searches | hidden until unlocked | only behind sign-in; not on shared devices |

Before anything comes back: may this person still see it, does it still exist, is it still true, would somebody else see it? Kept only on this device or in the account: say it. **Going on at another device** needs drafts on the server: a question for engineering, not a promise. A session that ends for safety is not made longer by design: draft on the server, warning in time, back to the same place after signing in.

---

## File: `references/behaviour.md`

# How it behaves

Read the part the task needs. A switch needs the first table; a payment, shared work or a long job needs more.

## One action, five questions
| Ask | A gap looks like |
|---|---|
| What does the person want, and what do they know now? | the words of the system on the button |
| How do they find the action? | only by a gesture, a hover, or after a mistake |
| What do they see at once, later, at the end? | a button that does nothing for two seconds |
| How do they know what really happened? | "Done", and only the sending is known |
| How do they get on when it does not work, or stop in the middle? | an error with "OK" |

## What is known, and what may be said
| Known | Say | Not |
|---|---|---|
| pressed | the control answers | |
| sent | "Sending ..." | "Saved" |
| accepted by the service | "We have it. It takes about a day" with a place to look | "Done" |
| completed | the result itself | |
| checked by a second source | "Confirmed" | |
| no answer | "We do not know yet whether it went through. Look before you try again" | "Failed, try again" |

- **Heavy effects** (money, deletion, a message to others): a second press or a second try has the effect of one. How, is a question for engineering; write it down as open until it is answered.
- **Late or crossed answers:** the newest request counts. An answer to an older one never overwrites what the person sees now.
- **Part of it worked:** say what is done and what is not, and repeat only the rest.
- **Show at once, correct later** only where failure is rare and easy to take back.
- **How long it takes** comes from measurement or from the project. Without it write "not known", not a number.

## Prevent, take back, or ask
| Effect | Frequent | Rare |
|---|---|---|
| can be taken back | do it, offer undo | do it, offer undo |
| cannot be taken back, small | a clear label is enough | show what will happen |
| cannot be taken back, heavy | make the slip hard: distance, a summary, a time to call it back | ask once, with the consequence in words |

Undo is offered only where the system can really undo. After an error say: what happened, what is known of the cause, what is kept, what to do now, and whether trying again makes sense.

## In the middle of it something happens
For each that can occur here (call, other app, lock, reload, a second tab, no connection, time over, signed out, other rights, new device, restart, storage full or cleared, app removed, a mail or code that never arrives):
| Kept | Lost on purpose | Asked again | May have changed meanwhile | Seen on return |
|---|---|---|---|---|

Whatever exists in one place only is named as such, with every way to lose it. Entered work is never lost in silence. Secrets, card data and other people's data are not kept without a rule of the project. What the person comes back to is the place they left, with one sentence if something has changed.

## Two people, two devices
| Task | Begins on | Goes on at | Owner of the truth | Seen on both | Both at once | One of them away |
|---|---|---|---|---|---|---|

Choose for "both at once" and say it: one at a time (who has it, until when), the later one is told and chooses, or both are joined. "The last one wins" is a loss that nobody sees; only for things without weight. How fresh the shown state is, is part of the state.

## Finding the way
- Back goes to the place before, with search, filter, selection and position as they were. In a chain of steps it goes one step back, not out.
- One thing on top of the page, not two. Escape and a visible way close it; the focus returns to what opened it.
- A link from outside opens the thing itself, and there is a way up from there.
- What the person changed and what the system changed look different.

## With an assistant that acts
| State | Shown as | The person can |
|---|---|---|
| suggested | a proposal with its source, not in the look of a result | take, change, leave |
| planned | the steps, and what each will touch | strike out, approve all or one by one |
| approved | who approved what | call it back until it begins |
| running | the present step, what is done | stop; what happens to the half that is done |
| finished | what was changed, with a way to see each | take back where possible |
| checked | who or what has checked | |

A heavy step waits for a yes for this step; a yes once is not a yes for later. Streaming text can be stopped and keeps what is there. Not sure: say what is missing and ask one question, or show two readings. A tool that failed is named, not filled in by a guess. No percentage of certainty without a measurement behind it. There is a way to a person or to doing it by hand.

---

## File: `references/effort.md`

# Comparing two ways

Fewer presses are not always better. First list what each step is for.

| Friction | Example | Do |
|---|---|---|
| needless | the same address typed twice, a page that only says "next" | take out |
| necessary | the choice only this person can make | make it easy, keep it |
| protective | the summary before paying, the name typed before a project is deleted | keep it, and only where the effect is heavy |
| hidden | the one press that needs three things from memory | count what has to be remembered, not only presses |

Compare on: decisions, things to remember, things to type, changes of place, waiting, ways to go wrong, effort to get back, first time against hundredth time, keyboard and screen reader. Say for whom and when each way is better; one table, one recommendation.

**Predicted effort.** For practised people without errors, steps can be added up: a key 0.28 s, pointing 1.1 s, moving the hand between keyboard and mouse 0.4 s, getting ready for a step 1.35 s (keystroke-level model; Card, Moran, Newell 1980, Communications of the ACM 23, 396-410, mean values, desktop, not re-read here). It compares two ways; it is no time anybody was measured at. For beginners, touch or thinking it says little. More: `xnm-cognitive-walkthrough-goms`.

Rules of thumb hold within limits: far and small targets take longer; more choices take longer when they have to be read one by one, not in a known order. Do not turn them into numbers without data. Call things by what they are: **observed** (in a test or in data), **stated** by the user of this skill, **assumed**.

For people who do it every day: the usual case first and filled in, several at once, a shortcut that is shown, nothing moves. Do not make the first time harder for it.

---

## File: `references/how-people-decide.md`

# How people see, remember and decide

Use a principle to **find** a problem or an idea, never to close a discussion. Each holds under conditions. Write: what goes wrong for whom → principle → does its condition hold here → what we change → what else would do → how we would see that we are wrong.

| Principle | Holds when | Then | Not | Misuse |
|---|---|---|---|---|
| **Little fits into working memory** | something has to be kept in mind from one place to the next | show it where it is needed, take it along | a limit for menu entries or steps: what stays visible need not be remembered | a number as the reason |
| **Recognising is easier than recalling** | words are familiar, the list can be scanned | choices, recent things, examples | when people know exactly what they want: let them type | long lists instead of a field |
| **People act on their idea of how it works** | they come from another tool or the paper way | keep the familiar part, name the new one | the old way is itself the trouble | "users are used to it" against every change |
| **More choices, more effort** | choices are alike, unknown, and nobody knows what they want | sort, filter, a reasoned recommendation, fewer at first | a known word in a known order | cutting what people need |
| **What is set beforehand mostly stays** | people have no firm wish, or trust the maker | the value that serves most of them, visible, easy to change | where a wrong value harms or spoils data: leave it open | consent, extras, the dearest plan |
| **A loss weighs more than a gain** | something they own is at stake | say what is kept, let them take back | small everyday choices | fear as a lever |
| **What others do counts** | unsure, and the others are like them | true numbers, reviews with their date | private or sensitive matters | invented or picked |
| **Attention goes to the task** | people are busy with something | put the message at the place of the work | messages that must reach everybody | louder everywhere |
| **A habit needs the same cue again and again** | the task comes back in the same situation | tie it to that situation | rare tasks | streaks that punish a break |
| **Being in control calms** | a system acts, or it takes long | see what happens, stop, take back | trivial steps | asking about everything |
| **Trust comes from kept promises** | money, data, health, first use | say what happens before it happens | | badges in place of answers |
| **Effort early costs most** | no value has been seen yet | later, or never | the step protects something heavy | hiding a condition until late |

## What research says, and how far
| Claim one hears | What was found | Label |
|---|---|---|
| "7 ± 2 items" | the limit for unrelated things held in mind is nearer to three to five, and the original seven was a rough estimate (Cowan 2001, Behavioral and Brain Sciences 24). It says nothing about visible lists | Research |
| "Too many choices kill the decision" | on average close to no effect over 63 conditions, with large differences between studies (Scheibehenne, Greifeneder, Todd 2010, Journal of Consumer Research 37). Look at the conditions above | Research |
| "Defaults always work" | a considerable effect on average over 58 studies, with several showing none or the opposite (Jachimowicz and others 2019, Behavioural Public Policy 3) | Research |
| "Losses hurt twice as much" | about 1.8 to 2.1 on average over 150 articles (Brown and others 2024, Journal of Economic Literature 62), mostly choices under risk in studies, not buttons | Research |
| "A habit takes 21 days", "66 days" | 66 was the middle of one small study, from 18 to a projected 254 days (Lally and others 2010, European Journal of Social Psychology 40) | Research |

No number of this table is a design target. A study not named here is looked up or left out; "studies show" without a name is not written.

## Which principles fit our product?
Not a list of twenty. Three to five that touch the main task, each with the decision it changes here, the opposite choice somebody could honestly make, and how to check it. Principles for the product as a whole: `xnm-ux-strategy`.

## Where it ends
Helping people do what they want is design. Getting a decision they would not take with full knowledge is not, whatever the principle is called: no false hurry, no false scarcity, no value set against them, no harder way out. Borderline: `xnm-persuasive-design-review`.

---

## File: `references/interaction-record.md`

# Writing it down for developers

For one small thing a sentence is enough: "On **Send** the button says Sending; after the answer the message stands in the list; without an answer in the time engineering names, it stays with *Not sent, try again*." Use the table for a screen. Use the record below when several people build it, when money, deletion or other devices are involved, or when a specification is asked for.

```json
{"title": "Cancel a booking", "goal": "The room is free and the money comes back", "done_when": "the cancellation is confirmed by the booking service",
 "screens": ["Booking", "Bookings"], "requirements": ["REQ-7"],
 "interactions": [{
  "id": "INT-1", "screen": "Booking", "from": "confirmed", "trigger": "presses Cancel booking", "if": "more than 24 hours before",
  "rule": "free of charge until 24 hours before", "rule_status": "given", "rule_source": "terms, section 4",
  "shows": "a summary: date, 80 euros back", "where": "request", "effect": "irreversible", "prevents": "the summary, then one press",
  "twice": "the button is off until the answer; the service knows the request by its number (open: engineering)",
  "wait": {"takes": "not known, open", "shows": "Cancelling", "leave": "yes, a mail follows"},
  "outcomes": {
   "done": {"shows": "Cancelled. 80 euros are on their way", "tells": "completed", "known": "completed", "to": "Bookings", "completes": true},
   "refused": {"shows": "Too late for a free cancellation", "next": ["cancel for 40 euros", "keep it"]},
   "failed": {"shows": "Nothing was changed", "next": ["try again"]},
   "unknown": {"shows": "We do not know yet whether it went through", "next": ["look at the booking"]}},
  "requires": ["REQ-7"], "accept": ["Given a booking in 3 days, when it is cancelled, then the room can be booked by others"],
  "tests": ["TC-12"], "status": "known"}],
 "interruptions": [{"event": "no connection", "keeps": "the booking as it was", "on_return": "the state from the service, not the last picture"}]}
```

| Field | Values |
|---|---|
| `where` | `local`, `request` (an answer is waited for), `background`, `external` (another company or a person) |
| `effect` | `none`, `reversible`, `money`, `deletion`, `message`, `irreversible` |
| `outcomes` | `done`, `refused`, `failed`, `partial`, `unknown`, `cancelled`; only those that can occur |
| `tells`, `known` | `nothing`, `sent`, `accepted`, `working`, `completed`, `verified`: what the text says, and what the system has confirmed |
| `input`, `keeps` | true when something was entered; what of it is kept, where, how long |
| `opens`, `focus` | what comes on top; where the focus goes when it closes |
| `undo`, `undo_source`, `asks_first` | how it is taken back, who confirmed that this is possible; true when a question comes before |
| `rule_status`, `status` | `given` or `assumed`; `known`, `assumed`, `open` with the question in `open` |
| `surfaces` | `task, from, to, owner, seen, when, conflict, fallback, evidence` for several devices or people |
| `allow` | `{"IXC-13": "reason"}` for what is right here although the check names it |

Take IDs that exist. IDs you make begin with `P-` until the team has taken them over. Behaviour of a service that nobody has confirmed is `assumed`.

`python scripts/interaction_check.py check interaction.json` names contradictions and gaps, `table` prints it for people, `--strict` also counts missing criteria. A final state, a loop back or a control that is off is no fault. States with many ways: `xnm-state-machine-model` and its `flow_check.py`. The way on: `xnm-spec-writer`, `xnm-spec-traceability`, `xnm-abnormal-case-finder`, and as something to try: `xnm-figma-to-prototype`.

---

## File: `references/scheduled-work.md`

# Work that runs by itself: schedules, jobs, approvals, logs

For back offices and administration. Progress and ends of long jobs: `data-and-recovery.md` in the references of `xnm-states-and-feedback-design`.

## Ask the service first
Can it: once, repeat, pause, run now, run late what was missed, repeat a failed run, stop a running one, tell the next time, keep a history? In which zone does it think? What happens when one run is not finished and the next begins? **What it cannot do is a question or a wish, not a button.**

## Setting a schedule
- Days, time and zone in words and fields: "On the first Monday of the month at 22:30, Oslo time". The expression of the system (cron and the like) at most beside it, for those who know it.
- A sentence that says it back, and **the next three runs with day, date, time and zone**. This shows mistakes better than any explanation.
- From when, until when or how often, or "until stopped".
- **Whose time?** Fixed place ("22:30 in Oslo") or fixed moment. If the service counts in UTC, a place with summer time shifts by an hour twice a year: decide, and show it. An hour that does not exist or comes twice needs a rule from engineering.
- 31st of the month, holidays, two jobs that must not run together: only if it can occur.

## Looking after them
| Column | |
|---|---|
| what, in words | purpose, not the technical name alone |
| state | on, paused (since when, by whom), running |
| last run | when, how it ended, how many done and not done |
| next run | time with zone; "none" when paused |
| who is asked | |

**Trouble comes first:** failed, late, never ran, runs longer than usual. A silent failure is the main danger: somebody is told without looking, and it is told once per trouble and not every minute. "No news" and "all well" look different: show when it was last checked.

| Act | Say before | Say after |
|---|---|---|
| pause | which runs will not happen, who misses them | since when, by whom |
| go on | whether missed ones are run late | next run |
| run now | that it is extra, what it touches, how long | running, then result |
| repeat a failed one | all, or only what failed; can something be done twice? | result |

## Settings for many people
Who is touched, from when, what was there before. Test or preview before it holds. Value inherited or set here. Back to the former value. Heavy ones: a second person, if the firm wants it.

## Approvals
Queue with the next case in front; what one needs for deciding is on the screen, also on the phone. Changed since it was opened, decided by somebody else, taken back by the asker, nobody there (who stands in?). Reason: who reads it. How long a decision can be taken back is a rule of the firm.

## Who did what
Built from the questions people really ask ("Who changed the price of the summer course, and what was it before?"): who · did what · to what, for whom · before and after · when with zone · by hand or by the system. Filter by person, thing, time. How far back; that entries cannot be changed, if so. What tells about people beyond that (device, place, address) is left out of the usual view, and those responsible for data protection decide.

## Roles
For each role the first screen of its day, not one screen with grey parts. Trying a role before giving it. What a role may see in exports, messages and logs, too.

---

## File: `references/screen-flow-notation.md`

# Screen flow notation

A screen flow shows what the user sees and what moves them on.

## Divide before drawing
1. List the results people come for: book, change, cancel, get in. Each is a use case with its own flow, name (verb and object) and ID.
2. Steps that several use cases take, such as signing in or paying, are drawn once as a shared part. The others name it and link to it.
3. A main path of more than 6 screens, or a branch of 4 or more, holds another use case. Take it out and link it.
4. Before the flows stands an overview of one page: the use cases in order of use, how they lead to each other, how far each is.

Do not cut by screens or by equal length: a part that ends without a result for the person is not a use case.

## Which form
| Reader and question | Form | Direction |
|---|---|---|
| Who decides: what is there, how far is it | The overview | One landscape page |
| Finding the steps before there are screens | Diagram of boxes, notation below | **Upright:** main path from top to bottom, branches to the side |
| Design team: what does one see and tap | Real screens side by side (wireflow) | **Horizontal:** main path from left to right, branches in one row below their step |
| Developers and testers | The same, with a table: screen, when, what it shows, what follows | Beside the flow |

In real screens an arrow begins at the control that is used, and that control is outlined. A branch ends with words ("Back to step 2", "Goes on in UC-03"), not with a long line back across the page. How it is built in Figma: `flow-pages.md` in the references of `xnm-figma-production`; without that skill these rules are enough.

## Notation for the diagram of boxes

| Element | Drawn as | Label |
|---|---|---|
| Entry point | Small filled circle, or a rounded tag when there are several | Where the user comes from |
| Screen | Rectangle with rounded corners | The screen's name as a noun: `Delivery address` |
| State of the same screen | Rectangle with a second line in the label | `Delivery address · error` |
| Dialog or sheet | Rectangle with a dashed outline, attached to its screen | Its title |
| Decision made by the system | Diamond | A question with a yes or no answer |
| User action | Arrow | Verb phrase: `taps Continue` |
| System event | Dashed arrow | `payment confirmed`, `session times out` |
| Exit | Ring with a dot | Where the user lands |

Rules:
- One flow for each use case. More than about 15 boxes: a use case is hidden in it; take it out and link the parts by name.
- Every screen has at least one arrow out. A screen with none is a dead end and must be fixed or marked as an exit.
- Unhappy paths are drawn in the exception style (dashed outline, red) and stay to the side of the main path.
- Number the screens on the main path, so that a review can refer to them.

In Mermaid, use `flowchart TB` with the theme block of the library's diagram style.

---

## File: `references/where-it-opens.md`

# In place, beside, on top, or a page of its own

For: popup or new page, drawer or dialog, new tab, which kind of message.

## Where something opens
| Place | Fits | Not |
|---|---|---|
| **in the line** (opens downwards, value becomes a field) | short, belongs to this thing, compare with the neighbours | long; pushes everything about |
| **small part at the control** (popover, menu) | choosing, a few settings | reading, typing much; opened only by hover |
| **beside** (drawer, second column) | look at or work on one while the list stays; go through several | needs the whole width; on small windows it becomes a page |
| **on top** (dialog) | short, one matter, has to be settled before going on | long, interrupted, needs what is behind it, opens another dialog |
| **sheet from below** | the same on phones, near the thumb | much typing |
| **a page** | long, interrupted, shared by address, own steps | a choice of two |
| **new tab** | the person wants both; a document; the present one would lose something | as a cure for a "back" that forgets the filter: repair that |

Ask in this order: **Does one need what is behind it?** (beside, in the line) · **How long, how often broken off?** (page with draft) · **Does it need an address?** (page) · **Must it be settled now?** (dialog) · else the smallest that carries it.

A dialog: focus goes in and stays in; Escape and a visible way close it; with entries in it ask or keep them; focus returns to what opened it, or to the next sensible place. Nothing opens a dialog from a dialog: a date is chosen at its field, help is text in place, a question replaces the content.

A new tab is announced, and is no surprise in the middle of a form.

## Which message
| | Stays | Interrupts | For |
|---|---|---|---|
| at the field or the thing | until solved | no | what belongs to it |
| line on the page (banner) | until solved or closed | no | the page or the account |
| toast, snackbar | seconds | hardly | light result of one's own action; undo |
| tooltip | while pointing or in focus | no | the name of a sign, an extra. Never what one needs |
| dialog | until answered | yes | cannot go on without a decision |
| list of messages, badge | until read | no | happened meanwhile |
| whole page | | yes | nothing else is possible here |

- **What one must read or act on does not vanish by itself**, and what reaches people on another page or later has a lasting place.
- What appears on pointing or focus can be closed without moving away, can be pointed at, and stays (WCAG 2.2, 1.4.13, level AA; *Standard*).
- **Not in the middle of typing.** Nothing takes the focus that the person did not call; a key pressed for the text must not press a button.

**Several at once:** order by what the person loses: danger, money, end of a term · what blocks this task · the answer to their own action · news · our wishes. One at a time in front, the rest in a quiet place. Tour, rating and news wait for a finished task, once; a no holds.

## Ask before, or undo after
Ask when it cannot be taken back **and** weighs. The question names thing, number and result; the button says the act ("Delete 12 photos"). The same question at every light step is pressed away unread, and then the heavy one too. Table: `behaviour.md`.

## Moving about
| Wish | Means |
|---|---|
| go back to where I was | back, with filter and position; a path of links shows the levels, not the way one came |
| see where I am | title as in the link, marked entry, also not only by colour |
| switch between parts of one thing | tabs, if one needs them one at a time; not for steps, not for comparing |
| come back to it | recent, starred |
| from this to what belongs to it | link with its kind ("Order 4410"), and the way back |

**Bars that stay** cost height at every moment. Worth it when what is in them is needed at every moment; on low windows and enlarged text let them go. They must not cover the element in focus.

**No right to it:** never concerns this person: leave it out · could be obtained, or holds only now and then: show it with the reason and who decides · seen but not changed: say so at the start. An address opened directly gives a plain page in any case. Rights change while one works: `data-and-recovery.md` in the references of `xnm-states-and-feedback-design`.

---

## File: `scripts/interaction_check.py`

```python
#!/usr/bin/env python3
"""Check a written interaction for behaviour that is missing or contradicts itself, and add up a review of it. Standard library only.

  python interaction_check.py check interaction.json [--strict] [--json report.json]
  python interaction_check.py table interaction.json          the interactions as one table for people
  python interaction_check.py rate review.json                points of a review; critical failures come first

The form of interaction.json stands in references/interaction-record.md. Four kinds of lines are kept apart:
  FAULT    the record contradicts itself, or something that has to be there is not; exit code 1
  LOOK     often a gap, sometimes right: somebody decides
  MISSING  a fact nobody has given yet; not a mistake of the design. With --strict (a specification) it counts as a fault
  ALLOWED  named in "allow" with a reason
States and transitions are checked by flow_check.py of xnm-state-machine-model, links between frames by screen_flow_check.py of
xnm-design-baseline, requirements and tests by trace_check.py of xnm-spec-traceability. This script reads what is written: it does not
know whether a rule is right, and a record without a fault is no proof that the product behaves so.
"""
import json, pathlib, sys

RANK = {"nothing": 0, "sent": 1, "accepted": 2, "working": 2, "completed": 3, "verified": 4}
HEAVY = {"money", "deletion", "message", "irreversible"}
WHERE = {"local", "request", "background", "external"}
OUTCOMES = ("done", "refused", "failed", "partial", "unknown", "cancelled")
WEIGHTS = {"task": 15, "logic": 15, "paths": 12, "errors": 12, "feedback": 10, "effort": 10, "consistency": 8, "accessibility": 8, "continuity": 5, "specification": 5}
SAY = {
    "IXC-01": ("FAULT", "major", "an ID is used twice", "nobody can tell which one a test means", "one ID for each interaction", "count the IDs"),
    "IXC-02": ("FAULT", "major", "it points to something that is not listed", "the reader lands nowhere", "list it, or correct the name", "follow the reference"),
    "IXC-03": ("FAULT", "major", "it leaves the device, and nothing says what happens when it fails", "the user waits, or believes it worked", "an outcome \"failed\" with what is shown and what one can do", "cut the connection and press"),
    "IXC-04": ("FAULT", "critical", "it tells more than is known", "the user relies on something that may not have happened", "say \"sent\" or \"we are working on it\" until completion is confirmed", "let the service accept and then refuse"),
    "IXC-05": ("FAULT", "critical", "a second press is not dealt with, and the effect is heavy", "paid, sent or deleted twice", "\"twice\": how the second one is stopped or recognised", "press twice quickly; press again after a lost answer"),
    "IXC-06": ("FAULT", "critical", "undo is offered for something that cannot be taken back", "the user presses because undo is promised", "prevent before instead: show what will happen, ask once", "press undo and look at the result"),
    "IXC-07": ("FAULT", "critical", "entered work can be lost and nothing says what is kept", "work is gone without a word", "\"keeps\": what, where, how long; or say before leaving that it will be lost", "fail, leave and come back"),
    "IXC-08": ("FAULT", "major", "an outcome that is not success offers no way on", "a dead end", "\"next\": at least one thing to do", "reach the outcome and try to go on"),
    "IXC-09": ("FAULT", "major", "two interactions answer the same trigger in the same state under the same condition", "it depends on chance which one happens", "conditions that exclude each other, or one interaction", "make both conditions true"),
    "IXC-10": ("FAULT", "major", "no outcome completes the task", "nobody knows when the user is done", "\"completes\": true at the outcome that fulfils done_when", "walk the main path to its end"),
    "IXC-11": ("FAULT", "critical", "a rule is written as given, and no source is named", "an assumption becomes a requirement", "name the source, or set the status to assumed", "ask who decided it"),
    "IXC-12": ("LOOK", "major", "the effect is heavy, and an answer that never comes is not dealt with", "the user does it again although it was done", "an outcome \"unknown\" with a way to check before trying again", "drop the answer after the service has done its work"),
    "IXC-13": ("LOOK", "minor", "a wait has no way to cancel or leave", "the user is held", "cancel, or permission to leave and be told", "wait and try to do something else"),
    "IXC-14": ("LOOK", "minor", "something opens on top, and nothing says where the focus goes afterwards", "people with a keyboard or a screen reader lose their place", "\"focus\": back to what opened it, or to the result", "close it with the keyboard"),
    "IXC-15": ("LOOK", "major", "the effect is heavy and nothing prevents an accident", "a slip costs money or data", "show what will happen, ask once, or allow time to take it back", "press by accident"),
    "IXC-16": ("LOOK", "minor", "a confirmation is asked although it can be taken back", "people learn to press yes without reading", "do it and offer undo", "count the confirmations on the main path"),
    "IXC-17": ("LOOK", "major", "work can be lost, and no interruption is described", "a call or a lost connection ends the task", "\"interruptions\": what is kept, asked again, shown on return", "leave in the middle and return"),
    "IXC-18": ("LOOK", "major", "a task moves between devices or people without an owner of its state or a rule for two at once", "both believe they hold the truth", "\"owner\" and \"conflict\"", "change both at the same time"),
    "IXC-19": ("MISSING", "minor", "no requirement and no acceptance criterion", "developers and testers cannot tell when it is right", "\"requires\" and \"accept\"", "write the test from the text alone"),
    "IXC-20": ("MISSING", "minor", "how long it takes, or what is seen meanwhile, is not known", "the feedback cannot be chosen", "ask engineering; until then mark as open", "measure in the product"),
    "IXC-21": ("MISSING", "minor", "it rests on an assumption or an open question", "it may turn out otherwise", "name who decides", "ask"),
}


class Wrong(Exception):
    pass


def read(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as why:
        raise Wrong("%s cannot be read: %s" % (path, why))
    if not isinstance(d, dict):
        raise Wrong("%s is no record" % path)
    return d


def full(x):
    return bool(x.strip()) if isinstance(x, str) else bool(x)


def check(d):
    """[{code, kind, level, where, seen, detail, effect, expected, test, why}]"""
    acts, out = d.get("interactions"), []
    if not isinstance(acts, list) or not acts:
        raise Wrong("no interactions: there is nothing to check")
    screens, needs = {s if isinstance(s, str) else s.get("id") for s in d.get("screens", [])}, {r if isinstance(r, str) else r.get("id") for r in d.get("requirements", [])}
    ids = [a.get("id") for a in acts]

    def add(code, where, detail="", allow=None):
        kind, level, seen, effect, expected, test = SAY[code]
        why = (allow or {}).get(code, "")
        out.append({"code": code, "kind": "ALLOWED" if full(why) else kind, "level": level, "where": where, "seen": seen, "detail": detail, "effect": effect, "expected": expected, "test": test, "why": why})

    for i in sorted({x for x in ids if x and ids.count(x) > 1}):
        add("IXC-01", i)
    same, stake = {}, False
    for n, a in enumerate(acts, 1):
        if not isinstance(a, dict) or not full(a.get("id", "")) or not full(a.get("trigger", "")):
            raise Wrong("interaction %d needs an id and a trigger" % n)
        me, ok = a["id"], a.get("allow", {})
        say = lambda code, detail="", me=me, ok=ok: add(code, me, detail, ok)
        where, effect, results = a.get("where", "local"), a.get("effect", "none"), a.get("outcomes", {})
        if where not in WHERE or effect not in HEAVY | {"none", "reversible"}:
            raise Wrong("%s: where is one of %s, effect one of none, reversible, %s" % (me, ", ".join(sorted(WHERE)), ", ".join(sorted(HEAVY))))
        strange = [o for o in results if o not in OUTCOMES]
        if strange or not results:
            raise Wrong("%s: outcomes are %s%s" % (me, ", ".join(OUTCOMES), "; found %s" % ", ".join(strange) if strange else "; at least one is needed"))
        if screens and a.get("screen") and a["screen"] not in screens:
            say("IXC-02", "screen %s" % a["screen"])
        for r in a.get("requires", []):
            if needs and r not in needs:
                say("IXC-02", "requirement %s" % r)
        for name, o in results.items():
            if screens and o.get("to") and o["to"] not in screens and o["to"] not in ids:
                say("IXC-02", "%s leads to %s" % (name, o["to"]))
            if name in ("refused", "failed", "partial", "unknown") and not full(o.get("next", "")):
                say("IXC-08", name)
            tells, known = o.get("tells", "nothing"), o.get("known", a.get("known", "completed" if where == "local" else "nothing"))
            if tells not in RANK or known not in RANK:
                raise Wrong("%s, %s: tells and known are one of %s" % (me, name, ", ".join(RANK)))
            if name == "done" and RANK[tells] > RANK[known] and RANK[tells] > 2:
                say("IXC-04", "tells \"%s\", known is \"%s\"" % (tells, known))
        if where != "local" and "failed" not in results:
            say("IXC-03")
        if effect in HEAVY and not full(a.get("twice", "")):
            say("IXC-05")
        if effect in HEAVY and full(a.get("undo", "")) and effect != "deletion" and not full(a.get("undo_source", "")):
            say("IXC-06", "undo: %s" % a["undo"])
        if a.get("input") and not full(a.get("keeps", "")):
            say("IXC-07")
        stake = stake or bool(a.get("input"))
        if full(a.get("rule", "")) and a.get("rule_status", "assumed") == "given" and not full(a.get("rule_source", "")):
            say("IXC-11", a["rule"])
        if where in ("request", "external") and effect in HEAVY and "unknown" not in results:
            say("IXC-12")
        w = a.get("wait", {})
        if where in ("background", "external") and not (full(w.get("cancel", "")) or full(w.get("leave", ""))):
            say("IXC-13")
        if a.get("opens") and not full(a.get("focus", "")):
            say("IXC-14", "opens %s" % a["opens"])
        if effect in HEAVY and not full(a.get("prevents", "")) and not full(a.get("undo", "")):
            say("IXC-15")
        if effect == "reversible" and a.get("asks_first"):
            say("IXC-16")
        if where != "local" and not (full(w.get("takes", "")) and full(w.get("shows", ""))):
            say("IXC-20")
        if not a.get("requires") or not a.get("accept"):
            say("IXC-19", "no " + " and no ".join([x for x, k in (("requirement", "requires"), ("acceptance criterion", "accept")) if not a.get(k)]))
        if a.get("status", "known") != "known" or a.get("open"):
            say("IXC-21", a.get("open") or a["status"])
        at = (a.get("screen", ""), a.get("from", ""), a["trigger"].strip().casefold(), str(a.get("if", "")).strip().casefold())
        if at in same:
            say("IXC-09", "%s and %s: \"%s\"%s" % (same[at], me, a["trigger"], " if " + a["if"] if a.get("if") else ""))
        same.setdefault(at, me)
    if not any(o.get("completes") for a in acts for o in a["outcomes"].values()):
        add("IXC-10", "whole record", d.get("done_when", ""), d.get("allow"))
    if stake and not d.get("interruptions"):
        add("IXC-17", "whole record", "", d.get("allow"))
    for s in d.get("surfaces", []):
        if not full(s.get("owner", "")) or not full(s.get("conflict", "")):
            add("IXC-18", s.get("task", "?"), "%s to %s" % (s.get("from", "?"), s.get("to", "?")), s.get("allow"))
    order = {"FAULT": 0, "LOOK": 1, "MISSING": 2, "ALLOWED": 3}
    return sorted(out, key=lambda x: (order[x["kind"]], {"critical": 0, "major": 1, "minor": 2}[x["level"]], x["code"]))


def table(d):
    cell = lambda t: str(t or "").replace("|", "/").replace("\n", " ")
    out = ["| ID | Where | When | If | The user sees | Outcomes | Kept | Twice | Status |", "|---|---|---|---|---|---|---|---|---|"]
    for a in d["interactions"]:
        o = "; ".join("%s: %s%s" % (k, v.get("shows", ""), " → " + (v["next"] if isinstance(v["next"], str) else ", ".join(v["next"])) if v.get("next") else "") for k, v in a["outcomes"].items())
        out.append("| %s |" % " | ".join(cell(x) for x in (a["id"], " ".join(x for x in (a.get("screen", ""), a.get("from", "")) if x), a["trigger"], a.get("if", ""), a.get("shows", ""), o, a.get("keeps", ""), a.get("twice", ""), a.get("status", "known"))))
    return "\n".join(out)


def rate(d):
    """(mean 0..4 or None, lines). Criteria that do not apply are left out by name and with a reason, and the others keep their proportion."""
    scores, crit, lines, total, got = d.get("scores", {}), d.get("critical", []), [], 0, 0.0
    unknown = [k for k in scores if k not in WEIGHTS]
    gaps = [k for k in WEIGHTS if k not in scores]
    if unknown or gaps:
        raise Wrong("criteria %s" % ("unknown: " + ", ".join(unknown) if unknown else "not judged: " + ", ".join(gaps)))
    for k, s in scores.items():
        if s.get("value") is None:
            if not full(s.get("why", "")):
                raise Wrong("%s does not apply: say why" % k)
            lines.append("does not apply: %s (%s)" % (k, s["why"]))
            continue
        if isinstance(s["value"], bool) or not isinstance(s["value"], (int, float)) or not 0 <= s["value"] <= 4 or not full(s.get("seen", "")):
            raise Wrong("%s needs a value from 0 to 4 and what was seen" % k)
        total, got = total + WEIGHTS[k], got + WEIGHTS[k] * s["value"]
    if not total:
        raise Wrong("nothing applies")
    return round(got / total, 2), ["CRITICAL: %s" % c for c in crit] + lines


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        if len(argv) < 2 or argv[0] not in ("check", "table", "rate"):
            print(__doc__)
            return 2
        d = read(argv[1])
        if argv[0] == "table":
            check(d)
            print(table(d))
            return 0
        if argv[0] == "rate":
            mean, lines = rate(d)
            print("\n".join(lines + ["%.2f of 4 over the criteria that apply: an estimate of %s%s" % (mean, d.get("reviewer", "a reviewer who is not named"), "; not ready, whatever the points say" if d.get("critical") else "")]))
            return 1 if d.get("critical") else 0
        found, strict = check(d), "--strict" in argv
        for x in found:
            print("%s %s %s: %s%s%s" % (x["kind"], x["code"], x["where"], x["seen"], " (%s)" % x["detail"] if x["detail"] else "", ". Allowed: %s" % x["why"] if x["why"] else ". " + x["effect"][0].upper() + x["effect"][1:] + ". Expected: " + x["expected"] + ". Test: " + x["test"]))
        n = {k: sum(x["kind"] == k for x in found) for k in ("FAULT", "LOOK", "MISSING", "ALLOWED")}
        print("%d interactions: %d faults, %d to look at, %d facts missing, %d allowed. A written behaviour is no working one" % (len(d["interactions"]), n["FAULT"], n["LOOK"], n["MISSING"], n["ALLOWED"]))
        if "--json" in argv:
            pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return 1 if n["FAULT"] or strict and n["MISSING"] else 0
    except (Wrong, AttributeError, TypeError, KeyError, IndexError) as why:
        print("Not done: %s" % why)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
