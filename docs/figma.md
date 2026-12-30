# Working in Figma

`xnm-figma-production` builds and changes designs in Figma as layers that others can edit. It needs an assistant with a Figma connection that may write. Without one it prepares the work and says that nothing in Figma was changed.

## What to say
| You want | You say |
| --- | --- |
| Screens in Figma | "Put these three screens into Figma, so that the team can go on." |
| A change in your file | "In this file, the button on the payment page should say Pay now. Nothing else." |
| To know the state of a file | "Can other people work with this file?" |
| Work without a connection | "I will build it myself. Give me everything I need." |

**Vietnamese:** "Dựng ba màn này trong Figma, để team sửa tiếp được."
**Vietnamese:** "Trong file này chỉ đổi chữ trên nút thanh toán thôi, chỗ khác giữ nguyên."
**Vietnamese:** "File này người khác vào sửa có dễ không?"

Files that exist: "Could a colleague go on with this file?" · "Which parts were pulled off their component?" · "Before we publish: what has to be put right?" · "Points for this file, and say what you could not see."

**Vietnamese:** "File này người khác mở ra làm tiếp được chưa, vướng chỗ nào?"

## What happens
```mermaid
flowchart TD
  T["Which tools are there"] --> W{"May it write"}
  W -- "no" --> H["Hand-over: tokens, layers in order, pictures.<br/>Nothing in Figma was changed"]
  W -- "yes" --> Y["Your yes for this file,<br/>and a way back"]
  Y --> R1["Read what is there"]
  R1 --> B["Variables, components, screens"]
  B --> R2["Read again and compare,<br/>look at pictures"]
  R2 -- "something is wrong" --> B
  R2 -- "it holds" --> S["Link, numbers, what is open"]
```

## What is measured
`figma_read.js` reads the frames and changes nothing. `figma_qa.py` judges the reading, on your computer:

| Code | Finds |
| --- | --- |
| FGQ-01 | A picture of a screen in place of a screen |
| FGQ-02, 03 | Parts without automatic layout, names nobody gave |
| FGQ-04, 05 | Colours and texts outside of variables and styles |
| FGQ-06, 07 | Missing fonts, text that a frame cuts or that runs out of its box |
| FGQ-08 | Copies in place of components, faulty variants, lost components |
| FGQ-09, 10 | Links to nowhere, sample text, unfinished marks |
| FGQ-11 | Less in the file than was announced |
| FGQ-12, 15 | Parts pulled off their component, or changed by hand on it |
| FGQ-13, 14, 16 | Texts that cannot grow, very many variants, hidden layers left in a screen |

A large page comes in several answers. The reader says where to go on, and the check takes all of them.

`figma_qa.py compare` shows for a change what is different beside the layers that were named.

`figma_score.py` counts from the same reading: layout, components, variables, names, links. Whether the file follows your system, holds long text or is ready to hand over counts only when somebody looked; the share that was looked at stands beside the points. What is placed freely on purpose is noted as meant and does not come up again.

## Limits
Publishing a library, merging a branch, bringing back an old version and playing a prototype stay with people.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
