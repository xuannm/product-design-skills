# xnm-usability-test-plan

> Plan and analyse a usability test with real participants, qualitative (find problems), quantitative (measure against targets) or both, or a first-click test. Use when a design, prototype or product exists to test. Not for needs with no design (xnm-user-interviews), live variants at scale (xnm-ab-test-plan), a category structure (xnm-tree-testing), expert inspection (xnm-cognitive-walkthrough-goms, xnm-heuristic-evaluation) or checking that the prototype is ready (xnm-prototype-test-readiness).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Usability Test Plan

Use when real people must show what an expert review can only estimate: plan a usability test, write its tasks and script, or analyse the data from one.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-usability-test-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `study`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The goal of the test and the decision it must support.
- What will be tested: prototype, staging build or product, and which screens or tasks (start with items an audit rated Critical or Major).
- Means available: lab, remote tool, the place of use, recording.
- Time, and how many participants can be recruited from which user groups.

## Step 1: Choose the mode
The two modes answer different questions. Decide first which one the plan is, or whether it is a **mixed** one: both, in separate phases, each with its own number of participants, protocol and results.

| | Qualitative (find and fix) | Quantitative (measure) |
|---|---|---|
| Question | What goes wrong, where, and why? | How well does it perform, against a target or a previous version? |
| When | During design, as often as possible | Before release, for a benchmark, or to compare versions |
| Participants | A handful per distinct user group (often about 5; more when people or paths differ widely or a missed fault is costly), in rounds: test, fix, test again | Enough for the precision needed: roughly 20 for a coarse estimate, 40 or more for a benchmark. Work it out with `xnm-ux-statistics` |
| Protocol | Moderated, think-aloud, the moderator may probe | Identical for everyone, no think-aloud and no probing during tasks (both change time and success) |
| Tasks | May be adapted between sessions when a problem is already understood | Fixed wording, fixed order or counterbalanced, fixed success rule |
| Output | A list of problems with severity, evidence and counts such as "4 of 6" | Success rate, time, errors and ratings, each with a confidence interval |
| Not allowed | Percentages, averages, pass or fail verdicts, "users prefer" | Conclusions from a handful of people; reporting a point estimate without its interval |
| Pass criteria | None. Agree instead what counts as a blocking problem | Yes, written before the test, each with its source |

**Mixed** is right when the decision needs both "how well" and "why", and one phase cannot change what the other measures. The measured part decides the number of participants. Never think-aloud or probing inside a task whose time, success or rating is reported as a measure. Four ways to do it, and what has to be controlled: `references/mixed.md`.

Five participants with a success rate is still no mixed test: five can show that a problem exists, not how common it is. Explain that, and offer the mode that fits the decision.

Whether an idea is understood and matters, and how to compare concepts fairly: `concept-test.md` in the references of `xnm-discovery-plan`. Getting through a prototype does not show that anybody wants it. Other methods for other questions: whether people start in the right place on a screen, a first-click test: `references/first-click.md`; whether they find it in the structure, `xnm-tree-testing`; an unmoderated remote test for scale in real conditions (quantitative mode); `xnm-ab-test-plan` for live variants.

## Step 2: Replace the goal with research questions
A test cannot prove that a design is good; it can answer questions about it. A goal such as "prove that it is intuitive", "validate the design" or "show that users like it" is never carried into the plan, not even reworded as one general aim ("find where people struggle"). Do this before writing any task:

1. Quote the goal as it was given and say why a test cannot reach it.
2. Name the decision that depends on the result, and who takes it.
3. Write two to five research questions. Each one is a question, names the user group and the situation, and can be answered by watching what people do. Each can also turn out badly for the design.
4. Link every task to at least one question. A task without a question is dropped; a question without a task gets one or is moved to another method.

| Given goal | Research questions |
|---|---|
| "Prove that the new booking page is intuitive" | 1. Do first-time customers find a free slot without help, and where do they look first? 2. What do they expect to happen after choosing a slot? 3. At which step do they stop, and what stops them? |

