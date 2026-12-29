# The voice of your brand, in your own file

How your product speaks belongs to your project. Keep it in an Excel file with the headings you like; the writing skills read it before they write or review. Without a file they write calm and clear texts and say that no voice was given.

## What to say
- "Read our voice file and rewrite the onboarding."
- "Make me an Excel file where we can keep our voice and the words we never use."
- "Do these texts sound like us?"

**Vietnamese:** "Đọc file giọng văn của bên mình rồi viết lại phần chào mừng."

**Vietnamese:** "Tạo giúp file Excel để team giữ giọng văn và danh sách từ cấm."

**Vietnamese:** "Viết thông báo này bằng tiếng Việt và tiếng Anh, hai bản đều phải tự nhiên."

## How the voice is used
```mermaid
flowchart TD
  F["Your file: voice, tone, words"] --> V["What it means for this text"]
  A["No file, but approved texts"] --> V
  N["Neither: calm and clear"] --> V
  S["Situation: error, payment, success"] --> V
  V --> W["Text, in the language of the product"]
  W --> C{"True, safe, understandable"}
  C -- "no" --> W
  C -- "yes" --> D["Draft, with what the voice rests on"]
  D -- "a wording that comes back" --> P["Proposal for your file, after your yes"]
```

The situation goes before the voice: a playful brand is not playful about money that was lost. Truth goes before both.

## A file to start with
| Sheet | Columns | For example |
| --- | --- | --- |
| Voice | Attribute, Value | Formality: friendly and direct, never chummy |
| Tone | Situation, Value, Do, Dont | error: calm, says what to do next |
| Restricted | Forbidden, Note | "please note that": says nothing |
| Terms | Source, Definition | Loan: a tool somebody has borrowed |

One sheet and three rows are enough. Your file is changed only after you have seen the change; approved rows only with your yes to these rows. A copy of the old file is kept. Two projects have two files, and nothing is carried over.

## In other languages
Texts are written directly in the language of the product, not turned from English. Turning a finished text into another language, with checks, is [translation](localization.md), done by a library of its own that can read the same file.

## How it was tested
70 invented jobs: [writing evals](../evals/writing/README.md). Texts came out as good as with the library before, not better; new is that the file is read, checked and kept: [results](../evals/results/2026-12-28-writing/README.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
