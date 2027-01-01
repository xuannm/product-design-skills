# Research: how do we know?

A short lecture on nineteen skills. For each: the question, the thought behind it in one picture, and why it works in the order it does. You need none of this to use them. Say what you want to know, and `xnm` chooses; what to say stands in [research](../research.md).

## The one idea

Every research method is a way of not fooling yourself. People tell you what they believe about themselves. Data tells you what happened, without the reason. You yourself see most clearly what you hoped for. So no method is good or bad; each closes one door to error and leaves others open. Choosing a method means knowing which door is open.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../pictures/research-map-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="../pictures/research-map-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../pictures/research-map-dark.svg">
  <img src="../pictures/research-map.svg" alt="A map of the research skills. Rows: what people say, what people do, without people. Columns: why and what goes wrong, with a few people; how many and how much, with many people. Below: read it, join it, doubt it, use it and keep it, with the skills for each.">
</picture>

**How to read the picture:** what people say and what they do are different things, and so are reasons and numbers. No single method gives all four. That is why there are several skills, and why the answer often names a second one. This way of sorting methods follows Christian Rohrer's [map of research methods](https://www.nngroup.com/articles/which-ux-research-methods/). Choosing between them is the work of `xnm-discovery-plan`.

All examples are invented.

## Ask people

### User interviews · `xnm-user-interviews`
**What is it like for them, and why?**

![Two questions side by side. Would you use it leads to a guess about the future. Tell me about last Tuesday leads to a real case with place, reason and trouble.](figures/research/user-interviews.svg)

**The heart of it.** Memory of a real event is evidence. A forecast about oneself is not: people answer "Would you use this?" with what they would like to be. So the talk goes to the last real case, its place, its order, its trouble.