## Step 3: Plan
```
# Test plan – <feature> – <date> – Mode: <qualitative | quantitative | mixed>
1. The goal as given, the decision it must support, and the research questions that replace it (Q1, Q2 …)
2. Scope: screens, version, what is real and what is faked in the prototype
3. Mode and method, with the reason; mixed: the phases in order, n of each, and what keeps one from changing the other; environment (lab / remote / place of use)
4. Participants: user groups, number per group, screening criteria, exclusions, incentive, what each needs to take part, ways of using the product that are not tested
5. Tasks: | ID | Scenario as read to the participant | Start point | Success means | Stop rule | Research question | Linked audit finding |
6. What is recorded
   Qualitative: observations, quotes, where each participant struggled, assists given
   Quantitative: success (binary, by the written rule), time on task, errors, a post-task rating, a post-test questionnaire
7. Qualitative: what counts as a blocking problem · Quantitative: pass criteria with the source of each threshold
8. Session procedure and moderator script
9. Pilot session: date, who, what will be checked
10. Safety and ethics: consent, the right to stop, care with vulnerable participants, no real money or real data at risk
11. Data and privacy: recording, storage, anonymisation, deletion date
12. Schedule, roles (moderator, note-taker, observers), equipment
```
Read `references/tasks-and-moderating.md` before writing the tasks and the script: it holds the rules for scenarios that do not lead, the think-aloud instructions, the neutral prompts, and the pilot checklist. Add a note-taking form (Excel) if the user needs one. People with a screen reader, enlarged text, an interpreter or a helper, or who read with difficulty: `including-people.md` in the references of `xnm-discovery-plan`, also for thinking aloud and for times, which are not pooled with those of others.

Two or more designs are compared: `references/comparing-designs.md` before tasks and people are fixed: same or different people, order, what else must be alike.

Load (NASA-TLX), overview, noticing, or getting back after an interruption is to be measured: `references/measuring-load.md`.

## Step 4: Pilot
One full session with someone outside the team, never skipped. It tests the test, not the design: fix tasks, prototype and timing, and leave its data out of the results.

## Step 5: Analyse and report
Results are there: read `references/analysing.md` for the steps, the rating of severity and the report. In short: check the data and name what is missing before any result; qualitative, a list of problems with severity and "4 of 6", no percentages; mixed, each phase by its own rules; quantitative, each measure with its interval from `xnm-ux-statistics`, and a task passes only when the interval clears the threshold (two designs: by the rule agreed in the plan). Tie the results to earlier audit findings, state who was not tested, and never say that a design "meets" a standard whose procedure was not followed.

**Sources:** a handful of people in rounds: Jakob Nielsen, "Why You Only Need to Test with 5 Users" (2000); about 40 for figures: Raluca Budiu and Kate Moran, "How Many Participants for Quantitative Usability Studies" (2021), both Nielsen Norman Group.

---

## File: `references/analysing.md`

# Analysing and reporting a usability test

Read with `xnm-usability-test-plan` when the sessions are done.

Check the data first (missing sessions, device faults, tasks the moderator helped with) and report it before any result.

If the designer moderated, or the versions got unequal help, or people were unusually patient: signs and checks in `biases.md` in the references of `xnm-research-review`.

## Qualitative
1. List every observation per participant and task; merge observations that are the same problem.
2. For each problem: where it happens, what participants did and said, how many participants met it ("4 of 6 participants"; attempts are counted apart), and the likely cause.
3. Rate severity from three questions: how many met it, how badly it hurt (failed the task, lost time, mild irritation), and whether people recover once they have seen it. Use Critical / Major / Minor, and write the count beside the level, not into it: what stops or harms one participant can be Critical.
4. **Fault, need or taste?** They lead to different work.

   | Heard or seen | Is | Then |
   |---|---|---|
   | tried to do it and could not, went wrong, needed help | a usability problem | in the list, with severity |
   | could do it, and says that something else is what they need | a need, or a wish | ask for the last real case; out of the list, on to `xnm-user-interviews` or the requirements |
   | could do it, and would like it otherwise | taste | noted apart; no severity, no change on one voice |
   | says it was easy, and failed | the failure counts | the ease is a finding about what they noticed |
5. **Two people make the list** where it carries a decision: each alone from the same recordings, then joined. Across studies in which evaluators watched the same sessions, any two shared a median of 59% of the problems (27% over all studies). One list by one person is one reading.
6. Report problems in order of severity, with a recommendation each, and what worked well. No percentages and no averages.

