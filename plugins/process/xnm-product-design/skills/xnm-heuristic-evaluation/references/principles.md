# Laws and principles that explain a finding

Known laws of psychology and principles from design books, in our own words, each with the point where it stops being true.

**How to use it.** First see what goes wrong and for whom. Then look here for what explains it, and check that its condition holds in this case. Usually one principle per finding, seldom two. Never go down the list and write a line for each. **A principle alone is no finding**, and a design that breaks one and works is no fault.

| | |
|---|---|
| Weak | "Violates Hick's law: too many options." |
| Strong | "The filter shows 34 materials in no order. Somebody who wants oak reads up to 34 lines; sorted by name, or with a field to type in, it is one look." |

**When two pull apart:** safety and access come first, then what the person came to do, then ease for the many, then looks. Say which one gave way.

**Contents:** Is it clear at once? · Can I see what to do, and what happened? · What does the eye do? · What does it ask of memory and effort? · How does it feel, and what remains? · Does it hold as a whole? · Leave out · Where it comes from

## Is it clear at once?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Self-evident** (Krug) | each question a page raises costs a little attention and goodwill | labels one has to interpret, things that may or may not be pressed | expert tools may ask to be learned, if it pays every day |
| **People scan** (Krug) | they look for what fits their aim and take the first thing that seems good enough | the word they look for is missing from headings, links, buttons | contracts, instructions and articles are read; give them room |
| **Fewer words** (Krug) | what says nothing hides what does | welcome texts, instructions nobody needs, the same thing twice | cutting a condition, a price or a warning is hiding it |
| **Where am I** (Krug) | on any page one should see where one is, what is here, and where else one can go | deep links and pages opened from search, with no name, no way up | one step of a checkout may leave the navigation out on purpose |
| **Information scent** (Pirolli, Card) | people follow the words that promise what they seek | vague or invented menu names; the click leads to something else | the three-click rule: how sure each step is counts, not how many there are |
| **Jakob's law** (Nielsen) | people expect things to work as on the other sites they use | a well-known thing that behaves in its own way | no ban on anything new: where the new way is clearly better, or the known one is bad |
| **Conceptual model** (Norman) | people act on their idea of how it works | saved or not, here or everywhere, mine or shared: the screen does not say | explaining the technology instead of the effect |

## Can I see what to do, and what happened?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Signifiers** (Norman) | what can be done needs a perceivable sign | flat text that is a button, gestures with no hint, a box that only looks pressable | an arrow and a "tap here" on everything |
| **Mapping** (Norman) | controls arranged like the things they act on need no learning | an order of switches that differs from the order of things; a button far from what it changes | |
| **Constraints** (Norman) | what cannot be done wrongly needs no error message | free text for a date, impossible combinations offered | a disabled button without a reason is a riddle |
| **Feedback; gulf of evaluation** (Norman) | after an action one must see whether it worked | no reaction, or "done" before it is confirmed | a message for each small thing is noise |
| **Forgiveness** (Lidwell and others; Tognazzini) | slips happen: make them hard, cheap and reversible, and never lose entered work | no undo, a form emptied by an error | a question before everything is clicked away unread; undo is better where it is possible |
| **Response times; Doherty threshold** | about 0.1 s feels immediate, 1 s keeps the thought, 10 s the attention; quicker answers make people work more fluently | a wait without a sign, a long one without a way out | 400 ms comes from work at IBM terminals around 1982: a direction, no limit to pass or fail |

