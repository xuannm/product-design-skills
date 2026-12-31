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
