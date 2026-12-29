# Reviews and approval

Who looks at what, and what counts as an answer. Read this when a result leaves the hands of the person who made it.

| Checkpoint | When | Who | They get | They decide |
|---|---|---|---|---|
| Self-review | before anybody else sees the result | the designer, with the gates of the workflow | the checklist below | ready for review or not |
| Peer review | a result others will build on | another designer | the result, its goal, two or three questions | comments; no approval needed |
| Design lead review | a new pattern, a change of direction, before handoff | the design lead | the decision to take, the options, the risks, what is open | approved, or changes requested |
| Engineering clarification | a design rests on behaviour nobody confirmed | the engineer who owns it | numbered questions, each with the consequence for the design | an answer per question, with a source |
| Stakeholder approval | scope, budget, legal or brand is touched | the person with the authority | one page: what changes, for whom, what it costs, what is not known | yes, no, or a condition |

Routine work that can be undone goes from self-review straight on. Do not invent a checkpoint the team does not have.

## Self-review
- Does the result answer what was asked, in the form that was asked for?
- Is every statement given, observed, assumed or open, and can the source be found?
- Do IDs, names and numbers agree with the inputs?
- Are the states covered that a user meets when something goes wrong?
- What is missing, and does the reader see it without searching?

## Asking for a review
Write it so that it can be answered in five minutes: what to look at, what is already decided, the questions, by when, and what happens if there is no answer. Without an answer the status stays `ready for review`.

## Recording an answer
| Said | Record |
|---|---|
| "Looks good, go ahead" from the person who may decide | `approved`, name, date, where it was said, version |
| "Looks good" from somebody else | a comment; the status does not change |
| "Fine if the text gets shorter" | `changes requested`, with the condition |
| Nothing | `ready for review` |
| "Kim said it is okay", without a source | `ready for review`; ask for the message, or have Kim confirm |

An approval belongs to one version. A later change that touches what was approved needs a new one.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
