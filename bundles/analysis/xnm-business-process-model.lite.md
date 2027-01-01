# xnm-business-process-model

> Model a business process as a UML activity diagram with swimlanes or in BPMN, as a picture, a web page or editable layers in Figma. Use to understand or redesign how work flows across people and systems, to find the gaps between today and the goal, or to start from events. Not for: one customer's experience over time with emotions and touchpoints (xnm-journey-map-service-blueprint), messages exchanged between systems (xnm-sequence-model) or the screens of one user task (xnm-interaction-flow-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Business Process Model

Use when the question is how work gets done: which roles and systems take part, what each does, where it is handed over, where it waits and where it goes wrong. The result is one activity diagram with swimlanes per process, a step table, and findings.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-business-process-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- A description of the process from any source: interview notes, a procedure document, tickets, a walkthrough by someone who does the work.
- Which version is wanted: **as-is** (what happens today, including workarounds) or **to-be** (the proposed process). Never mix them in one diagram.
- Where the process starts (the trigger) and where it ends (the result that matters to the business).

## Method
1. **Name the process** with a verb and an object ("Refund an order") and fix its trigger and its end results, including the unsuccessful ones.
2. **List the participants**: roles, not people's names; systems that act by themselves count as participants. Each becomes a lane.
3. **Write the steps** in a table before drawing. One row is one action by one participant: verb + object, at the same level of detail throughout. If a step needs "and", it is two steps.
4. **Add the control flow**:
   - decision: a question with named outcomes; every outcome leads somewhere;
   - parallel work: a fork where work splits and a join where it comes together again;
   - exceptions: what happens when a step fails or an outcome is "no"; they are part of the process, not noise;
   - loops: where work goes back, and what stops the loop;
   - what nobody decides: no answer comes, somebody cancels or changes it midway, there are several at once. Read `references/beyond-the-happy-path.md` and ask it of each step that waits, commits or handles more than one;
   - **two organisations, or anybody whose work is not ours to direct:** each side is a process of its own with its own start and end; what passes between them is a named message, never one line of work running through both. Read "Between organisations" in `references/bpmn-in-depth.md`, also when nobody asked for BPMN;
   - messages, deadlines or changes of data drive the process, or BPMN is asked for: `references/events-and-bpmn.md`, with the symbols the script draws.
5. **Record what the diagram cannot show**, in the step table: the input and output of each step, the system used, the rule applied (`xnm-business-rules-decision-model`), and for an as-is process the time taken and the waiting time where known. Use only figures the source gives; otherwise leave the cell empty and list the question.
6. **Analyse** an as-is process: count the handovers between lanes, find the waits, the rework loops, the steps done twice, the decisions made late, the steps with no owner. For a to-be process, say for each change which finding it answers. Today and the goal both there, or "what is missing": `references/gap-analysis.md`.
7. **Draw** (below), look at the result, and correct it. The script also walks every way through the process and prints lines with `flow:`: repair what is stuck, runs twice, has no way out, is cut off or never reached, or say why it is meant. That is the logic of the flow, no proof that the process or the BPMN is right: say so when you report it.
8. **Confirm** with someone who does the work. An as-is model built from documents alone is marked `Unconfirmed`.

## Drawing the diagram
Read `references/diagram-style.md` first: it holds the rules every diagram in this plugin follows.

**Where it goes.** What the user names; else a web page where somebody will read it, a picture for a document. All come from one file and one layout:

| Wanted | Command | Result |
|---|---|---|
| Web page | `python scripts/swimlane.py process.json process.html` | One file: the diagram, and the steps as a table. Pointing at a step shows only its lines |
| Picture | `… process.svg` | For a document, a slide or a report (`report.md` in the references of `xnm-presentation-website`) |
| Another BPMN tool | `… process.bpmn` | A BPMN 2.0 file with its picture: `references/bpmn-in-depth.md` |
| Figma | `… process.js` | Code that builds the diagram in a design file: see below |

**Where code can run**, write the process as JSON and draw it with `scripts/swimlane.py`. By default it draws a portrait diagram that fits a tall page or a phone screen: the lanes are columns, time runs from top to bottom, and the lines are routed at right angles around the steps. Add `"orientation": "landscape"` for lanes as rows, when the user asks for it or for a slide:
```json
{
  "title": "Refund an order",
  "subtitle": "To-be · v0.2 · 2026-01-15",
  "lanes": ["Customer", "Support agent", "Finance system"],
  "nodes": [
    {"id": "start", "type": "start", "lane": "Customer"},
    {"id": "a1", "type": "action", "lane": "Customer", "label": "Request a refund"},
    {"id": "a2", "type": "action", "lane": "Support agent", "label": "Check the order"},
    {"id": "d1", "type": "decision", "lane": "Support agent", "label": "Within 30 days?"},
    {"id": "x1", "type": "action", "lane": "Support agent", "label": "Explain the refusal", "exception": true},
    {"id": "a3", "type": "action", "lane": "Finance system", "label": "Create the refund"},
    {"id": "a4", "type": "action", "lane": "Customer", "label": "Receive the outcome"},
    {"id": "end", "type": "end", "lane": "Customer"}
  ],
  "edges": [
    {"from": "start", "to": "a1"}, {"from": "a1", "to": "a2"}, {"from": "a2", "to": "d1"},
    {"from": "d1", "to": "a3", "label": "Yes"}, {"from": "d1", "to": "x1", "label": "No"},
    {"from": "a3", "to": "a4"}, {"from": "x1", "to": "a4"}, {"from": "a4", "to": "end"}
  ]
}
```
Node types: `start`, `end`, `action`, `decision`, `fork`, `join` (for BPMN also `event`, `gateway`: `references/events-and-bpmn.md`); `"exception": true` marks an exception step; `"object": true` on an action node draws a data object, the thing the steps work on, named with its status (`Post [Draft]`). The script finds the places of the steps itself, numbers them as they are read and prints the numbers: use them in the step table. For the page, a node can also carry `input`, `output`, `system`, `rule`, `time` and `note`, which become columns; in another language give `lang` and `words`.

Look at the result, as a picture, before delivering: no label cut, every outcome beside its line, reading order top to bottom. A label too long for its shape stops the script with a message: shorten it. It warns when an outcome has no clear place. If a line takes a confusing route, change the order of the lanes so that lanes which exchange most work are neighbours, or split the process in two.

**In Figma.** A link to a file with "draw it there" is a yes for that file; without a link, make a new one and say where it is. Run `process.js` unchanged with the tool that runs code in the file; it needs a connection that writes (`connection.md` in the references of `xnm-figma-production`).
- It adds one frame beside what is there: steps are instances of components with their text as a property, colours are variables, lines and outcomes are named layers. A second diagram on the page uses the same parts.
- Read the answer: numbers of lanes, steps and lines as in the file, `over` empty (texts that do not fit). Then look at a picture of the frame.
- **Lines are drawn and do not follow a step that is moved.** Texts and colours are changed in Figma; for another order or a new step change the JSON and build again beside the old one, which is removed only after a yes. Say this when handing over.
- No connection that writes: deliver the page or the picture, and say that nothing is in Figma.

**Where no code can run**, give the same model as a Mermaid flowchart with one subgraph per lane, using the theme in `references/diagram-style.md`, and say that lanes drawn this way are not aligned as bands.

**Limits per diagram**: at most 4 lanes in portrait (5 in landscape) and about 15 steps. A longer process is drawn as one overview (each step a sub-process) and one diagram per sub-process.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-01 | One start trigger (in BPMN for each pool that is drawn open); every path reaches an end; no step is a dead end. As-is: a break that really happens stays in the picture and is a finding about the process, not a fault of the model | C |
| BPM-02 | Every step is in the lane of the participant who does it; no step sits on a line between lanes | M |
| BPM-03 | Every decision is a question, and each outgoing line carries its outcome; the outcomes cover every case | C |
| BPM-04 | Every fork has its join, or the model says why the branches never meet | M |
| BPM-05 | Steps are verb + object, at one level of detail; no step hides a decision ("check and approve") | M |
| BPM-06 | Failure and refusal paths are drawn, not left out | M |
| BPM-07 | Every loop has a condition that ends it | M |
| BPM-08 | As-is and to-be are separate diagrams, each labelled with version and date | M |
| BPM-09 | Times, volumes and rates come from a source; none is estimated without saying so | C |
| BPM-10 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |
| BPM-11 | Every step that waits for somebody or for another system says how long and what happens then, or stands under the open questions | M |
| BPM-12 | It is said who may cancel or change it, up to which step, and what is undone and by whom | M |
| BPM-13 | Where several things or people take part, it is said whether all are needed and what happens when only some succeed | M |

