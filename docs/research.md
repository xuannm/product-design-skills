# Research: from a question to a decision

Say what you want to know, or hand over what you have. Nobody has to name a method. How each method works and why stands in [research skills explained](skills/research.md).

## What to say
| You have | Say | You get |
| --- | --- | --- |
| a question | "Many people start the order and never finish it. How do we find out why?" | the way to learn it, what it will not show, whom to ask |
| a plan or a guide | "Would you run this study like this?" | what would spoil the result, with better wording; what is right stays |
| a study to run | "Get everything ready so that I can start asking people next week." | Word and Excel files: plan, guide, messages, consent draft, notes, with shared IDs |
| people you usually miss | "Half of our customers are over 65, and some cannot see the screen. How do we ask them?" | where to find them, what to prepare for each, how to hold the session, what it shows |
| a guide to try out | "Be somebody who hardly says a word, and let me ask." | a rehearsal with an invented participant, then what to change in your questions |
| sessions under way | "Three done. What do I still need from the next one?" | what is covered, what is thin, one to three changes |
| a raw recording text | "There are names all over this one." | a clean copy with codes, times and unclear places, made on your own computer |
| notes, transcripts | "What are these eight conversations telling us?" | themes with people and quotations, what speaks against them |
| several sources | "The survey says they love it, the numbers say nobody opens it." | what explains the difference, what stays open, one check |
| conclusions | "Would you bet on this?" | what holds, what does not, whether it is enough to decide |
| files of your own | "Have we learned anything about returns before?" | the entries, their age and version, what contradicts them |
| a design and research of your own | "Which parts of this checkout do we know, and which do we only believe?" | the main choices with evidence, conflict or assumption |
| a release ahead | "We go live on Monday. Write down what we think will happen." | a prediction that can turn out wrong, with the value now and the day to look |
| numbers after a release | "Two months later: were we right about the reminder?" | what came, which link broke, whether the insight goes up, down or stays |
| product figures | "Here is an export of who did what since spring. Do people stay, and what should we improve first?" | who comes back and who leaves, the weakest link, what a repair could bring as a range |
| a figure that fell | "Fewer people finish booking since last Tuesday. What happened?" | where it sits, what was ruled out, how sure the cause is, what would prove it |
| scores from several countries | "Our rating is higher in Spain than in Japan. Are they happier there?" | whether the scale holds, what may be compared, a sentence that is true |
| many needs and ideas | "There are twenty things we could look into. Which one first?" | a tree of needs, ideas and assumptions, one thing to find out first |
| findings and a requirement list | "What should change in the list because of this?" | proposals with evidence; nobody approves them but you |

**Vietnamese:** "Nhiều người đặt hàng nửa chừng rồi bỏ, làm sao biết được lý do?"

**Vietnamese:** "Khảo sát thì khen mà số liệu lại thấy ít ai mở, vậy tin bên nào?"

**Vietnamese:** "Muốn hỏi cả người lớn tuổi mắt kém thì chuẩn bị thế nào?"

**Vietnamese:** "Điểm hài lòng nước này cao hơn nước kia, so vậy có đúng không?"

**Vietnamese:** "Mấy kết luận này có đủ chắc để làm luôn không?"

**Vietnamese:** "Trong màn thanh toán này, chỗ nào mình biết chắc, chỗ nào chỉ là đoán?"

**Vietnamese:** "Ra mắt được hai tháng rồi, hồi đó mình nghĩ có đúng không?"

**Vietnamese:** "Số người đặt lịch giảm từ thứ ba tuần trước, tìm giúp mình vì sao với."

**Vietnamese:** "Đây là dữ liệu dùng app từ mùa xuân, khách có quay lại không và nên sửa gì trước?"

**Vietnamese:** "Có hai chục thứ muốn tìm hiểu, nên bắt đầu từ cái nào?"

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
- Each statement leads back to who said or did it. Support is counted in participants; sources, sessions and events are named as such and never mixed with them. A small group gets no percentage.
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
  crit --> val["Validation,<br/>or a prediction<br/>before the release"]
  val -.->|"result"| ev
```

In words: every entry names the one it rests on, so a new piece of evidence shows which insights, decisions and requirements it touches. Steps nobody needs are left out. Dashed: the result of a validation is new evidence. If it was predicted before the release, it can raise or lower the insight at the beginning, by one level and after your yes.

When a project keeps research, reviews and specifications also say what the main choices of a design rest on: evidence, something that speaks against it, or an assumption. An assumption is no fault. Without such files nothing changes, and nobody asks for them.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
