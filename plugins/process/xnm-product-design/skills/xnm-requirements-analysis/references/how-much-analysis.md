# How much analysis, and which model?

Read at the start of a larger analysis, when somebody asks which diagrams are needed, how detailed, what "ready" means, or how the analysis fits the way the team delivers. Method of each model: its own skill.

**Contents:** what it is for · which model · context · depth · way of delivery · keeping it alive · who does what · several departments · checks · answer

## 1. What is it for?
Write down who will do or decide what with the result. A document nobody acts on is not made, also if the template has a place for it. A duty to keep evidence (audit, contract) is a use; then make what it asks for, not more.

## 2. The question picks the model
| The question that is open | Model | Leave it out when |
|---|---|---|
| What belongs to it, and who and what is outside? | Context (below) | One screen, nothing outside |
| Who wants to reach what with it? | `xnm-use-case-model` | One role with one goal |
| Who does what in which order, where does it wait? | `xnm-business-process-model` | One person does it in one go: `xnm-interaction-flow-design` |
| What applies when? | `xnm-business-rules-decision-model` | One condition: a sentence |
| What do the words mean, what belongs to what, how many? | `xnm-domain-model` | Everybody means the same by few words |
| What may happen to it, and when? | `xnm-state-machine-model` | It has no status, or two and one way between them |
| Who talks with whom, and if no answer comes? | `xnm-sequence-model` | One system, no partner |
| Where do the data come from and go to? | `data-in-use.md` of `xnm-domain-model` | They are typed and read in one place |
| How well must it do it? | `xnm-nonfunctional-requirements` | Never wholly |

- Start with the question that could bring the rest down, not with the first line of the table. Two or three models are the rule. A second one of the same thing needs its own question.
- **A model is right when it can be told with real cases, not when its notation is.** A clean diagram can describe a process nobody has. Notation, logic and truth are three checks; the last is made by people who do the work.
- Pictures for those who have to agree, tables for those who have to be complete. If a table answers it, no diagram.
- Parts inside the system, services, databases and code are the work of engineering. What analysis brings: the outside parties, what is exchanged and in which words, who owns it, what has to hold if it fails.

## 3. Context: what is inside, what is outside
One box for the system; around it people in their roles and other systems; on each line **what goes over it**, and which way. No technology.
```mermaid
flowchart TB
  M(["Member"]) -->|"booking, cancellation"| S["Tool library: bookings"]
  S -->|"confirmation, reminder"| M
  V(["Volunteer at the desk"]) -->|"handed out, came back"| S
  S -->|"amount due"| P["Payment provider"]
  P -->|"paid, refused"| S
```
Then ask of each line: who owns the other end, can it change without us, what if it stays silent, what personal data go over it. And of what is **not** in the picture: who gets something by hand, by file, by phone? What is out is written beside it, with who does it instead.

## 4. How deep
Not the same for all. Go deeper **only where** one of these holds, and say which:
a mistake costs money, rights or safety · it is hard to undo (data moved, contract signed, promise made) · those who build are far away or bound by contract · it is new to all · many cases or rules meet.

| Depth | Enough when |
|---|---|
| A sentence and a talk | Easy to change, team sits together, done before |
| Sentence, example, criterion | The usual case |
| Table of all cases, or a model | Conditions, statuses, partners |
| Model tried with real cases, checked by a second person | One of the reasons above |

**Stop** when the next step can be taken without guessing, and more analysis would not change it. Then building a small part teaches more. **Go on** when two people read the same text in two ways, when an open question would change what is built first, or when "we will see later" concerns something that cannot be undone. Waiting has a price too: name both.

## 5. The way the team delivers
| | Small steps | Agreed beforehand | Mixed |
|---|---|---|---|
| Settled before the start | Goal, limits, what cannot be undone, qualities for all | The whole scope with criteria | The frame, the interfaces, fixed dates |
| Detail | Just before it is built, for the next piece | For all, before the contract or design | Fixed part for all, the rest piece by piece |
| Agreement | The product owner, piece by piece, with those concerned at the showing | Signature on a version | Both: say which part has which |
| What goes wrong | Nobody sees the whole; processes over several pieces break at the seams | Mistakes come to light late and dear | "Agile" with a fixed list, date and price |
| So | One picture of the whole that is kept true; the hard and the irreversible first | Try the risky part before signing | One list that says what is fixed and by whom |

