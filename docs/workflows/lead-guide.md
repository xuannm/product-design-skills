# Guide for design leads

For the person who looks at a result before others build on it. You can review it without having used the library.

- [Ten minutes for a review](#ten-minutes-for-a-review)
- [Status words](#status-words)
- [From a draft to the hand-over](#from-a-draft-to-the-hand-over)
- [What counts as an approval](#what-counts-as-an-approval)
- [Questions to ask](#questions-to-ask)
- [What the checks do not prove](#what-the-checks-do-not-prove)
- [Introducing it in a team](#introducing-it-in-a-team)

## Ten minutes for a review
Ask for the result, the session card and the one decision that is wanted from you.

| Minute | Look at | A bad sign |
|---|---|---|
| 1 | The first lines: what is the result, what should happen next? | You cannot tell what you are to decide |
| 2 to 3 | What is assumed. Would the result change if one of these were wrong? | No assumptions at all. There are always some |
| 4 to 6 | Two findings or requirements of your choice, followed to their source | The source is missing or says something else |
| 7 to 8 | What a user sees when something fails, is slow or is not allowed | Only the good path is there |
| 9 | What is open, and who answers it | Questions without a role behind them |
| 10 | What could not be judged | The part is missing, and nobody mentions it |

You can also let the assistant prepare it. Attach the result and say:

- **English:** "I have to decide on this tomorrow. What is at risk, what is undecided, and what do you need from me?"
- **Vietnamese:** "Mai mình phải quyết việc này. Rủi ro ở đâu, còn gì chưa chốt, và cần mình quyết điều gì?"

The order of the points then follows your decision. The findings stay the same, and the evidence stays with them.

## Status words
| Word | Means | Who sets it |
|---|---|---|
| `draft` | Work is going on | the assistant or the designer |
| `ready for review` | The maker's own check is done. Nothing more | the assistant or the designer |
| `changes requested` | A person looked at it and named what has to change | a person |
| `approved` | A person who may decide it said yes to this version | a person |
| `blocked` | It waits for something that is named | the assistant or the designer |

The package for developers also carries a readiness: `ready`, `ready with named gaps` or `not ready`. That says whether it can be built. It is no approval.

## From a draft to the hand-over

```mermaid
flowchart TB
  result["Result, draft"] --> self["The maker's own check"]
  self --> ready["Ready for review"]
  ready --> person(["The person who may decide"])
  person -->|"no answer"| ready
  person -->|"change this"| changes["Changes requested"]
  changes --> result
  person -->|"yes: name, date, place"| approved["Approved, this version"]
  approved --> package["Package for developers"]
  package --> build["Build, compared<br/>with the design"]
  approved -.->|"something changes later"| impact["What does it touch?"]
  impact -.-> result
```

In words: a draft is checked by its maker and is then ready for review. It stays there until the person who may decide says something. A yes with name, date and place makes this version approved, and it goes to the developers; the build is compared with it later. A wish for changes makes it a draft again. Dashed: if something changes after the approval, the parts it touches become a draft and need a new yes. The round shape is a person.

Not every result needs you. Work that can be undone goes on after the maker's own check. You are needed for a new pattern, a change of direction, and before the hand-over. Do not add a checkpoint that your team does not have.

## What counts as an approval
An approval has a person, a date, a place where it was said, and a version.

| What was said | What it is |
|---|---|
| "Yes, build version 4", from the person who may decide, in the comments of the file | An approval of version 4 |
| "Nice!", from a colleague | A comment |
| "Okay once the prices are bigger" | A request for changes, with its condition |
| "She said it was fine", without a message | No approval yet. Ask for the message |
| No answer until Friday | No approval, whatever the deadline says |
| A good review by the assistant, all checks passed | No approval |

If you approve only a part, name the part you leave out. [Example 2](../examples/workflows/2-design-to-handoff/README.md#approved-and-not-approved) shows what happens with a design that was approved except for one screen.

Your role alone is no reason for the assistant to take your word as an approval of everything. If budget, law or a promise to customers is touched, the person with that authority has to say yes.

## Questions to ask
**About any result**
- Which statement would hurt us most if it were wrong? Where does it come from?
- What did you leave out, and did you do so on purpose?
- Who has seen this apart from the assistant?

**About a prototype**
- Which question was it meant to answer, and what is the answer?
- What in it is simulated?
- Who tried it? "We walked through it" and "five customers used it" are two things.

**About a specification or a package for developers**
- Which requirements came from a person, and which were read out of the design?
- Which screen can the developers not build yet, and who removes the obstacle?
- What does the user see if the server does not answer?

**About the effect of a change**
- Where was looked, and nothing found?
- Which approvals does this change undo?

**About findings of a review**
- Which finding would you drop, and why?
- Which one needs real users to settle it?

## What the checks do not prove
| Check | It shows | It does not show |
|---|---|---|
| Gate of a step | A named condition was judged as met, by the assistant or the designer | That another person would agree |
| `session_check.py` on the card | The card does not contradict itself | That the files say what the card says, or that an approval was really given |
| Scripts of the skills, for coverage or states | References, links and gaps in the structure | That a requirement is right or that people understand the screen |
| Review by the assistant | Likely problems, with evidence | What users do. It may miss faults and may report some that are none |
| `tools/check_repo.py`, `tools/check_workflows.py` | The files of the library fit together | Anything about your result |
| Stored runs in [evals](../../evals/README.md#results) | How an assistant did on certain cases, in one version | How it does on your product. Most skills are [not evaluated](../../evals/coverage.md) |

A report keeps three parts apart: what a script checked, what the assistant judged, and what a person has to decide ([conventions](../conventions.md#three-kinds-of-statement-in-a-report)). If the third part is empty, ask why.

## Introducing it in a team
- Begin with one designer, one workflow and work whose right answer you know. The [three tasks](designer-guide.md#three-tasks-for-the-first-week) are meant for this.
- Agree on where cards and results are kept, and who may approve what. The library cannot know either.
- Settle which data may be given to the assistant before the first customer document is attached.
- Count what matters to you: questions from developers after the hand-over, faults found late. The library measures neither.
- Collect wrong choices and wrong findings, and report them as [issues](https://github.com/xuannm/product-design-skills/issues) with `--explain` switched on.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