BPM-14 to 18 stand in `gap-analysis.md`, BPM-19 to 23 in `events-and-bpmn.md`, BPM-24 to 29 in `bpmn-in-depth.md`; they count only when that page was used.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Step | "Refund handling" | "Check the order", "Create the refund", "Notify the customer": three steps in two lanes |
| Decision | A diamond labelled "Check" with two unlabelled lines | "Within 30 days?" with lines "Yes" and "No", both leading to a step |
| Happy path only | The diagram ends at "Refund paid" | A "Payment rejected" outcome leads back to the agent, with the limit on retries |
| Lanes | Lanes named after people or departments' nicknames | "Customer", "Support agent", "Finance system": roles and systems |
| Analysis | "The process is slow." | "Four handovers; the refund waits for the daily finance batch (source: ops lead). The to-be process removes two handovers by creating the refund at approval." |

## Output
```
# Process model – <process name> – <as-is | to-be> – v<n> – <date>
Trigger: … · End results: … · Participants: … · Confirmed by: <name, date> | Unconfirmed

## Diagram
<the page, the picture, the link to the Figma frame, or the Mermaid source>

## Steps
| # | Lane | Step | Input | Output | System | Rule | Time / wait (source) |

## Checked
Flow walked by the script: <result> · for BPMN also: notation, schema, opened in <tool>: <yes, no, not done>

## Findings (as-is) or changes (to-be)
| # | Where (step) | Finding or change | Evidence | Effect |

## Open questions
```
The steps feed `xnm-use-case-model` (each step a system supports is a candidate use case), `xnm-requirements-analysis` and `xnm-abnormal-case-finder`.

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/beyond-the-happy-path.md`

# What a process forgets

Yes, no and "goes wrong" are usually drawn. What is missing is what nobody decides: silence, a change of mind, and more than one of something. Open this page for every to-be process, and for an as-is process where people say "that depends" or "we sort it out by phone".

Go through the steps and ask only what can really happen there and changes who does what. Three cases that matter are better than a full list. **The answer comes from the people who own the process:** a period, a limit or a right that no source gives is an open question, never a number of your own.

**In BPMN** a wait is not a decision: an event-based gateway, or a timer on the edge of the task (`events-and-bpmn.md`). The decisions "Answer in 2 days?" below are for the plain activity diagram.

## Nobody answers
Ask at every step that waits for a person, another organisation or a system. The other side is an organisation: also "Between organisations" in `bpmn-in-depth.md`; whoever stops waiting tells the partner.

| Ask | Then in the model |
|---|---|
| How long is waited, from which moment, in calendar or working days? | A decision "Answer in 2 days?" with both outcomes. The period stands in the step table with its source |
| What happens first: a reminder, somebody else, or the end? How many times? | The loop with what stops it ("Already reminded once?") |
| Who takes over when the person is away or has left? | A step in the lane of the role that takes over |
| Does silence mean yes, no, or nothing? | An outcome of its own. Silence is not drawn as a yes unless a rule says so |
| What is held meanwhile (a room, an amount, a place), and when is it let go? | A step "Release …" on the way out |
| What if the answer comes after the time is over? | It happened before, or something was let go meanwhile: a way of its own in the picture, from the late answer to its end, with what the other side is told. Else a line in the table: accepted, refused, or starts anew |
| A system does not answer: did it do the work or not? | "Outcome known?" before a second try, so that nothing is paid or sent twice |

## Somebody stops or changes it midway
| Ask | Then in the model |
|---|---|
| Who may cancel, and up to which step? | The step after which it is no longer possible is named in the table: the point of no return |
| What has been done by then and must be undone, by whom, in which order? | One step for each thing to be undone: give the money back, release the place, tell the supplier. What cannot be undone is said |
| Who has to hear of it? | A step for each party that has begun to work |
| Something is changed after it was approved: does the approval still hold? | A decision "Still within the approval?"; the no leads back to the approval |
| Is there a cost, and who bears it? | A rule, by `xnm-business-rules-decision-model` |

**Draw it once.** Cancelling is possible at many steps; a line from each of them hides the process. Make it a diagram of its own ("Cancel a booking") with its own start, and say in the step table from which steps it can begin and what each has to undo.

## More than one at a time
| Ask | Then in the model |
|---|---|
| One request holds several things: are they handled together or each for itself? | The step says so: "Check each item". What happens to one item is a diagram of its own if it has more than two steps |
| Several people decide: is the first answer enough, all of them, or a number? What if they disagree? | "All answered?" or "Two approvals?" as a decision, and the outcome when they disagree |
| Some succeed and some fail: does the rest go on, wait, or stop? | An outcome "Some" beside "All" and "None" |
| The same request comes twice, or two people work on one case | A decision "Already open?" near the start; who has the case is written down in a step |
| Is the number known at the start, or can more be added on the way? | Until which step more can be added |

## In the diagram or beside it
- **In the diagram:** what happens often, or costs money, rights, safety or trust when it is forgotten.
- **In the step table or as an open question:** the rest, in one line each.
- More than about 15 steps: take a branch out as a diagram of its own rather than drawing smaller.
- State what was asked and does not apply, in one line. Nobody can see otherwise that it was looked at.

The states an object can be in while it waits or is cancelled belong to `xnm-state-machine-model`; what a person sees on the screen then, to `xnm-abnormal-case-finder`.

## Weak and strong
| Weak | Strong |
|---|---|
| "Wait for approval" | "Ask for approval", then "Answer in 2 days?": yes, on to the decision; no, one reminder; still nothing, the room is released (period: office manager, 12 May) |
| "The order can be cancelled at any time" | Up to "Hand over to the carrier"; before it the payment is returned, after it the order becomes a return |
| "Managers approve" | Both managers approve; if one refuses, the request goes back with the reason |

## Sources
That a deadline that passes, work that fails, somebody who is not available, a signal from outside and a broken rule each need their own answer, planned when the process is designed: [N. Russell, W. van der Aalst, A. ter Hofstede, Workflow Exception Patterns](https://www.vdaalst.com/publications/p325.pdf). Several instances of one step, cancelling a step or the whole case, and the milestone after which something is no longer possible: [the workflow patterns, overview](https://en.wikipedia.org/wiki/Workflow_pattern). The questions and the ways of drawing are this library's own.

---

## File: `references/bpmn-in-depth.md`

# BPMN in depth

Read when a model in BPMN has more than one organisation, work done once for each item, interruptions, undoing or a rare way of joining; when it goes to another BPMN tool; or when somebody asks whether it is right. What the common symbols mean and how they are drawn: `events-and-bpmn.md`.

**Contents:** what may be claimed · what a marker does · which event may stand where · once for each item · between organisations and how a message finds its case · rare ways to split and join · when the rules give way · to and from other tools · checks

## What may be claimed
Five different questions. Answer each by itself, in the report too; a yes to one is no yes to the next.

| Question | Who answers | May be written |
|---|---|---|
| Can the steps be gone through? | `process_check.py`, lines `flow:` | "Flow walked: no fault found", with what the walk does not see |
| Are the symbols used as the standard allows? | the same script, lines `bpmn:`, for what this file format holds | "Notation checked by the script and by this page" |
| Is the file well formed? | the schema of the OMG | "Valid against the BPMN 2.0 schema" |
| Does another tool read it? | that tool, opened | "Opens in <tool, version>" |
| Is it how the work is or shall be? | the people who do and own the work | "Confirmed by <name, date>" |

Never "valid BPMN", "verified" or "correct" from a clean walk. The walk knows no conditions, data, times or second case. It takes a deadline as always possible and a message as never lost.
**Sound is not the same as right:** a process can end properly and still pay twice, or pay the wrong person. **Not sound is not always wrong:** work that is meant to be cut off or done twice is allowed when the model says so.

## What a marker does
| Where | Rule | Watch |
|---|---|---|
| Step, several lines in | Runs once for each marker that comes | Right behind a decision; twice behind a parallel split |
| Step, several lines out | All start; lines with a condition only when it is true | At least one must be true, or a default line |
| Exclusive split | First condition that is true, in the order given | None true and no default: the case fails. Conditions must cover all and not overlap, or their order is part of the rule |
| Inclusive split | Every condition that is true | The same: a default for "none" |
| Inclusive join | Waits only for markers that can still arrive | In loops tools differ: keep split and join of one block in pairs |
| Parallel join | One marker from each line | A second marker on one line stays and joins the next round |
| Event-based gateway | The first event wins, the others are no longer awaited | At least two; only awaited messages, deadlines, signals, conditions or receive tasks, no other line into them, no mixture of message events and receive tasks |
| Plain end | Takes its own marker; the process is over when none is left | |
| Terminate end | Takes all markers of its own process or sub-process; the level above goes on. In work done for each item it ends that one item | Messages already sent are not taken back |
| Error end | Goes up to the nearest edge event that catches this error, and stops everything in between | Nobody catches it: the standard leaves the result open, so name a catcher |
| Escalation | Goes up in the same way; the work below goes on unless the catcher interrupts | Nobody catches it: nothing happens |

## Which event may stand where
| Event | Starts a process | Awaited in the flow | On the edge | Sent in the flow | End |
|---|---|---|---|---|---|
| Message, signal | yes | yes | yes, both kinds | yes | yes |
| Timer, condition | yes | yes | yes, both kinds | no | no |
| Escalation | no | no | yes, both kinds | yes | yes |
| Error | no | no | yes, always interrupting | no | yes |
| Compensation | no | no | yes; it waits until the step is completed and interrupts nothing | yes | yes |
| Cancel | no | no | only of a transaction | no | only in a transaction |
| Plain | yes | no | no | yes, as a milestone reached | yes |

An **event sub-process** starts by any of the first five, while its parent is at work; no line goes in or out. Interrupting: once, and it replaces the rest; an error always interrupts. Not interrupting: each time. Take it when the same thing may happen anywhere in the parent, an event on the edge when what follows lies outside.

- **Message or signal:** a message goes to one receiver and finds its case. A signal goes to everybody who listens at that moment, in every process; who listens later has missed it. "The order was paid" for one order is a message.
- **Timer:** a date, a period or a rhythm. A rhythm on the edge that does not interrupt fires again and again: say how often. From which moment it counts, and in which calendar, stands in the step table.
- **Error or outcome:** the step gave a valid answer nobody likes (refused, not covered): gateway. The step could give no answer: error. A deadline is a timer and not an error.
- **Compensation:** for completed steps only, normally last done first undone, with the data as they were then. A step that was interrupted or failed cleans up after itself. The handler has no line in or out but the dotted one.

## Once for each item
Four things have to be said, else it is a question to the owner: **over what** (each line of the order), **one by one or side by side**, **when it is enough**, **what happens to the rest and to a failure**.

| Need | Model | Except |
|---|---|---|
| Number known when the step begins | Multi-instance over the list; the number is fixed at that moment | Items that come later are not in it |
| Items are added while others are at work | A loop that asks "Another one?", or an event sub-process that does not interrupt and starts one for each | Not multi-instance |
| Two of three are enough | Multi-instance with "until": the others are stopped at that moment | They must go on and only their result is ignored: say so, and let them end by themselves |
| The first answer counts | The same with one | The late answers still arrive: say what they are told |
| One failure stops all | The error leaves the step and stops the others | It shall stop only itself: catch it inside, for each item, and collect the failures |
| Each depends on the one before, or they share something that only one can use | One by one | |
| Approval by two people | Two may not be the same person: a rule, no symbol shows it | |
| Each item has a life of its own (its own dates, its own end) | A process of its own for each, started by a message | |

Markers inside the items do not mix with those outside: the step is over when the last needed item is.

## Between organisations
1. **One pool for each process that runs by itself.** Usually another organisation. Also a process of ours with another rhythm: orders come one at a time, the invoice run once a month; one pool for both is wrong, they are joined by messages or by shared data.
2. **Its steps are not known, or not ours to say:** a closed pool, or here no lane and the party in the name of the event. Do not invent steps for others. Known: then also its start and its end.
3. **Each side must be able to finish by itself.** Every wait for the other has a second way out: deadline, withdrawal, refusal. Both wait for each other: `process_check.py` finds it.
4. **What does the other side know?** Whoever ends early (deadline, cancellation) tells the partner, or the partner works on for nothing.
5. **An answer that comes too late** stays unread. Decide: ignored, answered, or opens a new case.
6. **Many of them** (three suppliers): a pool with several participants, and for each its own request, its own answer, its own key. One "Answer received" for three offers is a fault that only this question finds.

**How a message finds its case**
| Ask | Weak | Strong |
|---|---|---|
| By which fact? | The customer's name; the date | A number both sides hold and that stands in every message; for each request its own, when one case asks several times |
| Who sets it, and is it in the first message? | "The system knows" | "We send the claim number, the maker returns it" |
| No case fits, or it is closed | Not said | To a person, or refused with a reason |
| Two cases fit | Not said: with some engines chance decides | The key is unique among open cases, or a rule says which |
| It comes before we wait for it | Lost without notice | Kept for a stated time, or we wait before we ask: a parallel split before the request |
| It comes twice | Handled twice | Recognised by its own number, answered the same way, done once |
| The start message comes again while the case is open | A second case | Joined to the first, or a second one on purpose |

The standard says what a key is, not whether a message is kept or how a doubled one is found: that is the engine's part. It goes to the engineers as a requirement (`xnm-technical-input-to-design`, `xnm-sequence-model`).

## Rare ways to split and join
| Pattern | When | In BPMN | What to say with it |
|---|---|---|---|
| Deferred choice | The world decides, not our data | Event-based gateway | What the ways not taken do with a late event |
| Synchronising merge | One or more ways, and all taken ones are needed | Inclusive split and join as a pair | |
| Multiple merge | What follows is meant to run for each way | Parallel split, no join | "Runs once for each of …": the script reports it as "twice" |
| Discriminator, N out of M | The first, or N, are enough | Same work for each: multi-instance with "until". Unlike work: a complex gateway, which few tools run, or a sub-process with a terminate end after the first | Are the others stopped, or do they end by themselves unheard? |
| Cancel one step, a part, the case | Something makes the work needless | Interrupting event on the step, on a sub-process around the part, on the whole | What has been done and is undone, who hears of it |
| Milestone | Allowed only while the case is in a state | No symbol: a condition or an event sub-process in the part where it is allowed | The step from which it is no longer allowed |
| Interleaved, one at a time | Any order, never two together | No plain symbol: an ad hoc sub-process in sequence | Who picks the next one |
| Critical section | Two cases may not do it at the same time | No symbol: a separate process that gives and takes back the right | What happens when it is never given back |
| Free loop | Going back to several places | Exclusive gateways | What stops it, and what of the earlier result still counts |

A pattern without a symbol is not forced into one: one sentence beside the diagram is clearer. A rare gateway that the readers do not know is replaced by a longer drawing they do know.

## When the rules give way
- **A finding that the facts rule out** (two decisions that ask the same thing can never differ): best redraw, so that it is asked once. Else write the fact beside it.
- **For people to read:** plain steps, without start in the partner's pool, no task types. **For a system to run:** none of these shortcuts.
- **As-is:** draw what happens, also when it is not sound. The fault is the finding; do not repair it in the picture.
- **House rules on names** (ends as states, gateways as questions, no two with one name) are style: they help, and a team may have others. The lines marked `must` are the standard.

## To and from other tools
`python scripts/swimlane.py process.json process.bpmn` writes a BPMN 2.0 file with its picture, lanes as rows. Before handing over:
1. Repair or explain every line `flow:` and `bpmn: must`.
2. Check it against the schema where it is at hand (`xmllint --schema BPMN20.xsd process.bpmn`), and open it in the tool of the receiver. Look at it. Not possible: say that it has not been opened there.
3. Say what is not in it: data objects, the inside of sub-processes and called processes, conditions as formulas, forms, services. It is marked as not executable; "until" and conditions are words and no formulas.
4. From then on there are two files. Agree which one is changed; nothing is carried back by itself. This library does not read `.bpmn`: for a file from elsewhere build the JSON from it, and say what was left out.

What the format here cannot hold (event sub-process, transaction, complex gateway, link, several participants in one pool, a sub-process drawn open): in the step table, or in the receiver's tool after the hand-over. It is never replaced silently by something that looks alike.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-24 | The report says for each of the five questions whether it was answered and by what; no "valid" or "correct" from the walk alone | C |
| BPM-25 | Each awaited message has a key that is unique among open cases, a way out when it does not come, and an answer for early, late, doubled and unknown ones, or this is listed as not decided | M; C for money, rights or safety |
| BPM-26 | Work done for each item says over what, in which order, when it is enough, and what happens to the rest and to a failure | M |
| BPM-27 | Every split has a way for "none of these", every error a place that catches it | M |
| BPM-28 | A rare pattern says what happens to the ways that are no longer needed | M |
| BPM-29 | A `.bpmn` file was opened in another tool, or it is said that it was not; what is missing in it is named | M |

**Sources:** OMG, BPMN 2.0.2, chapters on events, gateways, activities and execution semantics; [rules drawn from it, by page](https://cloud.trisotech.com/bpmnrulebook/bpmn-rule-book/event-gateways.html); B. Silver, BPMN Method and Style, [rules and style](https://method-and-style.pages.dev/blog/the-rules-of-bpmn); W. van der Aalst, A. ter Hofstede and others, [workflow patterns](https://en.wikipedia.org/wiki/Workflow_pattern); Camunda on [messages](https://docs.camunda.io/docs/components/concepts/messages/) and [recurring situations](https://camunda.com/best-practices/modeling-with-situation-patterns/), an example of how one engine fills what the standard leaves open; F. Corradini and others on [soundness between organisations](https://arxiv.org/abs/1809.06178v1). The wording, the checks and what the script looks at are our own.

---

## File: `references/diagram-style.md`

# Diagram style

One style for every diagram this library draws, so that a set of models reads as one document. This file is generated from `docs/diagram-style.md` of the library; it is the same in every skill that draws diagrams.

**Contents:** What a good diagram does · Naming · Colour and line · Title block · Mark · Mermaid theme · Choosing the format · Before delivering

## What a good diagram does
- **One question per diagram.** State it in the title ("Refund an order: to-be process"). If the diagram answers two questions, draw two.
- **Small enough to read at once.** About 15 shapes at most. Past that, draw an overview and one detail diagram per part.
- **Portrait first.** Diagrams are drawn to fit a tall page or a phone screen (about 9:16): the flow runs from top to bottom and the picture grows downwards, not sideways. A diagram that would be wider than it is tall is turned, split, or cut down. Use landscape only when the user asks, for a slide, or where real screens stand side by side (a wireflow: main path from left to right, one board for each use case).
- **One direction of reading.** Top to bottom for processes, state machines and class diagrams; sequence diagrams read downwards by nature, so keep their participants few (about four) to stay narrow. The normal path is a straight line; exceptions branch off to its side.
- **Few crossings.** Reorder lanes, participants or classes until lines that cross are the exception. If a crossing cannot be avoided, the diagram is probably two diagrams.
- **The words carry the meaning.** Every shape and every line is labelled in the language of the business. A reader should not need the text beside the diagram to understand it.

## Naming
| Element | Form | Example |
|---|---|---|
| Process step, use case | Verb + object, sentence case | Check the order |
| Decision | A question | Within 30 days? |
| Outcome on a line | The answer | Yes · No · Rejected |
| State | Adjective or past participle | Approved |
| Event | Who does what, or what happens | payment confirmed |
| Entity | Singular noun | Order line |
| Relation | Verb, read in one direction | places |
| Lane, actor, participant | A role or a system, never a person's name | Support agent |

Keep a label to four words where possible. Use one term for one thing in every diagram of a set, taken from the glossary.

## Colour and line
Colour is used sparingly and never alone: whatever colour says, a label, a line style or a shape says too, so the diagram still reads in greyscale and for people who do not tell colours apart.

| Use | Fill | Outline | Text |
|---|---|---|---|
| Step, state, use case | blue `#EAF2FF` | `#4A7BD0`, 1.5 px, rounded corners (10 px) | `#17305C`, semibold |
| Data object (the thing the steps work on, with its status: `Post [Draft]`) | green `#E2F5ED` | `#1F8062`, 1.5 px, nearly square corners (3 px) | `#0F4A39`, bold |
| Good end (a final state that is not a failure) | green `#E2F5ED` | `#1F8062` | `#0F4A39` |
| Decision | orange `#FFF2D9` | `#B7751A` | `#573706` |
| Exception or failure path | red `#FDECEB` | `#C5352B`, dashed | `#7F1D1D` |
| Lane or system header | dark `#26334A` | – | white, semibold |
| Lane body | white and `#F5F7FA` in turn | `#D3DAE4` | – |
| Lines and arrows | – | `#475467`, 1.5 px, rounded corners, solid filled arrowhead; `#C5352B` where a process line leads into a failure step | – |
| Label on a line | white | `#D3DAE4` in a process, none elsewhere | `#1B2538` |
| Start and end | `#1B2538` dot; ring with a dot | – | – |
| Notes and open questions | `#FFFBEB` | `#D97706` | `#1B2538` |

