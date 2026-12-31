# The method in pictures

How the library works and why it was built like this. For everyday use you need none of it: `xnm` and a sentence are enough.

## It reads the result you want
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="pictures/how-it-works-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="pictures/how-it-works-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="pictures/how-it-works-dark.svg">
  <img src="pictures/how-it-works.svg" alt="The sentence “Guests give up when they pay for a room. What do we repair first?” is read in four parts: the question, the field, the result and the material. xnm chooses xnm-conversion-review and xnm-travel-pack, leaves two other skills for later or out, and gives one list, the worst first. You decide.">
</picture>

**Why:** a word misleads. "The prototype failed, why?" asks for no prototype. So the result, the material and the field decide, and the fewest skills are taken that give it. Ask "How did you choose?" to see the reasons. More: [asking in plain words](asking.md).

## It looks first, then asks
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="pictures/research-first-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="pictures/research-first-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="pictures/research-first-dark.svg">
  <img src="pictures/research-first.svg" alt="You say one sentence. xnm looks how others solve it, proposes a brief with reasons and asks one to four questions. After a few clicks from you it goes on step by step.">
</picture>

**Why:** a feature name is no brief, and twenty questions are no help. What others do and what is known can be looked up. Left are the few things only you know. A small or clear job starts at once.

## Skills hand on their results
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="pictures/together-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="pictures/together-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="pictures/together-dark.svg">
  <img src="pictures/together.svg" alt="Five skills in a row, from requirements to flow, prototype, forgotten cases and review. Each takes what the last one made; what does not hold in the review goes back to the prototype.">
</picture>

**Why:** one skill does one thing well and says what it is not for. A job of several steps goes along a [workflow](workflows/README.md), where each step names what it takes, what it makes and when the next may begin. A fault is repaired where it began, not at the end.

## Every finding can be checked
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="pictures/evidence-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="pictures/evidence-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="pictures/evidence-dark.svg">
  <img src="pictures/evidence.svg" alt="One finding in five parts: seen, measured, compared, repair, and what is still open.">
</picture>

**Why:** taste cannot be discussed, a measured value can. Facts, conclusions and open points stay apart, so that you can disagree with one of them and keep the rest. What nobody has measured is said to be open.

## Who made it does not judge it
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="pictures/critic-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="pictures/critic-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="pictures/critic-dark.svg">
  <img src="pictures/critic.svg" alt="One session builds. Another one criticises from the pictures and the goal alone. What does not hold goes back, and after three rounds at most the best version stays.">
</picture>

**Why:** whoever built a screen sees what they meant. A session that gets only the pictures and the goal sees what is there. It is still an AI and no user: a test with people stays necessary. This way is used when the look itself is the job; a small change gets one look. More: [a look of its own](visual-quality.md).

## What it does not do
- It does not replace a test with users, a lawyer or a specialist of the field. It names the question for them.
- It writes nothing into your files before your yes.
- Results vary between runs and models.

**Go deeper:** [the lectures](skills/README.md) take every skill by itself, with the theory it stands on.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
