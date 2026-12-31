# Interface design: how the eye understands

A short lecture on eight skills. You need none of this to use them: say what you want, and `xnm` chooses. What to say stands in [visual quality](../visual-quality.md).

## The one idea

The eye decides before the mind reads. In a fraction of a second it has divided a screen: what belongs together, what is important, where to begin. The Gestalt psychologists, Wertheimer, Koffka and Köhler, described this a hundred years ago. It happens whether you design it or not. So beauty is not a layer on top. Order that the eye can see is most of what we call beautiful, and the rest is character: why it looks like this product and no other.

A number brings a design close. The eye, on the real words, finishes it. That is why these skills draw, look and correct, and do not only calculate.

## Decide what it is

### Direction · `xnm-art-direction`
**Which way does this product go, and why does it look like itself?**

![A word, calm, leads to three questions and three decisions with values: one thing on a screen, much air, slow movement. What it is not stands beside it.](figures/ui/art-direction.svg)

**The heart of it.** "Modern and clean" is what remains when nobody decides. A character comes from the thing: who uses it, where, how often, and what only this product has to show. The best form is often the content itself.

**Foundation.** [Hekkert and others 2003](sources.md#hekkert03): people like what is as new as possible and still recognisable as its kind. *Evidence: mixed.* **In the skill:** three directions that differ in idea, and one thing kept familiar.

**Why in this order.** First the facts, since a tool for a whole working day and a page for one visit pull in opposite directions. Then a form that says the content, not a style from a collection. A feeling is turned into two or three decisions that can be measured. All is tried on the hardest real screen, because an empty one flatters every direction.

- **Easy mistake:** looking at five beautiful products and becoming the sixth.
- **Not for:** a small wish on a look that is agreed.
- **Example:** "Calm" becomes one thing at a time, 32 between groups, nothing blinks. Pale grey is not calm, only hard to read.

### What comes first · `xnm-visual-hierarchy-design`
**Where should the eye go?**

![Two screens with the same six parts. On the left all are equally loud and the eye finds no beginning. On the right one is large, two support it, three are quiet.](figures/ui/visual-hierarchy-design.svg)

**The heart of it.** Emphasis is a comparison. If five things are loud, none is. So one makes the important thing stronger by making the others quieter.

**Foundation.** [Treisman and Gelade 1980](sources.md#treisman80): one difference, in colour, size or direction, is seen at once; a combination has to be searched for. *Evidence: strong.* **In the skill:** one thing stands out, by one clear difference.

**Why in this order.** The screen gets its purpose in one sentence, then a rank with three levels at most. Things are grouped before they are styled, for a wrong group cannot be repaired by colour. The means are used sparingly: place, size, weight, and colour late. At the end one squints: what is still there?

- **Easy mistake:** a bigger, bolder, more colourful button on a page where everything already is.
- **Not for:** what the page should say.
- **Example:** On a bill the amount and "Pay" remain. "Due on 3 May" is there for whoever looks for it.

## The means

### Space · `xnm-layout-grid-design`
**What belongs together, and how does one see it?**

![Five equal gaps say nothing. Small gaps inside and larger gaps between make two groups without any line.](figures/ui/layout-grid-design.svg)

**The heart of it.** Nearness is the strongest sign of belonging, stronger than colour and line. Whoever sets all gaps alike has said that everything has equally little to do with everything.

**Foundation.** [Kubovy and others 1998](sources.md#kubovy98) measured that grouping follows the relation of distances and falls quickly with it. *Evidence: strong.* **In the skill:** gaps within a group are clearly smaller than those between.

**Why in this order.** First what is in use is collected, usually thirty different gaps. Then a short scale in which each step clearly differs. Then the rule that carries all others: inside smaller than between, at every level. Columns come after that. They help people who build, the eye does not see them.

- **Easy mistake:** boxes around everything, because the gaps do not speak.
- **Not for:** what is most important.
- **Example:** Street and town stand 4 apart, address and card 28. Two groups, and not one line drawn.

### Letters · `xnm-typography-system`
**How does text become easy to read and get a voice?**

![The same paragraph twice. With lines of 110 characters the eye loses the next line. With 60 it finds it. Line height follows the length.](figures/ui/typography-system.svg)

**The heart of it.** Reading is jumping. The eye flies back at the end of each line and has to land on the right one. Length of line, height of line and size depend on each other; none is right alone. About 45 to 75 letters in a line has proved itself, as Robert Bringhurst describes.

**Foundation.** [Rayner 1998](sources.md#rayner98) on how eyes jump while reading; [Dyson 2004](sources.md#dyson04) finds no single best length of line on screens. *Evidence: strong.* **In the skill:** size, length and height of line are set together and read, not only looked at.

**Why in this order.** First the running text at its real width in the real language, since most of an interface is that. Every other size is judged beside it. Then few roles, because five sizes one can tell apart say more than twelve. At the end the eye corrects what the numbers leave uneven.

- **Easy mistake:** a typeface tested with "Hamburg". Vietnamese puts two marks on one letter, German needs a third more room.
- **Not for:** the words themselves.
- **Example:** In a table of amounts the digits get equal width, so that the commas stand below each other.

### Colour · `xnm-color-system`
**Which colour has which task?**

![Three layers: a value, a role and a component. Components ask for the role. In the dark theme only the arrow between role and value moves.](figures/ui/color-system.svg)

**The heart of it.** We never see a colour alone, only beside its neighbours. Josef Albers filled a book with one colour that looks like two. A single value can therefore be neither right nor wrong. And not everybody sees it: about one man in twelve sees red and green differently.

**Foundation.** [Birch 2012](sources.md#birch12): about eight in a hundred men of European origin see red and green less well, elsewhere fewer. [Albers 1963](sources.md#albers63) shows how neighbours change a colour. *Evidence: strong.* **In the skill:** roles and contrast before taste, and never colour alone.

**Why in this order.** First what a colour is for, then which one. Between paint and part stands a role, "danger text". In the dark theme only the way from role to value changes, and nothing has to be drawn again. Contrast is measured for each pair that meets. The eye decides the rest: muddy, dull, loud.

- **Easy mistake:** red as the only sign of an error.
- **Not for:** finding the character of a product.
- **Example:** The dark theme is not the light one turned over. The red is lighter, or it would glow on black and be hard to read.

### Signs · `xnm-iconography-design`
**Is a picture faster than a word here?**

![A magnifying glass and a house are read at once. A gear with an arrow could mean four things and needs its word.](figures/ui/iconography-design.svg)

**The heart of it.** Nobody understands a sign by itself; it was learned. For search, home and closing the whole world has learned it. For "reconcile account" nobody has.

**Foundation.** [Isherwood and others 2007](sources.md#isherwood07): at first it matters how near the picture is to its meaning, later how well one knows it. *Evidence: strong.* **In the skill:** a word beside it wherever the sign is not known by everybody.

**Why in this order.** Each concept first has to earn its sign. Then rules for the drawing: one grid, one width of line, one perspective, so that they come from one hand. A circle is drawn a little larger than a square, because the eye finds it smaller. Then strangers are asked what it means, without the word.

- **Easy mistake:** asking "Do you like it?"
- **Not for:** logos and illustrations.
- **Example:** A gear with an arrow: settings, export, sync? With the word beside it nobody has to guess.

### Size and window · `xnm-responsive-adaptive-design`
**What happens when the space changes?**

![On a wide window list and detail stand side by side. On a narrow one they are two steps. Nothing is missing, only the arrangement differs.](figures/ui/responsive-adaptive-design.svg)

**The heart of it.** A page is no picture but a set of relations. In another space it is not made smaller, it is arranged anew. Ethan Marcotte took the thought from architecture, where walls answer to people.

**Foundation.** [Marcotte 2010](sources.md#marcotte10) proposed flexible grids instead of fixed pages. That is a way of building, not a finding. *Evidence: model.* **In the skill:** breaks come from the content, and the important things survive.

**Why in this order.** What matters is ranked first, since a narrow window shows it in this order. Then one pulls the window until something breaks; there is the border, not at the width of a telephone in fashion. Nothing disappears on a small screen. People there want the same and have less room. Large letters are treated like a small window.

- **Easy mistake:** a comparing table that turns into cards. Now nobody can compare.
- **Not for:** one screen of one fixed size.
- **Example:** List and detail stand side by side, or one after the other. The way back is then drawn as well.

### Numbers one can see · `xnm-data-visualization-design`
**Which question does this figure answer?**

![The same two values, 52 and 55, drawn twice. With an axis that begins at 50 the second looks more than twice as large. With an axis from zero they are nearly equal.](figures/ui/data-visualization-design.svg)

**The heart of it.** The eye compares lengths very well, angles badly and areas hardly at all; William Cleveland and Robert McGill measured it. A bar says "so much" with its length. Cut off its foot and it lies, even if every number is right.

**Foundation.** [Cleveland and McGill 1984](sources.md#cleveland84): position and length are read more exactly than angle, area or shade. Repeated many times since. *Evidence: strong.* **In the skill:** question, then form, and bars begin at zero.

**Why in this order.** First the question, then the answer as a sentence with the real data. If the sentence is enough, no chart is needed. Otherwise the form follows from the question: comparing, change, share, relation. An estimate shows its range, a gap in the data stays a gap. What the chart says stands above it as a sentence.

- **Easy mistake:** a dashboard of everything one has, in place of the few questions somebody has every morning.
- **Not for:** calculating.
- **Example:** 52 and 55. On an axis from 50 a sensation, on one from 0 a quiet week.

## What to take home

- Squint. What remains is what you have said.
- Take away before you add: a line, a colour, a size.
- Test with the longest name, the ugliest picture and four thousand entries.

All examples are invented. Each skill names its sources at its end: [all skills](../../SKILLS.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