- Typeface: Inter, or the nearest sans-serif available; title 18 to 20 px bold, shape names 13 px semibold, labels 11.5 to 12 px; never below 11 px at the size it will be read.
- Shapes are flat, filled with colour and outlined: no shadows, no gradients, no glow, no decorative curves. The lanes stay behind; the outlined shapes carry the content.
- Lines are darker than anything behind them, so that the eye can follow the flow; they run straight or at right angles with rounded corners and end in a solid arrowhead. Lines to the same step may join; other lines never share a way.
- One colour, one meaning: blue is something done or a state, green is an object or a good end, orange is a decision, red (always dashed) is a failure.
- Text contrast is at least 4.5:1 against its fill; every outline of a shape is at least 3:1 against the lane behind it.

## Title block
Every diagram carries, in or directly under the picture: a title, what kind of model it is (as-is or to-be; business or system level), a version and a date. A diagram built from documents alone and not yet confirmed by the people who know says `Unconfirmed`.

## Mark
Diagrams carry no mark by default. When the user asks for one, add `"mark": true` to the description given to a drawing script: it draws the small visible mark `xnm` in the bottom right corner, in grey. Under a Mermaid diagram, end the caption line with `· xnm` on the same request. Nothing is ever hidden in metadata.

## Mermaid theme
Where a diagram is written in Mermaid, start it with this block so that all diagrams share the style:
```
---
config:
  theme: base
  fontFamily: "Inter, Arial, sans-serif"
  themeVariables:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 14px
    primaryColor: "#EAF2FF"
    primaryBorderColor: "#4A7BD0"
    primaryTextColor: "#17305C"
    lineColor: "#475467"
    secondaryColor: "#E2F5ED"
    secondaryBorderColor: "#1F8062"
    secondaryTextColor: "#0F4A39"
    tertiaryColor: "#F5F7FA"
    tertiaryBorderColor: "#D3DAE4"
    clusterBkg: "#F5F7FA"
    clusterBorder: "#D3DAE4"
    edgeLabelBackground: "#FFFFFF"
    noteBkgColor: "#FFFBEB"
    noteBorderColor: "#D97706"
    noteTextColor: "#1B2538"
    actorBkg: "#EAF2FF"
    actorBorder: "#4A7BD0"
    actorTextColor: "#17305C"
    actorLineColor: "#5A6678"
    signalColor: "#475467"
    signalTextColor: "#1B2538"
    labelBoxBkgColor: "#26334A"
    labelBoxBorderColor: "#26334A"
    labelTextColor: "#FFFFFF"
    activationBkgColor: "#FFF2D9"
    activationBorderColor: "#B7751A"
    classText: "#17305C"
  sequence:
    mirrorActors: false
---
```
For an exception shape in a Mermaid flowchart add `classDef exception fill:#FDECEB,stroke:#C5352B,color:#7F1D1D,stroke-dasharray:4 3;` and apply it with `:::exception`; for an object or a good end, `classDef object fill:#E2F5ED,stroke:#1F8062,color:#0F4A39,font-weight:bold;`; for a decision, `classDef decision fill:#FFF2D9,stroke:#B7751A,color:#573706;`.