It is chosen by how much is still unknown and what a change costs, not by taste. Law, a tender or a safety case may demand more on paper; that does not forbid small steps.

## 6. Keeping the set alive
- **A version that counts:** from an agreed point on, what holds has a number, a date and who agreed to what. Before it, change freely; after it, a change goes through `change-impact.md`.
- An ID is never used again. What no longer holds is **marked `Deprecated` with date and reason**, not deleted; changed text goes back to `Draft`; what rested on it is looked at. What replaced it is linked.
- **New detail or new scope?** Same goal, clearer: detail. Another goal, group or case: scope, and the owner says what goes out for it, or who pays with time or money.
- Assumptions, open questions and decisions stand in one list with owner and **date by which they must be settled**: before the first work that rests on them. An assumption past its date is a risk.
- **Words for what is open,** the same in all documents: *not decided* (somebody may settle it and has not) · *not known* (a fact; who could know it) · *not confirmed* (written, but those concerned have not said yes) · *assumed* (work already rests on it) · *proposed* (a value or answer to work with until somebody confirms it) · *TBD* (a figure to be set, and what it takes). They ask for different people; one word for all hides whom.
- Now and then go through it backwards: what has nobody asked about, built or tested since? Still needed?
- Links from goal to requirement to design to test: `xnm-spec-traceability` (its script takes `goals` and `serves`). Do links for what is risky, asked for as evidence or often changed; a complete table nobody keeps is worse than none, because it is believed.

## 7. Who does what
Ask by decision, not by title; titles differ. **Worth it, and in which order:** the product owner or sponsor · **what the need is, complete and without contradiction:** analysis · **how people use it:** design with research · **how it is built, what it costs:** engineering · **how we show it is right:** testers, from the first draft on · **which rule holds:** the owner of the rule. One person may hold several; then somebody else checks. A decision nobody holds is the first open question.

## 8. Several departments, or the whole organisation
Only when the question is where to invest, what is done twice, or who is hit by a change across departments:
1. **What must we be able to do?** 8 to 15 abilities, named by what they give ("decide on a claim"), without department, system or person.
2. **The way of the value:** from what sets a customer off to what they have in the end, 5 to 8 stages; beneath each the abilities it needs.
3. **Judge few:** for the stages that miss the goal, how good is the ability, with evidence, and what is missing: rule, people, information, system. No colours without evidence.
4. **Twice** is only a finding if both do the same for the same cases with the same demands; a difference in law or customers is a reason. Joining them costs those who lose their own way.
5. What several goals depend on goes first; then one process in depth: `gap-analysis.md` of `xnm-business-process-model`.

Reorganising is decided by those who lead. This gives them questions and evidence, no organisation chart.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-29 | Each model or document names the question it answers and who uses it; questions left without a model are named | M |
| REQA-30 | More depth than usual has its reason; what cannot be undone was not left at "later" | M; C for money, rights or safety |
| REQA-31 | Every line of the context says what goes over it and which way; what is outside says who does it | M |
| REQA-32 | After agreement nothing changes without a version, and nothing is deleted without a trace | M |
| REQA-33 | Each assumption and open question has an owner and a date before the first work that rests on it | M |

## Answer
Half a page: `| Question | Model or text | Depth, why | Who takes part | Used by, for | Ready when |`, what is left out on purpose and what that risks, the first step.

**Example** (invented). "Booking of tools, six people, one team, small steps. Needed: context, the states of a booking (cancelled while out? twice booked?), a table for late fees, because money hangs on it. No process diagram: one desk, two steps. No data model yet; it comes when repairs are added. First: the states, with three real bookings, on Tuesday."

**Sources:** a context diagram for everybody, with people and systems and without technology: Simon Brown, c4model.com. Choices that can and cannot be taken back: Jeff Bezos, letter to shareholders for 2015. The rest is practice, arranged by us; it claims no conformity with a standard.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
