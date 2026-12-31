# Research skills explained

What each skill is at heart: the question it answers, how it works and why it was built like that. You need none of this to use them. Say what you want to know, and `xnm` chooses. What to say stands in [research](../research.md).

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

It asks about the last real case, never about "would you". People remember what happened better than they foresee what they will do. Questions that carry their answer inside are taken out, because a polite person agrees.

- **Not for:** how many people think so, or whether a design works.
- **Example:** "Why do small shops stop using our stock list?" gives a guide with one recent case, one that went well, one that went badly, and the last ordinary one.

### Diary study · `xnm-diary-study`
**What happens over days or weeks, when nobody is watching?**

People note it when it happens, in under two minutes. Memory smooths things out; a note from the same evening does not. A talk at the end explains the entries. Ten entries of one person count as one person.

- **Not for:** anything one session can show.
- **Example:** Two weeks of learning a language: when people practise, and what made them skip a day.

### Survey · `xnm-survey-design`
**How many, how often, how satisfied?**

It starts from the end: a question whose answer changes no decision is left out. Words stay neutral, and the general rating comes before the particular ones, since each question colours the next. When a list is long, people choose the most and least important in small sets, because rated one by one nearly everything is important.

- **Not for:** reasons, and what people really do.
- **Example:** "Which of these fourteen features matter?" becomes small sets to choose from, not fourteen rows of stars.

### Card sorting · `xnm-card-sorting`
**What belongs together, in their heads?**

People put cards into groups and name the groups. A menu built like the company makes sense only to the company. Each group of participants is read before the total, since an average can hide two opposite views.

- **Not for:** checking a menu that exists: that is a tree test.
- **Example:** Forty help topics of a bank; new customers group by event ("I lost my card"), staff by department.

## Watch what they do

### Usability test · `xnm-usability-test-plan`
**Can people use it, and what stops them?**

"Prove that it is good" is turned into questions that can also end badly for the design. Then one of two ways is chosen: a few people who think aloud, to find faults, or many people in silence, to measure. Mixed in one task they spoil each other, because talking changes time and success. To compare two designs, the size of the gap that decides is settled before anybody is invited.

- **Not for:** what people need before there is a design.
- **Example:** Five people book a table. Four look for the number of guests in the wrong place: a fault found, but no percentage.

### Behaviour in numbers · `xnm-behavior-analytics-review`
**Where do people leave, and do they come back?**

The number is doubted first: what does the event really count, and did the base change? Then it shows the place, never the motive. Clicks do not say why. A cause stays a guess until another kind of evidence supports it.

- **Not for:** reasons. It hands them on as questions for interviews.
- **Example:** "38% leave at the address step" is a finding. "The form is too long" is one of three explanations, each with a way to rule it out.

### Tree test · `xnm-tree-testing`
**Can people find it in this structure?**

Only the words of the menu are shown, no layout and no search. So a failure belongs to the labels or the order, and to nothing else. Right answers are written down before the first result.

- **Not for:** discovering how people group things: that is a card sort.
- **Example:** "You need proof of a payment for your tax return." Most open Account first, although it stands under Billing.

### A/B test · `xnm-ab-test-plan`
**Which version does better, by how much?**

Chance decides who sees what, so that nothing else can explain the difference. Measure, size and end are fixed beforehand: whoever looks every day and stops at a good moment finds effects that are not there. Some figures must not get worse, and "nothing significant" does not show that they did not.

- **Not for:** products with little traffic, and the question why.
- **Example:** A shorter sign-up brings more accounts and also more refunds: not a win.

## Look without people

### Benchmark · `xnm-design-benchmark-research`
**How do others solve it, and where could we differ?**

It compares real screens on the same points, with a source for each. What many do is a habit, not a proof that it is good; so each strength and weakness needs a reason, and the result is a direction rather than a collection.

- **Not for:** whether your own users would like it.
- **Example:** Six apps for splitting a bill, side by side: all ask for names first, one lets you begin with the amount.

### Walkthrough and time · `xnm-cognitive-walkthrough-goms`
**Where would a newcomer get stuck, and how long does an expert need?**

At each step it asks four questions: do they want this, see it, recognise it, and notice that it worked? For time it adds up small actions, such as pointing and deciding. This compares two designs on the same day, before anybody is invited.