## Choosing the format
| Situation | Use |
|---|---|
| Code can run, and the diagram is a swimlane process, a use-case diagram or a state machine | The skill's own script, which writes an SVG with a controlled layout |
| A process is wanted as a web page or as layers in Figma | The same script of `xnm-business-process-model`: it writes the page, or the code that builds the layers |
| Class and sequence diagrams, and any diagram where no code can run | Mermaid with the theme above |
| No code can run and no renderer is available | Mermaid source in a code block, plus the model as tables, and a note that the picture was not rendered |
| The team works on a whiteboard tool and a connection to it exists | Build the diagram there, after the user approves what will be written |

## Before delivering
Render the diagram where a renderer exists and look at the picture, not only at the source. Check:
1. No label is cut off or overlaps a line or another label.
2. No line passes through a shape it does not belong to.
3. The picture is taller than it is wide (unless landscape was asked for or real screens stand side by side), the start is at the top, and the eye can follow the normal path without turning back.
4. Every decision has a labelled line for each outcome; every line has an arrowhead where direction matters.
5. Exceptions are marked by line style or label as well as colour.
6. The title block is present.

If the picture could not be rendered and looked at, say so in the delivery; do not describe a diagram as checked when only its source was written.

---

## File: `references/events-and-bpmn.md`