## Quantitative
1. Compute each measure per task with `xnm-ux-statistics` and its script: success rate and its confidence interval, time as a geometric mean or median with its interval, ratings as a mean with its interval.
2. Compare with the criteria written in the plan. A task passes only when the interval, not just the point estimate, clears the threshold; otherwise the result is "not shown". Two designs compared: the rule agreed in the plan decides (`comparing-designs.md`, part 5); say beside it when the interval still allows less than the difference that decides.
3. Charts: success and time per task with the interval and the threshold line.
4. Explain numbers with observations where they exist, without counting the qualitative participants in.

## Mixed
1. Analyse each phase by its own rules, with its own n. A participant of the think-aloud phase is in no measured figure, and a comment made afterwards changes no measured result.
2. Then join them for each task: the measure, the problems that may explain it, and whether they fit. "Success 61% (interval 47 to 74); 5 of 6 participants in the open phase overlooked the second step." The problem is a possible cause, not a proven one.
3. They do not fit: say so, and look at what differed (people, order, version, protocol) before choosing one.
4. Say what may have passed from one phase to the other after all.

## Both
- Tie the results back to the audit findings: confirmed, not confirmed, or new; update severity.
- State the limits: who was tested and who was not, the setting, what the prototype could not show.
- Never state that a design "meets" a standard when the method, the number of participants or the conditions do not follow that standard's procedure; write "indicative result".

## Report
```
# Usability test – <feature> – <date> – Mode: <qualitative | quantitative | mixed: phases, n of each>
## Decision this supports · What was tested · Who took part (groups, n)
## Data quality
## Qualitative: Problems | # | Severity | Task and screen | What happened | Met by (n of N participants) | Quote | Recommendation |
## Quantitative: Results per task | Task | n | Success (rate, interval) | Time (estimate, interval) | Rating | Criterion | Verdict |
## Mixed: Together | Task | Measured | Seen and said | Fits? | What follows |
## What worked well
## Limits of this study
## Next step (fix and retest, measure with a larger sample, or decide)
```

**Sources:** how often, how badly and whether it stays once known: Jakob Nielsen, "Severity Ratings for Usability Problems", Nielsen Norman Group (1994). How far two evaluators agree: Jeff Sauro, "How Large Is the Evaluator Effect in Usability Testing?", MeasuringU (2018), 33 studies. Writing the count beside the level, and the table of fault, need and taste, are our own.

---

## File: `references/comparing-designs.md`

# Comparing two or more designs fairly

Read with `xnm-usability-test-plan` when a test is to say which design does better, before tasks and people are fixed. Live, with chance assigning real users: `xnm-ab-test-plan`. Ideas on paper: `concept-test.md` in the references of `xnm-discovery-plan`. Which design to take when nobody can be tested: `xnm-review-summary`.

The aim: when the result differs, the **design** is the only thing left that can explain it.

## 1. From the word to the measure
| Step | Example (invented) |
|---|---|
| Claim | "B is easier" |
| Meant here | a first-time customer changes a booking without help |
| Seen by | done or not by the written rule; wrong turns; time of those who finish; one question on ease |
| **Main measure, one** | done without help |
| Difference that would decide | at least 15 points more; below that A stays, since rebuilding costs |
| Would speak against it | done more often, and more wrong bookings |

A measure that does not touch the word ("time on page" for easy) is thrown out now. Two measures of different kind for a word that matters.

## 2. The same people on both, or different ones?
| | Same people on all (within) | Different people for each (between) |
|---|---|---|
| Take it when | people are few, and one design teaches little about the other | seeing one spoils the other: learning, first impression, a surprise, a habit; or the session gets too long |
| Gains | far fewer people: each is compared with themselves | no traces of the other design |
| Price | order, learning, tiredness; ratings drift apart, since side by side the weaker looks worse than alone | many more people; groups may differ by chance |
| Ratings say | which of the two is preferred | how each is judged by itself |

The kind that fits a claim about **first use** is different people, or only each person's first design.

## 3. Order
- **Two designs:** half begin with A, half with B, by lot. Everybody A first shows nothing: practice and design cannot be told apart.
- **Three or more:** a balanced Latin square, in which each stands equally often in each place and follows each other one equally often (one square for an even number of designs, two for an odd one). The number of people is a multiple of its rows.
- **Tasks too:** two sets of equal difficulty, swapped between the designs; otherwise the second time is remembered.
- **Changing the order spreads the effect of the order; it does not remove it.** If A helps for B more than B for A, the comparison stays skewed. **Look:** is the gap the same in both orders? Compare also only what each person saw first. They do not fit: report the first ones, as a comparison of different people with a smaller number.

