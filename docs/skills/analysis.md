# Analysis: what exactly do we mean?

A short lecture on eight skills. You need none of this to use them: say what you want, and `xnm` chooses.

## The one idea

Language hides disagreement. Ten people nod at "the customer can cancel an order", and each has pictured something else: which customer, cancel until when, and what about the money? A model is a language in which such gaps cannot hide. The drawing is not the result. The result is the empty cell, the line without an end, the question somebody now has to answer.

![One order in a shop seen in six ways: who wants what, how the work goes, which things there are, which states one thing has, which rule decides, who talks to whom.](figures/analysis/analysis-map.svg)

One drawing cannot show everything, as one photograph cannot show a house. So there are several, and each leaves things out on purpose. `xnm-requirements-analysis` also lays them side by side: where two disagree, a decision is missing.

## Begin with the need

### Requirements · `xnm-requirements-analysis`
**What is really needed, and can we test it?**

![A wish, a red button please, is asked why twice and leads to a need: stop the machine before somebody is hurt. From the need lead several solutions.](figures/analysis/requirements-analysis.svg)

**The heart of it.** People bring solutions, because solutions can be pictured. The need behind them is worth more: it stays true when the solution is replaced.

**Foundation.** [Zave and Jackson 1997](sources.md#zave97) separate what shall be true in the world from what the machine does, and from what one merely assumes about the world. [Davis and others 2006](sources.md#davis06) compared ways of asking: interviews do well, but the studies are few and unrepeated. [DeLone and McLean 1992](sources.md#delone92) sorted what success of a system can mean, from its quality to its effect. *Evidence: mixed.* **In the skill:** need, demand and assumption stand apart.

**Why in this order.** First who is concerned, since a forgotten group speaks up after the launch. Then every statement is collected with its source, and the need is asked for behind it. Kinds are kept apart: why the organisation does it, what people need, what the thing must do. Then contradictions are shown, not smoothed. What was never said is a question and never quietly added. People leave out what they take for granted, so the work is watched and rare cases are gone through. A heap of customer requests is sorted by the difficulty behind them, not by the function they name, and those who asked get an answer. When it runs, three things are asked apart: is it there, is it used, was it worth it?

- **Easy mistake:** "The system shall be user-friendly." No test can fail it, so it asks for nothing.
- **Not for:** the specification of finished screens.
- **Example:** "A red button, please" turns out to mean that the belt has to stop within half a second.

### Quality in figures · `xnm-nonfunctional-requirements`
**How well must it work, and under which conditions?**

![The word fast becomes a sentence with a condition, an event, a figure and a way to test it.](figures/analysis/nonfunctional-requirements.svg)

**The heart of it.** "Fast", "secure" and "reliable" are wishes. They become requirements when somebody could be shown to have failed them.

**Foundation.** [Glinz 2007](sources.md#glinz07) shows how confused the term is and orders it by what one can check: performance, qualities, limits. *Evidence: model.* **In the skill:** for each quality a situation, a measure and a limit.

**Why in this order.** First a walk through the kinds of quality, so that none is forgotten, and most are allowed not to matter. Then a small scene for each: when, what happens, how well, how often. The figure needs a source, such as a measurement or a contract. Without one it stays open and has an owner.

- **Easy mistake:** an average. "2 seconds on average" hides the ten who waited a minute.
- **Not for:** what the product does.
- **Example:** "Fast" becomes "On Monday at eight, 95 of 100 searches answer within 2 seconds".

## Look at who and how

### Goals of the users · `xnm-use-case-model`
**What does the system do, for whom, and what is outside?**

![Inside the border of a system stand three goals, outside the people and the bank. Log in is a step and no goal, and stands crossed out.](figures/analysis/use-case-model.svg)

**The heart of it.** The border is the most useful line of the drawing. Most quarrels of a project are about what lies just beyond it. Ivar Jacobson's use case asks from outside: with what goal does somebody come?

**Foundation.** [Jacobson and others 1992](sources.md#jacobson92) describe a system from outside, by what its actors want. *Evidence: model.* **In the skill:** border first, then actors, then goals.

**Why in this order.** Border, then roles, then goals. Each goal passes a test: does the person leave with something of value? "Log in" fails, since nobody comes to log in. What was left out is written down with its reason.

- **Easy mistake:** a list of functions with little figures beside it.
- **Not for:** the steps of one use case.
- **Example:** A tool library: "Borrow a tool", "Report damage". The reminder starts by itself, so time is an actor as well.

### How work runs · `xnm-business-process-model`
**Who does what, where does it wait, and where does it go wrong?**

![Two lanes, desk and finance. A request goes from the desk to finance, waits for four days, is approved in ten minutes and comes back.](figures/analysis/business-process-model.svg)

**The heart of it.** In most processes work takes minutes and waiting takes days. The waiting is not in anybody's task, therefore nobody sees it. It lies on the lines between the lanes.

**Foundation.** [Little 1961](sources.md#little61) proved it: what lies in a process equals what comes in per time, times how long it stays. So waiting work can be counted. *Evidence: strong.* **In the skill:** time is written on the lines between the steps, too.

**Why in this order.** A trigger and all ends come first, the unhappy ones too. Steps are written in a table before drawing, one action by one role. What nobody decides is asked for: no answer comes, somebody cancels midway. A script then walks every way through and finds where work gets stuck. That shows the drawing is free of such faults, not that it is how people work. For that somebody who does the work has to look at it. Between two organisations each keeps its own drawing, and only messages cross.

- **Easy mistake:** drawing the process of the handbook.
- **Not for:** the life of one object, or the talk between systems.
- **Example:** A refund needs ten minutes of work and nine days. Four of them it lies before one approval.

## Look at what and when

### The things and their names · `xnm-domain-model`
**What do we mean by this word?**

![Three departments say customer and mean three things: who pays, who uses, who signed. The model gives each its own name.](figures/analysis/domain-model.svg)

**The heart of it.** When one word means three things, three departments build three things and all are right. Eric Evans calls the cure a language shared by everyone, from the talk to the code.

**Foundation.** [Evans 2003](sources.md#evans03): one language from the talk to the code, valid within a border. [Furnas and others 1987](sources.md#furnas87) shows how far words lie apart without it. [Wang and Strong 1996](sources.md#wang96) asked those who use data what good means: more than correct, it has to fit the use. *Evidence: model.* **In the skill:** words first, then relations, then numbers of each.

**Why in this order.** All nouns are collected with their source, then sorted: a thing of its own, a fact about a thing, a role, a state, a second name. Each gets one sentence and a counter-example. Then two questions for each pair: can one exist without the other, and can there be more than one? These sound childish and find the expensive mistakes. Whether data are good is asked last, and only for a use: good enough for what?

- **Easy mistake:** beginning with the tables of a database. They say how something is stored, not what it is.
- **Not for:** what happens to one thing over time.
- **Example:** "Customer" is the one who pays, the one who uses and the one who signed. In a family plan these are three people.

### The life of one thing · `xnm-state-machine-model`
**What may happen to it now?**

![An order goes from requested to approved to paid. A table of states and events has two empty cells: cancelled while approved, and cancelled when paid.](figures/analysis/state-machine-model.svg)

**The heart of it.** Whether something is allowed depends on where a thing stands in its life. David Harel's state charts made this visible. The drawing shows the ways that somebody thought of. The table of states and events also shows those nobody thought of.

**Foundation.** [Harel 1987](sources.md#harel87) extended the state diagrams of mathematics with nesting and states side by side, so that they stay readable. *Evidence: strong.* **In the skill:** a table of states and events, in which no cell is empty.

**Why in this order.** One object only. States first, tested by a sentence: "The refund is …". Then what happens to it from outside. Then every cell of the table is filled: next state, ignored, not possible, or not decided. A guess is never written into a cell.

- **Easy mistake:** an activity called a state. "Checking" is one only if the thing waits there.
- **Not for:** work of several people.
- **Example:** Can a booking be cancelled after it was paid? The cell is empty, and the team learns it in the meeting and not from a customer.

### The talk between parties · `xnm-sequence-model`
**Who asks whom, and what if nobody answers?**

![Three parties exchange messages in time. A request to the bank gets no answer. The question is what the customer sees meanwhile.](figures/analysis/sequence-model.svg)

**The heart of it.** Two systems never fail like one. A silence can mean "not received", "still working" or "done, but the answer was lost". The one who asked cannot tell these apart, and may ask twice.

**Foundation.** [Saltzer and others 1984](sources.md#saltzer84): whether something really arrived only the two ends can know, not the line between them. *Evidence: strong.* **In the skill:** for each message: what if no answer comes, what if it comes twice?

**Why in this order.** One case and one level. First the good way, every question with its answer. Then four questions for every message that crosses a border: no answer, an error, twice, too late? And each time: what does the person see meanwhile?

- **Easy mistake:** drawing only the good way.
- **Not for:** all ways through a process.
- **Example:** The bank is silent. Does the customer see "paid", "not paid" or "we are asking"? Only the third is true.

### Rules and decisions · `xnm-business-rules-decision-model`
**By which rule is this decided, and is every case covered?**

![A table with two conditions and an outcome. Three combinations have an answer, the fourth is empty: late and damaged. Nobody has decided it.](figures/analysis/business-rules-decision-model.svg)

**The heart of it.** A rule is what the business would keep even if all software were replaced. Hidden in a screen or a drawing it cannot be changed, only searched for.

**Foundation.** [Huysmans and others 2011](sources.md#huysmans11) let people work with tables, trees and rules; tables were often the quickest and surest. [Parnas 1972](sources.md#parnas72) for keeping rules apart from their use. *Evidence: mixed.* **In the skill:** conditions as columns, and gaps and doubles are counted.

**Why in this order.** Rules are collected from everything that says "must" or "only if", and each becomes one sentence with an owner. Decisions with several conditions become a table, because the number of cases can be counted. An empty row is a question to the owner. Every limit says on which side the limit itself falls: is the thirtieth day still in time?

- **Easy mistake:** two rules that are both right and meet in one case.
- **Not for:** the steps of the work.
- **Example:** Too late and damaged: the rules for "late" and for "damaged" say the opposite. The table shows it in a minute.

## What to take home

- Look for the empty cell. It is what you paid for.
- Ask after silence, cancelling and "twice" at every step.
- A clean drawing says that the drawing is clean. Whether it is true, the people who do the work decide.

All examples are invented. Each skill names its sources at its end: [all skills](../../SKILLS.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