# Events, and the meaning of BPMN

Read when a process is driven by what happens (messages, deadlines, changes of data) and not only by one step after another, or when BPMN is asked for. How waits, withdrawals and many items at once are handled: `beyond-the-happy-path.md`. Several organisations, work for each item, rare joins, a file for another tool, or "is it valid?": `bpmn-in-depth.md`.

## Working from the events
1. **Collect the events** first, before the steps: facts the business cares about, in the past tense ("payment received", "deadline passed"). A **command** ("pay") can be refused; an **event** has happened and cannot. A wrong one is corrected by a further event, not erased.
2. **Sort them:** message from outside · time (a date, a period, a rhythm) · data reaching a value · broadcast to whoever listens · failure of a step · result of a step.
3. **Write the reaction** as "whenever … [if …], … does …". An event nobody reacts to is noise or a gap. A step that follows from no event and no step is a gap too. Two reactions to one event: does their order matter? Reactions that set each other off need an end.
4. **Which case does it belong to?** Name the fact that joins event and case (order number and not the name). Then: no case fits, several fit, the case is closed.
5. **Four questions for each event from outside:** never, late, twice, in the wrong order. Twice must not pay twice.
6. **Two at the same moment:** the customer cancels while the agent approves. Say which counts, by what (arrival, time of the act), and what the loser is told.
7. **Undoing:** for each effect outside (money, goods, a message sent) who takes it back, and how. Name the point after which it cannot be undone. Undoing is a step of its own that can fail too.
8. **Hold it against the life cycle** (`xnm-state-machine-model`): each event has an answer in each state of the object.

`| Event | Kind | From | Joins the case by | Whenever … then … | Never / late / twice / wrong order | Source |`
What no source settles is "not decided", with who decides.

## BPMN: what each means
Notation does not repair an unclear process: events and rules first. By default draw the activity diagram; take BPMN when asked, or when messages between organisations, deadlines and interruptions are the point.

| The business says | BPMN | Common mistake |
|---|---|---|
| Another organisation, or a party whose steps we do not know | A pool of its own, closed; only messages (dashed) go to it | Departments of one process as pools; a sequence flow across pools; a message flow inside one |
| A role in our process | A lane; it says who, nothing about order | A lane for a system that only stores |
| It starts by a message, at a time, when a value is reached | Message, timer or conditional start | A plain start that hides the trigger |
| Our data decide | Exclusive gateway (one), inclusive (one or more), parallel (all, no condition) | A gateway that does the checking: the task or rule before it finds the answer, the gateway only routes |
| Whatever happens first decides | Event-based gateway, followed directly by the awaited events | An exclusive gateway "Answered?" with nobody there to ask |
| Remind after 3 days, the work goes on | Timer on the edge of the task, not interrupting (dashed) | An interrupting one: the reminder ends the task |
| After 10 days it is over | Timer on the edge, interrupting (solid) | No path after it |
| It cannot be completed | Error on the edge; always interrupts | An error for an ordinary "no": that is an outcome with a gateway |
| Somebody must know, the work may go on | Escalation | An error, which stops it |
| It may happen at any time in this part | Event on the edge of a sub-process, or an event sub-process | The same line drawn from every step |
| Take back what was done | Compensation; reaches only completed steps | Expected to undo the step that has just failed |
| A person does it, a system does it, a table of rules decides it | User task, service task, business rule task (the table: `xnm-business-rules-decision-model`) | One task in which a person and a system act: two tasks |
| Several processes use the same part | Call activity: a process of its own, kept once | Copied into each diagram, or a sub-process, which belongs to one process only |
| Once for each item | Multi-instance, one after another or side by side, with when it is enough | A loop with no count |
| This path is finished | Plain end: other paths go on | A terminate end where others still work: it stops all of them, in this process or sub-process |

**Splits and joins.** Exclusive split and parallel join: waits for ever. Parallel split and exclusive merge: what follows runs twice. An inclusive split needs an inclusive join. One gateway splits or joins, never both.

**Sub-process:** its different ends have names, and the gateway after it has the same ones.

**Naming:** task verb and object; event what has happened; message a noun; end the state reached; gateway for data a question with its answers on the lines; parallel and event-based gateways none.

## Drawing it
`scripts/swimlane.py` draws the symbols in the same file format as the other processes. This is the part that is new:
```json
{
  "title": "Handle a warranty claim",
  "lanes": ["Service desk", "Manufacturer"],
  "outside": ["Manufacturer"],
  "nodes": [
    {"id": "s", "type": "start", "event": "message", "label": "Claim received", "lane": "Service desk"},
    {"id": "a", "type": "action", "label": "Ask the manufacturer", "lane": "Service desk"},
    {"id": "m", "type": "action", "label": "Examine the claim", "lane": "Manufacturer"},
    {"id": "g", "type": "gateway", "gate": "event", "lane": "Service desk"},
    {"id": "e", "type": "event", "event": "message", "label": "Answer received", "key": "claim number", "lane": "Service desk"},
    {"id": "t", "type": "event", "event": "timer", "label": "Deadline passed", "lane": "Service desk"},
    {"id": "d", "type": "decision", "label": "Claim accepted?", "lane": "Service desk"},
    {"id": "q", "type": "action", "label": "Agree with the customer who pays", "exception": true, "lane": "Service desk"},
    {"id": "r", "type": "action", "label": "Repair the device", "lane": "Service desk"},
    {"id": "x", "type": "event", "event": "error", "on": "r", "label": "No spare part", "lane": "Service desk"},
    {"id": "o", "type": "action", "label": "Offer a replacement", "exception": true, "lane": "Service desk"},
    {"id": "n", "type": "end", "event": "none", "label": "Claim closed", "lane": "Service desk"}
  ],
  "edges": [
    {"from": "s", "to": "a"}, {"from": "a", "to": "m"}, {"from": "a", "to": "g"}, {"from": "g", "to": "e"},
    {"from": "g", "to": "t"}, {"from": "m", "to": "e"}, {"from": "e", "to": "d"}, {"from": "t", "to": "q"},
    {"from": "d", "to": "r", "label": "Yes"}, {"from": "d", "to": "q", "label": "No"}, {"from": "q", "to": "n"},
    {"from": "r", "to": "n"}, {"from": "x", "to": "o"}, {"from": "o", "to": "n"}
  ]
}
```
An answer is not yet a yes, and a passed deadline is none either: so neither leads straight to the repair here. If a rule says what silence means, name it at the line.

