# Do the models tell the same story?

Read when two or more models of one subject exist (process, use cases, rules, domain model or ERD, state machine, sequence, requirements), before a specification, or after a change to one of them. Compare only what is there. A missing model is a finding only when a question hangs on it.

## Method
1. **Same subject?** Scope, as-is or to-be, version, date and level of each. Different ones are not compared: that is the first finding.
2. **Names first.** List actors, things, states, events and answers from each model side by side. One word for two things and two words for one cause most of the other contradictions. The glossary of `xnm-domain-model` decides.
3. **Lay them against each other** (table below), in both directions.
4. **Tell three cases through all models at once:** the normal one, a refusal, and an event at the worst moment (cancelled while being paid). Note at each step: who, state, rule, data, message. Where the story breaks is a finding that comparing lists does not show.
5. **Do not choose the winner.** Give both statements with their places and sources, and who decides. The newer, prettier or more detailed model is not the right one for that. Then correct all models that say it, not one.

## What has to agree
| Between | Must hold | Sign of trouble |
|---|---|---|
| Process · use cases | Each step a system supports is part of a use case. If a person or an outside system does the step, that is its actor; what our system does by itself belongs to the use case that sets it off | A use case no step needs; the agent approves in one, the team lead in the other |
| Process · rules | Each decision names its rule or table; its outgoing lines are exactly the answers of the table | Table: approve, examine, refuse. Diagram: Yes, No |
| Process · data | What a step needs was made by an earlier step or comes in from outside; what is made is used | A check needs the income nobody asked for |
| Process · states | Each change of status is made by a step or event; the object ends in a state that fits the end of the process | Process ended, order still "Open" |
| Events · states | Each event has an answer in each state; a deadline has the same length everywhere | 14 days in the diagram, 10 in the rule |
| Rules · data | Each condition is a fact in the model, with the same unit and the same allowed values, known at the time of the decision | "Good customer" exists only in the rule |
| Rules · roles | Who may decide in the rule has the step; nobody approves their own request unless a source allows it | Limit for the team lead, but the step lies with the agent |
| States · data | Status values are the states, no more; what a state requires is mandatory there, not always | "Paid" without a date of payment; "On hold" only in the list of codes |
| How many · process | "None or many" in the data has its loop and its empty case in the process | Several refunds for one order, the process ends after the first |
| Sequence · process | Same order across parties; each message has its event; failures lead to a path that exists | The provider rejects, the process knows only success |
| Requirements · models | Each requirement a model should carry (step, rule, data, status) is found there, each exception of a model in a requirement or an open question | An exception everybody knows and nobody has written down |
| Goal · data | What the business requirement or the case measures can be measured with data the process records | "Median waiting time" without a recorded start |

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-21 | Compared models have the same scope, time and level, or the difference is the first finding | M |
| REQA-22 | Every pair that exists was laid side by side both ways; pairs not checked are named | M |
| REQA-23 | Three cases were told through all models, one of them with an event at the worst moment | M |
| REQA-24 | Each contradiction shows both statements with place and source, and who decides; none was settled silently | C |

## Output
Verdict: consistent, or which contradictions block the next step. Then
`| # | Code | Level | Between | Model A says (place) | Model B says (place) | What goes wrong | Who decides |`
Levels: C when money, a right, safety or a stuck case hangs on it; M when somebody would build it wrongly; m for names. Then pairs not checked, and why.
