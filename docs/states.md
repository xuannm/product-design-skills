# When things do not go as drawn

Most designs show the good day. People also meet the empty list, the lost connection, the row that somebody else has just deleted. You need not ask for these: when you have something designed here, the few that matter for it come along. This page is for the times you want more.

## What to say
| You want | Say |
| --- | --- |
| what is missing | "Which screens am I still missing?" |
| a file checked | "Look through this Figma file for states nobody drew." |
| one moment | "What do people see when the server does not answer after they pressed Pay?" |
| codes sorted out | "Here is the error list from the developers. What does each one mean for the page?" |
| a list decided | "Two hundred orders a day, people look for one of them. Pages, or scroll on?" |
| a working table | "Design the table our support team works in all day." |
| to keep track | "Make an Excel file that shows how complete the states are." |

**Vietnamese:** "Thiết kế này còn thiếu màn hình nào?"

**Vietnamese:** "Danh sách đơn này nên phân trang hay kéo xuống tải tiếp?"

**Vietnamese:** "Dev gửi mình bảng mã lỗi, mỗi mã thì người dùng nên thấy gì?"

## Where it comes from
```mermaid
flowchart TB
  need["Brief, flow, screens,<br/>Figma file, API"] --> find["What can happen?<br/>xnm-abnormal-case-finder"]
  api["Codes and errors"] --> mean["What does it mean<br/>for the person?<br/>xnm-technical-input-to-design"]
  mean --> find
  find --> show["How is it shown, what is the way on?<br/>xnm-states-and-feedback-design"]
  show --> table["Tables and lists<br/>xnm-data-visualization-design"]
  show --> form["Forms<br/>xnm-form-design"]
  show --> part["Parts of a system<br/>xnm-component-spec"]
  find -.-> book["Workbook"]
```

In words: from whatever you have, the cases that can happen are found. Codes of a service are first translated into what they mean for the person. Then it is decided how each case looks and how one gets on, in tables, forms and parts of a design system by their own rules. Dashed: a workbook, if the cases are to be followed over time.

## Things that are easily mixed up
| Not the same | |
| --- | --- |
| nothing found | could not be loaded |
| zero | not known |
| received | done |
| no answer | failed |
| loading a part at a time | drawing only what is seen |
| not in the pictures I have | not in the file |

After a payment or an order without an answer nobody is told "try again" before it was looked up whether it went through.

## The workbook
[Empty workbook](../templates/design-qa/Design-State-Coverage.xlsx) · [example with an invented project](../templates/design-qa/Design-State-Coverage.example.xlsx) · [how it counts](../templates/design-qa/README.md)

## Limits of this
- From pictures one sees states, not behaviour. What could not be opened is "not checked", never "missing".
- What a service can do comes from your documents. What they do not say is a question.
- How often something happens is known only if somebody has counted it.
- No list of cases is complete. It is ordered by harm, so that the first ones are worth your time.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