- `event`: `message`, `timer`, `error`, `signal`, `escalation`, `condition`, `compensation`, `none`; `"send": true` for one we send. A `start` or `end` takes the same, an end also `terminate`.
- `"on": "<step>"` sets an event on the edge of a step, with one line out; `"goes_on": true` when the step goes on.
- `gate`: `event`, `parallel`, `inclusive`. One way out of several stays a `decision`.
- `outside`: lanes that are pools of their own; lines to and from them become messages. A party whose steps nobody knows gets no lane: name it in the event ("Answer of the bank received").
- On a step: `task`: `user`, `service`, `rule`, `send`, `receive`, `manual`, `script`, `call` (a shared process) or `sub` (a sub-process with a diagram of its own). `many`: `side by side` or `one by one`, with `until`: when it is enough. Both only where they tell the reader something.
- `key` on an awaited message: the fact by which it finds its case. Not drawn; the script asks for it. A message may also go to an event on the edge: the line is drawn to its step.
- In BPMN give `start` and `end` an `event` too, `none` for a plain one.
- `… process.bpmn` instead of `.svg` writes a file for other BPMN tools.
- Not drawn: event sub-processes, transactions, complex gateways, open sub-processes. Put them in the step table.

## Walk it with a marker
`swimlane.py` does this for the lines when it draws, and `python scripts/process_check.py process.json` alone: every way, first for each organisation by itself, then together with their messages, with the choices that lead to a fault. It prints `flow:` (can it be gone through), `bpmn:` (is the notation used as the standard allows; `must` or `style`) and `ask:` (what somebody has to decide). **Nothing found is no proof of valid BPMN and none of a right process:** it knows no conditions, data, times, lost messages or second case. Those, the worst moment and two facts that exclude each other stay yours. Where no code runs, by hand: put one marker at the start and move it: split doubles it, join waits for all. Do it for the normal case, each refusal, each deadline, and an event at the worst moment. Sound means: from everywhere the end can be reached, at the end no marker is left behind, and no step is never reached.

The result is a diagram with its tables for people to agree on, not a file that a process engine runs. Say so when somebody means to execute it.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-19 | Every event names what joins it to its case, and what happens when it is missing, late, repeated or out of order, or is listed as not decided | M; C for money, rights or safety |
| BPM-20 | Events that can compete have a stated winner and an answer for the loser | M |
| BPM-21 | Every effect outside has a way back or a named point of no return | M; C for money, rights or safety |
| BPM-22 | Splits and joins match; the walk leaves no marker waiting or behind; as-is: as in BPM-01 | C |
| BPM-23 | In BPMN: pools, message flows, interrupting and not interrupting events mean what the table says | M |

**Sources:** OMG, BPMN 2.0.2, for the meaning of the symbols; B. Silver, BPMN Method and Style, for named end states; A. Brandolini, EventStorming, for events and "whenever"; W. van der Aalst for soundness. The wording and the checks are our own.

---

## File: `references/gap-analysis.md`

# From today to tomorrow: gap analysis of a process

Read when an as-is and a to-be process are compared, or when somebody asks what has to change to reach a target.

## Before comparing
- **Comparable:** both models have the same trigger, the same end results, the same kind of case and the same level of detail. Otherwise the differences come from the drawing.
- **True today:** follow a few real cases from start to end, one that went wrong among them. Where the procedure, what people say and the cases differ, all three are noted; the as-is model shows what the cases show.
- **A target:** the result that is to improve, its measure, today's value and the wanted one, and what must not get worse (errors, control, load on another team). No target: it is a list of differences, and the first question is what better means.

## Method
1. **Pair the steps by the result they give,** not by their names. Every step of both models gets one row and one word: keep, change, move (another role), merge, split, automate, remove, add. A step of today without a partner is removed on purpose or was forgotten: say which.
2. **Look for what a removed or moved step carried** besides its work: a check, a second pair of eyes, evidence for an audit, a record another team reads, the only moment somebody noticed an error. It is placed elsewhere, or its loss is accepted by a named owner.
3. **Compare beyond the steps:** results and measures · roles and who may decide · rules · data and its quality · systems · events and waits · exceptions · controls · volume at peak. Skip a line with no difference.
4. **Find the cause before the remedy.** Ask why until you reach something that can be changed, with evidence for each link; where the evidence ends, write "assumed" and how to check it. Several causes may hold at once. Name the kind: rule, role, information, system, skill, capacity, incentive. Test: if only the tool changed, would the gap come back?
5. **Find the constraint.** Faster work in front of the slowest point only makes its queue longer. Say which step limits the whole today, and which would limit it after the change.
6. **Write each gap** so that it can be closed: today, tomorrow, evidence, cause, effect, what closes it, what it depends on, how one sees that it is closed. The remedy may be a rule, a role or training; software is one of several.
7. **Decide: close, close in part, accept.** An accepted gap has an owner and a reason. Rank with `xnm-prioritization`; what other gaps depend on goes first.
8. **The time between.** Not everything changes at once: say which mixed state runs meanwhile, whether it works on its own, and what happens to cases already running (`change-impact.md` of `xnm-requirements-analysis`).

## Reading the figures
- Part **working time** from **waiting time**. Mostly the wait is the larger part, and a faster step then changes little.
- Give the median and a high value (nine of ten cases), not only the average: people complain about the slow tail.
- **Right first time:** the share that passes without going back. For steps in a row the shares multiply: four steps at 90 % leave about 66 %.
- Plausible? Open cases ≈ cases finished per day × days each takes on average (here the average, not the median), if the load is steady. Figures far from it have another scope or period.
- Same period, same kind of case, and the source, for both sides. The to-be value is a target or an estimate and is called so.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-14 | As-is and to-be have the same trigger, results, kind of case and level of detail | C |
| BPM-15 | Every step of both models is paired or marked removed or added, on purpose | M |
| BPM-16 | What a removed or moved step controlled or recorded has a new place, or an owner who accepts the loss | C |
| BPM-17 | Every gap has evidence, a cause marked shown or assumed, and a sign that it is closed | M |
| BPM-18 | Remedies answer causes; "a new system" is not the answer to a missing rule or owner | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Gap | "Manual today, automated tomorrow." | "Refunds wait 2 to 3 days for the second signature (12 of 15 cases, March). Cause, shown: the limit for one signature dates from when orders were smaller. Closed by: a new limit, finance lead decides. Seen closed: median wait under 4 hours." |
| Removed step | "Second check dropped." | "The second check also caught wrong account numbers (3 of 15). It moves to the entry of the account." |

## Output
`| # | Today (step) | Tomorrow (step) | Word | Gap | Evidence | Cause (shown / assumed) | Closed by | Depends on | Seen closed when | Decision, owner |`
First the verdict in two sentences: what holds the process back, and which few gaps reach the target. Then the table, controls that moved, the time between, open questions.

---

## File: `scripts/figma_swimlane.js`