## 4. What else must be alike
| Differs without being meant | Remedy |
|---|---|
| finish, speed, real content, faults: one is a prototype, one the product | same state for both, or the claim is about this state |
| practice: people know A from daily use | newcomers; or practice with B before; or say that it measures the change-over. Old users mostly do worse with anything new at first |
| help and tone of the moderator | script; count each help; at best somebody who made neither |
| tasks taken from the strengths of one design | tasks from what people come to do, written before looking at B |
| time of day, device, place, moderator tied to one design | spread both evenly over all |
| who drops out | count everybody who began, for each design |
| several changes in B | the result holds for the bundle. Which part did it is open |

**By lot** means a list drawn beforehand, not "every second one" and not "whoever fits". With small groups draw separately for each kind that matters (newcomers, practised), so that both get as many.

## 5. How many people, how many tasks
People: from the difference in part 1, with `size-compare-rates` or `size-compare-means` of `xnm-ux-statistics`. Both reckon with different people for each design. The same people on both: for means `--paired` with the spread of the **differences**; for done or not done it depends on how many change sides (McNemar), so show that calculation: `limits-of-formulas.md` part 4, in the references of `xnm-ux-statistics`. The interval: there in the main file, below the table of commands. **This number shows that there is a difference, not that it exceeds the one that decides:** if B is truly 15 points better, the whole interval lies above 15 in only about 1 study of 40. Either plan with the gap you expect minus the gap that decides, or agree beforehand on a softer rule: "above zero, and the best estimate at least 15". With the number reckoned for 15 points this one says yes in only about half of the studies when B is exactly 15 better, and in about 8 of 10 from a true gap of about 20: it suits a B you expect to be clearly better. Too many for the means at hand: change the claim, not the reckoning. A round to find faults in both is honest and often more useful.

**Tasks are a sample as well.** Three tasks on which B wins show it for these three. For "B is better" take several that differ, show the result of each, and treat a result carried by one task as one about that task.

## 6. Write down before the first person
Main measure and the difference that decides · design, order, how drawn · who counts, what is left out · what is done with failures and missing times · which groups are looked at · **what happens if no difference is shown**: keep A, the cheaper one, or test on. Pilot with both orders.

## 7. What may be said
| Seen | Say |
|---|---|
| the interval lies beyond the difference that decides | "B: more finish, 18 to 40 points, for first-time customers on phones in these four tasks" |
| above zero, but may be smaller than what decides | "B does better; whether by enough is open" |
| zero inside | "no difference shown; up to … points either way are possible". "Equal" needs its own proof: part 2 of `judging-results.md` in the references of `xnm-ux-statistics` |
| success and preference part | both, side by side. What people like is a finding of its own and decides nothing about use |
| order or drop-outs differ | that first, then the figure |

Six people for each design: "in A 4 of 6 overlooked the date, in B 1 of 6", and why. No winner by numbers.

**Sources:** same or different people, sample, ratings side by side: Jeff Sauro, "Comparing Between and Within Subjects Studies", MeasuringU (2015). Balanced Latin squares and one design helping the other: I. Scott MacKenzie, "Within-subjects vs. Between-subjects Designs: Which to Use?", York University (2013). Tasks or examples as a sample: Judd, Westfall and Kenny, Journal of Personality and Social Psychology (2012), read in its abstract. The two squares for an odd number are textbook knowledge. The table of what must be alike, the order of steps and the wording are our own.

---

## File: `references/first-click.md`

# First-click test: where do people go first?

Read with `xnm-usability-test-plan` when the question is whether people start in the right place on a page or screen. They see a picture, get a task, and click once. It is quick, works on a sketch, and says nothing about what comes after the click.

| Question | Method |
|---|---|
| Do they start in the right place on **this layout**? | First-click test |
| Do names and structure work, without any layout? | `xnm-tree-testing` |
| Do they get to the end, and what stops them? | Usability test |
| Where do they click in the live product? | `xnm-behavior-analytics-review` |

It does not fit when the way in lies behind something a picture does not show: a menu that opens under the pointer, search results, scrolling, gestures. Show the open state as its own picture, or use a prototype that can be clicked.

