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