// Builds a swimlane diagram in a Figma design file as layers that can be edited: steps are instances of components, colours are variables, texts are text.
// swimlane.py puts the drawing in place of MODEL; run the result with a tool that runs code in the file and may write.
// Adds one new frame beside what is there, and the parts it needs; changes nothing else. Lines are drawn: they do not follow a step that is moved.
const M = /*MODEL*/null, HEX = M.colors, SET = 'Process diagram';
if (figma.editorType !== 'figma') throw new Error('This code is for a design file, not for a board or slides. Nothing was changed.');
const have = (await figma.listAvailableFontsAsync()).filter(f => f.fontName.family === M.font).map(f => f.fontName.style), pick = (...s) => s.find(x => have.includes(x));
const R = pick('Regular', 'Book', 'Roman'), B = pick('Semi Bold', 'SemiBold', 'Bold', 'Medium');
if (!R || !B) throw new Error('The font ' + M.font + ' is not here in regular and bold. Name another in "font". Nothing was changed.');
const reg = {family: M.font, style: R}, bold = {family: M.font, style: B}; await figma.loadFontAsync(reg); await figma.loadFontAsync(bold);
const cols = await figma.variables.getLocalVariableCollectionsAsync(), V = {}, made = [], over = [], name = {};
let col = cols.find(c => c.name === SET); if (!col) col = figma.variables.createVariableCollection(SET);
for (const id of col.variableIds) { const v = await figma.variables.getVariableByIdAsync(id); V[v.name] = v; }
for (const k in HEX) if (!V[k]) { V[k] = figma.variables.createVariable(k, col, 'COLOR'); V[k].scopes = ['ALL_FILLS', 'STROKE_COLOR']; V[k].setValueForMode(col.modes[0].modeId, figma.util.rgb(HEX[k])); }
const C = k => figma.variables.setBoundVariableForPaint({type: 'SOLID', color: figma.util.rgb(HEX[k])}, 'color', V[k]);
const right = figma.currentPage.children.reduce((m, n) => Math.max(m, n.x + n.width), -120) + 120;
const box = (p, title, b, fill, line) => { const f = figma.createFrame(); f.name = title; f.resize(b[2], b[3]); p.appendChild(f); f.x = b[0]; f.y = b[1]; f.fills = fill ? [C(fill)] : []; f.clipsContent = false; if (line) { f.strokes = [C(line)]; f.strokeWeight = 1; } return f; };
const T = (p, s, size, font, c, x, y) => { const t = figma.createText(); t.fontName = font; t.fontSize = size; t.characters = s; t.fills = [C(c)]; t.name = s.slice(0, 40); p.appendChild(t); t.x = x; t.y = y; return t; };
const middle = f => { f.layoutMode = 'VERTICAL'; f.primaryAxisSizingMode = f.counterAxisSizingMode = 'FIXED'; f.primaryAxisAlignItems = f.counterAxisAlignItems = 'CENTER'; };
const words = (f, s, size, c, w) => { const t = T(f, s, size, bold, c, 0, 0); t.textAlignHorizontal = 'CENTER'; t.lineHeight = {unit: 'PERCENT', value: 130}; t.textAutoResize = 'HEIGHT'; t.resize(w, t.height); return t; };

// one component for each kind of shape on this page; a later diagram on the page takes the same ones
let shelf = figma.currentPage.children.find(n => n.type === 'FRAME' && n.name === SET + ' parts'); const PART = {};
if (shelf) for (const c of shelf.children) if (c.type === 'COMPONENT') PART[c.name] = c;
function part(n) {
  const [, , w, h] = n.box, bar = n.kind === 'fork' || n.kind === 'join', diamond = n.type === 'decision', failed = n.kind === 'failure', plain = !n.number && !bar && n.kind !== 'start' && n.kind !== 'end';
  const title = bar ? (w > h ? 'Bar' : 'Bar upright') : (failed && diamond ? 'Failure decision' : n.kind[0].toUpperCase() + n.kind.slice(1)) + (plain ? ' without number' : ''); if (PART[title]) return PART[title];
  if (!shelf) { shelf = figma.createAutoLayout('VERTICAL'); shelf.name = SET + ' parts'; shelf.itemSpacing = 16; shelf.paddingTop = shelf.paddingBottom = shelf.paddingLeft = shelf.paddingRight = 24; shelf.cornerRadius = 12; shelf.fills = [C('paper')]; figma.currentPage.appendChild(shelf); shelf.x = right + M.width + 80; shelf.y = 0; }
  const c = figma.createComponent(); c.name = title; c.resize(w, h); shelf.appendChild(c); PART[title] = c; c.fills = []; c.clipsContent = false;
  if (bar) { c.fills = [C('ink')]; c.cornerRadius = 3; return c; }
  if (n.kind === 'start' || n.kind === 'end') { const ring = (d, fill, line) => { const e = figma.createEllipse(); e.resize(d, d); e.fills = [C(fill)]; if (line) { e.strokes = [C('ink')]; e.strokeWeight = 1.6; } c.appendChild(e); e.x = e.y = (w - d) / 2; e.name = line ? 'Ring' : 'Dot'; }; if (n.kind === 'start') ring(20, 'ink'); else { ring(22, 'paper', true); ring(12, 'ink'); } return c; }
  let on = c; middle(c);
  if (diamond) { on = figma.createVector(); on.name = 'Diamond'; on.vectorPaths = [{windingRule: 'NONZERO', data: `M 0 ${h / 2} L ${w / 2} 0 L ${w} ${h / 2} L ${w / 2} ${h} Z`}]; c.appendChild(on); on.layoutPositioning = 'ABSOLUTE'; on.x = on.y = 0; on.strokeJoin = 'ROUND'; } else c.cornerRadius = n.kind === 'object' ? 3 : 10;
  on.fills = [C(n.kind)]; on.strokes = [C(n.kind + 'line')]; on.strokeWeight = 1.5; if (failed) on.dashPattern = [5, 3];
  const own = (t, k) => { t.name = k; t.componentPropertyReferences = {characters: c.addComponentProperty(k, 'TEXT', k === 'Number' ? '1' : k)}; };
  own(words(c, 'Label', diamond ? 12 : 13, n.kind + 'ink', diamond ? 104 : w - 40), 'Label');
  if (!plain) { const t = T(c, '1', 11, bold, n.kind + 'ink', 0, 0); t.layoutPositioning = 'ABSOLUTE'; t.x = diamond ? 30 : 9; t.y = diamond ? 3 : 4; own(t, 'Number'); }
  return c;
}

// an event or a gateway of BPMN, drawn as layers of one frame
const sign = (p, s, title) => {
  const pts = [...s.circles.flatMap(c => [[c[0] - c[2], c[1] - c[2]], [c[0] + c[2], c[1] + c[2]]]), ...s.shapes.flatMap(q => q[0])], x0 = Math.min(...pts.map(q => q[0])), y0 = Math.min(...pts.map(q => q[1])), ink = s.red ? 'failureline' : 'ink';
  const f = box(p, title, [x0, y0, Math.max(...pts.map(q => q[0])) - x0, Math.max(...pts.map(q => q[1])) - y0]);
  const rings = () => { for (const [x, y, r, w, dash, full] of s.circles) { const e = figma.createEllipse(); f.appendChild(e); e.resize(2 * r, 2 * r); e.x = x - r - x0; e.y = y - r - y0; e.fills = [C(full ? ink : 'paper')]; e.strokes = [C(ink)]; e.strokeWeight = w; e.strokeAlign = 'CENTER'; if (dash) e.dashPattern = [4, 2.5]; e.name = 'Ring'; } };
  const gate = title.startsWith('Gateway'); if (!gate) rings();
  s.shapes.forEach(([q, closed, full], i) => { const a = Math.min(...q.map(z => z[0])), b = Math.min(...q.map(z => z[1])), v = figma.createVector(); f.appendChild(v); v.vectorPaths = [{windingRule: closed ? 'NONZERO' : 'NONE', data: 'M ' + q.map(z => (z[0] - a) + ' ' + (z[1] - b)).join(' L ') + (closed ? ' Z' : '')}]; v.x = a - x0; v.y = b - y0; v.fills = closed ? [C(full === true ? ink : 'paper')] : []; v.strokes = [C(full === 'paper' ? 'paper' : ink)]; v.strokeWeight = 1.2; v.strokeJoin = 'ROUND'; v.name = 'Mark'; if (gate && !i) rings(); });
  return f;
};

