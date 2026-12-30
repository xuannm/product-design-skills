# Validity, one kind after another

Read with `xnm-research-review` for a report, a decision with consequences, a cause, a comparison, a score, or when somebody asks how valid a result is. For one plain finding, run through it in your head and write only what decides.

**Validity belongs to a statement, not to a study or a method.** The same test can carry "this can go wrong here" and not "this is why sales fell". So never "the study is valid": say which statement, for whom, for which decision.

**Contents:** 1. What kind of statement is it? · 2. The kinds · 3. Is the threat a real one here? · 4. The state of each kind · 5. How to show it

## 1. What kind of statement is it?
It decides which kinds are looked at. The others do not arise; a study that wants to understand is not blamed for having no control group.

| The statement says | Look at |
|---|---|
| **It happens:** this problem, need or behaviour exists | V1, V5; for what people said or meant also "Meaning" |
| **How many, how often** | V1, V2, V4 |
| **A differs from B; it went up** | V1, V2, V4; V3 as soon as a reason is given |
| **This caused that** | V1, V2, V3; V4 and V5 for use elsewhere |
| **A score of something unseen:** satisfaction, trust, effort, ease | V1 first and hardest, then as "how many" |
| **Why, what it means to them** | Meaning, V1, V5 |
| **They will do it** | V1 (does this sign foretell it?), V4, V5 |

A sentence that holds two statements ("half give up because it is long") is taken apart first.

## 2. The kinds
**V1 Measure: does what was recorded stand for what the statement says?** (construct validity)

| Threat | Looks like | What answers it |
|---|---|---|
| The idea is not defined | "engagement", "trust", "easy" with no meaning given | the definition, and the wording that uses the measure's own name |
| A stand-in | time on page read as interest; clicks as success; "would use" as use | a second measure of another kind; the later behaviour itself |
| Only one task, one item, one method | ease shown by one question after one task | another task, item or method that agrees |
| The sign mixes two things | a long visit: absorbed or lost? | what separates the two, such as a recording or whether the goal was reached |
| Reaction to being studied | politeness to the maker, watched behaviour, guessing what is wanted, the charm of the new | neutral person, logs, a look some weeks later |
| Home-made scale | "UX score 8.2" | an established questionnaire, unaltered; or report the single items |
| A scale that works differently in two groups | countries, languages or ages ranked by a mean score | a check that the items work alike; otherwise a measure without a scale, or each group against itself (`measurement.md` in the references of `xnm-survey-design`) |

**V2 Number: is the pattern really there, and how large?** (statistical conclusion validity)

| Threat | Looks like | What answers it |
|---|---|---|
| Too few to see it | "no difference" from a small sample | the interval; "not shown" instead of "equal" |
| Searched until found | one of many segments or measures is reported, or the test was stopped when it looked good | what was fixed beforehand; all comparisons shown |
| Rows that are not separate | sessions, visits, attempts or mentions counted as participants | participants as the unit; events only with the number of participants behind them, or "number of people unknown" |
| Noisy measure or uneven sessions | different moderators, prompts, tracking gaps; a score with no word on its reliability | the same procedure; how much is missing; the reliability in this data |
| Real but tiny | "significant" with no size | the size, against what would change the decision |

Calculations: `xnm-ux-statistics`.

**V3 Cause: did this bring it about, and not something else?** (internal validity)

| Threat | Looks like | What answers it |
|---|---|---|
| Order in time | heavy users rate it higher: which came first? | the sequence |
| Different people | those who chose the new version were keener already | assignment by chance; the same people before and after |
| Something else happened | a campaign, season, price, failure in the same weeks | a group without the change in the same period |
| It would have changed anyway | people learn; a very bad week is followed by a normal one | a longer series before the change |
| Who dropped out | only those who finished are compared | count from the start, for each group |
| Practice and order | version B always second | order changed between people |
| Measuring changed | new event definition, new wording | the same measure on both sides |

**V4 Carrying over: does it hold for the people, places, versions and times of the decision?** (external validity)

| Threat | Looks like | What answers it |
|---|---|---|
| Other people | customers for non-customers, experts for beginners, one country for all | somebody from the missing group; or the limit in the sentence |
| Other version of the thing | a prototype, an early release, another price | what changed, and whether it touches the finding |
| Other place, device or market | desktop for phone | one check there |
| Other outcome | easier to use, therefore bought more | that outcome itself |
| Other time | before a rule, a season or a competitor changed things | the date, and what has happened since |

A few people chosen for their differences can show that something exists, and a mechanism may hold elsewhere. How common it is, they do not show.

**V5 Real use: did people behave as they would without us?** (ecological validity)
Compare five things with real life: **person** (own goal, own data, own money), **task** (theirs or given; told where to look?), **surroundings** (noise, hurry, interruption, other people), **thing** (device, connection, speed, real content), **help** (a moderator who waits, prompts or explains). Name only the difference that could change this statement. Nearer to life is not always better: a rough prototype at a desk is often enough to find a problem, and seldom enough for how long it takes, how often it happens or whether people will come back.