- **Not for:** replacing people. The time is an estimate for practised use without errors.
- **Example:** "Turn off email messages" fails at the third question: the button is called Preferences.

## Make sense of it

### Reading notes · `xnm-qualitative-analysis`
**What do these conversations tell us?**

Every source is read to the end before grouping, since people correct themselves late. A theme is a statement, not a topic. Then it looks for what speaks against its own themes. Support is counted in people, and one voice about access or harm stays visible.

- **Not for:** joining several studies, or percentages.
- **Example:** "Delivery" is a drawer. "People plan their day around a delivery window they do not trust" is a theme.

### Calculating · `xnm-ux-statistics`
**How sure can this number make us?**

Each estimate comes with its range. With few people the range is wide, and seeing it stops a small sample from being read as a fact. The sums are done by a script, so the same data gives the same figures. Then comes what the figure means: whether the difference is large enough to matter, and whether "no difference found" shows anything.

- **Not for:** choosing what to measure.
- **Example:** 8 of 10 finished the task. That fits roughly anything from 48% to 95% of all users.

### Joining sources · `xnm-research-synthesis`
**Why does the survey say one thing and the data another?**

First it asks whether two sources are one, such as a report and the study it quotes. A contradiction is taken apart: other people, another time, another question? It is never settled by an average. Often both are right about different people.

- **Not for:** a single set of notes.
- **Example:** The survey praises the export, hardly anybody uses it. The survey went to administrators only.

### Doubting it · `xnm-research-review`
**Does this conclusion carry this decision?**

The decision comes first: a change you can take back needs less proof than a price. Each statement is split into who, what, how often and why, since the first parts often hold and the last do not. A sound conclusion gets a short yes.

- **Not for:** finding faults at any price.
- **Example:** "Users want dark mode" becomes "three of eight, all of them night workers, asked for it".

## Use it and keep it

### Personas and jobs · `xnm-persona-jtbd`
**For whom is this, and what are they trying to get done?**

People are divided by what they try to do, not by age or income, because that is what changes a design. Without data a persona is called provisional and has no invented quotation.

- **Not for:** a journey across several teams.
- **Example:** "When a colleague calls in sick, I want to see what they had due, so that I can move it."

### Journey and service · `xnm-journey-map-service-blueprint`
**What happens across all channels, and who behind the scenes causes it?**

The map shows the side of the person, the blueprint what the organisation does for it. A bad moment on a screen often begins at a hand-over between two teams. Each cell says whether it was researched or assumed.

- **Not for:** the steps of one screen flow.
- **Example:** Returning a parcel: the angry call comes from a refund that waits three days for a stamp.

### Measures · `xnm-ux-metrics-heart`
**How will we know that it worked?**

It goes from a goal to a sign to a measure (HEART). Whoever starts from the figures at hand measures what is easy. Each main measure has a partner that must not get worse.

- **Not for:** calculating or explaining figures.
- **Example:** Not "time in app" but "plans finished per week", watched together with messages to support.

### Presenting findings · `xnm-findings-presentation`
**What should the team decide now?**

The answer stands first. A finding is chosen because it bears on the decision, also when it speaks against the message; otherwise the meeting decides on half of the evidence.

- **Not for:** the analysis itself.
- **Example:** Forty findings become four that decide, one of them against the plan, and the rest goes into the appendix.

### Research memory · `xnm-research-repository`
**What do we already know?**

It reads your own Excel, CSV or JSON files as they are and links evidence to insights, decisions and requirements. So a new result shows what rests on it. Nothing is written without your yes, and old entries stay with a note, except where somebody withdraws. An old finding is not dropped by its age but by what has changed since.

- **Not for:** raw notes.
- **Example:** A new test contradicts an insight of last year: two requirements rest on it and need another look.

## What they share
- A statement leads back to who said or did it. Small groups get counts, no percentages.
- What was seen, what it may mean and what nobody knows stay apart.
- No skill replaces the study. People hold the talks and the tests; the skills prepare, read and doubt.

The methods come from published work, such as Nielsen Norman Group, Kohavi, Tang and Xu on experiments, and Card, Moran and Newell on time. Each skill names its sources at its end: [all skills](../../SKILLS.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
