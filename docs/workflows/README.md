# Workflows

A workflow takes a design job from what you have to a result others can review: a prototype from requirements, a package for developers, the effect of a change. It says which skill comes when, what is handed on, where a person decides and when the work is done.

You do not have to choose one. Say what you need, as in [asking in plain words](../asking.md). This page shows what is there.

- [Quick start in five minutes](#quick-start-in-five-minutes)
- [All the way, step by step](#all-the-way-step-by-step)
- [What you have, what you get, what to say](#what-you-have-what-you-get-what-to-say)
- [From idea to release and back](#from-idea-to-release-and-back)
- [One skill or a workflow](#one-skill-or-a-workflow)
- [How a workflow runs](#how-a-workflow-runs)
- [Going on another day](#going-on-another-day)
- [Handing over to another person](#handing-over-to-another-person)
- [With another library](#with-another-library)
- [Examples to read](#examples-to-read)

More: [guide for designers](designer-guide.md) with three tasks for the first week, and [guide for design leads](lead-guide.md).

## Quick start in five minutes
1. Install the plugin `xnm-product-design`: [getting started](../../README.md#getting-started).
2. Open a new chat and attach something real and small: one page of requirements, or three screens.
3. Say what you want to have. Add `/xnm-product-design:xnm` in front if your assistant has commands.

   "Here is a one-page request from sales. Give me a rough version I can show at two o'clock."
4. Read the first lines: the result, and what to do first. Then read what is assumed and what is open.
5. Correct it in your own words: "The second screen is wrong, customers are already signed in there."

Want to go on tomorrow? Say "Give me the session card" and keep it with your files.

## All the way, step by step
You have only the name of a feature? Say "I want to design a feature that lets neighbours lend each other tools. Take me through it", or type `/xnm-product-design:xnm` in front.

After the prototype it goes on, when you want: aligning with others, the next versions from their feedback, the official UX and UI documents, translation, and corrections after the release. Later, in a new chat, `/xnm-product-design:xnm-continue-topic` with the topic card picks it up. You have a concept already? `/xnm-product-design:xnm-build-from-concept` makes the design system and the screens from it.

| Stage | You get | You decide |
| --- | --- | --- |
| 1 Direction | a benchmark with real screens, a direction, slides to present | which way to go |
| 2 Requirements | a brief and requirements | what is in and what is out |
| 3 Flow and technology | two or three ways to solve it, all states, questions for developers | which flow |
| 4 First prototype | a plain version you can click | whether the idea holds |
| 5 Look and final screens | screens with all states and texts | which look |
| 6 In the hand | a link, an installed web app, or Android or iPhone code | how close to the real app |
| 7 Try and learn | a test plan, then the next version | what to change |

- Each stage ends with one question, a few options and a recommendation. "You decide" is an answer.
- Each stage says what the design asks of the technology and what nobody has confirmed yet.
- What you have already is taken over. Skip a stage, stop, and go on another day with the session card.
- All data is invented and all answers are simulated.
- An iPhone app needs a Mac with Xcode and your own Apple account. Without paid membership it runs for 7 days. For Android a computer with Android Studio is enough. You press Install yourself.

**Vietnamese:** "Mình muốn thiết kế tính năng cho hàng xóm mượn đồ của nhau. Dẫn mình đi từng bước tới bản chạy được trên điện thoại nhé."

## What you have, what you get, what to say
The last column is for people who want to look inside. Nobody has to type it.

| You have | You get | You could say | File |
| --- | --- | --- | --- |
| a request, notes, wishes | a brief: problem, scope, open questions, next step | "Five people want five things for the account page. Sort this out before I draw." | [WF-01](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-01-intake-and-brief.md) |
| interviews, feedback, findings | insights with evidence, chances, a direction | "We have all these conversations. What should we build out of them?" | [WF-02](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-02-research-to-direction.md) |
| a PRD or a feature request | something to try, its states, what is open | "Make these two pages of requirements clickable." | [WF-03](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-03-requirement-to-prototype.md) |
| an API, state logic, limits | a flow, all states, questions to engineering | "This is all the backend can do. Which screens follow from it?" | [WF-04](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-04-technical-input-to-design.md) |
| screens or a prototype | findings with evidence, what to fix first | "I present these screens on Monday. Find the weak points and put them in order." | [WF-05](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-05-design-review.md) |
| a prototype, perhaps notes from sessions | a test plan, or changes with reasons | "Four customers tried it, two gave up. Work that into the next version." | [WF-06](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-06-prototype-validation.md) |
| a finished design | requirements, states, acceptance criteria | "The screens are settled. Write down how they behave, so that testers can use it." | [WF-07](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-07-design-to-specification.md) |
| an approved design | one package to build from, with its gaps | "Put together everything the app team needs to start on Tuesday." | [WF-08](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-08-developer-handoff.md) |
| a build and its design | differences, fixes, what to test again | "Here is the test version and here are my frames. What did they build differently?" | [WF-09](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-09-build-qa.md) |
| a change, and work that rests on it | what is touched, updates in order, what to test again | "Legal wants a second consent. What does that break in our sign-up?" | [WF-10](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-10-change-and-impact.md) |
| a brief, or a screen like any other | an interface with a look of its own, before and after | "This could be anybody's booking page. Make it ours, and let someone else criticise it before I see it." | [WF-11](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-11-visual-quality.md) |
| findings, perhaps a requirement list | proposed requirements with evidence, conflicts with those that exist | "Our study on returns is done. What does it change in what we planned to build?" | [WF-12](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-12-research-to-requirements.md) |
| an agreed flow or prototype | finished screens: states, texts, windows, notes for developers | "We settled how booking a room works. Draw the real screens now, the awkward cases too." | [WF-13](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-13-final-screens.md) |
| a release that is near, or live | what to measure, what came of it, what to do next | "We go live on Monday. How will we know in six weeks whether it was worth it?" | [WF-14](../../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/wf-14-release-and-learn.md) |

In the same order, in Vietnamese:

- **Vietnamese:** "Năm người muốn năm kiểu cho trang tài khoản, gỡ rối giúp mình trước khi vẽ."
- **Vietnamese:** "Có cả đống trao đổi với khách rồi, giờ nên làm gì từ đó?"
- **Vietnamese:** "Hai trang yêu cầu này, dựng thành bản bấm được giúp mình."
- **Vietnamese:** "Backend chỉ làm được chừng này, vậy cần những màn hình nào?"
- "Thu Hai minh trinh bay may man nay, tim diem yeu roi xep thu tu giup."
- **Vietnamese:** "Bốn khách đã thử, hai người bỏ giữa chừng. Đưa vào bản tiếp theo nhé."
- **Vietnamese:** "Màn hình chốt rồi, viết rõ cách hoạt động để tester dùng được."
- "Gom het nhung gi team app can de thu Ba bat dau lam."
- **Vietnamese:** "Đây là bản test, còn đây là frame của mình. Họ làm khác ở đâu?"
- **Vietnamese:** "Pháp chế muốn thêm một bước đồng ý, luồng đăng ký của mình hỏng chỗ nào?"
- **Vietnamese:** "Trang đặt lịch này ai dùng cũng được, làm cho ra chất riêng, có người soát rồi hãy đưa mình."
- **Vietnamese:** "Nghiên cứu về trả hàng xong rồi, những gì mình định làm phải đổi chỗ nào?"
- **Vietnamese:** "Cách đặt phòng chốt rồi, vẽ màn hình thật đi, cả mấy trường hợp khó chịu nữa."
- **Vietnamese:** "Thứ Hai lên sóng, sáu tuần nữa làm sao biết có đáng không?"

A skill that is missing does not stop the work. Its step is done only as far as an installed skill covers it, and is marked as partial.

## From idea to release and back
Each workflow stands alone. Together they make the usual way of a feature; the finished results of one are the input of the next, and nobody types them again.

```mermaid
flowchart TB
  brief["Brief<br/>WF-01"] --> learn["Direction or requirements<br/>WF-02, WF-12"]
  learn --> try["Prototype<br/>WF-03, WF-04"]
  try --> test["Tried with people<br/>WF-06"]
  test --> screens["Final screens<br/>WF-13, WF-11 for the look"]
  screens --> review["Review<br/>WF-05"]
  review --> spec["Specification<br/>WF-07"]
  spec --> handoff["Handoff<br/>WF-08"]
  handoff --> qa["Check of the build<br/>WF-09"]
  qa --> release["Release and learn<br/>WF-14"]
  release -.->|"next round"| brief
  release -.->|"change what is live<br/>WF-10"| screens
```

In words: a brief leads to a direction or to requirements, these to a prototype, which people try. Then the final screens are made, reviewed, specified, handed over and compared with the build. Around the release you say what should change and look whether it did. Dashed: from there the next round begins, or a change goes back to the screens. Begin where your material stands; a small change needs two or three of these.

Texts, translations and accessibility have no workflow of their own. They are steps on the way: written and checked with the final screens, written down in the specification, looked at again in the handoff and in the build.

## One skill or a workflow
| Your case | What runs |
|---|---|
| You want one thing: a list of requirements, a contrast check, a better text | One skill. A workflow would only be slower |
| You want two or three things that do not need each other | The skills for them, and one answer |
| You want something whose parts build on each other | A workflow |
| You have a session card or finished parts | The workflow, from the first step that is missing |
| You are planning a whole project over weeks | A project plan, with the skill `xnm-design-thinking-plan` |

If more comes out than you wanted, say "only the …". The picture of this choice is in [asking in plain words](../asking.md#what-a-request-leads-to).

**How deep.** "A rough first go" runs only the steps marked for it. "The normal extent" runs all steps that apply. "Everything, for sign-off" adds every relevant state, coverage and a formal checklist. Nothing said: the assistant chooses by size and risk, and takes the full one for a handover, a specification, a release, and where health, money, rights or personal data are at stake. A risk, a contradiction or a missing proof is named in every depth.

## How a workflow runs

```mermaid
flowchart TB
  request["Request and material"] --> entry["xnm"]
  entry -->|"one result"| single["One skill"]
  entry -->|"results that build on each other"| workflows["xnm-design-workflows"]
  workflows --> file["One workflow file<br/>steps, hand-over, gates"]
  file --> step["A step loads its skill"]
  step --> gate{"Gate passed?"}
  gate -->|"no: one repair"| step
  gate -->|"yes: next step"| step
  gate -->|"no again"| blocked["Blocked, with the reason"]
  gate -->|"yes: last step"| results["Results and next action"]
  results --> card["Session card"]
  card -.->|"another day or person"| workflows
```

In words: `xnm` sends a job of several steps to `xnm-design-workflows`, which reads one workflow file. Each step loads the skill that does it. A gate, one sentence that has to be true, is checked before the next step may use the result. A gate that fails gets one repair; after that the step is blocked with its reason, and parts that do not need it go on. At the end stand the results, the next action and the card. Dashed: the card leads back in, whenever the work goes on.

The method is in the skills. A workflow adds the order, the hand-over and the gates, nothing else. It stops where people have to act: test sessions, answers from engineering, an approval.

## Going on another day
Assume that the assistant remembers nothing from another chat. The session card replaces the memory: inputs with their versions, steps, results, decisions, open questions, next action.

1. At the end of the day, copy the card into a file beside your results. If you did not get one: "Give me the session card."
2. Next time, attach the card and the results it names.
3. Say "Here is the card from Friday, take it from there." or:
   - "Day la the lam viec hom thu Sau, lam tiep giup minh."
4. Say what changed since: a new version of the requirements, an answer from engineering. Only what rests on it is done again.

No card, only a prototype or a document? Hand it over and say what it is. It counts as a finished step if it passes the gate of that step.

What a card looks like: [guide for designers](designer-guide.md#the-session-card).

## Handing over to another person
Give the card, the files it names, and three sentences: what is decided, what is open, what to do first. The other person needs nothing from your chat. What a lead looks at, and what counts as an approval: [guide for design leads](lead-guide.md).

## With another library
Some jobs need knowledge that the general skills do not have. It can come as a pack, or from another library that you have installed, such as the one for [texts in several languages](../localization.md).

```mermaid
flowchart TB
  request["Your request"] --> see{"Does something installed<br/>cover a part of it?"}
  see -->|"no"| general["General workflow"]
  see -->|"a pack"| pack["General workflow,<br/>pack applied in each step"]
  see -->|"another entry skill"| own["It makes its part<br/>and gives it back"]
  own --> result["One result,<br/>each problem once"]
  general --> result
  pack --> result
  general -.-> gaps["What a specialist<br/>should still check"]
```

In words: what you want and the material decide, not a word in your request. A pack such as `xnm-fintech-pack` adds rules to every step. Another library makes the part that its own description covers. One of them leads and gives you one answer. Dashed: when nothing covers a part, the answer lists what a specialist should check.

You name no library and no skill for this. The rules for dividing, handing over and joining: [working with other installed libraries](../../plugins/process/xnm-product-design/skills/xnm/references/together.md). How the packs work: [industry packs](../industry-packs.md).

## Examples to read
[Three worked examples](../examples/workflows/README.md) show whole jobs with input, results and session cards: a requirement that becomes a prototype, a design that goes to developers, an API that changes. All material in them is invented.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
