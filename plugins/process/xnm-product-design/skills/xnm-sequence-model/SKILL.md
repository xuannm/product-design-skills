---
name: xnm-sequence-model
description: "Model one scenario as a UML sequence diagram with an interface list and failure handling. Use to see how a use case runs across an app, services and outside parties, and to find missing answers and error paths. Not for who does which step across roles (use xnm-business-process-model) or the statuses of one object (use xnm-state-machine-model)."
user-invocable: false
---

# Sequence Model

Use when one scenario crosses several parties and the team needs to see the exchanges in time order: who asks whom for what, what comes back, and what happens when it does not.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-sequence-model.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- One scenario: a use case flow from `xnm-use-case-writer`, a path through the process model, or a description of an integration.
- The parties involved, as far as known. Ask engineering for the real ones; do not invent services.

## Method
1. **Pick one scenario and one level.** Business level: the participants are people, the system as one box, and outside parties. System level: the system is opened into its main parts (app, back-end, each outside service). Do not mix levels in one diagram.
2. **List the participants** left to right in the order they first take part: the actor who starts it first, then the system, then the parties it calls.
3. **Write the main flow** as messages in time order. Each message is `sender → receiver: what is asked or told`, named by its meaning ("Create the refund"), not by a technical endpoint unless the diagram is for an interface agreement.
4. **Give every request its answer.** For each message ask: does the sender wait for a result (synchronous) or carry on (asynchronous)? What comes back on success?
5. **Add what can differ**, using frames:
   - `alt`: alternatives with a condition each (accepted / rejected);
   - `opt`: a part that happens only under a condition;
   - `loop`: repetition with its limit;
   - `par`: parts that run at the same time.
   Keep frames shallow: more than two levels of nesting means the scenario should be split.
6. **Ask the failure questions** of every message that crosses a boundary: what if there is no answer (timeout)? what if the answer is an error? what if it arrives twice or late? what does the person who started the scenario see meanwhile? Each answer is either in a source, or it goes to the open questions. Do not decide the behaviour yourself.
7. **Fill the interface list**: for each exchange between two parties, what data goes each way, and who owns the interface.
8. **Draw**, look at the result, and correct it.

## Drawing the diagram
Read `references/diagram-style.md` first. Use a Mermaid sequence diagram with the shared theme:
```mermaid
sequenceDiagram
  autonumber
  actor C as Customer
  participant A as Shop app
  participant O as Order service
  participant P as Payment provider
  C->>A: Ask for a refund
  A->>O: Check the order
  O-->>A: Eligible
  A->>P: Create the refund
  alt Refund accepted
    P-->>A: Accepted
    A-->>C: Refund on its way
  else Refund rejected
    P-->>A: Rejected (reason)
    A-->>C: Explain, offer support
  else No answer within the time limit
    A-->>C: Refund pending, we will confirm
  end
```
- Solid arrow for a request, dashed arrow for an answer; `actor` for people, `participant` for systems.
- Number the messages (`autonumber`) so that the text and the interface list can refer to them.
- At most about 4 participants in one diagram, so that it stays narrow enough for a tall page or a phone screen (6 when the user asks for a wide one), and about 15 messages. A longer scenario is cut at a natural hand-over into two diagrams.
- Message labels are a few words; details go in the interface list.

## Checks
| Code | Check | Level |
|---|---|---|
| SEQ-01 | One scenario, one level of detail, named in the title | M |
| SEQ-02 | Every participant is real: a role, or a system or service confirmed by a source or by engineering | C |
| SEQ-03 | Every request that expects a result has its answer, or is marked asynchronous | M |
| SEQ-04 | Every message crossing a boundary has its failure answers (no answer, error, late or repeated) from a source, or an open question | C |
| SEQ-05 | Every `alt` branch has a condition, and the conditions cover every case | M |
| SEQ-06 | Every `loop` has a limit | M |
| SEQ-07 | The person who started the scenario gets an outcome on every path | C |
| SEQ-08 | Each exchange is in the interface list with its data and its owner | M |
| SEQ-09 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Scope | "Refund sequence" mixing agents, services and database tables | "Customer asks for a refund: accepted and rejected (system level)" |
| Message | "POST /v2/rfd" or "data" | "Create the refund (order, amount, reason)" |
| Answer | Requests with no return arrows | "Accepted" and "Rejected (reason)" in an `alt` frame |
| Failure | Only the success path | A branch "No answer within the time limit", and the open question "How long is the limit, and who retries?" |
| Invented | A "Notification service" nobody mentioned | "Open question: which system sends the confirmation email?" |

## Output
```
# Sequence model – <scenario> – <business | system> level – v<n> – <date>
Source scenario: <UC or process step> · Confirmed by engineering: <name, date> | Unconfirmed

## Diagram
<Mermaid source, and the rendered image where a renderer exists>

## Interface list
| Msg # | From → To | Purpose | Data sent | Data returned | Sync / async | Owner |

## Failure handling
| Msg # | No answer | Error | Late or repeated | What the user sees | Source |

## Open questions
```
The failure rows feed `xnm-abnormal-case-finder` and the error states of `xnm-spec-writer`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
