# A look of its own

How to get from "it works" to "that is ours": a direction, an arrangement that fits the content, a look at the real picture, a critic who did not make it, and corrections until it holds.

## What to say
| You want | You say |
| --- | --- |
| A look, from an idea | "We rent garden tools to neighbours. Find us a look, and show it on the first screen." |
| A choice | "Three directions for this screen that really differ. Same texts in all." |
| Something in the spirit of pictures | "We like these four pictures. What is it about them, and what would that be for us?" |
| The next look of what exists | "People know this app. Make it sharper, not strange." |
| An honest judgement | "Could this page belong to anybody? Say where." |
| To know what is off | "Something bothers me here. What exactly, and what do I change?" |
| Marks on the picture | "Put numbers where the problems are, I send it to the team." |
| A decision between two | "Old and new. Which one do we keep?" |
| Only the last touches | "Polish it, leave the structure." |
| It done properly | "Build it, look at it, let somebody else criticise it, correct it. Show me before and after." |

**Vietnamese:** "Tìm cho mình một phong cách riêng cho app này, thể hiện luôn trên màn đầu."
**Vietnamese:** "Cho mình ba hướng khác hẳn nhau, nội dung giống nhau."
**Vietnamese:** "Trang này nhìn như của ai cũng được đúng không, chỉ ra chỗ nào."
**Vietnamese:** "Làm xong tự mở lên xem, nhờ bên khác soát rồi sửa, cho mình xem trước và sau."

**Vietnamese:** "Nhìn màn này thấy lấn cấn, chỉ ra đúng chỗ và sửa thế nào giúp mình."
**Vietnamese:** "Đánh số các chỗ lỗi ngay trên ảnh để mình gửi cho team."

A small change in an agreed look needs none of this: just say it.

## The way
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="pictures/critic-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="pictures/critic-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="pictures/critic-dark.svg">
  <img src="pictures/critic.svg" alt="One session builds. Another one criticises from the pictures and the goal alone. What does not hold goes back, and after three rounds at most the best version stays.">
</picture>

```mermaid
flowchart TD
  B["Brief, or an existing screen"] --> D["Direction:<br/>an idea from the subject"]
  D --> C["Arrangement:<br/>what comes first, two windows"]
  C --> M["Built with real content"]
  M --> S["Opened, measured, photographed"]
  S --> K["Criticised from the pictures<br/>by a separate session"]
  K -- "something to correct" --> F["Correction, at most three rounds"]
  F --> S
  K -- "it holds" --> E["Best version, with before and after"]
```

In words: from a brief or an existing screen comes a direction, then an arrangement for a large and a small window. It is built with real content, opened, measured and photographed. A separate session criticises the pictures; what has to be corrected goes round at most three times, and the best version is kept with before and after.

## What a critique gives you
Each finding says where, what is seen, what it does to the person here, what to change, and how to see that it helped. Values are measured or called "about". What is meant, such as a loud poster or a dense table, is no fault, and a screen that works gets a short answer.

`annotate.py` draws numbers and frames on a copy of your picture and writes a page with the findings beside it. Frames placed by eye have a broken line. Your picture is not changed.

Your own direction, patterns, exceptions, gates and weights can stand in a workbook: [empty](../templates/visual-review/Visual-Review-Config.xlsx) · [example](../templates/visual-review/Visual-Review-Config.example.xlsx) · [how to fill it in](../templates/visual-review/README.md). It is optional.

A review that asks for more than the look goes on from the faults to what causes them: two or three possible causes, what speaks for each, how sure it is, how to check it cheaply, and a change at the cause. A thorough one also looks several times with different questions, tries to refute its own findings, and gives the strongest case for the design before it argues against it. Every point needs a place and evidence, taste is left out, and improvements stand in order of impact and effort, the effort being an estimate. You can also ask about the solution alone: does it serve the goal, which steps can go, what else could one do and what would that cost. Say "thorough", or ask why something does not work. All of it is one assistant's reading; several looks are not several experts.

## Who does what
| Question | Skill |
| --- | --- |
| What should it look like, and why | `xnm-art-direction` |
| Which pictures and movement, from where, made with which tool | `xnm-art-direction` |
| What stands where | `xnm-visual-hierarchy-design` |
| Letters and colours | `xnm-typography-system`, `xnm-color-system` |
| Does it open, is anything cut, unreadable, out of line | `xnm-browser-check` |
| Is it good, is it ours | `xnm-visual-design-review` |
| What causes several faults, is the direction right | `xnm-review-orchestrator` |
| All of it in rounds | `xnm-design-workflows`, WF-11 |

## What a machine can say, and what not
| | Says | Does not say |
| --- | --- | --- |
| Measured in the browser | cut text, contrast, overlaps, missing pictures and fonts, edges two pixels apart, twelve sizes of letters | whether it is beautiful |
| Concept check | that three concepts are one in three colours | which one is good |
| Points | where one reviewer sees strength and weakness | the truth. Five points up or down mean nothing |
| Gates | that something must be put right, however nice it looks | that it is accessible as a whole |
| People | whether it is them | |

Points never make up for text nobody can read. Without a picture there are no points, and the answer says that nobody has seen it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
