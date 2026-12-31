# Specification: saying it so that others can build it

A short lecture on eight skills. You need none of this to use them: say what you want, and `xnm` chooses.

## The one idea

A picture shows one moment, a product lives in all of them. Between the two lies what the designer knew and did not say. Developers fill it, for they have to, and they fill it with what is easiest to build. A specification is not bureaucracy; it is the talk you will not be there for. Its quality is not its length but whether a stranger can decide with it: is this right, yes or no?

## Tell it completely

### Use cases · `xnm-use-case-writer`
**What happens, step by step, and how can it end?**

![A straight line of steps with two branches: another way that comes back, and a failure that ends well or badly but with a stated end.](figures/spec/use-case-writer.svg)

**The heart of it.** Alistair Cockburn taught to write a use case as a contract over behaviour: a goal, a way there, and every end. The good end takes ten minutes to write. The others are the work.

**Foundation.** [Cockburn 2000](sources.md#cockburn00): a use case is an agreement about behaviour, with every way it can end. [Wake 2003](sources.md#wake03) gave six marks of a good story, among them small and testable. *Evidence: model.* **In the skill:** good way first, then each step is asked what can go wrong.

**Why in this order.** First who wants what and in which state the thing is, since a locked account has another story. Then steps, one person or the system, one act. At each step: what else could happen here? Each branch comes back or has an end that says what is true now. If the team works with stories, the use case is cut along its ways, and afterwards one counts back whether each way has a story. Money taken or not?

- **Easy mistake:** colours and buttons in the steps. They change every month, the goal does not.
- **Not for:** the map of all goals.
- **Example:** Lending a bicycle: the lock does not open, the money is gone. What is true, and who tells whom?

### The forgotten cases · `xnm-abnormal-case-finder`
**What did we not think of?**

![Paying is held against five sides: person, device, network, data, time. Each gives a case. Three of thirty matter.](figures/spec/abnormal-case-finder.svg)

**The heart of it.** Whoever thinks freely finds what they have already seen. One finds the rest by turning one side at a time: person, device, network, data, time. That is how testers work, and how Charles Perrow explained accidents: harmless things that meet.

**Foundation.** [Kuhn and others 2004](sources.md#kuhn04): in the systems examined, most faults came from one condition or from two together, hardly any from more than six. [Perrow 1984](sources.md#perrow84) describes accidents from harmless things that meet. *Evidence: strong.* **In the skill:** one side at a time, then in pairs.

**Why in this order.** First sides, then cases, never the other way round. Then two questions strike out most: can it happen here, and does anybody notice? In ordinary software the forgotten thing is seldom an error. It is the daily work: the new entry that the filter hides. If the design is complete, it says so.

- **Easy mistake:** thirty cases. Nobody reads thirty, and the three that matter lie in the middle.
- **Not for:** how such a state looks.
- **Example:** Two members of a family order the same thing at the same time, on two telephones.

### The specification · `xnm-spec-writer`
**Can one build and test from this?**

![A designer's picture becomes sentences with one behaviour each, a number and a test. What the picture does not show becomes a question with a name.](figures/spec/spec-writer.svg)

**The heart of it.** A sentence is a requirement when somebody can fail it. "Quickly locked" cannot be failed. "Locked for 15 minutes after 3 wrong codes" can.

**Foundation.** [Naur 1985](sources.md#naur85): a program lives in the understanding of those who built it, and papers pass on only part of it. *Evidence: model.* **In the skill:** sentences one could fail, and the reasons beside them.

**Why in this order.** Screen by screen, one behaviour for each sentence and each with a number that stays. What the picture does not show becomes a question with a name beside it. An invented value looks like a decision afterwards, and nobody asks again. How it is used without sight and without a mouse belongs in it too and not in a later repair.

- **Easy mistake:** describing what one sees. Everyone sees it.
- **Not for:** whether the design is good.
- **Example:** "To confirm: who unlocks it?" is the most valuable line of the page.

### Nothing dropped · `xnm-spec-traceability`
**Is everything that was asked for there, and why is the rest there?**

![Requirements on the left, screens on the right, joined by lines. One requirement has no screen, one screen has no requirement.](figures/spec/spec-traceability.svg)

**The heart of it.** Things get lost silently. A requirement without a screen does not complain. Draw a line from each to each, and both holes show at once: asked and not drawn, drawn and never asked.

**Foundation.** [Gotel and Finkelstein 1994](sources.md#gotel94) found that the trouble lies mostly before the document: nobody knows any more who wanted it and why. *Evidence: mixed.* **In the skill:** the thread goes back to the person, not only to the page.

**Why in this order.** All get a number, then lines are drawn, then a script counts, since people overlook the ninth. A mail or a sound can fulfil a requirement as well. After that somebody has to read: the line says that two things belong together, not that one does what the other wants.

- **Easy mistake:** "98% covered" as proof of quality.
- **Not for:** writing requirements.
- **Example:** The coupon field stands on the screen. Nobody asked for it. It was in the template.

## Remember it

### A fixed point · `xnm-design-baseline`
**Which version are we talking about?**

![A design keeps moving along a line. At one point it is frozen with a name and a list of its contents. The line goes on.](figures/spec/design-baseline.svg)

**The heart of it.** A design file is a river. "The current version" is another one tomorrow. Whoever wants to build, test or sign needs a point that no longer moves.

**Foundation.** From the management of versions: what one checks must not move meanwhile. *Evidence: craft.* **In the skill:** a name, a saved state, and what was checked in it.

**Why in this order.** First what belongs to it, then a name by a fixed rule, then a look whether it is fit for it. Then every frame is written into a list, read from the file and not from memory. The next version will be compared with this list, so what is missing here will never be noticed.

- **Easy mistake:** "final_final2".
- **Not for:** what has changed since.
- **Example:** "Checkout 2.1, 14 March, 38 frames". In June one can still say exactly what was agreed.

### What changed · `xnm-design-change-log`
**What is different, and do I have to do something?**

![Seven differences in the file are one change for people: a card can now be stored. The machine finds the differences, a person gives the reason.](figures/spec/design-change-log.svg)

**The heart of it.** Machine and person each know half. A script finds every difference and never the reason. People know the reason and forget half of the differences.

**Foundation.** A comparison shows what, never why. That is a border of the method itself. *Evidence: craft.* **In the skill:** the machine lists, people give the reason.

**Why in this order.** The script compares, then somebody looks at each picture, then seven differences become one change: "a card can be stored". Only then why, who, and what it touches. A reason nobody knows is entered as not known. An invented one would be believed.

- **Easy mistake:** "Various improvements."
- **Not for:** the document for the readers.
- **Example:** A colour had changed with no word altered. Only the look at the picture found it.

### Why it is so · `xnm-design-decision-record`
**Why did we do it like this, and may we change it?**

![Two options on a scale with their reasons. One was chosen. Beside it stands what would open the question again.](figures/spec/design-decision-record.svg)

**The heart of it.** What was decided one can see in the product. What was turned down one cannot. Without it every new colleague asks the same question, and the talk begins again. G. K. Chesterton's rule was not to pull down a fence before one knows why it was put up.

**Foundation.** [Conklin and Begeman 1988](sources.md#conklin88) kept questions, positions and arguments of a discussion together. The cost of keeping it up is known to be the weak point. *Evidence: model.* **In the skill:** short, on the same day, with what was turned down.

**Why in this order.** First whether it is worth it, for ten minutes on a matter of taste are too many. Then the question, so that it could have been answered otherwise. The options with what speaks for them and how strong that is: measured, seen elsewhere, a must, an opinion. At last the sentence that helps most: when do we open it again?

- **Easy mistake:** a justification afterwards in which the loser never had a chance.
- **Not for:** routine.
- **Example:** Price before account. Open again as soon as guests can pay without one.

### For the readers · `xnm-design-release-notes`
**What do I have to know, in one minute?**

![A page for people in a hurry: what is new, what you must do, and what is open come first, the pictures before and after later.](figures/spec/design-release-notes.svg)

**The heart of it.** Everyone who reads it asks one thing: does it concern me? Whoever hides the answer on page seven has written for the archive.

**Foundation.** [Grice 1975](sources.md#grice75) read practically: say what concerns the reader and no more. *Evidence: craft.* **In the skill:** sorted by who has to do something.

**Why in this order.** The first page is complete in itself: what is new, who has to do something, what is open. Then every change with before and after side by side, marked where it happened. What went away has a place as well, since people look for it longest. Marks in the file can be taken off again.

- **Easy mistake:** the list of changes with a cover.
- **Not for:** notes about an app for its customers.
- **Example:** Page one: "Testers: three cases are new. Developers: nothing before Thursday."

## What to take home

- Write what a stranger could fail.
- Mark what you do not know. That is not weakness but the best part.
- Keep the reason. The result keeps itself.

All examples are invented. Each skill names its sources at its end: [all skills](../../SKILLS.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
