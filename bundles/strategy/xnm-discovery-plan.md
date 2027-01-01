# xnm-discovery-plan

> Plan the research before a decision: what has to be learned, and how; problem, assumptions, research questions, method, whom to ask and what such a sample can say; studies of a market, concept or brand; the opportunity solution tree; the Word and Excel files a study needs (plan, guide, invitations, consent draft, study book). Use at the start of a project, for which research comes first and who may do it, how much evidence a decision needs, how to choose people or include disabled, older or low-literacy ones, whether a concept is any good, a pre-mortem, or to check a research plan for bias. Not for one study's guide, form or tasks (xnm-user-interviews, xnm-survey-design, xnm-usability-test-plan), judging finished conclusions (xnm-research-review), the direction (xnm-ux-strategy), the whole project (xnm-design-thinking-plan) or choosing a skill (xnm).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Discovery Plan

Use when the team does not yet know enough to say what should be built, or asks how to find out. Research is worth its cost only when an answer could change a decision. This skill finds that decision, looks at what is already known, and chooses the smallest study that can answer the rest. Its product is agreement on a problem and a way to learn, not a design.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-discovery-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `plan`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- What triggered the work: a strategy goal, a complaint, a metric, a request for a specific feature.
- Who decides, by when, and what already exists: research, data, earlier attempts.
- Limits: time, money, access to people.

What triggered the work, or the decision it serves, is missing: ask what is open in short rounds of one to four, with choices, and wait. A missing limit is no obstacle: say what you took and go on. The user wants no questions: take the likeliest and say so first.

## Which job
| Asked | Do |
|---|---|
| "We want to find out why…", "which method?", "how should I study this?" | Steps 1 to 5. Usually one page |
| "Plan the discovery" | All steps, the full template |
| "Check this plan, these questions, this guide" | `references/plan-check.md`. What is right stays word for word; if nothing is wrong, say so |
| "Prepare the study", "make the files", invitations, a consent form | `references/study-kit.md` and `scripts/study_kit.py`: one description, a folder of files with shared IDs |
| "Is this concept any good?", "how do we test the idea?" | `references/concept-test.md`: a reading, a test, or both, never mixed up |
| "What should we research next?" with needs, ideas or a backlog on the table; an opportunity solution tree | `references/opportunity-tree.md`: one thing to find out first, and why |
| "How sure do we have to be?", "can we stop researching?", hardly any time, people or money, a decision already made | `references/enough-evidence.md`: the least evidence by what being wrong would do |
| Several teams or questions want research, a research roadmap, regular talks with users, colleagues doing research | `references/research-programme.md` |
| Two or more studies that build on each other | `references/combining-studies.md` |
| "What could make this fail?", a pre-mortem of a feature, release or plan | `references/pre-mortem.md` |
| A market, customer groups, how a brand is seen, changes over time | `references/market-studies.md` |
| "Whom do we ask?", "how many?", "is this representative?" | `references/choosing-people.md` |
| Disabled or older people, people who read with difficulty or are unsure with technology: finding, inviting, holding sessions, what it shows | `references/including-people.md` |

## Process
1. **Reframe the request as a problem.** If the brief names a solution ("add a chatbot"), ask what it is meant to achieve and for whom, and write that down as the starting problem.
2. **The decision.** What will be done differently depending on the answer, who decides, when, what it costs to be wrong and whether it can be undone. No decision depends on it: say so and propose to leave the study out.
3. **Known, assumed, unknown.** Three lists. Each assumption gets a note on how risky it is if wrong and how it could be checked. Existing data that already answers a question ends that question. Hear those who decide before planning: what they expect, what they fear, which result they would not believe.
4. **Questions.** Two to five research questions for the riskiest unknowns. Keep the levels apart:
   | Level | Example (invented) |
   |---|---|
   | Business objective | Fewer cancelled orders this year |
   | Research objective | Understand what happens before a cancellation |
   | Research question | What do people try before they cancel, and where does it fail? |
   | Interview question | "Tell me about the last order you cancelled. What happened first?" |
   | Hypothesis | People cancel because they do not find how to change the address |
   | Criterion | Go on with the change flow if people looked for it before they cancelled, in most of the cases we see |
   A question is repaired when it holds its answer, names a solution, asks for everything at once, or cannot be answered by the method chosen.
5. **Method.** The question decides: does it ask what people do, can do, say, or how many, or what caused something? Then access, time, risk and what exists: `references/method-choice.md`. Recommend one way, say in a line why, what it cannot show, whom to recruit, and the runner-up with what would make it better. Then one line for each likely result: if we see this, we do that. Two results that lead to the same step mean a smaller study, or none.
6. **Plan** who does what and by when, with a fixed end date and what counts as enough to decide (`references/enough-evidence.md` when being wrong is dear or nobody agrees). Discovery that never ends is a failure mode.
7. **Synthesise** (`xnm-qualitative-analysis` for one set of notes, `xnm-research-synthesis` for several sources), then frame the problem: a problem statement, the outcomes wanted and how they would be measured (`xnm-ux-metrics-heart`), what is out of scope.
8. **Decide next:** ideas (`xnm-ideation`), more research on a named gap, or stop because the problem is not worth solving. Stopping is a valid result. Whichever it is, keep the decision with its evidence: `xnm-design-decision-record`.

## Rules
| Code | Rule |
|---|---|
| DSCV-01 | No solution is designed during discovery; ideas are parked in a list |
| DSCV-02 | Every finding is labelled evidence or assumption |
| DSCV-03 | The problem statement names who has the problem, in what situation, and what it costs them |
| DSCV-04 | Outcomes are stated as changes for users or the business, not as features |
| DSCV-05 | The plan has an end date and a decision owner |
| DSCV-06 | Every method comes with what it cannot show for this question |
| DSCV-07 | No number of participants without its reason. For a figure: the precision or the smallest difference that matters, the significance level and power, the base rate and the design; what is not known is asked for or declared as an assumption |
| DSCV-08 | A small qualitative sample is chosen for variety and never called representative. "How many to be representative" is answered with what it depends on first, then with cases, never with one bare number |
| DSCV-09 | Who cannot take part because of the way of recruiting, the place, the language or the tool is named, with a remedy: `references/including-people.md` |
| DSCV-10 | In a check, a fault is one that would change what the study can show. Taste is not a fault |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Problem statement | "We need a chatbot." | "New customers contact support about delivery dates 3 times more often than returning ones; we do not know why." |
| Question | "Do users like the new planner?" | "How do people plan the week today, and where does the plan break?" |
| Method | "Interviews, a survey and a test." | "Watch six people do it this week. Not a survey: people cannot tell you what they overlook. It will not show how common it is; your logs do." |

## Output
Short answer: the way to go and why · what it will not show · whom to ask and how to reach them · what to prepare · how the result is read · the alternative. For a plan:
```
# Discovery – <topic> – <date>
## Trigger, the decision, who takes it, by when
## Known · Assumed (with risk) · Unknown
## Research questions (which decision each one serves)
## Way to learn: method, why, what it cannot show, alternatives
## People: who, who is left out otherwise, how reached, consent and data
## Material, pilot, owners, schedule, what counts as enough
## Findings (once research is done), each labelled evidence or assumption
## Problem statement · Desired outcomes and measures · Out of scope
```

**Sources:** understanding the problem before solutions, and that a discovery may end without a project: Maria Rosala, "Discovery: Definition", Nielsen Norman Group (2020). The levels of questions and the rules are common research practice; the references name their own sources.

---

## File: `references/choosing-people.md`

# Whom to ask, and what that allows one to say

Read when people have to be chosen, or a sample is to be judged. Two different things share the word "sample".

| | To understand | To count |
|---|---|---|
| Aim | see what there is, and why | say how many, how sure |
| Choose for | difference: whoever may show something else | a known chance for everybody to be drawn |
| Good when | new sessions add little, and nobody important is missing | the list is complete, and those who do not answer are not special |
| May say | "this exists, in these forms" | "x %, give or take y" |
| May not say | how common it is | why |

## Ways to choose
**With a known chance** (there is a list, or a way to reach everybody):

| Way | Fits | Mind |
|---|---|---|
| everybody | few people, all reachable | who does not answer? |
| random draw | a good list | small groups hardly turn up |
| random in layers | small groups matter, or are to be compared | give each layer its true weight in the total; uneven weights widen the interval (below) |
| every n-th | a long list or a flow of visitors | an order in the list that repeats |
| whole groups (teams, schools) | no list of persons, travel costs | people in a group are alike: more people for the same precision (below) |

What this costs, before a margin is stated or a number planned:
- **Weights:** reckon with (sum of the weights)² ÷ (sum of the squared weights) in place of the number of answers. 200 people with weight 0.5 and 100 with weight 2 count like 200, not 300.
- **Whole groups:** multiply the number by 1 + (m − 1) × r, m being the people asked in each group and r how alike they are (intraclass correlation). r not known: show it for 0.02, 0.05 and 0.1. With 20 from each firm and r = 0.05 it takes nearly twice as many. More groups help more than more people in each.
- Both are first estimates. Unequal groups, fewer than about 30 of them, a few very large weights: `limits-of-formulas.md` part 7, in the references of `xnm-ux-statistics`.

**Without** (most product research):

| Way | Fits | Leaning, and what helps |
|---|---|---|
| who is at hand | a trial run, coarse faults | friends, colleagues, regulars: look elsewhere at least once |
| on purpose, very different | what are all the ways this goes? | choose along 2 or 3 things that may change the answer, and fill the corners |
| on purpose, alike | one narrow question, depth | says nothing about others |
| on purpose, extreme or failed | where does it break? | rare by choice: say so |
| on purpose, one after the other (theoretical sampling) | an explanation is growing, and the last talks say who could overturn or complete it | needs analysis between the talks; write down why each was chosen |
| passed on by others | hidden or rare groups | all know each other: start from several places; nobody hands over names without asking |
| quotas | the mix has to look right | right on the traits that were set, unknown on the rest. **Quotas do not make it random** |
| panel, open link | quick numbers for a direction | those who like to answer, who are often online, who care strongly |

A manager who "picks some good ones" picks good ones. Take the list and choose yourself, or say what that does.

## "How many so that it is representative?"
The figure is not the first answer. A number makes a survey exact, not representative; that comes from who can be drawn and who answers. Begin with this in one or two sentences, and with what the number depends on, as far as it is not known:

1. What is decided with it, and which difference would change that?
2. About whom is something to be said: is there a list, or who is left out?
3. A share, a mean, a comparison, or only what there is?
4. For all together, or for each group? This often multiplies the number.
5. How exact, how sure; how many can be reached and will answer?

Then help at once: two or three cases as a table ("if ± 5 points for all: …; if for each region: …"), each with its assumptions, and set against what is reachable. If somebody waits for "the figure", give the sentence they can pass on, with its condition in the same sentence. Leave a case out rather than give one number that looks like the answer. If data exist that cover everybody, say so before counting answers.

| Situation | Then |
|---|---|
| few people, all reachable | ask all; the question is who stays away. With a part of a small whole, the correction for small wholes |
| no list | say what can still be claimed; look for a list; otherwise describe those who answered |
| each group for itself | number per group first, then the total with weights |
| interviews | no number for representativeness; variety, and why one stops |
| test to find faults | not a share: a fault that stops somebody is real with one person. The number decides what is missed: five people miss a fault that hits 1 in 10 in about 6 of 10 rounds |
| which of two is better | difference that matters, spread, same or different people. Not a question of representing everybody |

## How many
**To understand:** no number is a rule. Start with a few for each group that may really differ, analyse as you go, go on while something new comes, and say why you stopped. Wide question, different people, thin talk, an interviewer new to it: more. Narrow question, alike, rich talk: fewer. A fixed number for each group is often more than needed.

**To count:** the number follows from precision or the smallest difference that matters, base rate, level, power, design and how many will not answer; for groups, the number per group. If the whole population is small, that lowers it. Calculate with `xnm-ux-statistics`.

## Margin of error
It describes the chance of a random draw. For people who chose themselves, a panel or quotas it is **not** written as if it had been one. The guidance of the American Association for Public Opinion Research (2016) allows a measure of precision there only together with the model behind it, its assumptions and how they were checked. Without that write: "Of the 640 visitors who clicked on the question at the exit, 44 % …; how all visitors think is not known."

**More answers do not repair a leaning.** A thousand wrong ones are more convincing, not more right. Nor is a high share of answers proof of a good sample, or a low one of a bad: what counts is whether those who stayed silent differ in the thing asked about.

## Who is missing
Compare those who answered with something known about all: how long a customer, how often, region, device. Name those who left, who never came, who do not use this channel, language, hours or tool. Those whom a channel or a tool shuts out, and how to reach them: `including-people.md`. If the leaning is tied to the topic, it is the main finding about the study. Weighting mends known traits only.

## The screener
Ask for behaviour lately, among several choices, so that nobody sees which answer is wanted. Who is in, who is out, why. No more personal data than the choice needs. Say what it is about, how long, the thank-you, how to stop, and that a no has no consequence. People who depend on the one who asks (staff, pupils, tenants) need a way to refuse unseen.

**Source:** AAPOR, Guidance on Reporting Precision for Nonprobability Samples, April 2016. More or fewer talks by aim, people, theory, quality of the talk and analysis: Malterud, Siersma and Guassora, "Sample Size in Qualitative Interview Studies: Guided by Information Power", Qualitative Health Research (2016), read in its abstract. Share of answers and leaning: Nishimura, Wagner and Elliott, International Statistical Review (2016). The rest is common practice in survey and qualitative research.

---

