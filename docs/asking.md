# Asking in plain words

Say what you need as you would say it to a colleague, and add your material. You do not need the name of a skill or a workflow, a flag, or English. Mixed languages, missing accents and typing mistakes are fine.

- [How to start](#how-to-start)
- [Examples](#examples)
- [What a request leads to](#what-a-request-leads-to)
- [Follow-ups](#follow-ups)
- [Limits you set](#limits-you-set)
- [How deep, and for whom](#how-deep-and-for-whom)
- [When a question comes back](#when-a-question-comes-back)
- [When a skill is missing](#when-a-skill-is-missing)
- [Why was this chosen?](#why-was-this-chosen)
- [How it is tested](#how-it-is-tested)
- [Known limits](#known-limits)

## How to start
| Where | How |
|---|---|
| Claude app, Claude Code | Type `/xnm-product-design:xnm` and your request. Alone it shows a menu of six lines |
| ChatGPT | Type `@`, choose the plugin `xnm-product-design` or the skill `xnm`, then write your request |
| Codex | Type `$`, choose `xnm`, then write your request |
| Assistants without plugins | Attach a file from [`bundles/`](../bundles), then write your request |

The sentence without any name can be enough. The assistant then decides by itself whether it uses the library. With `xnm` or the plugin you have decided it. What an app offers while you type is up to the app and was not tested.

Three things make a request clear. None of them is a duty.

1. **The result:** what you want to have at the end.
2. **The material:** a file, a link, a picture, or text you paste.
3. **What is settled:** limits, decisions, who will read it, by when.

## Examples
| You want to | Say |
|---|---|
| know whether a screen works | "Would a new customer understand this page? Two screenshots attached." |
| find gaps before others do | "Which situations did I forget in this sign-in flow?" |
| hear what people said | "Eleven support chats are in this file. Which three complaints come up most?" |
| check a conclusion | "Sales says everybody wants this. Is that shown anywhere in these notes?" |
| look at others | "Three shops, one step: choosing a delivery day. Put them next to ours." |
| see an idea | "Turn this one-page request into something the team can tap through." |
| get better words | "This message scares people. Say the same thing calmly, in one sentence." |
| understand a document | "The backend team sent this. What does it mean for the order page?" |
| get two things at once | "Look over the checkout, then write me the message to the developers about it." |
| ask, not order | "What is the difference between a persona and a job to be done?" |

The same in Vietnamese:

- **Vietnamese:** "Trang này khách mới vào có hiểu không? Mình gửi kèm hai ảnh chụp."
- **Vietnamese:** "Luồng đăng nhập này mình còn quên trường hợp nào?"
- **Vietnamese:** "Trong file là mười một đoạn chat hỗ trợ. Khách phàn nàn điều gì nhiều nhất?"
- **Vietnamese:** "Câu thông báo này nghe đáng sợ quá, viết lại nhẹ nhàng hơn, một câu thôi."

Without accents, or with both languages mixed:

- "Trang thanh toan nay roi qua, sua cho nao truoc?" (this payment page is too messy, what do I fix first?)
- "Bien ban hop day, tom tat thanh brief mot trang nhe." (here are the minutes, turn them into a one-page brief)
- **Vietnamese:** "Backend mới update docs, trang order của mình bị ảnh hưởng gì?" (the documentation changed, what does it do to our order page?)
- **Vietnamese:** "Empty state của list này viết sao cho friendly mà vẫn ngắn?" (words for an empty list, friendly and short)

The answer comes in the language you write in, unless you ask for another one.

## What a request leads to
The result you want decides, not a word in the sentence. "The prototype failed, why?" does not ask for a prototype.

```mermaid
flowchart TB
  request["Your request and your material"] --> kind{"What do you want to have?"}
  kind -->|"an explanation"| answer["An answer at once"]
  kind -->|"one result"| skill["One skill"]
  kind -->|"several results"| few["The fewest skills, in order"]
  kind -->|"finished work in several steps"| flow["A workflow"]
  kind -->|"a change to earlier work"| same["The earlier work goes on"]
  kind -->|"not clear"| question["One question"]
  question --> kind
  skill --> result["One result, the most important first"]
  few --> result
  flow --> result
  same --> result
```

In words: a question about a term or about an earlier result is answered at once. One result takes one skill. Several results take the fewest skills that are needed. A piece of work whose steps build on each other, such as a prototype from requirements, runs as a [workflow](workflows/README.md). A change to earlier work keeps everything you did not mention. If the wish is not clear, you get one question.

**The material decides too.** "Is this okay?" is a different job for a screen, a requirement list, a specification, an interface document or a finished build. If you name an aspect, such as the wording or the contrast, that aspect is looked at and nothing else.

## Follow-ups
You do not have to repeat yourself. A short sentence is read together with what came before.

```mermaid
flowchart TB
  follow["You add a short sentence"] --> points{"Does it point to earlier work?"}
  points -->|"no"| fresh["Read as a new request"]
  points -->|"yes"| found{"Is that work here?"}
  chat["This conversation"] -.-> found
  files["Files you attach"] -.-> found
  card["Session card"] -.-> found
  found -->|"no"| asks["Asks for that one thing"]
  found -->|"yes"| keep["Files, product, language<br/>and limits stay"]
  keep --> change["Only what you named changes"]
```

In words: if your sentence points to earlier work, the assistant looks for it in this conversation, in attached files or in a [session card](workflows/README.md#going-on-another-day). It keeps the material, the product, the language and your limits, and changes only what you named. If the work is not there, it asks for it. Dashed: any one of the three places is enough.

| Before | You add | What happens |
|---|---|---|
| A review of a page | "How did you arrive at the second point?" | The evidence for that finding. The page stays as it is |
| Three ideas for a start page | "The last one. Go further with it." | Work goes on from idea three |
| A prototype | "Now the version where the network is gone." | One state is added, the rest stays |
| A specification | "Half as long, please." | The same content, shorter |
| Findings for a booking page | "Read it again as somebody with poor eyesight." | The same page, looked at for that person |

- **Vietnamese:** "Ý thứ hai căn cứ vào đâu vậy?" (what is the second point based on?)
- **Vietnamese:** "Lấy ý cuối cùng, làm kỹ thêm giúp mình." (take the last idea and work it out)
- "Gon lai con mot nua thoi." (cut it to half)

## Limits you set
A limit holds until you take it back. The newest instruction wins over an older one.

| You say | What it does |
|---|---|
| "Tell me what is wrong, but leave the file alone." | Findings only. Nothing is redesigned |
| "Leave the texts out of it." | No remarks on the wording |
| "The layout is fixed." | Proposals work within the layout |
| "No document yet, I only want to see it." | A prototype, no specification |
| "Do not ask me, use what is there." | No question if the material allows a start. Guesses are marked as guesses |

- **Vietnamese:** "Góp ý thôi nhé, đừng động vào file." (comments only, do not touch the file)
- **Vietnamese:** "Bố cục chốt rồi, chỉ xem phần chữ." (the layout is settled, look at the texts only)
- "Dung viet tai lieu voi, cho xem thu da." (no document yet, let me see it first)

Three things are said even when you ask for less: a risk to safety, privacy or money, a contradiction in your material, and what could not be judged.

## How deep, and for whom
| Depth | Say, or type | You get |
|---|---|---|
| Quick | "only the big problems", "I need it in ten minutes", `--quick` | The three to five points that matter most, and what was not looked at |
| Standard | nothing | The normal extent |
| Deep | "leave nothing out", "this goes to sign-off", `--deep` | All states, edge cases, coverage and what is still to check |

Name the reader and the form if it matters: "for my manager, half a page", "as a list for the developers". The order, the length and the words change. The findings do not.

The field of the product (a bank, a shop, a clinic) is taken from your material. You can also say it, or add a flag such as `--fintech`. See [industry packs](industry-packs.md).

## When a question comes back
You get one question, with two or three choices, only in these cases:

- The readings lead to different work and the material does not settle it. "Improve this" with nothing attached is one.
- Several files are there and it is not clear which one you mean.
- Something needed is missing and no part can be done without it.
- Something would be written, sent or published outside the conversation, or the work would grow far beyond your request.

Answer with a word, a number or a file. The work then goes on; you do not start again. If the question misses the point, say what you wanted instead.

In all other cases the assistant takes the likeliest reading, says so in half a sentence and begins.

## When a skill is missing
With the plugin installed, all skills of this library are there. A skill can still be missing when it belongs to another library, or when you work with single files. Then the answer

1. says what kind of knowledge is missing and which plugin or library holds it,
2. does the part that an installed skill honestly covers,
3. says what stays undone.

It must not say that a missing skill was run.

## Why was this chosen?
Names of skills stay out of the answer. If you want to see them, add `--explain` or ask "How did you choose?" ("Sao lai lam theo cach nay?"). The answer then ends with a short part:

- the skills and packs that were used, why, and in which order
- what was missing or not installed
- the assumptions that were made

Use it when a result surprises you, or when you report a problem.

## How it is tested
Requests are written as people type them, together with the outcome that is right, before any run. An assistant then says for each request what it would do.

```mermaid
flowchart TB
  write["Requests with their right outcomes,<br/>written before the run"] --> dev["Development set"]
  write --> held["Held-out set"]
  dev --> decide["An assistant decides<br/>what it would do"]
  held -.->|"once, after the last change"| decide
  decide --> count["score.py counts"]
  decide --> mark["A marker judges limits,<br/>results, critical failures"]
  count --> report["Points for each measure<br/>and each language"]
  mark --> report
  report --> stored["Stored in evals/results/"]
  report -.->|"may lead to a change"| dev
```

In words: one half of the requests may be used to improve the text that chooses. The other half is held back and run once at the end. A script counts what can be counted, a marker judges the rest, and everything is stored. A person starts all of this; no push runs it. Dashed: a later or optional step.

Requests, rules, measures and all reports: [evals/ask](../evals/ask/README.md). A result belongs to the version it was made with, so this page repeats no score. The requests on this page are not taken from the test sets.

## Known limits
- The assistant chooses by reading, so it can choose wrongly, and the same request can lead to another skill on another day. Say what you wanted instead.
- A right choice is not a good result. Check the evidence in the answer.
- It knows only this conversation and the files it can open. It has no memory of another chat unless your assistant gives it one.
- A link may lead to a place that it cannot open. Then it should say so. A picture or an export helps.
- Abbreviations with two meanings are read by the material. If the answer took the wrong one, spell the word out once.
- Vietnamese examples here and in the tests were written by an AI model. No native speaker is recorded as having checked them.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