**Foundation.** [Flanagan 1954](sources.md#flanagan54) built a method on single, real events told in detail. [Nisbett and Wilson 1977](sources.md#nisbett77) argued that people often cannot name the causes of what they do; how often is still disputed. *Evidence: mixed.* **In the skill:** the last real case comes first, opinions and wishes last.

**Why in this order.** First the decision, then the research questions, then the questions for people, since a question that serves no decision only fills the hour. The last ordinary case is asked for as well, because extremes come to mind first. Going on stops when new talks no longer change the picture, not at a fixed number.

- **Easy mistake:** a question that carries its answer, "How annoying was it?" A polite person agrees.
- **In a group:** a focus group shows how people talk about a thing among each other, where they part and on what ground. The group is the case, not the person, so one group is never enough. The skill says when it fits, and how to lead and read it.
- **Not for:** how many people think so, or whether a design works.
- **Example:** "Why do small shops stop using our stock list?" gives a guide with one recent case, one that went well, one that went badly, and the last ordinary one.

### Diary study · `xnm-diary-study`
**What happens over days or weeks, when nobody is watching?**

![The same two weeks twice: the daily notes go up and down, the memory at the end keeps only the peak and the last day.](figures/research/diary-study.svg)

**The heart of it.** We remember an experience by its strongest moment and its end. Daniel Kahneman called this the peak-end rule. The quiet middle, where habits live, is lost. A note made the same evening keeps it.

**Foundation.** [Kahneman and others 1993](sources.md#kahneman93) found that people judge an episode by its peak and its end and hardly by its length. [Bolger and others 2003](sources.md#bolger03) describe entries made close to the event as the remedy, at the price of effort and dropout. *Evidence: mixed.* **In the skill:** short entries on the same day, and a plan for people who stop.

**Why in this order.** An entry takes less than two minutes, or people stop in the first week. A trial of a few days comes first, since a bad question cannot be repaired later. A talk at the end gives the reasons the notes leave out.

- **Easy mistake:** counting ten entries of one person as ten people.
- **Not for:** anything one session can show.
- **Example:** Two weeks of learning a language: when people practise, and what made them skip a day.

### Survey · `xnm-survey-design`
**How many, how often, how satisfied?**

![A path read from right to left: first the decision, then the figure it needs, then the question. A question without a decision is left out.](figures/research/survey-design.svg)

**The heart of it.** A survey cannot ask back. Whatever is unclear in the question stays unclear a thousand times. Its strength, many people, multiplies its faults.

**Foundation.** [Krosnick 1991](sources.md#krosnick91) describes how people under effort give an answer that is good enough: the first one, the middle one, yes to everything. *Evidence: strong.* **In the skill:** each question is tried on a few people, and matrices and leading words go out before it is sent.

**Why in this order.** It is written backwards: the decision, the figure that would change it, and only then the question. The general rating comes before the particular ones, because each question colours the next. A long list is not rated one by one, where nearly everything is important; people choose the most and the least important in small sets, and must give something up.

- **Easy mistake:** many answers taken for the right people. A thousand visitors of your own page are still visitors of your own page.
- **Not for:** reasons, and what people really do.
- **Example:** "Which of these fourteen features matter?" becomes small sets to choose from, not fourteen rows of stars.

### Card sorting · `xnm-card-sorting`
**What belongs together, in their heads?**

![The same six cards sorted twice. The company makes the groups Cards and Payments. A customer makes the groups I lost something and I want to pay.](figures/research/card-sorting.svg)

**The heart of it.** People carry a model of your subject in their heads, and it was not drawn by your departments. Sorting cards makes this model visible, before anything is built on the wrong one.

**Foundation.** [Rosch 1975](sources.md#rosch75) showed that categories have a clear centre and blurred edges: some members are typical, others doubtful. *Evidence: strong.* **In the skill:** cards that wander between groups are read as a finding about the subject, not as noise.

**Why in this order.** Cards carry no word that already gives the group away. People name their groups at the end, and the names are often worth more than the groups. Each kind of participant is read alone before the total, since an average can hide two opposite views.

- **Easy mistake:** taking the result as the menu. It is evidence for one.
- **Not for:** checking a menu that exists: that is a tree test.
- **Example:** Forty help topics of a bank; new customers group by event ("I lost my card"), staff by department.

## Watch what they do

### Usability test · `xnm-usability-test-plan`
**Can people use it, and what stops them?**

![A curve: the first five participants show most of the faults that many people meet. A second task is measuring, for which many people are needed.](figures/research/usability-test-plan.svg)

**The heart of it.** What people do tells more than what they say about it. A serious fault shows itself soon, because it stops nearly everybody: Jakob Nielsen and Thomas Landauer showed how quickly the first few sessions find the common ones. A percentage is another matter. It needs many people.

**Foundation.** [Nielsen and Landauer 1993](sources.md#nielsen93) modelled how each new session finds fewer new problems. The often quoted “five users” is an average from their projects, not a law; rare or hard problems need more. *Evidence: mixed.* **In the skill:** the number of people follows from the question, and finding problems is kept apart from measuring.

**Why in this order.** One question decides first: find faults, or measure? Thinking aloud shows the reason and changes the time, so the two are never mixed in one task. "Prove that it is good" is turned into questions that can also end badly, otherwise the test was a ceremony. To compare two designs, the size of the gap that decides is settled before anybody is invited.

- **Easy mistake:** "80% succeeded" from five people.
- **Not for:** what people need before there is a design.
- **Example:** Five people book a table. Four look for the number of guests in the wrong place: a fault found, but no percentage.

### Behaviour in numbers · `xnm-behavior-analytics-review`
**Where do people leave, and do they come back?**

![A funnel of four steps, 100, 82, 44 and 40 people. The place of the loss is known. Three possible reasons are guesses.](figures/research/behavior-analytics-review.svg)

**The heart of it.** A log records that something happened. The motive is not in the log. Whoever reads one out of it has written it there.

**Foundation.** [Bickel and others 1975](sources.md#bickel75) showed at one university that a difference in the total can vanish or turn round once the groups are looked at one by one. *Evidence: strong.* **In the skill:** numbers are split by group before anybody explains them.

**Why in this order.** The number is doubted first: what does the event really count, did the base change? Then the place of the loss is found. Then come several explanations, each with a way to rule it out, since the first one that comes to mind feels true without any work.

- **Easy mistake:** two curves that rise together, called cause and effect.
- **Not for:** reasons. It hands them on as questions for interviews.
- **Example:** "38% leave at the address step" is a finding. "The form is too long" is one of three explanations.

### Tree test · `xnm-tree-testing`
**Can people find it in this structure?**

![A menu as a bare tree. The right path goes over Billing to Receipts. Most people open Account first and have to come back.](figures/research/tree-testing.svg)

**The heart of it.** To test one thing, take everything else away. No layout, no colour, no search: only the words of the menu. A failure then belongs to a label or to the order, and to nothing else.

**Foundation.** [Pirolli and Card 1999](sources.md#pirolli99) describe people who follow a scent: they choose the label that seems nearest to their goal. [Furnas and others 1987](sources.md#furnas87) found that two people seldom name one thing alike. *Evidence: model.* **In the skill:** only labels and order are tested, and each wrong turn is read as a false scent.

**Why in this order.** The right answers are written down before the first result, or every surprising path begins to look acceptable. Tasks avoid the words of the menu, because matching a word is not finding. The first choice is read with care: whoever starts right mostly arrives.

- **Easy mistake:** counting a success after five wrong turns like a straight one.
- **Not for:** discovering how people group things: that is a card sort.
- **Example:** "You need proof of a payment for your tax return." Most open Account first, although it stands under Billing.

### A/B test · `xnm-ab-test-plan`
**Which version does better, by how much?**

![The measured difference over three weeks swings widely in the first days and comes to rest near zero. Whoever stops at the early peak finds an effect that is not there.](figures/research/ab-test-plan.svg)

**The heart of it.** Chance is the only fair judge. When a coin decides who sees what, the groups differ in nothing but the version, and Ronald Fisher's old field experiment works on a web page too.

**Foundation.** [Fisher 1935](sources.md#fisher35) gave the argument: only chance makes two groups alike in everything one has not thought of. *Evidence: strong.* **In the skill:** size and end of the test are fixed before it starts, or chance no longer protects.

**Why in this order.** Measure, size and end are fixed beforehand. Differences swing widely in the first days; whoever looks daily and stops at a good moment finds effects that are not there. Some figures are named that must not get worse, since a win can be paid for elsewhere. "Nothing significant" does not show that they did not.

- **Easy mistake:** "no difference found" read as "they are the same". The test may have been too small to see it.
- **Not for:** products with little traffic, and the question why.
- **Example:** A shorter sign-up brings more accounts and also more refunds: not a win.

## Look without people

### Benchmark · `xnm-design-benchmark-research`
**How do others solve it, and where could we differ?**

![Four products compared on the same points. All four do the first thing, which makes it a habit and no proof. Nobody does the third, which may be a chance.](figures/research/design-benchmark-research.svg)

**The heart of it.** Copying shows you the answer and hides the question. Others had other users, other limits, and perhaps no reason at all. What everybody does is a habit; people know it, which is worth something, but it proves nothing.

**Foundation.** [Jansson and Smith 1991](sources.md#jansson91) let engineers design after seeing an example. They took over its features, even the bad ones. Later work confirms the effect and argues about its cure. *Evidence: strong.* **In the skill:** the own problem is written down before the first foreign screen is opened.

**Why in this order.** All products are looked at on the same points, with real screens and a source for each, or the loudest example wins. Every strength needs a reason why it works. Only then comes the question where to follow the habit and where a difference would be worth its price.

- **Easy mistake:** a wall of beautiful screens without a conclusion.
- **Not for:** whether your own users would like it.
- **Example:** Six apps for splitting a bill: all ask for names first, one lets you begin with the amount.

### Walkthrough and time · `xnm-cognitive-walkthrough-goms`
**Where would a newcomer get stuck, and how long does an expert need?**

![Four gates a newcomer passes at each step: want it, see it, recognise it, notice that it worked. Here the third gate is closed because the button is called Preferences.](figures/research/cognitive-walkthrough-goms.svg)

**The heart of it.** Newcomers do not read instructions, they explore: they have a goal and take whatever looks like it. Clayton Lewis and Peter Polson made four questions of this. For practised people another law holds: their time is the sum of small acts, which Stuart Card, Thomas Moran and Allen Newell measured one by one.

**Foundation.** [Polson and others 1992](sources.md#polson92) derived questions for each step from a theory of learning by exploring. [Card and others 1980](sources.md#card80) added up times for keys, pointing and thinking for practised people without errors. *Evidence: mixed.* **In the skill:** newcomers are judged by questions, experts by times, and neither replaces a test.

**Why in this order.** The four questions are asked at every step and in the same order, because a person who does not see a button cannot fail to understand it. Designs can be compared the same day, before anybody is invited.

- **Easy mistake:** taking the calculated time for the time of real people. It knows no errors and no doubt.
- **Not for:** replacing people.
- **Example:** "Turn off email messages" fails at the third question: the button is called Preferences.

## Make sense of it

### Reading notes · `xnm-qualitative-analysis`
**What do these conversations tell us?**

![Many quotes are first grouped, then raised to a statement. A quote that contradicts stays beside it and changes the statement.](figures/research/qualitative-analysis.svg)

**The heart of it.** A topic is a drawer, a theme is a statement. "Delivery" can never be wrong, so it says nothing. "They plan the day around a time they do not trust" can be wrong, and therefore teaches something. This is the thought behind the thematic analysis of Virginia Braun and Victoria Clarke.

**Foundation.** [Braun and Clarke 2006](sources.md#braun06) describe analysis as work in passes, from marking to themes. They stress that themes are made by somebody; they do not lie there to be found. *Evidence: model.* **In the skill:** codes, then themes as sentences, then the search for what contradicts them.

**Why in this order.** Each source is read to its end before grouping, since people correct themselves late. Then the skill looks for what speaks against its own themes, because our eyes collect agreement by themselves. Support is counted in people, not in quotes: one person can talk a lot.

- **Easy mistake:** the best quote in place of the common case.
- **Not for:** joining several studies, or percentages.
- **Example:** One voice says "I don't mind waiting". She works from home: the theme now says for whom it holds.

### Calculating · `xnm-ux-statistics`
**How sure can this number make us?**

![Eight of ten people succeeded. The range that fits this goes from 48 to 95 per cent. With 80 of 100 it goes only from 71 to 87.](figures/research/ux-statistics.svg)

**The heart of it.** You measured these ten people. You want to know about all the others. Between the two lies a range, and an honest number brings its range with it. With few people the range is wide; that is no shame, it is the information.

**Foundation.** [Agresti and Coull 1998](sources.md#agresti98) compared ways of drawing the range round a share and showed that a simple correction does well also with few people. [Lakens 2017](sources.md#lakens17) explains how to show that two things are alike enough; finding no difference does not show it. *Evidence: strong.* **In the skill:** a number is given with its range, and small samples get the method made for them.

**Why in this order.** The kind of data decides the calculation: yes or no, times, ratings each have their own. A difference is asked for its size before it is asked whether it is chance, since a certain but tiny difference changes nothing. A script does the sums, so the same data gives the same figures. Then comes what the figure means: whether the difference matters, and whether "no difference found" shows anything. Formulas are approximations: a page says where each one stops, and what to take then.

- **Easy mistake:** "significant" heard as "important".
- **Not for:** choosing what to measure.
- **Example:** 8 of 10 finished the task. That fits anything from about 48% to 95% of all users.

### Joining sources · `xnm-research-synthesis`
**Why does the survey say one thing and the data another?**

![A survey says the export is loved, the data says hardly anybody uses it. Asked who took part, both are right: the survey went to administrators only.](figures/research/research-synthesis.svg)

**The heart of it.** A contradiction between two good sources is the most valuable thing you have, because one of your assumptions is hidden in it. An average throws it away.

**Foundation.** [Jick 1979](sources.md#jick79) compared methods with bearings taken from several places. Where they disagree one learns most, but only if the methods do not share a weakness. *Evidence: model.* **In the skill:** contradictions are laid open before anything is summed up.

**Why in this order.** First: are these really two sources, or a report and the study it quotes? Then the contradiction is taken apart: other people, another time, another question? Often both are right about different people. What remains open is named with the study that would settle it.

- **Easy mistake:** the larger number of participants wins. A large study can ask the wrong people.
- **Not for:** a single set of notes.
- **Example:** The survey praises the export, hardly anybody uses it. The survey went to administrators only.

### Doubting it · `xnm-research-review`
**Does this conclusion carry this decision?**

![A sentence taken apart into who, what, how often and why. The first two are carried by evidence, the last two are not.](figures/research/research-review.svg)

**The heart of it.** A conclusion is not strong or weak by itself, only strong enough for something. What can be taken back tomorrow may rest on little. A price or a promise may not.

**Foundation.** The strength a finding needs depends on what follows from it. [Howard 1966](sources.md#howard66) gives the reason in decision theory: information is worth what it can change. *Evidence: craft.* **In the skill:** first the decision and whether it can be taken back, then the evidence.

**Why in this order.** The decision comes first and sets the measure. Then the sentence is split into who, what, how often and why, since the first parts often hold and the last do not. Splitting saves what is good in a conclusion that is too large. If all is sound, the answer is a short yes.

- **Easy mistake:** doubting only the results one dislikes.
- **Not for:** finding faults at any price.
- **Example:** "Users want dark mode" becomes "three of eight, all of them night workers, asked for it".

## Use it and keep it

### Personas and jobs · `xnm-persona-jtbd`
**For whom is this, and what are they trying to get done?**

![Two people of different age and income share one job and need the same design. Two people of the same age have different jobs and need different ones.](figures/research/persona-jtbd.svg)

**The heart of it.** Age and income describe people; they do not explain what they do. People take a product into service for a job they want done, as Clayton Christensen put it. Two people with the same job need the same design, however different they look.

**Foundation.** [Christensen and Raynor 2003](sources.md#christensen03) explain a purchase by the progress somebody seeks. [Chapman and Milham 2006](sources.md#chapman06) object that personas can hardly be tested and that nobody knows how many people one stands for. *Evidence: mixed.* **In the skill:** a persona keeps its evidence, and what is assumed is marked.

**Why in this order.** People are divided by what they try to do, and only then described. For somebody who changed products, the story of the change is told backwards: what pushed, what pulled, what held them. Without data a persona is called provisional and gets no invented quotation, because a face makes any guess believable.

- **Easy mistake:** a portrait with hobbies that decides nothing.
- **Not for:** a journey across several teams.
- **Example:** "When a colleague calls in sick, I want to see what they had due, so that I can move it."

### Journey and service · `xnm-journey-map-service-blueprint`
**What happens across all channels, and who behind the scenes causes it?**

![Above a line the parcel return as the customer sees it, with a drop in mood while waiting. Below the line the cause: a stamp that waits three days between two teams.](figures/research/journey-map-service-blueprint.svg)

**The heart of it.** Customers live through a line, companies work in boxes. The bad moment mostly arises where one box hands over to the next, and nobody there sees it. Lynn Shostack drew the service blueprint for this: above the line what is seen, below it what makes it happen.

**Foundation.** [Shostack 1982](sources.md#shostack82) drew services as processes, with what the customer sees and what stays hidden. *Evidence: model.* **In the skill:** the line of sight is drawn, and each bad moment is followed to the handover behind it.

**Why in this order.** One person, one case, from beginning to end, or the map shows nobody. Then the side of the person, and only then the work behind it, since the other order draws the organisation once more. Each cell says whether it was researched or assumed.

- **Easy mistake:** repairing the screen where the anger is shown and not the step where it began.
- **Not for:** the steps of one screen flow.
- **Example:** Returning a parcel: the angry call comes from a refund that waits three days for a stamp.

### Measures · `xnm-ux-metrics-heart`
**How will we know that it worked?**

![From a goal to a sign to a measure. A second measure watches that nothing gets worse. Starting from the figures at hand is the wrong way round.](figures/research/ux-metrics-heart.svg)

**The heart of it.** What is easy to count is seldom what matters, and what is counted gets improved. Whoever rewards the number gets the number, and not always what it stood for. This is known as Goodhart's law.

**Foundation.** [Rodden and others 2010](sources.md#rodden10) propose to go from goal to signal to metric, from their work at one company. [Strathern 1997](sources.md#strathern97) put the warning into words that a measure loses its worth when it becomes the target. *Evidence: mixed.* **In the skill:** goals first, and beside each metric one that would show the damage.

**Why in this order.** From the goal to a sign of it in what people do, and from there to a figure. That is the way of the HEART framework from Google. Each main measure gets a partner that must not get worse, so that success cannot be bought. If the team works with objectives and key results (OKRs), a key result names an effect and never a piece of work.

- **Easy mistake:** time in the app. It rises when people are lost, too.
- **Not for:** calculating or explaining figures.
- **Example:** Not "time in app" but "plans finished per week", watched together with calls for help.

### Presenting findings · `xnm-findings-presentation`
**What should the team decide now?**

![Forty findings are sorted by one question: does it bear on the decision? Four remain, one of them speaks against the plan. The rest goes to the appendix.](figures/research/findings-presentation.svg)

**The heart of it.** You found things out in one order; the listener needs them in the opposite one. Barbara Minto's pyramid puts the answer first and the reasons below, so that everybody can stop when they are convinced.

**Foundation.** [Minto 1978](sources.md#minto) teaches answer first, reasons below. [Camerer and others 1989](sources.md#camerer89) show why it is needed: who knows something cannot well imagine not knowing it. *Evidence: craft.* **In the skill:** the decision stands on the first page, the method at the end.

**Why in this order.** Findings are chosen by one test: does it bear on the decision? One that speaks against the message stays in, or the meeting decides on half of the evidence. How sure we are stands beside each, since nobody asks for it afterwards.

- **Easy mistake:** showing all the work, to prove that it was done.
- **Not for:** the analysis itself.
- **Example:** Forty findings become four that decide, one of them against the plan, and the rest goes into the appendix.

### Research memory · `xnm-research-repository`
**What do we already know?**

![A chain from evidence to insight to decision to requirement. New evidence against the insight shows at once which two requirements rest on it.](figures/research/research-repository.svg)

**The heart of it.** A finding is worth what rests on it. When the thread from evidence to insight to decision to requirement is kept, a new result can say by itself what it shakes.

**Foundation.** Nobody has proved a best form. The idea is that of argument in general: a claim is kept together with what supports it. *Evidence: craft.* **In the skill:** evidence, insight and decision get numbers and stay linked.

**Why in this order.** Your own Excel, CSV or JSON files are read as they are; a system nobody fills is no memory. New entries are linked, not only stored. Old ones stay with a note, because knowing why we were wrong is knowledge too; only somebody who withdraws is taken out. A finding is dropped not by its age but by what has changed since. Nothing is written without your yes.

- **Easy mistake:** an archive of reports. It keeps everything and answers nothing.
- **Not for:** raw notes.
- **Example:** A new test contradicts an insight of last year: two requirements rest on it and need another look.

## What to take home

- Say and do, why and how many: ask which of the four you need before you ask for a method.
- Write down beforehand what would prove you wrong.
- What was seen, what it may mean and what nobody knows stay apart.
- No skill replaces the study. People hold the talks and the tests; the skills prepare, read and doubt.

Each skill names its sources at its end: [all skills](../../SKILLS.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