## What does the eye do?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Proximity** (Gestalt) | near things belong together | a label nearer to the wrong field; equal distances everywhere | |
| **Similarity** (Gestalt) | alike in look means alike in kind | a link and a heading in one style; one action in three styles | |
| **Common region, connection** (Palmer; Palmer and Rock) | a shared ground, frame or line binds, and can outweigh nearness and likeness | a border that cuts a group in two; a button outside the card it belongs to | frames around everything bind nothing |
| **Simplest form; alignment** (Gestalt) | the eye takes the simplest order it can find; common edges make one | many edges that almost meet, shapes hard to read | an edge broken on purpose, once, draws the eye |
| **Von Restorff effect** | the one that differs is noticed and remembered | three things stand out; the one that matters does not | works once per view; never by colour alone |
| **Signal and noise** (Lidwell and others) | whatever informs nothing weakens what does | lines, icons and badges without a job | dense is not noisy: tools for daily work may be full |
| **Attention goes to the task** (Mack and Rock; Simons and Chabris) | people miss what is in plain view when busy with something else | a message at the edge while the work is in the middle; a change nobody announces | "make it bigger": place it where the work is |
| **Banner blindness** | what looks like advertising is skipped | important news in a coloured box at the side | |
| **Aesthetic-usability effect** (Kurosu and Kashimura) | what looks good seems easier to use, and small faults are forgiven | praise for the look while the task failed: trust what people did | not found in every study; in one, bad use made the look seem worse (Tuch and others). Does not carry over heavy faults |

## What does it ask of memory and effort?
Working memory, recognising, choice, defaults, loss, other people, habits: conditions and misuse stand in `how-people-decide.md` in the references of `xnm-interaction-flow-design`. Here only what to look for.

| Principle | Look for on the screen |
|---|---|
| **Working memory** (Miller; Cowan) | a code, a price or a choice that must be carried to the next screen; things to compare that are never seen together |
| **Recognition before recall** | an empty field where people do not know what is possible; no recent items; icons without a word |
| **Too many choices** | options that are alike, in no order, with nothing to tell them apart. The number alone proves nothing |
| **Good defaults** (Tognazzini) | the usual case has to be set by hand each time; a default that serves the seller |

| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Hick's law** (Hick; Hyman) | choosing among equally likely, known signals takes longer with their number, more and more slowly | many equal actions at a moment when one has to react quickly | it does not say "show fewer": the time grows so slowly that one list can beat two nested ones, and for a list one reads, order and search matter more (Liu and others) |
| **Fitts's law** | a target is reached faster when it is near and large | small or far main actions; "Delete" right beside "Edit" | making everything large; a dangerous action need not be quick to reach. The least size is a matter for accessibility |
| **Steering law** (Accot and Zhai) | moving through a narrow passage takes time and care | menus inside menus that close when the pointer slips | pointers, less so fingers |
| **Progressive disclosure** | first what most need, the rest one step away | rare settings among the daily ones | hiding a cost, a risk or a condition; hiding what people compare |
| **Cognitive load** (Sweller) | attention spent on the interface is missing for the task | calculating, translating or looking elsewhere because of the design | not every effort is bad: before something heavy, a pause protects |
| **Chunking** | parts with a meaning are taken in more easily | long numbers in one piece, a form without sections | a number of parts as a rule |
| **Tesler's law** | some complexity cannot be removed, only moved | the person does what the system could: formats, codes, looking up | "simpler" that moves the work to support or to a later screen |
| **Postel's law**, used for forms | accept what people type in many forms, give out one clear form | "wrong format" for a space in a phone number | guessing where a wrong guess costs: amounts, dates, dosages. Show how it was understood. Its use between machines is disputed (RFC 9413) |
| **Active user** (Carroll and Rosson) | people begin at once and do not read the introduction | a tour before the first use; help only in a manual | where a mistake is dangerous, teach first |
| **Flexibility and ease pull apart** (Lidwell and others) | what can do everything is harder to use for each thing | one screen for beginners, experts and administrators | not a reason to take from experts what they need daily |
| **80/20** | a small part is used most | the frequent thing as small as the rare one | the figures are no measurement. The rare part may be the vital one: cancelling, help, access |

## How does it feel, and what remains?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Peak and end** (Kahneman, Fredrickson and others) | a past experience is judged mostly by its strongest moment and its end | a worst moment nobody worked on; an end that just stops | about what is remembered, not what is good for the task; confetti does not cover a bad middle |
| **Goal gradient** (Hull; Kivetz and others) | nearer to the goal, people try harder | no sign of what is left; the hardest step last without a word | an invented start or progress is deception. In questionnaires a steady progress bar did not keep more people on average (Villar and others) |
| **Unfinished things pull back** (Ovsiankina; Zeigarnik) | people tend to take up an interrupted task again | no way back to a draft, no sign of where one was | that unfinished things are *remembered* better was not confirmed by a review of the studies (Ghibellini and Meier). No reason for red dots |
| **First and last** (Ebbinghaus) | of a series, the ends are remembered best | the important thing in the middle of something heard, or seen once | says little about lists that stay in view |
| **Being in control** | waiting and automatic things are borne if one sees what happens and can stop it | the system acts and says nothing | |

