# Benchmark: see what others do, find what you can do better

The result shows real screens side by side, with notes on them, and ends with chances for your own product.

## What to say
| You want | Say |
| --- | --- |
| to see how others do it | "How do other library apps let people renew a book? Show me the screens." |
| notes on pictures you have | "Here are five screenshots. Write on them what works and what does not." |
| to know where you stand | "This is our page, these are three others. Where are we behind, and where are we ahead?" |
| a way to be different | "Everybody does it the same way. What has nobody solved?" |
| directions of your own | "Take what we saw and show me three ways that are really ours." |

**Vietnamese:** "Các app thư viện khác cho gia hạn sách thế nào, cho mình xem màn hình."

**Vietnamese:** "Trang của mình kém họ chỗ nào, hơn họ chỗ nào?"

## From a picture to a chance
```mermaid
flowchart TB
  aim["What it is for"] --> who["Whom to compare with"]
  who --> pics["Pictures of the same step<br/>with their source"]
  yours["Your own screens"] -.-> pics
  pics --> notes["Notes on the pictures<br/>seen, inferred or guessed"]
  notes --> trade["What each way gives and costs"]
  trade --> gap["Behind, ahead,<br/>or weak everywhere"]
  gap --> chance["Chances, in order"]
  chance -.-> own["Concepts of our own"]
  chance --> test["How to find out"]
```

In words: the aim decides whom to compare with. Pictures of the same step are collected with their source, and notes say what is seen and what is only guessed. Each way gives something and costs something; from that follow the places where you are behind, ahead, or where nobody does well. Dashed: without your own screens, chances are chances in the market only, and concepts are made only when you ask for them.

## An example
[An invented board](examples/benchmark/board.html) with [its data](examples/benchmark/board.json). The products do not exist and the screens were drawn for it. Download the page and open it: notes on and off, products on and off, a click for full size.

## Where the result can go
| Place | What is needed | State |
| --- | --- | --- |
| One HTML page that works without a network | Python in the session, pictures | made and opened in a browser on every push |
| Figma, with notes that can be edited | a Figma connection that writes | a plan in pixels is made by a script; building it was not run in a real file |
| Slides in Figma | the same | as before this version |
| FigJam, PowerPoint, a design canvas | the tool in the session | described, not run |
| Table with links | nothing | |

If the place you name cannot be reached, you are told so and get what is ready for it.

## Limits
- Screens behind a sign-in, a payment or a refusal are not reached, and are named as missing. "Not found" does not mean "they do not have it".
- Nobody outside knows why a competitor did something. Reasons are possible reasons.
- What others lack is not yet a need of your users.
- Pictures of others belong into your project and your report, with their source. Check the rights before you publish them.

Tests: [benchmark evals](../evals/benchmark-visual/README.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