## File: `references/combining-studies.md`

# One study after another, or two at once

Read with `xnm-discovery-plan` when one method cannot answer the question alone and the studies have to be planned together. Results that exist already: `xnm-research-synthesis`. Measuring and thinking aloud inside one usability test: `mixed.md` in the references of `xnm-usability-test-plan`.

**First: is a second study needed?** Only if it answers what the first cannot, and the decision hangs on it. Two studies on one half-understood question give two half answers.

## 1. Four ways
| Way | Take it when | What the first hands on | Goes wrong when |
|---|---|---|---|
| **Figures, then talks** (explanatory sequential) | you know what happens and not why | whom to talk to, chosen by what they did or answered; which result needs explaining | only those with a surprising figure are asked, or only those who gladly talk |
| **Talks, then figures** (exploratory sequential) | you do not yet know what to count, or in whose words | items, answers, groups, hypotheses in people's words | items are taken from three talks and never piloted; the survey asks only what was already found |
| **Both at the same time** (convergent) | time is short, or something passing has to be seen from two sides | nothing: each is analysed alone, then they are joined | they asked about different things, so there is nothing to join |
| **A small one inside a large one** (embedded) | an experiment or a rollout is running, and how it is lived matters | a few talks with people from each version, also those who stopped | the talks change how people act in the measured part |

The order follows from what is known least. In doubt talk first: a wrong item cannot be repaired after 800 answers.

## 2. Plan the joint before the first study
The usual fault: two good studies, and nobody thought about how they meet. Write down:
1. **What is joined,** question by question: a table with an empty column for each study. A row that only one can fill is meant so, or a gap.
2. **The same thing defined alike.** "Gave up" in the talks and "abandoned" in the log have to mean one act and one period.
3. **The same people, or others?** The same: explains individuals, but the first study colours the second; ask permission for the second contact at the start. Others: cleaner, explains groups only.
4. **Whom from the first goes into the second:** some typical, some at both ends, some who **contradict** the main result. Those who agree to a second talk differ from the rest; say how.
5. **What each may say alone.** Each has the size, the people and the rules of its own kind. Twelve talks do not become a share because a survey stands beside them.
6. **The stop between them.** What result of the first makes the second unnecessary or different? Time and money for the joining itself: often forgotten.

## 3. Three kinds of second look
| Second | Guards against | Does not guard against |
|---|---|---|
| **method** | the weakness of the first, if the second does not share it | a question asked wrongly in both |
| **source** (other people, place, time) | something true only there | a method that misleads everywhere |
| **reader** (`two-readers.md` in the references of `xnm-qualitative-analysis`) | one person's reading | bad material |

An interview and a survey are both what people **say**. For "do they do it", the second look has to be at what they do.

## 4. When the results meet
| They | Means | Then |
|---|---|---|
| **agree** | firmer, if they do not share people, period and weakness | say what still limits both |
| **add** | each explains a part the other cannot see | one statement from both, with who said what |
| **disagree** | often the most useful result | not an average, not the "better" method. People, time, definition, said or done: step 6 of `xnm-research-synthesis` |

**More research instead of a conclusion** when all three hold: the open point would turn the decision; the material cannot settle it, not even read again; and you can name the look that would, with the result expected under each explanation. Otherwise report both sides and decide with limits (`enough-evidence.md`).

**Example** (invented). Half of all new members of a sports club never book a course. Why?
| | Log, first | Ten talks, second |
|---|---|---|
| Chosen | all 900 who joined in spring | 4 who never booked, 3 who booked once, 3 who book weekly although they fit the picture of those who do not |
| Says | those who joined by themselves book half as often as those who came with a friend | "I did not know whether I was good enough for it" (5 of 10, one of them books weekly) |
| Together | the difference is shown; that it is about daring is a **possible** reason, told by few | next: say on the course page who it is for, for half of the new members |
Had the talks shown only a lack of time, the second step would have been another one.

**Sources:** the ways to combine, passing on people or questions, and agreeing, adding, disagreeing: Michael Fetters, Leslie Curry and John Creswell, "Achieving Integration in Mixed Methods Designs: Principles and Practices", Health Services Research (2013). The traps, the list in part 2 and the test for "more research" are our own judgement.

---

## File: `references/concept-test.md`

# Is the concept any good?

Two different jobs. **A reading** by an expert or an assistant finds what is unclear, contradictory or merely assumed. **A test** with people shows whether they understand it and whether it matters to them. A reading never says "people will like it".

## Reading a concept
Say it back in a sentence. Then, each with what it rests on:

| Criterion | Ask | Without people |
|---|---|---|
| Understood | what is it, for whom, what does one do first | unclear words, two ideas in one |
| Matters | which difficulty, how often, what do they do today | name the assumption |
| Better | than what they do today, not than nothing | compare the effort honestly |
| Believable | which promise needs a proof | "effortless", "never again", "for all" |
| Different | what would a rival have to change | `xnm-design-benchmark-research` |
| Whole | what happens when it goes wrong, who pays, who has the work | the gaps are often here |
| Possible | on what does it hang | a question for engineering or the business |

Close with the assumption that would sink it and the smallest honest test. No score without people behind it; a matrix with "assumed" in most cells is the honest result.

## What can be tested when
| There is | Can be learned | Cannot |
|---|---|---|
| a sentence, a paragraph | understood? to whom does it matter? what comes to mind? | use |
| a storyboard | does the situation exist in their life, where does it not fit | details |
| rough screens | order, words, what is expected next | beauty, speed |
| a finished picture | first impression, what kind of thing it is taken for | whether it works |
| a prototype to click | whether they get through | whether they will use it next month |
| a small real offer | whether people act | reasons |
| the live product | behaviour | what never comes to pass here |

## How to show it
| Way | Fits | Price |
|---|---|---|
| **one idea per person** (monadic) | what does this idea do by itself; comparing without influence | more people |
| **several, one after the other** (sequential) | few people | order counts: change it; the first answer is the clean one |
| **side by side** | which differences do people see, by what do they choose | shows differences nobody would notice alone |
| talk about it | why, what is missing, which words | not how many |
| experiment with a real offer | what people do | needs traffic and honesty |

**Same finish for all:** as rough or as polished, as long, the same words for what is alike, no logo, same kind of picture. Otherwise the test measures the finish. The person who made it does not hold it. Neutral text: what it does and what it costs, no praise. The price belongs in the concept, not after the answer. Open questions about their last real case come **before** the concept is shown.

## What to ask
"What is this, in your words?" · "For whom?" · "When was the last time you …? What did you do?" · "What would you have to give up or change?" · "What is unclear, what would worry you?" · then, if at all, the rating on a full scale.

## What an answer proves
| Heard or seen | Is | Is not |
|---|---|---|
| "I like B" | taste, in this comparison | B works, B is needed |
| got through the prototype | usable for this task | wanted |
| "I would buy it" | an intention | a sale |
| left an address, a deposit, came back | an act, at this price and place | the market |
| bought and kept it | behaviour | that the business carries itself |