## Does it hold as a whole?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **As little design as possible** (Rams) | keep what carries the purpose, leave out the rest | parts whose removal nobody would notice | empty is not simple: removing labels, states or help makes it harder |
| **Honest** (Rams) | it promises no more than it is | a finished look on something uncertain; a cost that comes late; results that are advertising | → `xnm-persuasive-design-review` |
| **Long-lasting** (Rams) | not tied to a fashion | effects that serve only to look new | a campaign may be of its moment |
| **Consistency** | the same thing looks and works the same; what works differently looks different (Tognazzini) | one action with two names, two behaviours under one icon | no aim in itself: alike where the tasks differ is a fault (Grudin) |

## Leave out
- **"At most seven menu items."** Miller wrote about what is held in memory, not about what stays in view.
- **"At most three clicks."** No data behind it.
- **The golden ratio** as a reason. Studies of whether people prefer it contradict each other and depend on how they were done (Green). Judge the proportion one sees.
- **Scarcity, loss, what others do** as advice for more effect. They are named only to recognise pressure: `xnm-persuasive-design-review`.
- **Percentages without a source**, such as how many seconds or how much of the page people read.

Numbers in this file explain; none is a limit to pass or fail.

## Where it comes from
**Books:** Steve Krug, *Don't Make Me Think, Revisited* (3rd edition 2014) · Don Norman, *The Design of Everyday Things* (revised 2013) · Susan Weinschenk, *100 Things Every Designer Needs to Know About People* (2nd edition 2020), for memory, attention, mistakes and motivation · William Lidwell, Kritina Holden and Jill Butler, *Universal Principles of Design* · Dieter Rams, ten principles for good design, [vitsoe.com](https://www.vitsoe.com/gb/about/good-design) · Bruce Tognazzini, [First Principles of Interaction Design](https://asktog.com/atc/principles-of-interaction-design/) · Jon Yablonski, [Laws of UX](https://lawsofux.com/), a good overview.

**Read for this file, as an abstract or a page:** Liu and others, "How Relevant is Hick's Law for HCI?" (CHI 2020) · Accot and Zhai, "Beyond Fitts' Law" (CHI 1997) · Palmer, "Common region" (Cognitive Psychology, 1992) · Tuch and others, "Is beautiful really usable?" (Computers in Human Behavior, 2012) · Alaybek and others on peak and end, 174 effects (Organizational Behavior and Human Decision Processes, 2022) · Kivetz, Urminsky and Zheng on the goal gradient (Journal of Marketing Research, 2006) · Villar, Callegaro and Yang on progress bars, 32 experiments (Social Science Computer Review, 2013) · Ghibellini and Meier, [doi 10.1057/s41599-025-05000-w](https://doi.org/10.1057/s41599-025-05000-w) (2025) · Green, "All that glitters" (Perception, 1995) · Grudin, "The Case Against User Interface Consistency" (1989) · RFC 9413 (2023) · Nielsen Norman Group on the [three-click rule](https://www.nngroup.com/articles/3-click-rule/), the [aesthetic-usability effect](https://www.nngroup.com/articles/aesthetic-usability-effect/) and the [active user](https://www.nngroup.com/articles/paradox-of-the-active-user/).

**Named from general knowledge, not read again:** the books themselves (their ideas were checked against publishers' pages and summaries), and the first studies by Hick, Hyman, Fitts, Miller, Cowan, Hull, von Restorff, Ebbinghaus, Zeigarnik, Ovsiankina, Sweller, Pirolli and Card, Palmer and Rock, Kurosu and Kashimura. Look one up before quoting a figure from it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