## Plan
1. **Decision and questions.** "Do people who want to return an order start in Orders or in Help?" What will change if they do not?
2. **Pictures** at the real size and for the device people use. Real words, no placeholder text. For two versions: different people for each, or the same people with the order changed.
3. **Tasks**, about five or fewer for each picture. Each is a situation with an end, in words that do **not** stand on the screen.

   | Weak | Strong |
   |---|---|
   | "Where would you click to see your orders?" (the menu says Orders) | "The shoes you bought last week do not fit. You want your money back. Where do you click first?" |
4. **The right areas, before anybody clicks.** Mark every place that really leads there, also the second-best way and search, and write down why. Moving an area after seeing the clicks makes the result worthless. A click just beside a target is counted by a rule set now.
5. **People** from the real group. With a handful, moderated, you learn why; for a share that means something, about 30 or more is a common start for one picture; between two versions 30 each show only gaps of about 33 points (50% against 83%, at 80% power), and `xnm-ux-statistics` gives the number for the margin needed. Newcomers and those who know the product are looked at apart.
6. **Order** of tasks changed from person to person. One picture seen many times teaches itself.
7. **Pilot** with two or three people: is the task understood, does the picture load at full size, are the areas right?

**Say to them:** "You will see a page and a task. Click where you would go first. Only the first click counts, and nothing will open. We test the page, not you."

**After each click:** "How sure are you that this is the right place?" (1 not at all, 7 completely), "What did you expect to find there?" For a wrong one the answer is worth more than the click.

## Read it
| Measure | How |
|---|---|
| **First click right** | Count and share of all who saw the task, with interval (`python scripts/ux_stats.py rate 21 30` in `xnm-ux-statistics`). Those who gave up count as not right |
| **Where the others went** | Count for each area. Many in one wrong place: that place promises it. Scattered: nothing on the page does |
| **Time to the click** | The middle value, only to compare tasks or versions. Slow and right: found, but not seen |
| **Sureness** | Beside right and wrong |

| | Sure | Unsure |
|---|---|---|
| **Right** | Works | Found by guessing: make the name or the place clearer |
| **Wrong** | The most serious: they will look for a long time in the wrong place. Give a way across from there, or move the thing | They have no idea: the page lacks a clue |

- A heat map shows where, not how many. Give the numbers with it, and never colour alone.
- No general pass mark. Set the limit before the test by what a wrong start costs, or compare with the present version.
- Two versions: different people `ux_stats.py compare-rates`, the same people `paired-rates`. "Not shown" is not "the same".
- Look at the task before blaming the page: did a word in it lead there?

**Report** for each task: the task word for word, the picture with the right areas, n, share with interval, the two most frequent wrong places with what people expected there, one change, and what the test cannot say.

## Limits to state
- **A right first click is no success.** An often quoted study found 87 % of tasks done after a right first click and 46 % after a wrong one. This goes together; it does not prove that repairing the click repairs the task, since easy tasks have both. Do not promise these figures for another product.
- **A picture is not the product.** In a comparison of clicks on pictures and on five live home pages the shares differed by about 5 to 7 points on average, but for single areas by up to 40, mainly where the live page had menus that open under the pointer or changed its layout.
- It does not test people who use a screen reader or a keyboard: a picture gives them nothing. Test the way in with them on a working page.

**Sources:** the 87 and 46 per cent, and time and sureness as measures: Jeff Sauro, "Getting the first click right", MeasuringU, which quotes the study; the study itself was not read. Pictures against live pages: MeasuringU, "Do click tests predict live site clicks?" (130 people, 2023). Five tasks at most, about 30 people, asking what they expected: GitLab Handbook, "First click testing for navigation". The table of sure and unsure is our own.

---

## File: `references/measuring-load.md`

# Measuring load, overview and interruptions

For a test of demanding work: several things to watch, interruptions, decisions under pressure. What to design for it, and what may be said without any data: `demanding-work.md` in the references of `xnm-cognitive-walkthrough-goms`. An ordinary task needs none of this: success, time, errors and one quick question (SEQ).

**Nobody fills in these scales for users:** not an expert, not an assistant, not "as an estimate". A walkthrough gives a prediction in words, never a score.