for (const n of M.nodes) name[n.id] = n.label || n.kind;
const root = box(figma.currentPage, M.title || 'Process', [right, 0, M.width, M.height], 'paper'); made.push(root.id);
if (M.title) T(root, M.title, 20, bold, 'ink', 32, 28).name = 'Title'; if (M.subtitle) T(root, M.subtitle, 13, reg, 'muted', 32, 58).name = 'Version';
const pool = box(root, 'Lanes', M.pool, 'lane1', 'edge'); pool.cornerRadius = 12; pool.clipsContent = true;
for (const [i, l] of M.lanes.entries()) {
  const at = b => [b[0] - M.pool[0], b[1] - M.pool[1], b[2], b[3]], f = box(pool, 'Lane: ' + l.name, at(l.box), 'lane' + (l.shade + 1)), h = box(f, 'Name', [0, 0, l.head[2], l.head[3]], l.outside ? 'muted' : 'head'); middle(h);
  const t = words(h, l.name, 13, 'paper', l.head[2] - 24); if (t.height > l.head[3]) over.push(l.name);
  const rule = (p, c) => { p.strokes = [C(c)]; p.strokeTopWeight = p.strokeRightWeight = p.strokeBottomWeight = p.strokeLeftWeight = 0; if (i) p[M.portrait ? 'strokeLeftWeight' : 'strokeTopWeight'] = 1; }; rule(f, 'edge'); rule(h, 'headline');
  if (l.apart) box(root, 'Between two pools', M.portrait ? [l.box[0] - 4, l.box[1], 8, l.box[3]] : [l.box[0], l.box[1] - 4, l.box[2], 8], 'edge');
}
const flow = box(root, 'Lines', [0, 0, M.width, M.height]), steps = box(root, 'Steps', [0, 0, M.width, M.height]), outs = box(root, 'Outcomes', [0, 0, M.width, M.height]);
for (const l of M.lines) {
  const xs = l.points.map(p => p[0]), ys = l.points.map(p => p[1]), x = Math.min(...xs), y = Math.min(...ys), v = figma.createVector(), last = l.points.length - 1; flow.appendChild(v); v.name = name[l.from] + ' → ' + name[l.to];
  await v.setVectorNetworkAsync({vertices: l.points.map((p, i) => ({x: p[0] - x, y: p[1] - y, strokeCap: i === last ? (l.message ? 'ARROW_LINES' : 'ARROW_EQUILATERAL') : 'NONE', cornerRadius: i && i < last ? 10 : 0})), segments: l.points.slice(1).map((p, i) => ({start: i, end: i + 1})), regions: []});
  v.x = x; v.y = y; v.fills = []; v.strokes = [C(l.failure ? 'failureline' : 'line')]; v.strokeWeight = 1.5; if (l.message) { v.dashPattern = [6, 4]; v.name = 'Message: ' + v.name; }
  if (l.label) { const f = box(outs, 'Outcome: ' + l.label, l.at, 'paper', 'edge'); f.cornerRadius = 10; middle(f); f.layoutMode = 'HORIZONTAL'; f.paddingLeft = f.paddingRight = 7; f.primaryAxisSizingMode = 'AUTO'; T(f, l.label, 12, bold, l.failure ? 'failureink' : 'ink', 0, 0); f.x = l.at[0] + (l.at[2] - f.width) / 2; }
}
for (const n of M.nodes) {
  if (n.symbol) { sign(steps, n.symbol, (n.kind === 'gateway' ? 'Gateway' : 'Event') + (n.label ? ': ' + n.label : '')); if (n.words) { const t = T(steps, n.symbol.text.join('\n'), 12, bold, 'ink', n.words[0], n.words[1]); t.name = 'Words: ' + n.label; if (!M.portrait) { t.textAlignHorizontal = 'CENTER'; t.x = n.box[0] + n.box[2] / 2 - t.width / 2; } } continue; }
  const c = part(n), i = c.createInstance(); steps.appendChild(i); i.x = n.box[0]; i.y = n.box[1]; i.name = n.label || n.kind; if (n.thick) i.strokeWeight = 3.5;
  const own = {}; for (const k of Object.keys(c.componentPropertyDefinitions)) own[k] = k.startsWith('Number') ? String(n.number) : n.label; if (Object.keys(own).length) i.setProperties(own);
  const t = i.findOne(x => x.type === 'TEXT' && x.name === 'Label'); if (t) { if (n.size === 11) t.fontSize = 11; if (t.height > n.box[3] * (n.type === 'decision' ? 0.6 : 0.95)) over.push(n.label); }
}
for (const s of [...M.attached, ...(M.marks || [])]) sign(steps, s, s.name || 'Event on the edge: ' + s.label);
if (M.mark) T(root, 'xnm', 11, bold, 'muted', M.width - 54, M.height - 24);
return {id: root.id, name: root.name, size: [M.width, M.height], lanes: pool.children.length, steps: M.nodes.length, lines: flow.children.length, outcomes: outs.children.length, parts: shelf ? shelf.id : null, made, over};

---

## File: `scripts/swimlane_page.html`

<!DOCTYPE html>
<html lang="{{lang}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin: 0; background: {{lane2}}; color: {{ink}}; font: 16px/1.5 {{font}}, "Helvetica Neue", Arial, sans-serif; }
main { max-width: 1240px; margin: 0 auto; padding: 48px 32px 80px; }
h1 { margin: 0; font-size: 32px; line-height: 1.25; letter-spacing: -.01em; text-wrap: balance; }
h2 { margin: 56px 0 16px; font-size: 20px; }
p { margin: 6px 0 0; color: {{muted}}; }
.picture { margin-top: 32px; overflow-x: auto; }
.picture svg { display: block; height: auto; max-width: 100%; margin: 0 auto; }
.hint { font-size: 14px; margin-top: 14px; text-align: center; }
.node, .line { transition: opacity .15s; }
.quiet .node:not(.on), .quiet .line:not(.on) { opacity: .22; }
svg a { cursor: pointer; outline: none; }
svg a:focus-visible > :first-child { stroke-width: 3.5; }
table { width: 100%; border-collapse: separate; border-spacing: 0; background: {{paper}}; border: 1px solid {{edge}}; border-radius: 12px; overflow: hidden; font-size: 15px; }
th { text-align: left; font-size: 13px; font-weight: 600; background: {{head}}; color: {{paper}}; padding: 12px 16px; }
td { padding: 12px 16px; border-top: 1px solid {{edge}}; vertical-align: top; overflow-wrap: break-word; }
td:first-child { font-variant-numeric: tabular-nums; color: {{muted}}; }
td:nth-child(3) { font-weight: 600; }
.then { white-space: nowrap; margin-right: 10px; }
td a { color: {{stepline}}; font-weight: 600; }
tr:target td { background: {{step}}; }
tr { scroll-margin-top: 24px; }
.kind { display: inline-block; width: 11px; height: 11px; margin-right: 10px; border: 1.5px solid; border-radius: 3px; }
.kind.step { background: {{step}}; border-color: {{stepline}}; }
.kind.object { background: {{object}}; border-color: {{objectline}}; border-radius: 0; }
.kind.decision { background: {{decision}}; border-color: {{decisionline}}; transform: rotate(45deg) scale(.86); border-radius: 0; }
.kind.failure { background: {{failure}}; border-color: {{failureline}}; border-style: dashed; }
@media (max-width: 720px) {
  main { padding: 28px 16px 56px; }
  h1 { font-size: 26px; }
  .picture { margin-inline: -16px; padding-inline: 16px; }
  .picture svg { max-width: none; width: auto; margin: 0; }
  thead { display: none; }
  table, tbody, tr, td { display: block; }
  tr { border-top: 1px solid {{edge}}; padding: 10px 16px; }
  tr:first-child { border-top: 0; }
  td { border: 0; padding: 3px 0; }
  td:empty { display: none; }
  td:nth-child(n+4)::before, td:nth-child(2)::before { content: attr(data-head) ": "; color: {{muted}}; }
}
@media (prefers-reduced-motion: reduce) { .node, .line { transition: none; } }
@media print { body { background: none; } main { max-width: none; padding: 0; } .hint { display: none; } .picture { overflow: visible; } .picture svg { max-width: 100%; max-height: 92vh; } tr { break-inside: avoid; } }
</style>
</head>
<body>
<main>
<h1>{{title}}</h1>
<p>{{subtitle}}</p>
<div class="picture" tabindex="0" role="region" aria-label="{{title}}">
{{picture}}
</div>
<p class="hint">{{hint}}</p>
{{table}}
</main>
<script>
// pointing at a step, or reaching it with the keyboard, leaves only its own lines and their other ends in full colour
const svg = document.querySelector('.picture svg');
const show = id => { const keep = new Set([id]); for (const l of svg.querySelectorAll('.line')) { const on = l.dataset.from === id || l.dataset.to === id; l.classList.toggle('on', on); if (on) keep.add(l.dataset.from).add(l.dataset.to); } for (const n of svg.querySelectorAll('.node')) n.classList.toggle('on', keep.has(n.dataset.id)); svg.classList.toggle('quiet', !!id); };
for (const n of svg.querySelectorAll('.node')) { n.addEventListener('mouseenter', () => show(n.dataset.id)); n.addEventListener('mouseleave', () => show('')); n.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) show(n.dataset.id); }); n.addEventListener('focusout', () => show('')); }
</script>
</body>
</html>

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
