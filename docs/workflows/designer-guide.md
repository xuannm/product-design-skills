# Guide for designers

For your first week with the library. You need no skill names and no commands: how to ask is in [asking in plain words](../asking.md), what there is in the [catalogue](README.md).

- [Three tasks for the first week](#three-tasks-for-the-first-week)
- [Prototype first](#prototype-first)
- [How to give material](#how-to-give-material)
- [What the assistant does and does not do](#what-the-assistant-does-and-does-not-do)
- [How to read a result](#how-to-read-a-result)
- [The session card](#the-session-card)
- [Common mistakes](#common-mistakes)

## Three tasks for the first week
Take work that you know well. Then you can judge the answer.

### 1. A screen you know, half an hour
Install the plugin `xnm-product-design`. Attach one or two pictures of a screen whose weak points you know.

- **English:** "This page has been live for a year. What would you change first, and what tells you so?"
- **Vietnamese:** "Trang này chạy cả năm rồi, nếu được sửa một chỗ thì bạn sửa chỗ nào, vì sao?"

Look at: does each finding name a place you can point to? Which faults did it miss, and which are none? Then ask about one that you doubt: "What do you base the third one on?" You learn how far you can trust it, and it learns nothing: the next chat starts fresh.

### 2. From a small requirement to something you can try, half a day
Attach one page of requirements, not the whole project.

- **English:** "Only the main path of this, rough, so that I can tap through it with two colleagues."
- **Vietnamese:** "Chỉ cần đường chính thôi, thô cũng được, để mình bấm thử với hai bạn trong nhóm."

Look at: which requirements did it take over, which did it assume, which contradict each other? Try the main task yourself. Then change one thing: "The code comes by email, not by text message. Change only that."

### 3. Stop, and go on the next day
Ask for the session card and close the chat. The next day open a new one, attach the card and the results, and say:

- **English:** "This is where I stopped yesterday. Add what happens when the connection drops."
- "Hom qua minh dung o day, them truong hop mat mang giup minh."

Look at: did it start again, or go on? Did it ask for something that stands in the card? If so, the card is missing a line; add it.

After these three you know more than any guide can tell you: where the assistant is quick, where it guesses, and what you have to give it.

## Prototype first
You do not have to write everything down before somebody can try it. The usual way is short: requirement, main flow, prototype, trial, and only then the specification.

```mermaid
flowchart TB
  needs["Requirements"] --> main["Main flow of one task"]
  main --> ask["One question that the prototype answers"]
  ask --> proto["Prototype"]
  proto --> states["Failure, empty and slow states"]
  states --> check["Check against the requirements"]
  check --> people(["People try it"])
  people --> holds{"Does the main task hold?"}
  holds -->|"not yet"| proto
  holds -->|"yes"| spec["Specification"]
  holds -->|"the idea fails"| brief["Back to the problem"]
  spec --> handoff["Package for developers"]
```

In words: the requirements give one main flow and one question. A prototype answers it, the failure states are added, and it is checked against the requirements. Then people try it. If the main task does not hold, the prototype changes. If it holds, the behaviour is written down and packed for developers. If the idea itself fails, the work goes back to the problem. The round shape is done by people, not by the assistant.

If you want no document, say so: "Nothing in writing yet." If you want no trial, the assistant can check the prototype itself. That is called an expert review and is no test with users.

## How to give material
| Material | How | What to add |
|---|---|---|
| Screens | Pictures, or a Figma link if a Figma connection is set up | Order of the screens, web or phone |
| Requirements | The file or the text itself, not a summary | Version and date, which part counts |
| Interviews, feedback | One file for each person, or a clear break between people | When, how, with whom. No names of participants |
| Interface or logic from engineering | The document, or the text of the message | Version, who wrote it |
| Your decisions | One sentence each | Who decided it, and when |
| A build | Pictures of each state, or a link that opens without a sign-in | Which version |

- Put what counts first. Ten files without a word take longer than two with a sentence each.
- Take out personal data, passwords and anything your company does not allow in this tool.
- If two documents contradict each other, leave both in. The answer should show the contradiction, not hide it.
- Say what you do not have. "There is no research on this" saves a question.

## What the assistant does and does not do
| It does | It does not |
|---|---|
| Read, analyse and draft at once | Write to your design file, a spreadsheet or a tracker before you say yes |
| Name what it assumed and who could confirm it | Turn an assumption into a fact, or invent people, numbers or quotes |
| Say which file or link it could not open | Claim that it saw something it could not open |
| Prepare a test and work through the notes | Hold the sessions. A review by the assistant is no user test |
| Mark a result as ready for review | Approve anything. Only a person can |
| Name a legal or privacy risk | Decide whether something complies |

These are the rules of the skills. An assistant can break a rule. If it does, say so in the chat. If it happens again, open an [issue](https://github.com/xuannm/product-design-skills/issues).

## How to read a result
1. **The first lines:** the result and what to do first. Often that is enough.
2. **Four kinds of statement.** `given` stands in your material, `observed` was seen in it, `assumed` was filled in, `open` needs an answer. Check the assumed ones first.
3. **The evidence.** Follow two findings to their source. If the place does not exist or says something else, read the rest with more care.
4. **What was not judged.** An empty list of problems means little if half the screens could not be opened.

## The session card
A card keeps a job that goes on later or with somebody else. The assistant offers one when work stays open, and writes it when you say "Give me the session card". It is yours: you may change it by hand.

```
# Session – Change the delivery address – 10 June 2026
Workflow: WF-03 Requirement to prototype · Mode: standard · Status: draft
Next: Designer asks the shop team Q-1 before the prototype is shown

## Inputs
| ID | What | Version or date | Where |
|---|---|---|---|
| IN-1 | Requirements "Change the address" | v2, 8 June | address.md |

## Steps
| Step | State | Result | Rests on |
|---|---|---|---|
| S1 | done | R1 | IN-1 |
| S2 | done | R2 | R1 |
| S3 | in work | R3 | R1, R2 |

## Results
| ID | What | Version | Status | Where |
|---|---|---|---|---|
| R1 | Requirement list | 1 | draft | requirements.md |
| R2 | Main flow | 1 | draft | flow.md |
| R3 | Question for the prototype | 1 | draft | flow.md |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
|---|---|---|---|
| A-1 | assumed | The address can change until the parcel is packed | shop team |
| Q-1 | open | Is there a fee for a late change? | shop team |
```

Product, people and dates in this card are invented.

- **Next** says what to do first and who does it.
- **Rests on** is the useful part. If the requirements change, everything that rests on `IN-1` has to be looked at again, and nothing else.
- **Settled by** names a role. An open question without one stays open.

If you can run Python, a script finds steps marked done without a result, and approvals without a person: `python plugins/process/xnm-product-design/skills/xnm-design-workflows/scripts/session_check.py session.md`. Or say "Check the card for gaps."

## Common mistakes
| Mistake | Better |
|---|---|
| "Make it better", with nothing attached | Say for whom and what bothers you. Attach the screen |
| The whole project in one request | One task, one result. The next one builds on it |
| Going on in a new chat without the card | Attach the card and the results |
| Starting again because one part is wrong | "Keep everything, only change …" |
| Taking a clean first page for proof | Read what is assumed and what could not be judged |
| Taking the full depth for a small question | Full depth is the default and takes longer. Say "only the big problems" or "the normal extent" |
| "My lead likes it" as an approval | Name, date, place, version: [what counts](lead-guide.md#what-counts-as-an-approval) |
| Passing a result on without reading it | Your name stands on it. Check two findings at their source |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