| Question | Measure | Mind |
|---|---|---|
| How hard did it feel? | **NASA-TLX** right after the task: mental, physical and time demand, own performance, effort, frustration | Compare two designs with the same task and like people, and look at the six scales, not only the sum. **No agreed limit exists** above which it is too much. Without weighting it is "Raw TLX": usual, say so. Scales left out, changed or translated: say so. What came just before colours the rating. |
| Do they know what is going on? | stop a simulation unannounced, hide the screens, ask what they see, what it means and what comes next, compare with the truth (SAGAT); or ask while it runs and time the answer | needs a simulation and questions prepared with people of the trade. How well it foretells performance is disputed. "Did you have the overview?" measures confidence |
| Do they notice? | events put in on purpose: seen or not, after how long, false alarms | at the worst hour, not on a quiet screen |
| Do they get back? | interrupt in the middle of a step: time to the first right act, steps left out or done twice | also after minutes, not only seconds |

## Setting it up
- **Measure load and performance together.** They can part: good results with high effort leave no reserve; a dull watch can be rated as hard.
- **Practised people,** and practice with the new design before measuring; otherwise the test shows that it is new.
- **The worst hour,** built with people of the trade: how many cases, which calls, which rare event. A quiet screen proves nothing.
- **Tasks of equal difficulty for both designs,** and which design comes first is drawn by lot: `comparing-designs.md`, part 3.
- **Thinking aloud** is itself a second task: not while load, time or noticing is measured.
- **Freezing, questions and ratings disturb** too: not all in one run, and task time and success come from a run without questions inside the task. Put the most important measure first.
- **With people really at work:** never interrupt or freeze real cases that can do harm. Simulation, or watching and asking afterwards.

## What the result may say
"In a simulation of a busy hour 8 of 12 noticed the new case within a minute; effort was rated higher than with the old screen (Raw TLX, same people)." Not: "the load is acceptable", "safe", "68 is good". Few participants: describe what happened, no shares of all users. Whether a difference is more than chance: `xnm-ux-statistics`.

**Sources:** NASA-TLX, weighting, changed scales, no limit, what colours the rating: Sandra Hart, "NASA-Task Load Index; 20 Years Later" (2006), https://humansystems.arc.nasa.gov/publications/HFES_2006_Paper.pdf. Stopping and asking (SAGAT): Mica Endsley, slides (2012), https://ndia.dtic.mil/wp-content/uploads/2012/armaments/WednesdayEndsley.pdf; the dispute about what it foretells: https://pmc.ncbi.nlm.nih.gov/articles/PMC7783317. The setting up is judgement from practice; the figures in the example are invented.

---

## File: `references/mixed.md`

# A mixed test: measuring and understanding in one study

Read with `xnm-usability-test-plan` when one study is to give both figures and reasons.

A mixed test is right when the decision needs both "how well" and "why", and one phase cannot change what the other measures. The measured part decides the number of participants. Ways to do it, from the safest:

| Way | How | What has to be controlled |
|---|---|---|
| Two groups | Some only measured, others think aloud | People and version alike in both. Nobody is in both counts |
| Measure first, talk afterwards | All tasks silent under the quantitative protocol; then go back to single tasks with the recording or the screen | Nothing about the subject is asked before the last measured task. What people say afterwards is memory |
| Measured tasks first, open tasks after | Fixed block, then a block with thinking aloud and probing | Only the first block is measured. The second uses other tasks or is reported as a second attempt |
| One after the other | A qualitative round, repairs, then a measured round | New participants, a frozen version. Figures of the first round are not carried over |

Not mixed: think-aloud and probing inside a task whose time, success or rating is reported as a measure. Thinking aloud made tasks about 20% longer in one series of studies and lowered ratings slightly; the effect on success differed from study to study. If it cannot be avoided, all versions compared get the same protocol, and the figures are not held against a silent benchmark. Write into the plan what could pass from one phase to the next (learning, tiredness, a hint in a question, a changed version) and how it is held off. The report keeps two parts of results, each with its own n, then one section on what they say together.

Analysing it: the part "Mixed" in `analysing.md`.

**Sources:** the effect of thinking aloud on time, ratings and success: MeasuringU, "10 key takeaways from the latest research on thinking aloud" (2023). The four ways and their order are our own judgement.

---

## File: `references/tasks-and-moderating.md`

# Tasks, moderating and the pilot

Read with `xnm-usability-test-plan`. These are the parts of a test that most often spoil the data.

## Writing tasks that do not lead

A task is a short scenario that gives the participant a reason to act and a clear end. It must not tell them how.