**Meaning: is this reading of people's words to be trusted?** (for qualitative material, in place of V2 and V3; trustworthiness after Lincoln and Guba)

| Ask | Looks sound | Looks weak |
|---|---|---|
| **Credible:** would they recognise themselves? | several passages for each person, a second source, cases that do not fit are discussed; participants were shown the reading | one quotation for each theme; the question suggested the answer |
| **Transferable:** can a reader judge whether it fits elsewhere? | who, where, when and under which conditions is described | "users" |
| **Dependable:** can the way from notes to theme be followed? | guide, changes to it and coding steps are kept | themes appear from nowhere |
| **Confirmable:** does it come from the material, not from hope? | evidence IDs; the researchers say what they expected and their part in the product | the maker interviewed, read and concluded alone |

That participants agree with a reading supports it and does not prove it. Do not ask such work for significance, a random sample or a percentage.

## 3. Is the threat a real one here?
A threat that can be imagined is no finding: every study has all of them. Three questions, and it is reported only if the first two are answered with something from the material:
1. **How** would it have worked here, step by step?
2. **What shows it,** or makes it likely? If the material is silent, it is a question to the author, not a fault.
3. **Which way does it push?** Towards the claim: the claim loses. Against it: the claim holds in spite of it and may even be stronger (people were helped, and still failed). Unknown: say so.

The eight biases met most often in product research, with their signs and checks: `biases.md`.

One cause of doubt is reported once, under the kind where it does most harm to the statement.

## 4. The state of each kind
| State | Means | What follows |
|---|---|---|
| **Holds** | the likely threats are answered by the design or the data | nothing to add |
| **Limited** | holds within a border that can be named | the border goes into the sentence |
| **Broken** | a real threat could by itself produce this result | not shown, or wrong; if the decision rests on it, a serious fault |
| **Cannot be judged** | the material does not say | name the one thing to ask for |
| **Does not arise** | this kind of statement does not need it | not mentioned |

**The weakest kind that the statement needs sets the limit** for how sure it can be. A large sample does not repair a wrong measure, and a clean experiment does not carry its result to other people. No points, no sum, no average.

- V1 broken: stop there. The other kinds would judge a statement about something else.
- V3 broken, V1 and V2 hold: drop the "because", keep the difference.
- V4 or V5 limited: keep the statement, name the group or situation; ready with limits.
- Cannot be judged, and it could turn the decision: find out more first. Could not turn it: say it in half a line and go on.

Strict control and closeness to life pull against each other. Do not ask one study for both: ask which one this decision needs more, and whether a second source covers the other.

## 5. How to show it
Within the table of statements, in plain words: "holds for those who finished; nobody who gave up was asked". The names of the kinds are for you, unless the reader uses them. For a full report or when validity was asked for, one row for each statement that matters:

| Statement | Measure | Number | Cause | Carrying over | Real use | Meaning | What limits it |
|---|---|---|---|---|---|---|---|

Leave out columns in which nothing arises.

**Example** (invented). "The new form made ordering easier: the score rose from 62 to 74, so we roll it out in all countries." Known: 40 participants, all customers in one country; everybody saw the old form first.

| Statement | Measure | Number | Cause | Carrying over | Real use | What limits it |
|---|---|---|---|---|---|---|
| The new form is easier, because of the redesign, everywhere | holds: known questionnaire, unaltered | cannot be judged: no interval | broken: old form always first, practice pushes towards the claim | broken: one country for all | limited: invented orders | order of the forms |

Wording that holds: "In one country, 40 customers rated the new form higher after having used the old one. Whether the form or the practice did it is open." Outcome: find out more first. Smallest check: the same test with half the people starting with the new form. The other countries come after that, beginning with the one whose addresses or payment differ most.

**Sources:** V1 to V4 and most of their threats: William R. Shadish, Thomas D. Cook and Donald T. Campbell, "Experimental and Quasi-Experimental Designs for Generalized Causal Inference" (2002), here put into the words of product research, read through later articles that cite it: Matthay and Glymour, "A Graphical Catalog of Threats to Validity", Epidemiology (2020), and Petursdottir and Carr, Behavior Analysis in Practice (2018). Threats in UX studies: Raluca Budiu, "Internal vs. External Validity", Nielsen Norman Group (2021). Measures and scales: Jeff Sauro, "Assessing the Validity of Your Research", MeasuringU (2014). Real use: Marcilly and others, "Usability Evaluation Ecological Validity: Is More Always Better?", Healthcare (2024); it studied one device with 30 people. Meaning: the criteria of Lincoln and Guba as described by Korstjens and Moser, European Journal of General Practice (2017). The choice by kind of statement, the states, the rule of the weakest kind and the five things of real use are our own arrangement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
