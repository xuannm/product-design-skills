# Research: from a question to a decision

Say what you want to know, or hand over what you have. Nobody has to name a method.

## What to say
| You have | Say | You get |
| --- | --- | --- |
| a question | "Many people start the order and never finish it. How do we find out why?" | the way to learn it, what it will not show, whom to ask |
| a plan or a guide | "Would you run this study like this?" | what would spoil the result, with better wording; what is right stays |
| notes, transcripts | "What are these eight conversations telling us?" | themes with people and quotations, what speaks against them |
| several sources | "The survey says they love it, the numbers say nobody opens it." | what explains the difference, what stays open, one check |
| conclusions | "Would you bet on this?" | what holds, what does not, whether it is enough to decide |
| files of your own | "Have we learned anything about returns before?" | the entries, their age and version, what contradicts them |
| findings and a requirement list | "What should change in the list because of this?" | proposals with evidence; nobody approves them but you |

**Vietnamese:** "Nhiều người đặt hàng nửa chừng rồi bỏ, làm sao biết được lý do?"

**Vietnamese:** "Khảo sát thì khen mà số liệu lại thấy ít ai mở, vậy tin bên nào?"

**Vietnamese:** "Mấy kết luận này có đủ chắc để làm luôn không?"

## How the skills hang together
```mermaid
flowchart TB
  question["A question or a decision"] --> plan["Which research, and how<br/>xnm-discovery-plan"]
  plan --> field(["People hold the study"])
  field --> read["One set of notes<br/>xnm-qualitative-analysis"]
  read --> join["Several sources together<br/>xnm-research-synthesis"]
  data["Survey, analytics, tickets,<br/>earlier studies"] --> join
  join --> judge["Does it hold, is it enough<br/>xnm-research-review"]
  judge --> decide["Requirements and decisions<br/>WF-12"]
  judge -->|"one gap could turn it"| plan
  files["Your own files"] -.-> keep["Look up, add, compare<br/>xnm-research-repository"]
  keep -.-> join
  decide -.-> keep
```

In words: a question leads to a plan, people hold the study, notes are read one set at a time and then together with other sources. A check says whether the conclusions carry the decision; if one gap could turn it, the way leads back to a small study. What holds becomes proposals for requirements. Dashed: a project may keep its evidence in files of its own, which are read before and updated afterwards. You can begin at any point.

## What holds everywhere
- Each statement leads back to who said or did it. People are counted, not mentions; a small group gets no percentage.
- Contradictions stay visible, and so does a single voice when it is about access, privacy, safety or harm.
- How sure something is stands in words with a reason. It is another matter than how serious, how frequent or how important it is.
- If the material does not carry an answer, the answer says so.
- A second reading in the same chat is called that. An independent one needs a session that has not seen the first conclusions.

## Your files
Excel, CSV or JSON with your own names, columns and languages. They are read as they are; nothing has to be moved. A change is shown first and written after your yes, cell by cell, with the former file kept beside it. Two projects are never read together. Starters with invented rows: ask for "an Excel file to keep our research in".

```mermaid
flowchart LR
  ev["Evidence"] --> ins["Insight"]
  ins --> need["Need"]
  need --> op["Opportunity"]
  op --> req["Requirement<br/>proposed"]
  req --> crit["Criterion"]
  crit --> val["Validation"]
  val -.->|"result"| ev
```

In words: every entry names the one it rests on, so a new piece of evidence shows which insights, decisions and requirements it touches. Steps nobody needs are left out. Dashed: the result of a validation is new evidence.

## What was tested
Invented cases and their results: [research evals](../evals/research/README.md). They show how an assistant treats prepared material. They do not show how good its research is with real people.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