| Rule | Leads the participant | Does not lead |
|---|---|---|
| Give a goal, not an instruction | "Tap Reserve on the study room page." | "You and two classmates need somewhere quiet to work this Saturday afternoon. Sort that out." |
| Avoid the words on the screen | "Find the Late fees page." | "You brought a book back a few days late. Find out whether you owe anything." |
| One goal per task | "Sign up, set your campus and reserve a room." | Three tasks, one after another |
| Make it realistic for this person | "Imagine you are a landlord with 40 flats." (to someone who is not) | Use what the screener told you about them, or let them pick their own item |
| Give the details they need, no more | "Reserve something." (nothing to check success against) | "…a room for three people, with a screen, for two hours." |
| Do not reveal the structure | "Go to Settings and change notifications." | "You are getting too many alerts. Make them stop." |
| Say when to stop | (nothing) | "Tell me when you think you are done." |

Before the test, write for every task: the start point, the success rule (what counts as done, checked how), and the stop rule (a time limit, or the point at which the moderator moves on). Order: an easy first task to settle the participant; then by importance, since late tasks get dropped when time runs out. In quantitative mode, vary the order between participants so that learning does not favour the later tasks.

Check each task against this list: could the participant succeed by matching a word in the task to a word on the screen? If yes, rewrite it.

## The session

1. **Welcome.** Who you are, what will happen, how long. "We are testing the design, not you. Nothing you do is wrong." The consent form was read before; say once more what is recorded and who sees it, and ask again before the recording starts.
2. **Warm-up questions** about their own context. They also check the screener.
3. **Think-aloud instruction** (qualitative mode only): "As you go, say what you are looking at, what you are trying to do and what you expect to happen. I may stay quiet or remind you to keep talking. I cannot help during the tasks, but everything you run into is useful to us." Let them practise on something unrelated for a minute.
4. **Tasks.** Read each one aloud and hand it over in writing.
5. **After the tasks.** What stood out, what they would change, any questionnaire.
6. **Close.** Thank them, incentive, what happens to the recording.

## Moderating without steering

The moderator's job is to keep the participant talking and to stay out of the way.

| Situation | Say or do | Do not |
|---|---|---|
| The participant goes quiet | "What are you thinking?" · "Keep talking." | Fill the silence with a hint |
| They ask "Should I tap this?" | "What would you do if I were not here?" | Answer yes or no |
| They ask what something does | "What do you expect it to do?" | Explain the interface |
| They say something vague ("that's odd") | Repeat their words as a question: "Odd?" | Suggest a reason ("because the button is small?") |
| They trail off mid-sentence | Wait. Count to ten in your head | Finish the sentence for them |
| They blame themselves | "That tells us something about the design. You are doing exactly what we need." | Say "don't worry, everyone fails this" (it reports others' results) |
| They are stuck | Wait until the stop rule. Then: "Let's leave that one there," and note an assist or a failure | Rescue early, or let them suffer past the stop rule |
| They ask for your opinion or praise | "I'd like to hear what you think first." Keep a neutral "OK", "mm-hm" | "Good!", "Right!", nodding at correct steps |
| They go off the supported path of a prototype | "That part isn't built. What were you expecting there?" then bring them back | Pretend it is a design problem, or ignore what they expected |

Rules that hold in both modes:
- Ask about what they did, not what they would do. Ask about the future only at the end, and treat the answer as opinion.
- Record an assist every time you help; a task finished with an assist is not a success.
- Observers stay silent and out of sight; they pass questions to the moderator for the end.
- In quantitative mode: no think-aloud, no probing, no conversation during a task. Ask afterwards.

## The pilot checklist

Run it one or two days before the first session, with one person who has not seen the design.

- [ ] Every task can be understood on first reading, without questions
- [ ] No task can be solved by matching its words to a label
- [ ] The prototype or build supports each task and the likely wrong turns
- [ ] The success rule can actually be judged from what is recorded
- [ ] The session fits the time, with a margin
- [ ] Recording, screen sharing, accounts and test data work
- [ ] The consent wording is clear
- [ ] The note-taking form captures what the analysis needs

Change what failed, note what was changed, and exclude the pilot from the results. If the changes were large, pilot again.

**Sources:** realistic tasks, acting instead of describing, no clues: Marieke McCloskey, "Turn User Goals into Task Scenarios for Usability Testing", Nielsen Norman Group (2014). The table for moderating and the checklist are common practice.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
