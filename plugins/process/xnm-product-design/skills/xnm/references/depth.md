# The depth picker

Read this when a job is large enough to ask for its depth and nobody has said it. The user picks one of three levels with one click; you say what differs and which one you advise.

**Contents:** When it is shown · How it is shown · What differs · Which one is advised · After the choice

## When it is shown
| The request | Do |
|---|---|
| A word for the depth, in any form: `--quick`, "just have a look", "do it properly", "for sign-off", "I need it in ten minutes" | That is the choice. No picker, no lesson about the right form |
| One element, state, sentence or question, quickly undone | No picker. The row of the entry skill that fits decides |
| Anything larger, and nothing about depth | The picker, once, **before the work starts** |
| A thin request for something new | The same, together with what aims the research, in one round. It is a question about the work, not about the feature |
| Already chosen in this conversation, or handed over by the skill or workflow that called you | That level holds until the user changes it. Never ask twice for one job |
| "You choose", no answer to the picker, a scheduled run, a subagent, a call nobody can answer | Take the level you would advise and say so in half a sentence |

A form that is only half right ("--thorough", "level 2") is read by its sense. Two senses fit: the picker.

## How it is shown
**With a tool for choices** (`AskUserQuestion` in Claude Code, a similar one elsewhere): one question, **one answer only**, so that it shows as a list of round buttons. Three choices, always in the order Quick, Standard, Deep, so that people find them again; "(advised)" stands behind the name of one. Under each name one line: what they get, what is left out. No table beside it, no other text that says the same.

| Name | The line below it (a review of an order list) |
|---|---|
| Quick | The three to five problems that matter most, here in the chat. Not looked at: rare states, details |
| Standard (advised) | All main problems, the serious ones checked twice, with a report. Not looked at: every rare case |
| Deep | Also error states, accessibility, causes; every finding is tested. Takes longest; good before a handover |


**Without such a tool:** the table below, cut to the rows that matter for this job, with A, B, C as heads and the advised one marked, then "Reply A, B or C". Then stop.

- Names and texts in the user's language, with the thing they gave: "How closely shall I look at the order list?", not "Select a depth level".
- The reason for the advice in half a sentence, from their request: "advised: people pay here".
- Say what truly differs for **this** job. No times or prices: only "shortest", "longer", "longest".
- Wait for the choice. Nothing is read, written or searched on a guess meanwhile, except what is needed to word the question.

## What differs
| | Quick | Standard | Deep |
|---|---|---|---|
| **A review** | The three to five points that matter most; one look | All main problems; the critical and major ones are checked again | Every state and edge case, accessibility, causes; several separate looks, an attempt to refute every finding |
| **Something new** (flow, screen, prototype) | The main path, one idea, main assumption named | Main path, usual errors and states, the reasons | Two or three ways compared, every state, limits, roles and the open points |
| **Desk research, comparison** | Three examples, what they share | Five to eight products, sources, proposal | Also other fields, law, complaints of users; important facts from two sources |
| **A document** (requirements, specification) | An outline with the open questions | The document as its skill writes it | IDs, coverage, dependencies, a formal checklist |
| **You receive** | A short answer in the chat | The result, with a report where one belongs | The same, with coverage and what is still to verify |
| **Good for** | An early idea, a talk today | One screen, one flow, daily work | A handover or release; money, health, personal data |
| **Effort** | Shortest | Longer | Longest |


**The same at every level:** risks to safety, health, money, access and personal data are looked at and named, evidence stands behind each finding, and what could not be judged is said. The picker says so in one short clause whenever such a part is in the material.

## Which one is advised
**Deep** when an error can harm health, safety, rights, privacy, money or data, or break a law; for children or people in need; for many screens, roles, systems or markets that hang together; before a release, handover or sign-off. **Quick** when it is an early idea nobody builds on. Otherwise **Standard**. One risky part in an ordinary job: advise Standard and say that this part is looked at closely anyway.

## After the choice
- Begin at once; do not repeat the choice, beyond half a sentence.
- The level says how much is looked at and how hard it is checked. How long the answer is follows its reader.
- A risk found on the way: its part is looked at closely, also at Quick. Say it in half a sentence.
- Desk research for something new follows the level too: Quick shortens it and says so, it does not skip it.
- At the end of a Quick job name what was not looked at. The next step may be the next level: "Look at the rest too."
- "Deeper", "that is enough" changes the level from there on; what is done is not done again.
