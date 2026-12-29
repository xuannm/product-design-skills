# Designing within what the technology can do

A design that cannot be built costs everybody time; a design that is timid because somebody guessed a limit costs more. Say what your product is built with, and the assistant keeps to it, asks where nobody knows, and looks for another way where something does not work.

## What to say
| You want | Say |
| --- | --- |
| to begin | "It is a web app, no offline mode. Keep that in mind for everything we do." |
| a file for it | "Set up a technical configuration for our project from these documents." |
| an answer | "Would a blurred background work on our counter tablet?" |
| a check | "What in this design would our developers have to say no to?" |
| other ways | "We cannot use sound. How else do people notice it?" |
| to dream first | "Forget the limits for a moment, then tell me what it would take." |
| to follow a change | "We move to the next version of the framework. Which screens should we look at again?" |

**Vietnamese:** "Thiết kế này dev bên mình làm được không?"

**Vietnamese:** "Đọc tài liệu kỹ thuật này rồi điền vào file cấu hình giúp mình."

**Vietnamese:** "Máy ở quầy không rung được, còn cách nào báo cho khách biết không?"

## The file
[Empty workbook](../templates/technical/Technical-Project-Config.xlsx) · [example with an invented project](../templates/technical/Technical-Project-Config.example.xlsx) · [how to fill it in](../templates/technical/README.md)

It is optional. A sentence in the chat, an engineering document or a workbook of your own serve as well.

```mermaid
flowchart LR
  said["What you say"] --> ctx["Technical context<br/>of your project"]
  docs["Engineering documents"] --> ctx
  book["Workbook"] --> ctx
  look["Official documentation<br/>of your version"] --> ctx
  ctx --> hard["Confirmed limits"]
  ctx --> open["Unknown"]
  hard --> design["Flows, screens,<br/>prototype, specification"]
  open --> ask["Questions with the role<br/>that can answer"]
  ask -.-> ctx
```

In words: what you say, your documents, the workbook and looked-up documentation make up the technical context. Confirmed limits shape the design. What nobody knows becomes a question, and the answer goes back into the context.

## Five things that are not the same
```mermaid
flowchart LR
  a["The platform<br/>can do it"] --> b["The framework<br/>offers it"] --> c["It is built<br/>in our product"] --> d["It is fast enough<br/>on our devices"] --> e["The team<br/>wants it"]
```

In words: each step needs evidence of its own. That another product shows an effect proves none of the last three.

## What happens to an idea
| Found | Then |
| --- | --- |
| Supported | it stays, without a remark |
| Conditional | the condition is written beside it |
| Blocked, with a source | said in the first lines, with another way that serves the same need |
| Unknown | a question, and a design that does not depend on the answer |
| Requires engineering | shown as a second proposal, never as ready |

A message that a request arrived is not shown as "done". That is where designs and systems part ways most often.

## Limits of this
- The assistant reads the file when it can reach it: attached, connected or named in the project's instructions. It remembers nothing from another chat.
- A document says what should be possible. Speed, memory and battery are measured on devices.
- The list of what a change touches is as complete as the inventory of your design.
- Nothing is written into your workbook before you have seen the change and agreed.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