Intentions do go along with later buying, but imperfectly, and how much depends on the product and the way of asking (Morwitz 2014, *Consumers' Purchase Intentions and their Behavior*, a review). So: never the share of "yes" as a forecast, no fixed discount from memory either. Use it to compare concepts asked alike, and go one step nearer to behaviour.

A **fake door** (a button for something that does not exist) says at once that it does not exist yet, takes no money and no more data than needed.

## The result
| Concept | Understood | Matters to whom | Believed | Better than today | Worries | Evidence (who, how many, how asked) | Next |
|---|---|---|---|---|---|---|---|

Few people: "5 of 8 said back …". Verdict: go on · change this and ask again · drop · not known yet.

---

## File: `references/enough-evidence.md`

# How much evidence does this decision need?

Read with `xnm-discovery-plan` when somebody asks how sure one has to be, whether to go on researching, or what to do with too little time, people or money. Whether evidence that is there carries a statement: `xnm-research-review`; its levels and its four outcomes are used here.

Two mistakes cost about the same: deciding on air, and studying what no result would change.

## 1. The minimum follows from the harm
Ask first what happens if we are wrong, **to whom**, and whether it can really be taken back. "We can switch it off" is not taking it back for somebody who has lost money, data or trust.

| If we are wrong | At least | Not needed |
|---|---|---|
| **Small, soon seen, taken back within days** | the reason in a sentence, called an assumption; a measure and a day to look at it | a study |
| **Costly or slow to take back** (structure, price, a promise, months of work) | moderate evidence that the problem exists in the groups concerned; the solution watched in use by some of them; somebody has looked for the opposite | exact shares, unless the choice hangs on a share |
| **Harms somebody, shuts people out, touches health, money, rights or safety, or cannot be taken back** | strong evidence for each statement the harm hangs on, from two methods that do not share a weakness; those most at risk are in it; the specialist responsible has agreed; a start in steps, with a limit at which it stops | – |

- Not sure which row: take the stricter one, with the greater harm.
- A duty is no research question. Law, safety rules and access are met whatever a study says.
- The table sets a floor by judgement; it is no standard. A field with rules of its own (medicine, vehicles, finance) keeps to those.

**The minimum is asked of each statement, not of the project.** Most plans prove the first one well and leave out the last two:

| Statement | Carried by | Not carried by |
|---|---|---|
| The problem exists, for these people | real cases told or seen | a wish list, our own experience |
| It is common or dear enough | logs, a survey, tickets with their base | "5 of 6 interviewees" |
| This solution removes it | people using it | evidence for the problem |
| It does no harm elsewhere | looking for harm: guard measures, those who depend on the old way | nobody complained |

## 2. Is another study worth it?
Four questions. One no, and it is left out or cut down.
1. **Can a result turn the decision?** Write down the possible results and the step after each.
2. **Is that result likely enough?** Everything known points one way and the choice is far from the border: more research makes the report surer, not the decision.
3. **Does it arrive in time,** and can it still be acted on?
4. **Does it cost less than being wrong,** the waiting included? Waiting harms people too when the present state is bad.

All yes: the **smallest** look that could turn it, not the best study one could imagine.

## 3. When to stop
| Stop | No reason to stop |
|---|---|
| the minimum of part 1 is met for each statement | the number planned is reached and the last sessions still changed the picture |
| what is left would not turn the choice | it says what we hoped for |
| what is left is learned faster by a careful start | the date has come. Then decide **with limits**, and do not call it enough |
| the method cannot answer it: more of the same will not either | everybody agrees, and all of them are alike |

Stopping because the problem is not worth solving is a result.

## 4. Too little time, people or money
**Quick on purpose** makes the question smaller. **Careless** keeps the question and makes the method worse.

| May shrink | Never shrinks |
|---|---|
| the number of questions: one instead of five | the fit between question and method |
| the groups: one, named | the right people: no colleagues in place of users |
| the finish of prototype and report | neutral questions, tasks that do not lead |
| length and number of sessions | consent, safety, data protection |
| the width of the claim | the sentence that says what is not known |

| Situation | Do | Do not |
|---|---|---|
| Decision in three days | own data and earlier studies on day 1, five sessions on the riskiest step on days 2 and 3; decide with limits | a survey without a pilot |
| Hardly anybody can be reached | longer and repeated talks with the few, their documents, people who work with them, marked second-hand; pay well; ask what kept others away | colleagues, invented or simulated users |
| Few figures, rare events | describe each case; say what the number could have missed (`judging-results.md` in the references of `xnm-ux-statistics`) | a percentage, a "trend" |
| The choice is made already | say so. Research can still ask how, for whom, and at what sign to stop | a study "to confirm" |
| Somebody powerful is sure | before the study ask which result would change their mind, and write it down with the limit. None: it is a decision by position, recorded as one | arguing about the sample afterwards |
| Two sides want opposite things | find out whether they differ on **facts** (a study can settle it) or on **aims** (it cannot: name who decides) | a study as referee in a dispute about aims |
| Results come, and the method is suddenly in doubt | test the doubt: how would it have worked, which way does it push? Same severity as for a welcome result | a second study until it fits |

## 5. Deciding while it is open
Usually neither "yes" nor "more research" but a decision with conditions:
```
We do <what> for <whom>, until <date>. It rests on: <statement: level> …
Not known: <…>. If that is wrong: <harm, to whom>
We stop or turn back when: <measure, limit>. Watched by <name>, looked at on <date>
Not covered: <groups, markets, uses>
```
Without a limit, a name and a date it is a yes in disguise. How to write the expectation so that it can fail: `prediction-and-result.md` in the references of `xnm-design-decision-record`.

**Example** (invented). A library app wants to drop the reminder by text message; the notification in the app is to be enough. "Little used" is well shown: 6% of loans. But who are they? Whoever misses the reminder pays a fee, and those without the app have nothing else. So the statement "nobody loses anything" needs strong evidence, and there is none. Not a survey of app users: they are the wrong people. Smallest look: how many of the 6% have never opened the app, one query, and a call to eight of them. **Until then:** drop it only for those who opened the app in the last month and can switch it on again; stop if late returns in this group rise by more than a tenth.

**Sources:** that research is worth something only where it can turn a decision, and more so the likelier and dearer the mistake: Fenwick and others, "Value of Information Analysis for Research Decisions", report 1 of the ISPOR task force, Value in Health (2020). That work calculates it; here it is only a way of asking. The rows, the floor for each, and parts 3 to 5 are our own judgement.

---

## File: `references/including-people.md`

# Research with people who are usually left out

Read when disabled people, older people, people who read with difficulty or people who are unsure with technology should take part, or when a plan leaves them out. How many people and what a sample may say: `choosing-people.md`. Whether a design keeps to the standard: `xnm-accessibility-review`. Children: `xnm-young-users-review`.

## 1. Which of two studies is it?
| | An ordinary study that leaves nobody out | A study about access |
|---|---|---|
| Question | the same as for everybody | where does the way with this aid or this difficulty break? |
| People | some in every round, among the others | several who share a way of using the product, such as a screen reader |
| Before it | the same preparation as for the others | a quick check of the obvious barriers, and repair. Nobody's hour is spent on a missing label that a tool finds |
| May say | what goes wrong for these people too | which barriers there are, for those who took part. Not that the product is accessible |

The first is the default. Once a year with "the disabled users" is no substitute, and "disabled" is not one group: someone who is blind and someone who tires quickly share no barrier. Choose by **how people use the product**: by ear, with enlarged text, with the keyboard or the voice, without sound, with little reading, with a helper. Nobody can cover all of it. Take the ways that this product is likely to fail first, and name the rest as not tested.

Older is not a difficulty in itself. Among people of 75 some do everything online and some nothing: choose by experience, sight, hearing and hands, not by age alone.

## 2. Finding them
- **Ask everybody the same question,** in the screener: "Is any of these difficult for you, even with glasses or a hearing aid: seeing, hearing, moving about, using your hands, remembering or concentrating, reading, speaking?" with *no, some, a lot, cannot do it, rather not say*. Then: "Do you use anything that helps you with a phone or computer?" Many who have a difficulty do not call themselves disabled. **No diagnosis is asked for:** it is not needed, and it is health data. The answers to these two questions can be health data as well: say why you ask, leave them optional, get a separate consent where the law asks for it, have it confirmed by whoever is responsible for data, and delete the answers of people who are not invited.
- **Reading:** do not test it and do not name it as the reason. Ask, for instance, how sure somebody feels filling in forms alone, or who helps with letters. Schooling or income are only rough signs.
- **Where:** organisations of disabled people, libraries, adult education, advice centres, clubs for older people, relatives and helpers. By telephone, on paper and in person. An online panel finds those who already manage online. An organisation that opens a door is paid or thanked too.
- **Time:** allow a month, for rare needs six to eight weeks.
- **Pay** the same as for others, and on top what taking part costs: taxi, helper, interpreter. Ask first in which form: money can affect a benefit.
- **Not enough:** colleagues with a disability for a product they know from inside; the same three testers every time; a helper answering for the person.

## 3. Before the session
One call or message, to everybody: what they use, what they need, how long is comfortable, how they like to be reached. Then plan:

| Way of using | Prepare | In the session |
|---|---|---|
| **By ear** (screen reader) | their own device and settings, at their place or remote; links and consent by email beforehand, in a format their reader can read; a prototype made of pictures says nothing here, it needs real markup | record the reader's voice too; no messages in the chat, they talk over the reader; describe the room and who is in it |
| **Enlarged, strong contrast** | their own screen; paper in large print; light without glare | leave their zoom as it is, also when the layout breaks: that is the finding |
| **Without sound** | ask which: sign language, captions, lip-reading, writing. Book the interpreter early, send them the script and the names, plan breaks or two of them | look at and speak to the person, not the interpreter; one speaks at a time; nobody can watch a screen and an interpreter at once, so wait |
| **Hands, movement** | step-free way, table that fits a wheelchair, their own switch, keyboard or voice | do not take the mouse; tiring is an observation |
| **Memory, attention, learning** | plain words, pictures, the plan sent before; fewer tasks, cut into parts; a card for "found it" and "I am stuck" | say and show each task; repeat it as often as wanted; breaks; time with no task is often the richest |
| **Little reading** | a familiar place, somebody they know who may introduce you; the way they really go online, often a phone with little data | read everything aloud, for all participants alike; "What would you tell a friend this says?" and "What would you do now?" show more than "Is it clear?" |
| **Unsure with technology** | in person; by telephone for a talk, not for a test | long start, no hurry, glasses at hand; "the page is being tested, not you" |

Double the time for setting up, leave an hour between sessions, pilot with **one person who uses the same aid**. A session may be split in two.

## 4. Consent
Information that somebody cannot read is no information. Large print, a file for the screen reader, easy words with pictures, read aloud, a spoken yes on the recording. Let the person say in their own words what will happen; explain again what was missed. A difficulty does not mean that somebody cannot decide. If that is truly in doubt, ask the person **and** whoever is responsible for them, and settle the rules of the country and of ethics review before inviting anyone. Consent form: `study-kit.md`.

## 5. In the session
- Ask before helping, and do not guess what somebody can do. "See you later" is fine. Use the word the person uses for themselves.
- A helper may assist with speech, hands or calm. Agree at the start that the person answers; write down what the helper did.
- **Thinking aloud** competes with a screen reader, with an interpreter and with concentration. Choose: speak at pauses, or do the task first and talk it through afterwards. In one comparison with 8 blind and 8 sighted people, talking afterwards showed more problems and was more tiring.
- An aid that fails is first of all a cause to look into. Note device, browser, aid with version, own settings, and how practised the person is.
- Pain, tiredness or shame: pause, offer to stop, full pay.

## 6. What it shows
- **One cause or several:** the product, the browser, the aid, or a way of working the person did not know. Say which it was and how you know; a second person with the same aid, or a look at the code, tells them apart. A problem that everybody has is a problem of the design and not "of the blind participant".
- **One person who is shut out is a finding,** with "1 of 1 who used a screen reader". It is not averaged away by those without the difficulty, and it is not "blind users cannot".
- **Times are not pooled and not compared** between people with and without an aid. Compare the same person on two versions, or look at done, done with help, shut out.
- **Tests with people do not replace the check against the standard,** nor the other way round.
- **Privacy:** in a small group, an aid plus a town plus an age is a name. Report the way of using, not the condition. Needs and difficulties are kept apart from the notes and deleted early.

## 7. Other methods
| Method | Watch |
|---|---|
| Survey | try the form with keyboard and reader; no grids, sliders or dragging; offer telephone or paper, and note who used which |
| Diary | spoken entries, photographs, a short call instead of writing |
| Card sort, tree test, first click | many tools rely on dragging or on a picture: sort real cards, or read the choices aloud |
| Analytics | use of an aid is mostly not visible there, and must not be guessed |

## 8. Nobody can be reached
Say so, and what therefore stays unknown. Check against the standard, talk to somebody who teaches or supports these people, and mark both as second-hand. **Not:** colleagues with a blindfold (such exercises leave out the skill people have built up over years, and raised pity more than understanding), or an invented participant.

**Weak and strong:** "Tested with 6 users, all fine" · "6 people, two with enlarged text, one of them over 70; nobody used a screen reader or a keyboard alone. For them nothing is shown."

**Sources:** sessions, own aids, consent, lead times, access needs: GOV.UK Service Manual, "Running research sessions with disabled people", "Finding participants for user research" and "Getting informed consent for user research", and the GDS user research blog, "Conducting remote research with people with access needs" (2020). Causes of a problem, check first, no general statement from a few: W3C WAI, "Involving Users in Evaluating Web Accessibility". Older people: Megan Chan, "Usability Testing with Older Adults", Nielsen Norman Group (2023). Little reading: "Health Literacy Online", US Office of Disease Prevention and Health Promotion (2016). An hour between sessions, room, small tasks: Peter McNally, Smashing Magazine (2018). Cards and easy words: dxw, "Including people with learning disabilities in research" (2019). Asking about difficulties: after the Washington Group Short Set, shortened and changed here, so its figures must not be compared with ours. Thinking aloud: Savva, Petrie and Power, INTERACT (2015). Blindfolds: Nario-Redmond and others, Rehabilitation Psychology (2017), read through its press release. Working with interpreters, the table by way of using and the rule on times are common practice or our own judgement.

---

## File: `references/market-studies.md`

# Studies about a market, a concept's place, a brand

Read when the question is larger than one feature. First the decision, then the study; one study seldom serves two rows.

| Question | Study | People | Gives | Does not give |
|---|---|---|---|---|
| What is out there, who offers what | look at the landscape | none: public sources, dated | offers, prices, gaps in supply | whether anybody needs the gap |
| How large is it | registers, statistics, own data, sizing | none, or a short count | a range with its assumptions | what people want. Interviews cannot answer this |
| Who does this, how often, with what, what do they think of it | usage and attitudes | many, chosen with care | shares, occasions, what is used today | why |
| Which groups exist | talks first to find what divides, then many to size the groups | few, then many | groups by need or behaviour | groups that stay true for ever |
| What is hard, what do they do instead | needs | few and different | difficulties, ways round | how common |
| Which need first | importance and how well it is met today, for needs that were found before: `opportunity-score.md` in the references of `xnm-persona-jtbd`; many items against each other: `maxdiff.md` in the references of `xnm-survey-design` | many | an order | needs nobody listed |
| Is this idea understood, does it matter | concept test: `concept-test.md` | few, or many to compare | what is unclear, for whom it matters | sales |
| How are we seen | brand study, below | many; users and non-users apart | known, associated with, considered | the reason for a change |
| How does it go after the start | use, support, short questions in place, talks with those who stopped | users and leavers | where it fails to keep its promise | the market |

**Who buys, who uses, who influences** may be three samples. A study of present customers cannot show why others stay away.

Regions differ in means of payment, trust, devices, law, language and in how freely people say no. Compare countries only with questions tried out in each, and look at behaviour beside ratings.

## Sources without people
Date, who made it and why, how they counted, what the words mean there. Two reports quoting one source are one source. A forecast is a forecast of its author. Pages that sell something are evidence of what is claimed.

## How a brand stands
| Ask | In this order | Mind |
|---|---|---|
| comes to mind | "Which … do you know?" without a list | before any name is shown |
| known when shown | list, order changed, one invented name in it | the invented one shows how freely people tick |
| what one thinks of | open, then statements for all brands alike | the same statements for rivals |
| would consider, prefers | among those who are in the market | few of them: say how many |
| satisfied, trusts, stays | only from people with experience; staying from behaviour | ask what the trust is about |

**Does the product say the same as the brand?** Take each promise and look where it is kept or broken: first use, words, errors, waiting, help by a person, the bill, leaving, access for all, other languages. From screens alone one can judge whether they fit each other. **How the brand stands in people's heads is not visible in a screen.**

**Over time** only what was asked alike: same questions and order, same way of choosing people, same moment, same place. A street survey one year and a mail to members the next are two studies, not a rise. If the way has to change, hold both once side by side.

**And the reason?** Between two waves more happened than our redesign: campaigns, prices, a rival's failure, the season. Say "after", not "because of". Nearer to a reason: a group that did not get the change, or a start region by region.

---

## File: `references/method-choice.md`

# Choosing a method

Read with `xnm-discovery-plan`. Go through the four steps; most cases are decided after the second.

## 1. What kind of answer is needed?
| The question asks | Needed | First choice | Not enough alone |
|---|---|---|---|
| What happens, where, how often, in the live product | recorded behaviour | `xnm-behavior-analytics-review` | asking people |
| Why, what it is like, what they try to do | people telling a real, recent case | `xnm-user-interviews` | a survey, analytics |
| How it is really done, with what tools, interruptions, people | seeing it where it happens | contextual inquiry (watch, and ask while they work): `contextual-inquiry.md` in the references of `xnm-user-interviews` | an interview in a meeting room |
| How practised people judge a difficult case | one hard case, taken apart turn by turn | `expert-decisions.md` in the references of `xnm-user-interviews` | "how do you decide?" |
| Why people changed to a product, or left it | one real change, told from the first thought on | switch interview: `switch-interview.md` in the references of `xnm-persona-jtbd` | a list of reasons to tick |
| Which of many things matter most to people | a forced choice from many | MaxDiff: `maxdiff.md` in the references of `xnm-survey-design` | rating each one: all are important |
| Which needs are important and badly served | importance and satisfaction from many | `opportunity-score.md` in the references of `xnm-persona-jtbd`, after interviews | the loudest wishes |
| How a group speaks about it: words, norms, where they disagree | people talking with each other | focus group, 5 to 8 people who are alike, several groups: `focus-groups.md` in the references of `xnm-user-interviews` | single interviews: they miss what is said only among others. A group in turn shows neither what each person does nor how many think so (count groups, not heads), and is wrong where being heard by the others can harm somebody, or where a boss sits in |
| How it develops over days or weeks | entries close to the moment | `xnm-diary-study` | one interview: memory tidies up |
| How many think, know, own, prefer | an answer from many, chosen with care | `xnm-survey-design` | ten interviews |
| Can they use it, where does it go wrong | people doing tasks | `xnm-usability-test-plan`, qualitative | their opinion, expert opinion |
| How well, against a target or another version | the same, measured, more people | `xnm-usability-test-plan`, quantitative, with `xnm-ux-statistics` | five sessions |
| Is the idea understood and wanted, before it is built | concept test: show it, let them explain it back, ask about their last real case and what they would give up; `concept-test.md` | interviews with a sketch | "would you use this?" |
| How large, which groups, how is the brand seen | `market-studies.md` | registers and own data first | interviews |
| Which of two or three designs, and why | comparative test, order changed from person to person | `xnm-usability-test-plan` | a vote |
| Did this change cause that | an experiment | `xnm-ab-test-plan` | before and after |
| How people group and name things | `xnm-card-sorting` | | the team's own logic |
| Do they find it in this structure | `xnm-tree-testing` | | card sorting |
| Do they start in the right place on this screen | one click on a picture | `first-click.md` in the references of `xnm-usability-test-plan` | the whole way to the end |
| How they believe it works | mental model: let them explain, draw, predict what happens next | interviews with tasks | asking "is it clear?" |
| Can a newcomer work it out step by step; how long for an expert | `xnm-cognitive-walkthrough-goms`. GOMS only for practised, error-free routine | no users needed | proof about real people |
| How others solve it | `xnm-design-benchmark-research` | | whether it works for your users |

Terms that help: **exploring** (what is the problem) or **evaluating** (is this right); **said** or **done**; **few and deep** or **many and countable**. If a question needs both, split it: two questions, two methods, in an order in which the first makes the second smaller: `combining-studies.md`.

## 2. What is there already?
Logs, tickets, search words, sales calls, an old study, a colleague at the counter. An hour with them often answers the "where" and "how many" and leaves one "why". Check date, version and who is missing. Say which part of the question is then settled.

## 3. What do the limits allow?
| If | Then |
|---|---|
| Two or three days | Five or six short sessions with the right people, or existing data. Not a survey that nobody has piloted |
| Few people exist or can be reached (specialists, a rare condition) | Longer sessions, several contacts with the same people, people who work with them as second-hand source, marked so |
| No access to users | Say what cannot be learned. Support staff, logs, an expert walkthrough: hypotheses, not findings. Never invented users: in comparisons by Nielsen Norman Group answers made by AI were too favourable, shallow and too much alike, and showed differences between groups that people did not have |
| Only a sketch | Test understanding and order, not speed or taste |
| A realistic prototype | Tasks from start to end |
| Live product | Real behaviour first, then sessions on the step where it breaks |
| A mistake can hurt, exclude or cost much | More direct evidence, more varied people, a second method that does not share the weakness of the first |
| Easy to undo, cheap to build | Try it with a few, watch, take it back if wrong. A study may cost more than the mistake: `enough-evidence.md` |
| Sensitive topic | One to one is the safe start, their choice of place and channel, support ready. A group only of people who share the experience, and never where being heard by the others can harm somebody: `focus-groups.md` part 1 |

## 4. How to hold it
| Choice | Take the first when | The second when |
|---|---|---|
| Moderated or not | reasons matter, the prototype is rough, the topic is sensitive | the task is clear, many people, own time |
| Remote or in person | people are far apart, screens only | hands, paper, space, other people matter; connection or skill is a hurdle |
| In the field or controlled | the surroundings shape it | versions must be compared fairly |
| Once or over time | a state | learning, habits, wear |

Access for all: a way to take part without a camera, without fast internet, with a screen reader or a helper, in their language, outside working hours; travel paid. A panel or tool that shuts people out is a sampling fault. How to do it: `including-people.md`.

## How many people?
To understand, no number is a rule; to measure, it is calculated from what must be told apart. Ways to choose people, how many, and what each allows one to say: `choosing-people.md`.

## What to hand over
1. The way to go. 2. Why it fits this question. 3. The runner-up, and what would make it better. 4. What each costs in time and people, as far as known. 5. What it cannot show. 6. Whom to recruit, how, and who would be missed. 7. What to prepare. 8. How the material will be analysed, and which result leads to which decision.

---

## File: `references/opportunity-tree.md`

# From an outcome to the next thing to find out

Read with `xnm-discovery-plan` when somebody asks what to research next, when several needs and ideas compete, or for an opportunity solution tree. The tree is the one of Teresa Torres; the order of what to find out next is ours.

## The tree
| Level | Is | Is not | Comes from |
|---|---|---|---|
| **Outcome** (one) | something people do or feel in the product that the team can move: "more visits end with the tool in hand" | income or churn, too far away; the use of one feature, too narrow | the strategy; from a business goal to it: `xnm-ux-metrics-heart` |
| **Opportunity** | a need, a difficulty or a wish, in the words of the people: "I cannot be sure that the tool is there" | a feature. Test: is there more than one way to meet it? | stories about real cases. Tickets and data say where to ask |
| **Solution** | one way to meet this opportunity | an answer to the whole tree | `xnm-ideation` |
| **Assumption** | what has to be true for the solution to work, as a sentence that can be wrong: "volunteers note every return on the same day" | "users will like it" | see below |
| **Test** | the smallest look that can show the assumption wrong | a test of the whole idea | the method that fits: `method-choice.md` |

Needs that already have an ID (`ND-`) stand on the level of opportunities and keep it; they are not written again as `OP-`.

A child is a part of its parent: whoever solves it has solved a piece of the one above. Opportunities on one level do not overlap; the steps of what people go through are a good first level. Two parents fit: the wording is too wide.

## Build it from what is there
1. Take the outcome. Several: ask which one counts now, one tree for each. None: propose one from the material, marked as assumed.
2. Take opportunities from insights and needs that exist, with their IDs. Do not think any up: a branch nobody spoke about is an empty place and gets a question, not a text. **Three or four stories are enough for a rough first tree;** it changes with each further one.
3. Choose **one** opportunity to work on: how many have it and how often, how much it matters to them and how badly it is met today, what it means for the position and the aims of the business. Effort does not count yet. Side by side and in words; a rank with numbers: `xnm-prioritization`.
4. Look for about three solutions for this one, not for the others. "Is this idea good?" has no answer by itself; "which of these three?" has.
5. For each solution write the assumptions. Go through its steps and ask at each: do they **want** it, can they **use** it, can we **build** and run it, does it **pay**, could it **harm** somebody? Then imagine that it failed, and say why.

Existing requirements and features may be hung in afterwards. What finds no place serves another outcome or none, and that is worth saying.

## What to find out next
Not the longest list of questions but the place where an answer changes most. In this order:

| | Place in the tree | Why first | Smallest look |
|---|---|---|---|
| 1 | an assumption on which the chosen solution falls, or which could harm somebody, and nobody has looked | everything built on it would be lost | often an hour with what exists: data, tickets, a call; then a small prototype task, one question at the right moment, a trial by engineering |
| 2 | an opportunity without evidence, or from one voice, that much hangs on | perhaps the wrong problem | stories from three or four people who had the case lately |
| 3 | only one solution, or a solution whose assumptions nobody has named | nothing to compare, risk not seen | think, not research |
| 4 | an assumption nobody knows the weight of | | ask: what happens if this is wrong? |
| – | what is known well enough, or would change nothing | | leave it, and say so |

- **Say before looking what counts as yes**, such as "at least 7 of 10 lists complete the same day", and what is done in either case. If both lead to the same step, skip it.
- An assumption that several solutions share comes before one that only one has.
- A failed test ends an assumption, not the need. Change the solution or take the next.
- One look decides little that is costly. How sure it makes you: `xnm-research-review`.
- Then choose: go on with one, think of others, or take another opportunity. Stop looking when what remains is cheap to undo; the rest is learned with a prediction after the release (`prediction-and-result.md` in the references of `xnm-design-decision-record`).

## With files of the project
Kind `items` of `xnm-research-repository`: ID, type (outcome, opportunity, solution, assumption, test), statement, `Parent` (place in the tree), `Based on` (evidence, for opportunities), `Confidence`, `If wrong` (sinks it · hurts · little). `research_book.py tree <files>` prints the tree and the thin places in the order above; `--mermaid tree.md` draws it. It sees what is missing, not whether an opportunity is well worded or in the right place. IDs of the project stay; new ones `OC-`, `OP-`, `SO-`, `AS-`. Without files: an indented list in the answer.

## Answer
Asked what to research next: **one** thing, why this one, the smallest way, what counts as yes and what follows; then at most two that come after, and what need not be researched. The tree below, only the branch in question, the others by name. The whole tree when it is asked for.

**Example** (invented). "Find out first whether volunteers note returns on the same day (AS-01). The time stamp promises what the shelf holds; if the lists are filled in on Fridays, it makes things worse. An hour is enough: compare last week's list with the shelf. At least 9 of 10 right: try the time stamp with one shelf. Fewer: look at reserving (SO-02), which does not need it. You need not ask again whether people ring first; six of eight told you."
```
outcome      More visits end with the tool in hand
  opportunity  I cannot be sure that the tool is there   (IN-07, 6 of 8, moderate)
    solution     Show when a tool was last checked
      assumption   Volunteers note returns the same day   nobody has looked · sinks it   ← first
    solution     Reserve for two hours
      assumption   People come when they have reserved   nobody has looked · hurts
    solution     A photo of the shelf every morning
  opportunity  I do not know which tool I need   (one voice, P3)
```

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Outcome | "More revenue" · "80% use the filter" | "People find a tool that fits on the first visit" |
| Opportunity | "Add reminders" | "I forget when it has to be back" |
| Assumption | "Users want it" | "People who are late would have come if they had known the day" |
| Next research | "Interviews, a survey and a usability test" | "Look at last week's list. One hour" |
| Tree | forty boxes, filled in one afternoon by the team | six, each with an ID, and two empty places with a question |

## Where this comes from
Teresa Torres, producttalk.org: "Opportunity Solution Trees" (2023), "Assumption Testing" (2023), which names the five kinds of assumptions and uses the map of importance and evidence of David Bland, and "How Compare and Contrast Decisions Lead to Better Product Outcomes" (2017). She takes opportunities from interviews about real cases, works on one at a time and compares three solutions. The order of thin places, the words for "if wrong" and the link to a prediction are our own arrangement.

---

## File: `references/plan-check.md`

# Checking a research plan, a guide or a questionnaire

Read with `xnm-discovery-plan`. Interview questions in detail: rules INT of `xnm-user-interviews`; survey questions: rules SUR of `xnm-survey-design`; test tasks: `xnm-usability-test-plan`.

## Order
1. **Does it hang together?** Decision → question → method → people → what is asked → how it is analysed. The first broken link is the main finding. A perfect guide for a question the method cannot answer is still the wrong study.
2. **What was said to be fixed** (budget, date, number of people) stays; work inside it.
3. **Read every item** against the table below. Give each fault once, with the words that show it, what it does to the result, and the corrected wording.
4. **Leave the rest alone.** Name in one line what is right and was not touched. Suggestions that would only be nice are marked optional, at most three. If there is no fault that matters: "You can run this as it is."

A warm-up question may be closed. An open question about the last time is not leading because it names the topic. A small sample is no fault in a study that wants to understand. A known limit that the plan itself states is not a finding.

## What goes wrong
| Fault | Looks like | Repair |
|---|---|---|
| Leading | "How much did it help you?" | "What was it like?" |
| Loaded words | "the annoying form", "our improved search" | neutral name |
| Two in one | "fast and easy" | two items |
| Solution in the question | "Would a reminder help?" | "What happened the last time you forgot?" |
| Guess about the future | "Would you pay for…" | what they paid, did or gave up last time. A price study may ask it to compare groups or packages, never as a forecast (`price-and-unit.md` of `xnm-ux-strategy`) |
| Priming | the concept, the brand or the problem is named before the open questions | open questions first, the concept last |
| Order | the same version always first; the general rating after a list of complaints | change the order; general before particular |
| Wish to please | "Do you check your data regularly?"; the maker of the design asks; the boss listens | normalise ("some people do, others never get to it"), ask for the last case, neutral person (a test for faults in a draft: `research-programme.md`) |
| Memory | "How often last year?" | the last time; a short recent period; a diary or the logs |
| Choice of people | only customers, only a newsletter, friends of the team, volunteers with strong views | say who is missing; a second way to reach them |
| Only those who stayed | asking present users why people leave | people who left, or stopped half-way |
| Screener that gives itself away | "Do you often shop online?" | recent behaviour among several options |
| Hunting for a yes | "to confirm that…", no result that would count against it | write down beforehand what would show the idea wrong |
| Culture and language | scales, examples, politeness or family names that hold in one country only; translated word for word | somebody from there reads it; pilot in that language |
| Shut out | app or video only, small print, working hours, no helper, one language | another way to take part: `including-people.md` |
| Comparison of scores | groups, countries or languages to be ranked by a score, with no word on whether the scale works alike in them | `measurement.md` in the references of `xnm-survey-design` |
| Scale | unbalanced, no "does not apply", agreement with statements all in one direction | balanced, complete, mixed |
| No pilot | first session is the real one | one run with somebody from outside |
| No plan for the answers | "we will look at it then" | which question is answered by what, what counts as enough |
| Consent and data | recording without asking, no word on who sees it, how long it is kept, how to stop; more data than needed | say it in plain words before the start; leave out what no question needs; sensitive topics late and skippable. What the law asks is for the responsible person to confirm |
| Promise too large | "representative", "prove", "all users" from a few | what it can show |

The same faults seen from the side of the results, with signs and checks for eight biases: `biases.md` in the references of `xnm-research-review`. If the maker of the design will also hold the study and judge it, the plan says who else reads the material.

## How to answer
The verdict first: run it · run it after these corrections · this study cannot answer the question, do this instead. Then the faults in the order of what they do to the result:

`| # | Where | What is wrong | What it does to the result | Instead |`

Then the unchanged parts in one line. A corrected version of the whole only if asked for, or if more than about a third of the items change; changed lines are marked.

---

## File: `references/pre-mortem.md`

# It has failed. Why?

Read for a pre-mortem of a feature, a release, a study or a plan, before the work begins and while it can still change. A choice of direction: `strategic-choice.md` in the references of `xnm-ux-strategy`. States and errors inside a flow: `xnm-abnormal-case-finder`.

"What could go wrong?" brings polite doubts. "It is <date>, and it **has** failed: what happened?" allows people to say what they keep to themselves.

1. **Say what failed means here,** with a day: "Three months after the start, four of five have gone back to the old way." Missed, harmful and successful with the wrong people are three different failures.
2. **Everybody writes alone first,** five minutes, reasons as events: "support was told on the day itself", not "communication". Then in turn, one each, until none is left. The one responsible speaks first about their own plan; no defence.
3. **Look where nobody looked:** they do not want it · cannot use it · it does not run or is late · it does not pay, or is not allowed · it harms somebody · nobody was told, trained or answerable · something outside changed.
4. **Sort in words,** no points multiplied:

| | Means | Then |
|---|---|---|
| **Brings it down, and likely or unknown** | the plan does not survive it | change the plan, or find out first |
| **Brings it down, unlikely** | | a sign to watch, and what is done then |
| **Loud, and small** | much spoken of, little harm | say so, leave it |
| **Not said aloud** | known to all, on no list | on the list, with somebody who takes it up |

5. **At most five are taken on.** Each: cause · **earliest sign**, and where one would see it · what changes in the plan **now** · who · by when. A worry without a change is not finished. Danger to people, rights or money of others is taken on whatever its number.
6. Look again half-way: which signs are there?

**Done by an assistant alone** it is a list of guesses from the material: call it that, name for each what in the material points to it, and what only the team can know. It does not replace the round.

```
Failed means: … · on: …
| Cause (what happened) | Points to it | Earliest sign | Change in the plan now | Who, until |
Left alone, and why · not known
```

**Sources:** the round, the order and the failure taken as given: Gary Klein, "Performing a Project Premortem" (Harvard Business Review, 2007). The 30% often quoted from there goes back to a study of 1989 on explaining events; it is no promise for projects. The seven places, the table and the limit of five are ours.

---

## File: `references/research-programme.md`

# Which research first, and who does it

Read with `xnm-discovery-plan` when several teams or questions compete for research, when a research roadmap is wanted, when contact with users is to become regular, or when people who are not researchers want to do studies. One product with one goal: `opportunity-tree.md`. How sure a single decision has to be: `enough-evidence.md`.

## 1. From requests to questions
Requests arrive as methods ("we need a survey"). Turn each into one line: **decision · who takes it · by when · what they would do if the answer were the opposite · what is known already.** Then:
- known already: give the answer (`xnm-research-repository`), check its age, done;
- no decision, or it is taken: back to whoever asked, with that reason;
- the same gap behind several requests: one question, all of them named.

## 2. The order
Compare in words, side by side. No points: they hide that harm and convenience are not of one kind.

| | What to do about the problem is fairly clear | It is unclear |
|---|---|---|
| **Being wrong is cheap** | build, measure, no study | a quick look, or somebody from the team with help |
| **Being wrong is dear** | test the solution early and more than once | research first; the researcher's time belongs here |

Within a field, in this order:
1. somebody could be harmed or shut out, and nobody has looked;
2. several decisions wait for the same answer;
3. the decision falls soon **and** the answer can still come in time. Too late for it: do not start, say what goes unexamined;
4. the answer will hold for long (how people work, what they need) before one that ends with the next release.

- What rests on another answer comes after it: no test of details before the need is shown.
- Loudness, rank and the date of the request are no reasons. Say openly what was not taken, and what is decided there without research.
- Keep a fixed part of the time for a question nobody asked for. A programme made only of requests never finds the group no team is thinking of.

## 3. A roadmap of questions
| Question | Decision, owner, date | Known, how sure | Way, smallest | Who does it | State |
|---|---|---|---|---|---|

Three columns of time are enough: now, next, later. Under "later" stands no method; it depends on what comes first. Look at it again when a result, a date or the strategy changes. Finished means: the decision was taken with it, or somebody said why not.

## 4. Regular contact with users
A few conversations every week or two keep a team near real life and catch changes early. **Good for** open questions, first looks at drafts, noticing something new. **Not for** shares, comparisons, a verdict on a release, or a hard question in small slices.

What goes wrong, and the remedy:
- **always the same friendly customers:** change who is invited; each month somebody who left, who is new, who has difficulties;
- **every talk about our idea:** first their last real case, then the draft;
- **the last talk steers the week:** nothing is changed on one voice, unless it shows harm; read the notes together every four to six weeks (`xnm-qualitative-analysis`);
- **asked too often:** one list of who was asked when, for all teams.

## 5. Who may do what
It depends on what a mistake would do and whether anybody would notice it, not on the job title.

| Study | Who | Support |
|---|---|---|
| Short usability test of a draft, open talks about a last case | anybody, once trained and watched in a first session | script to start from, somebody to ask |
| Interviews that carry a larger decision, a survey, a card sort or tree test | team member and researcher together | the researcher sees plan and questions before, and conclusions after |
| Choice of method, measured comparison, experiment, scales, joining several studies, new markets | researcher or analyst | a second reader for costly decisions |
| Children, illness, debts, violence, people who depend on us, risk of harm | experienced researcher, with whoever is responsible for protection and data | rules agreed before anybody is invited |

- The maker of a design may hold a usability test that looks for faults in a draft, says so, and does not read the notes alone. A concept test or a comparison is held by somebody else.
- Errors of a beginner that nobody sees in the report: leading questions, the wrong people, the first idea confirmed. So look at the plan and at two recordings, not at the slides.
- A researcher who only approves plans becomes a bottleneck. Lower rows are checked by sample.

## 6. Three short looks at quality
| When | Look | With |
|---|---|---|
| before the first invitation | does the chain hold: decision, question, method, people, analysis? | `plan-check.md` |
| after the first session or the first answers | does it bring what is needed, was anybody led? | `during-the-study.md` in the references of `xnm-user-interviews` |
| before anybody decides on it | does the evidence carry the statement, for this decision? | `xnm-research-review` |

The same for everybody: names of files and IDs, consent, where results are kept, when raw material is deleted. **Not** the same: guides, methods, length of a report.

**Is the programme any good?** Which decisions went another way because of it, which predictions held, what was decided without looking and went wrong. The number of studies or conversations says how busy people were.

**Sources:** clearness of the problem against risk: Jeanette Fuccella, a matrix for prioritising research (2021), read through a summary by Ananda Nadya (UX Collective, 2022), changed here. Simple tests for trained team members, choice of method and figures for the experienced, coaching: Kara Pernice, "Democratize User Research in 5 Steps", Nielsen Norman Group (2022). The order within a field, the four rows of part 5, the looks at quality and the rhythm are our own judgement.

---

## File: `references/study-kit.md`

# The study kit: every file a study needs, from one description

Read with `xnm-discovery-plan` when somebody wants to run a study and needs the material: "prepare the interviews", "make the files", "write the consent form and the invitations". The result is a folder of Word and Excel files that share their IDs, so that the analysis can join them.

| File | For |
|---|---|
| `1-plan.docx` | The team: decision, research questions, which question asks what, method and its limits, participants, screener, sessions, roles, last checks |
| `2-guide.docx` | Whoever leads: opening, topics with probes, tasks with their rules, close |
| `3-messages.docx` | Participants: invitation, confirmation, reminder, thanks, "not this time" |
| `4-consent.docx` | Participants: information and a separate choice for taking part, recording, quoting, observers, an AI service |
| `5-task-cards.docx` | Participants, only with tasks: one card a page, without the rule for success |
| `6-observers.docx` | Colleagues who watch: what to do, what not, a sheet for notes |
| `study-book.xlsx` | The team: participants as codes, sessions, notes, coverage, questions, a few lines after each session |
| `contacts-keep-apart/contacts.xlsx` | The one place that joins codes and names. Kept elsewhere, seen by as few as possible |

## Steps
1. **Take what is there.** Goal, plan, guide, earlier studies. A study that has no decision or no research question yet: steps 1 to 5 of the skill first, on one page.
2. **Ask once, in one message,** only for what changes the material and cannot be assumed: who decides what and by when; whom to ask; how it takes place and how long; what is recorded; and for the consent form: who is responsible and can be written to, how long data is kept and where, which services handle it, and whether an AI service will. Offer a suggestion for each. No answer: go on and leave the place open.
3. **Write the content** with the skill that holds the method: questions and screener with `xnm-user-interviews`, tasks with `xnm-usability-test-plan`, a visit on site with its `contextual-inquiry.md`. Check it with `plan-check.md`: does every research question have something that asks it, and does each question serve one?
4. **Describe the study** in `study.json`. `python scripts/study_kit.py example` prints a pattern with every field.
   - IDs: `Q1` research question, `I1` interview question, `T1` task, `S1` screener, `A` group. The script gives participants `P01`, sessions `SES-01`, evidence `EV-001`. They stay the same to the end of the study. A second study in the same project counts on, since two people with one code would be counted as one: `"id": "ST-02"`, `"first_participant": 7`, `"first_evidence": 201`.
   - `topic_for_people` is what participants read. It names the subject in their words and gives away neither the suspicion nor the answer hoped for.
   - What nobody said stays empty. The script writes "[to fill: …]" in yellow. An address, an amount, a date for deletion or a legal ground is **never** filled in from what seems likely.
5. **Language.** Participants read their own. `python scripts/study_kit.py labels` prints every fixed text; translate them, keep the parts in braces, put them under `labels`. The consent form and the messages are read by somebody who speaks the language before they go out.
6. **Make it:** `python scripts/study_kit.py make study.json <new folder>`. It writes into a new folder only and lists what is still open.
7. **Hand over** in a few lines: the folder, what is open and who can fill it, what was assumed, and what comes next: legal check, pilot, first invitation.

Without Python: give the texts of the files one after another, as tables to paste, with the same IDs, and say that no files were made. A survey, a diary or a card sort has other material; plan, messages, consent and participants can still be used.

## The consent form
**It is a draft and no legal advice.** Its first line says that nobody has checked it. Only a person deletes that line, after a lawyer or the data protection officer has read the form for the countries concerned. Never call it "compliant".

- Read before the session, not at its beginning; explained again at the start in two sentences; asked again at the end, since only then people know what they said.
- Each choice by itself. Somebody may take part and refuse the recording: then notes only. A refusal of observers or of the AI service is entered in the study book and kept to.
- Other ways to agree: read aloud with a spoken yes that is recorded, large print, a helper of their choice. What to prepare for whom: `including-people.md`.
- Minors, and people who cannot decide alone, need a form of their own and the agreement of a parent or guardian. Employees whose boss invites them can hardly refuse: say to both sides that the boss does not learn who took part or said no.
- Somebody withdraws: status "withdrawn" in the study book, then recording, transcript, notes and contact are deleted. The code is not used again. Quotations already taken into a repository or a report: what happens to them stands in the form, and is done (REPO-02 of `xnm-research-repository`).
- The incentive is paid also to those who stop early. It is told as an amount in the invitation, not as a surprise.

## During and after
`python scripts/study_kit.py status study-book.xlsx` shows after each session who has spoken about what, what is thin, and what does not join. What to do with it: `during-the-study.md` in the references of `xnm-user-interviews`. Preparing recordings: `transcripts.md` in the references of `xnm-qualitative-analysis`. The notes sheet, saved as CSV, is an evidence register for that skill. Where the project keeps its research, `research_book.py check study-book.xlsx` (scripts of `xnm-research-repository`) reads the notes as evidence, with the study as their source, and leaves the other sheets alone; an insight names their `EV-` IDs.

**Sources:** what participants are told, separate records, withdrawal, other ways to agree: GOV.UK Service Manual, "Getting informed consent for user research" and "Managing user research data and participant privacy". What observers do and leave: Susan Farrell, "Observer Guidelines for Usability Research", Nielsen Norman Group (2016). The files and IDs are our own.

---

## File: `scripts/study_kit.py`

```python
#!/usr/bin/env python3
"""Make the files a study needs (Word and Excel) from one description. Standard library only, no network.

  python study_kit.py example                               an invented description, as a pattern for study.json
  python study_kit.py labels                                every fixed text, to be translated and put under "labels" in study.json
  python study_kit.py make study.json <new folder>          writes the kit; an existing folder is refused unless it is empty
  python study_kit.py status <folder>/study-book.xlsx       during the study: who has spoken about what, what is thin, what does not join

What is not known stays visible as [to fill: ...] and is listed at the end. Nothing is made up.
IDs join the files: Q1 research question, I1 interview question, T1 task, S1 question of the screener, P01 participant, SES-01 session, EV-001 piece of evidence.
Names and addresses stand only in contacts.xlsx, in a folder of its own.
What "status" cannot see: whether an answer was good, or whether two people meant the same.
Exit code: 0 done, 1 status found something that does not join, 2 wrong call or unusable input.
"""
import argparse, json, pathlib, re, sys, zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

EXAMPLE = {
    "id": "ST-01", "first_participant": 1, "first_evidence": 1, "title": "How small teams plan their week (invented example)", "date": "2026-03-02", "language": "en",
    "method": "Interviews, 45 minutes, one to one", "why_method": "The question is how people do it today and why; nobody has seen it yet.",
    "cannot_show": "How many teams do it this way.",
    "decision": "Whether the next release helps with planning or with changes during the week", "decided_by": "Product lead, 30 March",
    "topic_for_people": "how you plan work with your team", "minutes": 45, "place": "Video call", "incentive": "",
    "organisation": "Example Ltd", "researcher": "", "contact": "", "complaints": "", "recorded": "sound and screen", "observed_by": "up to two colleagues of the researcher",
    "seen_by": "the research team", "kept_until": "", "quotes_after": "", "kept_where": "", "tools": "", "ai_tool": "", "travels_abroad": "",
    "questions": [{"id": "Q1", "text": "How do team leads decide what is done each week?", "if_yes": "", "if_no": ""}, {"id": "Q2", "text": "Where does the plan break, and what do they do then?"}],
    "groups": [{"id": "A", "name": "Leads of 3 to 15 people", "people": 6, "must": "Planned work for others in the last month", "must_not": "Works in software design"}],
    "screener": [{"id": "S1", "text": "When did you last plan work for other people?", "options": ["This week", "This month", "Longer ago", "Never"], "keep": "This week, This month"}],
    "topics": [{"title": "The last time you planned", "minutes": 15, "ask": [
        {"id": "I1", "text": "Think of the last time you planned the week. Walk me through it.", "probes": ["Who else was there?", "What took longest?"], "for": ["Q1"]},
        {"id": "I2", "text": "Tell me about a week that did not go to plan.", "probes": ["What did you do first?"], "for": ["Q2"]}]}],
    "tasks": [], "sessions": [{"date": "2026-03-09", "time": "10:00"}], "labels": {}}
TASK = {"id": "T1", "title": "", "text": "", "start": "", "done_when": "", "stop_when": "", "for": ["Q1"]}

L = {
    "to_fill": "to fill", "draft": "Draft. Read it through before you use it.",
    "f_plan": "Research plan", "f_guide": "Guide for the session", "f_messages": "Messages to participants", "f_consent": "Information and consent", "f_cards": "Task cards",
    "f_observer": "For observers",
    "decision": "Decision", "decided_by": "Decided by, and when", "method": "Method", "why_method": "Why this one", "cannot_show": "What it cannot show", "place": "Place", "minutes": "Minutes",
    "questions": "Research questions", "if_yes": "If we see this", "if_no": "If we do not", "people": "People", "group": "Group", "number": "Number", "must": "Must", "must_not": "Must not",
    "screener": "Screener", "screener_note": "The last column is for the team only. Never show it, and never tell people which answer counts.", "options": "Answers", "keep": "Goes on with",
    "sessions": "Sessions", "date": "Date", "time": "Time", "covered_by": "Asked by", "nothing_asks": "nothing yet: a gap", "roles": "Roles", "role_lead": "Leads the session", "role_notes": "Takes notes",
    "role_observes": "Observes", "before": "Before the first session",
    "before_list": ["Pilot with one person from outside the team", "Consent form checked by a lawyer or the data protection officer", "Recording, link and room tried out", "Study book opened by everyone who takes notes",
                    "It is agreed who deletes what, and when"],
    "open": "Opening", "open_list": ["Who I am, and who else is here", "What it is about: {topic}", "There are no right answers. We look at the subject, not at you", "You can leave out a question or stop at any time, without giving a reason",
                                     "May we record {recorded}? Start only after a yes", "Any questions before we begin?"],
    "warm": "Warm-up", "warm_text": "Two easy questions about their day and what they do.", "probes": "To go deeper", "neutral": "Always possible: What happened then? · Can you give me an example? · Could you show me? · Silence.",
    "tasks": "Tasks", "start": "Start", "done_when": "Done when", "stop_when": "Stop when", "close": "Close", "close_list": ["What should I have asked that I did not?", "Is it still all right that we use what you said?",
     "What happens now, and how to reach us", "Thank you"], "serves": "For",
    "m_invite": "Invitation", "m_confirm": "Confirmation", "m_remind": "Reminder, the day before", "m_thanks": "Thank you", "m_no": "Not chosen this time",
    "t_invite": ["Hello [name],", "We would like to learn {topic}. Would you talk with us about it?", "It takes {minutes} minutes. Place: {place}. For your time: {incentive}.",
                 "It is not a sale and not a test of you. Taking part is up to you.", "If you would like to, please answer the few questions here: [link]. We will write to you either way.", "{researcher}, {organisation}, {contact}"],
    "t_confirm": ["Hello [name],", "Thank you for taking part. We meet on [date] at [time, with time zone]. Place: {place}. Link or address: [link].",
                  "The information about your data is attached. Please read it before we meet; you can ask about anything in it.", "We would like to record {recorded}. You can say no to that and still take part.",
                  "Do you need anything so that you can take part well, such as breaks, captions, an interpreter, step-free access or somebody with you? Tell us, and we will arrange what we can.",
                  "If the time no longer suits you, a short answer to this message is enough.", "{researcher}, {contact}"],
    "t_remind": ["Hello [name],", "We meet tomorrow, [date], at [time, with time zone]. Place: {place}. Link or address: [link].", "You need not prepare anything. If something has come up, just tell us.", "{researcher}, {contact}"],
    "t_thanks": ["Hello [name],", "Thank you for your time today. [One sentence on what was helpful, without repeating anything private.]", "For your time: {incentive}. It reaches you by [way] until [date].",
                 "If you change your mind about the use of what you said, write to {contact}.", "{researcher}"],
    "t_no": ["Hello [name],", "Thank you for your answers. This time we have found enough people for this subject. That says nothing about you or your answers.",
             "We delete your answers on [date]. If we may write to you about other studies, please tell us; otherwise we will not.", "{researcher}"],
    "legal": "Not checked by a lawyer yet. Before anybody signs it, have it checked by a lawyer or the data protection officer for the countries where you ask people. Then delete this line.",
    "c_what": "What it is about", "c_what_t": "{organisation} would like to learn {topic}. You will talk with us for about {minutes} minutes. Place: {place}.",
    "c_free": "It is up to you", "c_free_t": "You can leave out any question and stop at any time, without a reason and without any disadvantage. You still receive what was promised for your time: {incentive}.",
    "c_data": "What we collect", "c_data_t": "What you say and show, our notes, and, only if you agree, a recording of {recorded}. Your name and address are kept apart from it; in our notes you have a code.",
    "c_use": "What we use it for", "c_use_t": "To improve what we make. In reports you do not appear by name. We may use your words without your name, if you agree.",
    "c_who": "Who sees it", "c_who_t": "{seen_by}. The session may be watched by: {observed_by}. Services that handle it for us: {tools}.",
    "c_ai": "Help by an AI service", "c_ai_t": "If you agree, notes or a written record of the talk, without your name, are worked on with: {ai_tool}. A person checks the result. If you do not agree, we work without it.",
    "c_ai_no": "No AI service is planned for this study. If that changes, participants are asked first.",
    "c_long": "How long we keep it", "c_long_t": "Until {kept_until}, here: {kept_where}. Then it is deleted. Sent to other countries: {travels_abroad}.",
    "c_rights": "Your rights", "c_rights_t": "You can ask what we have about you, have it corrected or deleted, and take back your agreement at any time: {contact}. Once your words are part of a summary without names, we may no longer be able to find them. Words of yours already quoted in a report or kept with our findings: {quotes_after}. Complaints: {complaints}.",
    "c_yes": "What I agree to", "c_yes_note": "Each line is a choice of its own. Nothing is ticked in advance.",
    "c_boxes": ["I have read or heard the information and could ask questions.", "I take part of my own free will.", "Recording of {recorded}.", "My words may be quoted without my name.", "The session may be watched by: {observed_by}."],
    "c_box_ai": "Notes or a written record without my name may be worked on with: {ai_tool}.", "yes": "Yes", "no": "No", "c_sign": "Name, date, signature (or a yes that is recorded, if somebody does not sign)", "c_code": "Code, filled in by us",
    "c_guard": "If somebody is a minor or cannot decide alone, a parent or guardian has to agree too. That needs a form of its own.",
    "card_note": "One card for each page. Hand over one at a time. The cards do not say when a task is done.", "card_done": "Tell us when you think you are done.",
    "o_do": "Please", "o_do_list": ["Be there before it begins, camera and microphone off, telephone silent", "Do not speak during the session; pass questions to the person who takes notes, for the end",
        "Write down what you see and hear, not what you conclude, one thing for each line, with the time", "Quotation marks only for the exact words", "Use the code of the person, never the name", "Stay for the ten minutes afterwards"],
    "o_not": "Please do not", "o_not_list": ["Help, explain, correct, defend the product or laugh", "Record or photograph anything yourself", "Talk about the person in the corridor, or after the session with others", "Draw a conclusion from one session"],
    "o_sheet": "Your notes", "o_after": "Afterwards, ten minutes", "o_after_list": ["What surprised you?", "What contradicts what we believed?", "What should we ask the next person?"],
    "s_read": "Read me", "s_people": "Participants", "s_notes": "Notes", "s_cover": "Coverage", "s_quest": "Questions", "s_debrief": "After each session", "s_contacts": "Contacts",
    "r_lines": ["One line in Notes for each thing seen or said, with the code of the participant, the session and the ID of the question or task.", "Kind: said (their words), seen (what happened), reading (what you think it means). Keep them apart.",
                "Coverage: 0 not asked, 1 mentioned, 2 told with a real case. Judge it after each session.", "One line in Sessions for each participant and session: somebody who comes twice has two lines, two participants in one session have a line each with the same session ID. The order tells later whether anything new still came up.",
                "Four units, never mixed: participant (one human being), session (one meeting), source (one file or study), event (one thing that happened). Support for a finding is counted in participants.",
                "No names here. Who is behind a code stands only in the contacts file.", "Rehearsals and pilots do not belong in this file.", "The sheets and columns can be renamed only together with the hidden sheet."],
    "code": "Participant", "order": "Order", "status": "Status", "status_list": ["invited", "agreed", "not chosen", "withdrawn"], "sess_list": ["planned", "done", "cancelled", "not come"], "sid": "Session", "consent": "Consent", "consent_rec": "May be recorded", "consent_quote": "May be quoted", "consent_ai": "AI service allowed",
    "needs": "Needs for taking part", "paid": "Thanked", "remark": "Remark", "ev": "Evidence ID", "src": "Source ID", "qid": "Question", "kind": "Kind", "kinds": ["said", "seen", "reading"], "words": "Words or observation", "led": "Led answer",
    "id": "ID", "text": "Text", "ask": "Question", "new": "What was new", "against": "What contradicts what we thought", "missing": "What is still missing", "change": "What to change for the next one", "name": "Name", "address": "E-mail or telephone", "found": "How found", "delete_on": "Delete on",
}
FIELDS = ("topic", "minutes", "place", "incentive", "researcher", "organisation", "contact", "complaints", "recorded", "observed_by", "seen_by", "kept_until", "quotes_after", "kept_where", "tools", "ai_tool", "travels_abroad")
MARK = re.compile(r"(\[[^\]]+\])")


class Bad(ValueError):
    pass


# --- Word -----------------------------------------------------------------------------------------------------------------------
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def clean(text):
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]", "", str(text))


class Doc:
    def __init__(self, title, note, lang):
        self.body, self.lang, self.title = [], lang, title
        self.p(title, "Title")
        if note:
            self.p(note, "Note")

    def run(self, text, bold=False):
        out = []
        for part in MARK.split(clean(text)):
            if part:
                props = ("<w:b/>" if bold else "") + ('<w:highlight w:val="yellow"/>' if MARK.fullmatch(part) else "")
                out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ("<w:rPr>%s</w:rPr>" % props if props else "", escape(part).replace("\n", '</w:t><w:br/><w:t xml:space="preserve">')))
        return "".join(out)

    def p(self, text, style=None, bold=False, page=False):
        props = ('<w:pStyle w:val="%s"/>' % style if style else "") + ("<w:pageBreakBefore/>" if page else "")
        self.body.append("<w:p>%s%s</w:p>" % ("<w:pPr>%s</w:pPr>" % props if props else "", self.run(text, bold)))

    def h(self, text, page=False):
        self.p(text, "Heading1", page=page)

    def items(self, lines, box=False):
        for t in lines:
            self.p(("☐ " if box else "• ") + t, "Item")

    def table(self, head, rows, widths):
        total = 9600
        widths = [int(total * w / sum(widths)) for w in widths]

        def line(cells, header=False):
            tc = "".join('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/>%s</w:tcPr><w:p>%s</w:p></w:tc>' % (w, '<w:shd w:val="clear" w:color="auto" w:fill="E7ECF2"/>' if header else "", self.run(c, header)) for c, w in zip(cells, widths))
            return "<w:tr><w:trPr><w:cantSplit/>%s</w:trPr>%s</w:tr>" % ("<w:tblHeader/>" if header else "", tc)
        edge = "".join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="9AA5B1"/>' % s for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
        self.body.append('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:tblBorders>%s</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="100" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/>'
                         '<w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>%s</w:tblGrid>%s%s</w:tbl><w:p/>'
                         % (total, edge, "".join('<w:gridCol w:w="%d"/>' % w for w in widths), line(head, True), "".join(line(r) for r in rows)))

    def save(self, path):
        def style(name, title, size, extra="", bold=False, after=120):
            return ('<w:style w:type="paragraph" w:styleId="%s"><w:name w:val="%s"/><w:basedOn w:val="Normal"/><w:pPr>%s<w:spacing w:before="%d" w:after="%d"/>%s</w:pPr><w:rPr>%s<w:sz w:val="%d"/></w:rPr></w:style>'
                    % (name, title, "<w:keepNext/>" if bold else "", 240 if name == "Heading1" else 0, after, extra, "<w:b/>" if bold else "", size))
        styles = ('<w:styles xmlns:w="%s"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="22"/><w:lang w:val="%s"/></w:rPr></w:rPrDefault></w:docDefaults>'
                  '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:pPr><w:spacing w:after="100" w:line="264" w:lineRule="auto"/></w:pPr></w:style>%s</w:styles>'
                  % (W, escape(self.lang, {'"': "&quot;"}), style("Title", "Title", 36, bold=True) + style("Heading1", "heading 1", 26, "<w:outlineLvl w:val=\"0\"/>", True) + style("Item", "Item", 22, '<w:ind w:left="340" w:hanging="260"/>', after=60)
                     + style("Note", "Note", 20) + style("Card", "Card", 36, after=360)))
        doc = ('<w:document xmlns:w="%s"><w:body>%s<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="567" w:footer="567" w:gutter="0"/></w:sectPr></w:body></w:document>' % (W, "".join(self.body)))
        head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        write(path, {
            "[Content_Types].xml": head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>',
            "_rels/.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>',
            "word/_rels/document.xml.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>',
            "word/document.xml": head + doc, "word/styles.xml": head + styles})


def write(path, parts):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in parts.items():
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, text)


# --- Excel ----------------------------------------------------------------------------------------------------------------------
S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def col(i):
    out = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        out = chr(65 + r) + out
    return out


def workbook(path, sheets):
    """sheets: (title, head, rows, widths, {column: allowed values}, hidden). Text only: a line that begins with = stays text."""
    head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    parts, names, rels, types = {}, [], [], []
    for n, (title, top, rows, widths, lists, hidden) in enumerate(sheets, 1):
        data = []
        for r, line in enumerate(([top] if top else []) + rows, 1):
            cells = "".join('<c r="%s%d" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (col(c), r, 1 if top and r == 1 else 2, escape(clean(v))) for c, v in enumerate(line) if str(v) != "")
            data.append('<row r="%d">%s</row>' % (r, cells))
        checks = "".join('<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="%s2:%s1000"><formula1>"%s"</formula1></dataValidation>' % (col(c), col(c), escape(",".join(str(v).replace(",", " ").replace('"', "") for v in values)))
                         for c, values in lists.items() if len(",".join(map(str, values))) < 250)
        parts["xl/worksheets/sheet%d.xml" % n] = (head + '<worksheet xmlns="%s"><sheetViews><sheetView workbookViewId="0">%s</sheetView></sheetViews><cols>%s</cols><sheetData>%s</sheetData>%s<pageSetup orientation="landscape" fitToHeight="0"/></worksheet>' % (
            S, '<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>' if top else "", "".join('<col min="%d" max="%d" width="%d" style="2" customWidth="1"/>' % (i, i, w) for i, w in enumerate(widths, 1)), "".join(data),
            '<dataValidations count="%d">%s</dataValidations>' % (checks.count("<dataValidation "), checks) if checks else ""))
        names.append('<sheet name="%s" sheetId="%d"%s r:id="rId%d"/>' % (escape(sheet_name(title), {'"': "&quot;"}), n, ' state="hidden"' if hidden else "", n))
        rels.append('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (n, n))
        types.append('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % n)
    rel = "http://schemas.openxmlformats.org/package/2006/relationships"
    parts["[Content_Types].xml"] = head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>' \
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>%s</Types>' % "".join(types)
    parts["_rels/.rels"] = head + '<Relationships xmlns="%s"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>' % rel
    parts["xl/workbook.xml"] = head + '<workbook xmlns="%s" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>%s</sheets></workbook>' % (S, "".join(names))
    parts["xl/_rels/workbook.xml.rels"] = head + '<Relationships xmlns="%s">%s<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>' % (rel, "".join(rels), len(sheets) + 1)
    parts["xl/styles.xml"] = head + '<styleSheet xmlns="%s"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>' \
        '<fill><patternFill patternType="solid"><fgColor rgb="FFE7ECF2"/></patternFill></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3"><xf/><xf fontId="1" fillId="2" applyFont="1" applyFill="1" applyAlignment="1">' \
        '<alignment vertical="top" wrapText="1"/></xf><xf numFmtId="49" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs></styleSheet>' % S
    write(path, parts)


def sheet_name(text):
    return re.sub(r"[\[\]:*?/\\]", " ", clean(text)).strip("' ")[:31]


def read_book(path):
    """{sheet title: rows of text}, also after Excel, LibreOffice or Google Sheets saved the file."""
    def xml(z, name):
        info = z.getinfo(name)
        if info.file_size > 50_000_000:
            raise Bad("%s unpacks to more than 50 MB" % path)
        text = z.read(info)
        if b"<!DOCTYPE" in text[:2000] or b"<!ENTITY" in text:
            raise Bad("%s holds a document type and is not read" % path)
        return ET.fromstring(text)
    n = "{%s}" % S
    with zipfile.ZipFile(path) as z:
        shared = ["".join(t.text or "" for t in si.iter(n + "t")) for si in xml(z, "xl/sharedStrings.xml")] if "xl/sharedStrings.xml" in z.namelist() else []
        goes = {r.get("Id"): r.get("Target") for r in xml(z, "xl/_rels/workbook.xml.rels")}
        out = {}
        for s in xml(z, "xl/workbook.xml").iter(n + "sheet"):
            target = goes[s.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")]
            rows = []
            for row in xml(z, target.lstrip("/") if target.startswith("/") else "xl/" + target).iter(n + "row"):
                line = {}
                for i, c in enumerate(row.iter(n + "c")):
                    letters = re.match(r"[A-Z]+", c.get("r") or "")
                    at = 0
                    for ch in letters.group(0) if letters else "":
                        at = at * 26 + ord(ch) - 64
                    v = c.find(n + "v")
                    value = "".join(t.text or "" for t in c.iter(n + "t")) if c.get("t") == "inlineStr" else "" if v is None or v.text is None else shared[int(v.text)] if c.get("t") == "s" else v.text
                    line[at - 1 if letters else i] = re.sub(r"^(-?\d+)\.0$", r"\1", value.strip())
                rows.append([line.get(i, "") for i in range(max(line, default=-1) + 1)])
            out[s.get("name")] = rows
    return out


# --- the description ------------------------------------------------------------------------------------------------------------
def load(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        raise Bad("%s is no valid JSON: %s" % (path, e))
    if not isinstance(d, dict):
        raise Bad("study.json holds one object; see: study_kit.py example")
    unknown = sorted(set(d) - set(EXAMPLE))
    if unknown:
        raise Bad("unknown field: %s. Known: %s" % (", ".join(unknown), ", ".join(EXAMPLE)))
    for key, value in EXAMPLE.items():
        if isinstance(value, (list, dict)) and not isinstance(d.setdefault(key, type(value)()), type(value)):
            raise Bad("%s has to be a %s" % (key, "list" if isinstance(value, list) else "set of names and texts"))
    asks = []
    for t in d["topics"]:
        if not isinstance(t, dict) or not isinstance(t.get("ask", []), list):
            raise Bad("each of the topics needs a title and a list \"ask\"")
        asks += t.get("ask", [])
    seen = set()
    for what, entries, form in (("questions", d["questions"], r"Q\d+"), ("interview questions", asks, r"I\d+"), ("tasks", d["tasks"], r"T\d+"), ("screener", d["screener"], r"S\d+"), ("groups", d["groups"], r"[A-Z]\w{0,5}")):
        for e in entries:
            if not isinstance(e, dict) or not re.fullmatch(form, str(e.get("id", ""))):
                raise Bad("%s: an entry has no ID of the form %s" % (what, form.replace(r"\d+", "1").replace(r"[A-Z]\w{0,5}", "A")))
            if (what == "groups", e["id"]) in seen:
                raise Bad("%s stands twice; an ID belongs to one thing" % e["id"])
            seen.add((what == "groups", e["id"]))
    known = {q["id"] for q in d["questions"]}
    if not known:
        raise Bad("no research question: a kit without one has nothing to join")
    for e in asks + d["tasks"]:
        if not isinstance(e.get("for", []), list) or set(e.get("for", [])) - known:
            raise Bad("%s is for %s, which is no list of research questions of this study" % (e["id"], e.get("for")))
    labels = d["labels"]
    for k, v in labels.items():
        if k not in L or type(v) is not type(L[k]) or (isinstance(v, list) and len(v) != len(L[k])):
            raise Bad("label %r: %s" % (k, "there is none of this name" if k not in L else "needs the same form as the original, with as many lines"))
        if sorted(re.findall(r"\{\w+\}", str(v))) != sorted(re.findall(r"\{\w+\}", str(L[k]))):
            raise Bad("label %r: the parts in braces have to stay as they are" % k)
    return d, asks


class Kit:
    def __init__(self, d, asks):
        self.d, self.asks, self.open = d, asks, {}
        self.t = {**L, **d["labels"]}
        self.values = {f: self.get(d, {"topic": "topic_for_people"}.get(f, f), None) for f in FIELDS}

    def get(self, entry, key, where):
        value = entry.get(key)
        if isinstance(value, list):
            value = ", ".join(map(str, value))
        if value in (None, ""):
            return "[%s: %s]" % (self.t["to_fill"], self.t.get(key, key.replace("_", " ")) if where is None else "%s, %s" % (where, self.t.get(key, key.replace("_", " "))))
        return str(value)

    def say(self, text):
        text = re.sub(r"\{(\w+)\}", lambda m: self.values[m.group(1)], text)
        return text[:1].upper() + text[1:]

    def lines(self, key):
        return [self.say(x) for x in self.t[key]]

    def doc(self, key, note=None):
        # what participants see carries no title of the study: it often gives away what is being looked for
        name = "" if key in ("f_consent", "f_cards") else self.d.get("title") or self.d.get("id", "")
        return Doc("%s: %s" % (self.t[key], name) if name else self.t[key], self.t["draft"] if note is None else note, str(self.d.get("language") or "en"))


def make(d, asks, folder):
    k, t = Kit(d, asks), {**L, **d["labels"]}
    folder = pathlib.Path(folder)
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        raise Bad("%s is not empty; name a new folder, so that nothing is written over" % folder)
    apart = folder / "contacts-keep-apart"
    apart.mkdir(parents=True, exist_ok=True)
    g = k.get
    # plan
    w = k.doc("f_plan")
    w.table([t["decision"], t["decided_by"]], [[g(d, "decision", None), g(d, "decided_by", None)]], [3, 2])
    w.h(t["questions"])
    serve = {q["id"]: [e["id"] for e in asks + d["tasks"] if q["id"] in e.get("for", [])] for q in d["questions"]}
    w.table([t["id"], t["questions"], t["covered_by"], t["if_yes"], t["if_no"]], [[q["id"], g(q, "text", q["id"]), ", ".join(serve[q["id"]]) or "[%s]" % t["nothing_asks"], g(q, "if_yes", q["id"]), g(q, "if_no", q["id"])] for q in d["questions"]], [1, 5, 2, 3, 3])
    w.h(t["method"])
    for key in ("method", "why_method", "cannot_show", "place", "minutes"):
        w.p("%s: %s" % (t[key], g(d, key, None)))
    w.h(t["people"])
    w.table([t["group"], t["name"], t["number"], t["must"], t["must_not"]], [[e["id"], g(e, "name", e["id"]), g(e, "people", e["id"]), g(e, "must", e["id"]), g(e, "must_not", e["id"])] for e in d["groups"]] or [["[%s]" % t["to_fill"]] * 5], [3, 7, 3, 7, 7])
    if d["screener"]:
        w.h(t["screener"])
        w.p(t["screener_note"], "Note")
        w.table([t["id"], t["text"], t["options"], t["keep"]], [[e["id"], g(e, "text", e["id"]), " / ".join(map(str, e.get("options", []))), g(e, "keep", e["id"])] for e in d["screener"]], [1, 5, 4, 3])
    w.h(t["sessions"])
    w.table([t["order"], t["date"], t["time"], t["group"]], [[str(i), g(e, "date", str(i)), g(e, "time", str(i)), str(e.get("group", ""))] for i, e in enumerate(d["sessions"], 1)] or [["1"] + ["[%s]" % t["to_fill"]] * 3], [1, 3, 3, 2])
    w.h(t["roles"])
    w.p("%s: %s" % (t["role_lead"], k.values["researcher"]))
    w.p("%s: [%s]" % (t["role_notes"], t["to_fill"]))
    w.p("%s: %s" % (t["role_observes"], k.values["observed_by"]))
    w.h(t["before"])
    w.items(t["before_list"], True)
    w.save(folder / "1-plan.docx")
    # guide
    w = k.doc("f_guide")
    w.h(t["open"])
    w.items(k.lines("open_list"), True)
    w.h(t["warm"])
    w.p(t["warm_text"])
    for topic in d["topics"]:
        w.h("%s (%s)" % (g(topic, "title", t["s_quest"]), "%s %s" % (topic.get("minutes") or "[%s]" % t["to_fill"], t["minutes"].lower())))
        for e in topic.get("ask", []):
            w.p("%s  %s" % (e["id"], g(e, "text", e["id"])), bold=True)
            w.p("%s: %s" % (t["serves"], ", ".join(e.get("for", [])) or "[%s]" % t["to_fill"]), "Note")
            if e.get("probes"):
                w.p(t["probes"] + ":", "Note")
                w.items(e["probes"])
    if d["topics"]:
        w.p(t["neutral"], "Note")
    if d["tasks"]:
        w.h(t["tasks"])
        w.table([t["id"], t["text"], t["start"], t["done_when"], t["stop_when"], t["serves"]], [[e["id"]] + [g(e, x, e["id"]) for x in ("text", "start", "done_when", "stop_when")] + [", ".join(e.get("for", []))] for e in d["tasks"]], [2, 9, 4, 5, 5, 2])
    w.h(t["close"])
    w.items(k.lines("close_list"), True)
    w.save(folder / "2-guide.docx")
    # messages
    w = k.doc("f_messages")
    for i, m in enumerate(("invite", "confirm", "remind", "thanks", "no")):
        w.h(t["m_" + m], page=i > 0)
        for line in k.lines("t_" + m):
            w.p(line)
    w.save(folder / "3-messages.docx")
    # consent
    w = k.doc("f_consent", "")
    w.p("[%s]" % t["legal"], bold=True)
    ai = bool(d.get("ai_tool"))
    for part in ("what", "free", "data", "use", "who", "ai", "long", "rights"):
        w.h(t["c_" + part])
        w.p(k.say(t["c_ai_no"] if part == "ai" and not ai else t["c_%s_t" % part]))
    w.h(t["c_yes"], page=True)
    w.p(t["c_yes_note"], "Note")
    boxes = k.lines("c_boxes") + ([k.say(t["c_box_ai"])] if ai else [])
    w.table(["", t["yes"], t["no"]], [[b, "☐", "☐"] for b in boxes], [10, 1, 1])
    w.p(t["c_sign"] + ":\n\n______________________________________________")
    w.p(t["c_code"] + ": ____________")
    w.p("[%s]" % t["c_guard"], "Note")
    w.save(folder / "4-consent.docx")
    # cards
    if d["tasks"]:
        w = k.doc("f_cards", t["card_note"])
        for e in d["tasks"]:
            w.p(e["id"], "Note", page=True)
            w.p(g(e, "text", e["id"]), "Card")
            w.p(t["card_done"])
        w.save(folder / "5-task-cards.docx")
    # observers
    w = k.doc("f_observer", "")
    w.h(t["o_do"])
    w.items(t["o_do_list"])
    w.h(t["o_not"])
    w.items(t["o_not_list"])
    w.h(t["o_sheet"])
    w.table([t["time"], t["qid"], t["words"], t["kind"] + ": " + " / ".join(t["kinds"])], [["\n", "", "", ""]] * 8, [2, 3, 10, 4])
    w.h(t["o_after"])
    w.items(t["o_after_list"])
    w.save(folder / "6-observers.docx")
    # the study book
    places = [(e["id"] if d["groups"] else "") for e in d["groups"] for _ in range(int(e["people"]) if str(e.get("people", "")).isdigit() else 0)]
    planned = [str(e.get("group", "")) for e in d["sessions"]]
    count = min(max(len(places), len(d["sessions"]), 1), 200)
    first = {x: int(d.get(x) or 1) if str(d.get(x) or 1).isdigit() else 1 for x in ("first_participant", "first_evidence")}      # a later study of the same project counts on
    codes = ["P%02d" % i for i in range(first["first_participant"], first["first_participant"] + count)]
    ask = [("Q", q["id"], g(q, "text", q["id"]), "") for q in d["questions"]] + [("I", e["id"], g(e, "text", e["id"]), ", ".join(e.get("for", []))) for e in asks] + [("T", e["id"], g(e, "text", e["id"]), ", ".join(e.get("for", []))) for e in d["tasks"]]
    yn = [t["yes"], t["no"]]
    group_of = [(planned[i] if i < len(planned) and planned[i] else places[i] if i < len(places) and not any(planned) else "") for i in range(count)]
    people = [[c, group_of[i]] + [""] * 7 for i, c in enumerate(codes)]
    dates = d["sessions"] + [{}] * count
    sessions = [["SES-%02d" % (i + 1), c, str(i + 1), str(dates[i].get("date", "")), str(dates[i].get("time", "")), "", ""] for i, c in enumerate(codes)]
    heads = {"s_people": ["code", "group", "status", "consent", "consent_rec", "consent_quote", "consent_ai", "needs", "remark"], "sessions": ["sid", "code", "order", "date", "time", "status", "remark"],
             "s_notes": ["ev", "code", "sid", "time", "qid", "kind", "words", "led", "remark", "src"], "s_cover": ["code"] + ["=" + q["id"] for q in d["questions"]], "s_quest": ["id", "ask", "serves"],
             "s_debrief": ["code", "new", "against", "missing", "change"]}
    top = {s: [x[1:] if x.startswith("=") else t[x] for x in cols] for s, cols in heads.items()}
    for s, row in top.items():
        if len(set(row)) != len(row):
            raise Bad("two columns of the sheet %r have the same name after translation: %s" % (t[s], ", ".join(row)))
    titles = [sheet_name(t[s]) for s in ("s_read", *heads)]
    if len({x.casefold() for x in titles}) != len(titles) or not all(titles):
        raise Bad("two sheets have the same name after translation, or one has none")
    hidden = [["sheet", s, sheet_name(t[s])] for s in heads] + [["column", s + "." + x, h] for s, cols in heads.items() for x, h in zip(cols, top[s])] + [["word", "status.done", t["sess_list"][1]], ["word", "status.withdrawn", t["status_list"][3]], ["word", "yes", t["yes"]], ["word", "no", t["no"]], ["word", "kind.reading", t["kinds"][2]]]
    workbook(folder / "study-book.xlsx", [
        (t["s_read"], None, [["%s %s" % (d.get("id", ""), d.get("title", ""))]] + [[x] for x in t["r_lines"]], [110], {}, False),
        (t["s_people"], top["s_people"], people, [12, 8, 13, 11, 12, 12, 12, 26, 30], {2: t["status_list"], 3: yn, 4: yn, 5: yn, 6: yn}, False),
        (t["sessions"], top["sessions"], sessions, [10, 12, 8, 12, 9, 13, 40], {1: codes, 5: t["sess_list"]}, False),
        (t["s_notes"], top["s_notes"], [["EV-%03d" % i] + [""] * 8 + [str(d.get("id", ""))] for i in range(first["first_evidence"], first["first_evidence"] + 200)], [11, 12, 10, 10, 10, 11, 70, 10, 30, 11], {1: codes, 2: [x[0] for x in sessions], 4: [x[1] for x in ask], 5: t["kinds"], 7: yn}, False),
        (t["s_cover"], top["s_cover"], [[c] + [""] * len(d["questions"]) for c in codes], [8] + [10] * len(d["questions"]), {i: ["0", "1", "2"] for i in range(1, len(d["questions"]) + 1)}, False),
        (t["s_quest"], top["s_quest"], [[x[1], x[2], x[3]] for x in ask], [8, 90, 14], {}, False),
        (t["s_debrief"], top["s_debrief"], [[c, "", "", "", ""] for c in codes], [8, 40, 40, 40, 40], {}, False),
        ("_map", None, hidden, [10, 26, 30], {}, True)])
    workbook(apart / "contacts.xlsx", [(t["s_contacts"], [t["code"], t["name"], t["address"], t["found"], t["paid"], t["delete_on"]], [[c, "", "", "", "", ""] for c in codes], [8, 28, 34, 24, 12, 14], {4: yn}, False)])
    return sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())


def gaps(folder, word):
    """The [to fill] places in the Word files, by file. [name], [date] and the like are filled in when a message goes out."""
    out = {}
    for f in sorted(pathlib.Path(folder).glob("*.docx")):
        with zipfile.ZipFile(f) as z:
            words = re.findall(r'<w:highlight w:val="yellow"/></w:rPr><w:t xml:space="preserve">(.*?)</w:t>', z.read("word/document.xml").decode("utf-8"), re.S)
        out[f.name] = sorted({w for w in words if w.startswith("[" + escape(word))})
    return out


# --- during the study -----------------------------------------------------------------------------------------------------------
def status(path):
    book = read_book(path)
    if "_map" not in book:
        raise Bad("%s has no hidden sheet _map, so it is not a study book of this script" % path)
    names = {(r[0], r[1]): r[2] for r in book["_map"] if len(r) > 2}
    word = lambda x: names.get(("word", x), x).casefold()

    def rows(sheet):
        title = names.get(("sheet", sheet))
        if title not in book:
            raise Bad("the sheet %r is missing or was renamed" % title)
        head, *lines = book[title] or [[]]
        cols = {k[1].split(".", 1)[1]: v for k, v in names.items() if k[0] == "column" and k[1].startswith(sheet + ".")}
        lost = [v for v in cols.values() if v not in head]
        if lost:
            raise Bad("the sheet %r has no column %s" % (title, ", ".join(lost)))
        return [{k: (r[head.index(v)] if head.index(v) < len(r) else "") for k, v in cols.items()} for r in lines if any(r)]
    people = {p["code"]: p for p in rows("s_people") if p["code"]}
    notes = [n for n in rows("s_notes") if n["words"]]
    serves = {q["id"]: ([q["id"]] if q["id"].startswith("Q") else re.findall(r"Q\d+", q["serves"])) for q in rows("s_quest") if q["id"]}
    asked = [q for q in serves if q.startswith("Q")]
    cover = {c["code"]: c for c in rows("s_cover")}
    out = {"wrong": [], "groups": {}, "questions": {}}
    sessions = [s for s in rows("sessions") if s["sid"] and s["code"]]
    held = [s for s in sessions if s["status"].casefold() == word("status.done")]
    done = [c for c in people if any(s["code"] == c for s in held)]
    who_in = {}
    for s in sessions:
        who_in.setdefault(s["sid"], set()).add(s["code"])
        if s["code"] not in people:
            out["wrong"].append("%s: participant %r is not in the list" % (s["sid"], s["code"]))
    out["sessions"] = {"done": len({s["sid"] for s in held}), "planned": len(who_in)}
    ids = [n["ev"] for n in notes]
    for x in sorted({i for i in ids if i and ids.count(i) > 1}):
        out["wrong"].append("%s stands %d times in the notes" % (x, ids.count(x)))
    for n in notes:
        at = n["ev"] or "a note without ID"
        if n["code"] not in people:
            out["wrong"].append("%s: participant %r is not in the list" % (at, n["code"]))
        if n["sid"] and n["code"] not in who_in.get(n["sid"], set()):
            out["wrong"].append("%s: %s was not in session %s" % (at, n["code"], n["sid"]))
        if n["qid"] and n["qid"] not in serves:
            out["wrong"].append("%s: question %r does not exist" % (at, n["qid"]))
        if not n["qid"]:
            out.setdefault("without_question", []).append(at)
    for c in sorted({n["code"] for n in notes} & set(people)):
        p = people[c]
        if p["consent"].casefold() != word("yes"):
            out["wrong"].append("%s has notes, but consent is not marked as given" % c)
        if p["status"].casefold() == word("status.withdrawn"):
            out["wrong"].append("%s has withdrawn, but notes are still there: delete them" % c)
        if p["consent_ai"].casefold() == word("no"):
            out.setdefault("no_ai", []).append(c)
    usable = [c for c in done if people[c]["status"].casefold() != word("status.withdrawn")]
    for q in asked:
        level = {c: cover.get(c, {}).get("=" + q, "") for c in usable}
        spoke = {n["code"] for n in notes if q in serves.get(n["qid"], []) and n["code"] in usable and n["kind"].casefold() != word("kind.reading")}
        out["questions"][q] = {"told with a case": sorted(c for c, v in level.items() if v == "2"), "mentioned": sorted(c for c, v in level.items() if v == "1"), "not asked": sorted(c for c, v in level.items() if v == "0"),
                               "not judged": sorted(c for c, v in level.items() if v not in ("0", "1", "2")), "has notes": sorted(spoke)}
        for c in sorted(c for c, v in level.items() if v == "2" and c not in spoke):
            out["wrong"].append("%s, %s: marked as told with a case, but no note on it" % (c, q))
    groups = {}
    for c in people:
        groups.setdefault(people[c]["group"] or "no group", []).append(c)
    out["participants"] = {"done": len(usable), "planned": len(people)}
    out["groups"] = {k: {"planned": len(v), "done": len([c for c in v if c in usable])} for k, v in sorted(groups.items())}
    return out


def show(r):
    lines = ["sessions: %(done)d of %(planned)d done" % r["sessions"], "participants: %(done)d of %(planned)d, those who withdrew left out" % r["participants"]]
    lines += ["group %s: %d of %d participants" % (g, v["done"], v["planned"]) for g, v in r["groups"].items()]
    lines.append("for each question, in participants:")
    for q, v in r["questions"].items():
        lines.append("%s: %s" % (q, "; ".join("%s %d%s" % (k, len(c), " (%s)" % ", ".join(c) if c else "") for k, c in v.items())))
    if r.get("without_question"):
        lines.append("notes without a question, perhaps something nobody asked about: %s" % ", ".join(r["without_question"]))
    if r.get("no_ai"):
        lines.append("do not give the notes of these participants to an AI service: %s" % ", ".join(r["no_ai"]))
    lines += ["DOES NOT JOIN: " + x for x in r["wrong"]]
    lines.append("Counted, not understood: whether a question is answered is for people to say.")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    sub.add_parser("example")
    sub.add_parser("labels")
    p = sub.add_parser("make")
    p.add_argument("study")
    p.add_argument("folder")
    p = sub.add_parser("status")
    p.add_argument("book")
    p.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.do == "example":
            print(json.dumps({**EXAMPLE, "tasks": [TASK]}, indent=1, ensure_ascii=False))
        elif a.do == "labels":
            print(json.dumps(L, indent=1, ensure_ascii=False))
        elif a.do == "make":
            d, asks = load(a.study)
            files = make(d, asks, a.folder)
            print("Written to %s:\n  %s" % (a.folder, "\n  ".join(files)))
            for name, words in gaps(a.folder, d["labels"].get("to_fill", L["to_fill"])).items():
                if words:
                    print("Still open in %s: %s" % (name, " ".join(words)))
            print("The consent form has not been checked by a lawyer; its first line says so until somebody has.")
        else:
            r = status(a.book)
            print(json.dumps(r, indent=1, ensure_ascii=False) if a.json else show(r))
            return 1 if r["wrong"] else 0
    except (Bad, OSError, UnicodeDecodeError, zipfile.BadZipFile, KeyError, IndexError, ET.ParseError) as e:
        print("Not done: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
