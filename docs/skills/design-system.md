# Design systems: decide once, use everywhere

A short lecture on eight skills. You need none of this to use them: say what you want, and `xnm` chooses. What to say stands in [design systems](../design-system.md).

## The one idea

A design system is not a collection of buttons. It is a memory of decisions. Somebody once thought about how one deletes, and the next fifty people need not. That is its whole worth, and also its danger: a wrong decision is repeated fifty times as well. So each decision needs a name, a reason and an owner, and a way to change it. Nathan Curtis put it well: a system is not a project, it is a product that serves products.

![Four layers, tokens, components, patterns and products. A decision goes up once from below, needs come down from above.](figures/design-system/system-layers.svg)

## Begin

### The foundation · `xnm-design-system-foundations`
**Do we need a system, and how much of one?**

![Thirty seven buttons were counted in the products. Eight remain that differ in meaning.](figures/design-system/design-system-foundations.svg)

**The heart of it.** A system answers a pain. Without pain it is a hobby, and nobody uses it. So one begins with what is there: screens cut up and laid side by side, as Brad Frost does with his inventory.

**Foundation.** [Parnas 1972](sources.md#parnas72): parts are cut so that each hides one decision that may change. *Evidence: model.* **In the skill:** inventory first; and two layers only where the two sides change for different reasons.

**Why in this order.** Counting comes first. "37 buttons" convinces those who pay, "consistency" does not. Then the smallest scope that takes away the worst pain. Then principles over which one could disagree. The first parts are proved in a real product before the second ones are built. Arrows between layers point one way: a button knows the role of its colour, the role never knows a button.

- **Easy mistake:** two years of building before anybody uses it.
- **Not for:** running a system that exists.
- **Example:** Of 37 buttons eight remain. The other 29 did not differ in meaning, only in the day they were made.

### From a look to a system · `xnm-concept-to-system`
**Can others build with this look?**

![From one agreed screen come decisions, then parts. The proof is a screen nobody had planned.](figures/design-system/concept-to-system.svg)

**The heart of it.** A picture shows results, a system needs the reasons. The gap of 32 in the picture could be chance or law. Only when it is known why does a screen come out right that nobody had planned.

**Foundation.** From one example many rules can be drawn, and all fit. Only a second and third screen decides between them. *Evidence: craft.* **In the skill:** a rule counts when it also gives a screen nobody had drawn.

**Why in this order.** First it is looked whether a system already exists, because a second one beside it is worse than none. A sound one is left as it is, a gap gets an addition. Only if there is nothing is a new one made: decisions, then values, then parts. Then comes the test with a strange screen.

- **Easy mistake:** a beautiful page of samples. It shows what one thought of.
- **Not for:** finding the look.
- **Example:** From one screen of a music school comes a system. The test is the page with a cancelled lesson.

## The building blocks

### Names for decisions · `xnm-design-tokens`
**How does one change reach every place?**

![Without names a blue stands in forty places. With a name it stands in one, and forty places ask for the name.](figures/design-system/design-tokens.svg)

**The heart of it.** A name in between makes the change possible. Computer science knows it as a proverb: every problem can be solved by one more level of indirection. "Main action" points to blue today and to green tomorrow, and nobody has to search.

**Foundation.** [Parnas 1972](sources.md#parnas72) again: a name hides the value behind it, so that the value can change alone. *Evidence: model.* **In the skill:** names by purpose, in layers, and few of them.

**Why in this order.** Raw values below, roles above them, and a third layer only where a part has to differ. The name says what for, not what it looks like: "red" is a lie as soon as it turns orange. Two roles with the same grey stay two if one of them could ever change alone. How values get from design to code belongs to it, or the two drift apart.

- **Easy mistake:** three layers for one small product.
- **Not for:** which colours are good.
- **Example:** A blue stood in forty places, in three shades. Now it stands in one.

### The contract of a part · `xnm-component-spec`
**What does this part promise, in every situation?**

![A button taken apart: sign, label, area to touch. Beside it the questions of the contract: what if the label is long, if it loads, if nobody may press it?](figures/design-system/component-spec.svg)

**The heart of it.** A drawing shows a part on a good day. Whoever builds it meets the others: long text, no text, loading, no right to it, no mouse. Without an answer everyone finds one, and each another.

**Foundation.** [Meyer 1992](sources.md#meyer92): a part and its users have a contract, what goes in, what comes out, what always holds. *Evidence: model.* **In the skill:** all states and limits, not only the picture.

**Why in this order.** First the right to exist. Three places that need it are a sign and no law: a date field or a consent is worth sharing at the first use, since it is hard to get right. Before something new is made, one asks whether a part can be used, joined with others or extended. Then its limits, when to take another part. Then names that are the same in design and code. Then the states that can really occur, not all there are. The last question is how it is used without seeing it.

- **Easy mistake:** one more switch for each wish, until nobody knows which combinations make sense.
- **Not for:** solving a whole task: that is a pattern.
- **Example:** "Send" while it is sending: does it stay as wide as before, or does the page jump?

### Solutions · `xnm-pattern-library`
**How do we solve this problem, always?**

![Three screens ask before deleting in three ways. The pattern holds the problem, one solution with its reason, and when not to use it.](figures/design-system/pattern-library.svg)

**The heart of it.** The architect Christopher Alexander collected solutions that return and wrote down for each the problem and the reason. The reason is the point. With it one may depart when the case is another; without it one may only copy.

**Foundation.** [Alexander and others 1977](sources.md#alexander77): a solution is kept together with its problem and the place where it holds. *Evidence: model.* **In the skill:** no pattern without the case in which it is wrong.

**Why in this order.** What comes back is a candidate, not yet a standard; the most frequent solution may be the oldest mistake. The existing solutions are laid side by side, and often one of them is good. Then: problem, when, when not, solution, reason. "When not" is the line most often read. Each rule also says how firmly it binds: must, should or may.

- **Easy mistake:** a pattern nobody has used yet.
- **Not for:** a single part.
- **Example:** Deleting: what can be undone is not asked about. What cannot names what is lost.

### Order in the library · `xnm-design-library-structure`
**Does one find it, and does it hold?**

![A designer searches for a button. Found in ten seconds it stays connected. Not found, a copy is made, detached from the system.](figures/design-system/design-library-structure.svg)

**The heart of it.** People take the shortest way. If the part is found in ten seconds they use it. If not, they build one, and nobody will ever hear of it.

**Foundation.** [Pirolli and Card 1999](sources.md#pirolli99): people go on searching as long as it seems worth it, and leave when it does not. *Evidence: model.* **In the skill:** names as people search for them, tried with real searches.

**Why in this order.** Files are divided by what changes together. Names are the same as in code, since a second name is a second thing. What is not meant for use stays hidden. Then it is tried: longest text, narrow width, a stranger who searches.

- **Easy mistake:** ordering by who made it.
- **Not for:** what a part must be able to do.
- **Example:** "Dialog" in the design is called "Modal" in the code. Every hand-over costs one question.

## Let it live

### Several brands · `xnm-theming-multibrand`
**What may differ, and what never?**

![Two brands share the skeleton: structure, behaviour, meaning of red. They differ in colour, type and corners. A contract says what each must fill in.](figures/design-system/theming-multibrand.svg)

**The heart of it.** A brand is recognised by little: a colour, a type, a shape, a voice. Everything else can be shared, and people are glad when things work alike. Every freedom has a price that is paid with each change.

**Foundation.** [Parnas 1976](sources.md#parnas76): first what the whole family shares, then what differs. *Evidence: model.* **In the skill:** few places may differ, and each is there on purpose.

**Why in this order.** First the reasons for change are separated: brand, light and dark, density, platform. On another platform the meaning stays the same, and the handling is the platform's. Then a contract: a brand has to fill in these names, within these limits. Contrast and the meaning of red are not for sale. A new brand is tested on the hardest screens and not on the start page.

- **Easy mistake:** one exception for the largest client, then another.
- **Not for:** inventing a brand.
- **Example:** Brand B wants pale yellow buttons with white letters. The contract says no before anybody has to.

### Keeping it alive · `xnm-design-system-governance`
**Who decides, and how does something new get in?**

![A need comes in. Can a part do it? Use it. With a small addition others want too? Contribute. New, and shared or hard to get right? Propose. Otherwise build it locally and look again.](figures/design-system/design-system-governance.svg)

**The heart of it.** A system dies in two ways. It says no to everything, and the teams leave. Or yes to everything, and it is a heap. In between stands a way that is short and known.

**Foundation.** [Conway 1968](sources.md#conway68): what an organisation designs takes the shape of the ways in which its people talk. [Lehman 1980](sources.md#lehman80) watched large programs: what is used has to change, and grows harder to change unless somebody works against it. *Evidence: model.* **In the skill:** who decides is settled for each kind of change, and tidying up is work with an owner.

**Why in this order.** It is settled who decides, then what happens to a need, with a time for every answer. When two good aims collide, some things are not weighed at all: safety, law, access for everybody. Above these floors there is no fixed order, and one asks who pays and whether there is a way back. "Only here" is an honest answer too, if it is written down. What goes away is announced, with a replacement and a date. Improvements are looked for in the use, not in the parts: what is detached shows what is missing.

- **Easy mistake:** counting use as success. The wrong part used a hundred times counts as well.
- **Not for:** checking one file.
- **Example:** Four teams detached the same table. It had no place for a sum. That was the most useful message of the year.

## What to take home

- Write down the reason. The value alone is dead in two years.
- What is used in one place is no system yet.
- Whoever departs is no enemy but a message.

All examples are invented. Each skill names its sources at its end: [all skills](../../SKILLS.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
