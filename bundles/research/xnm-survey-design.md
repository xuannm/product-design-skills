# xnm-survey-design

> Design or review a survey for product research. Use when the team needs numbers from many people: how many, how often, how satisfied, or which items of a list matter most and least (MaxDiff, best-worst scaling); also whether a scale is reliable and whether scores of groups, countries or languages may be compared. Not for understanding reasons in depth (xnm-user-interviews) or for finding usability problems (xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Survey Design

Use when the question is "how many" or "how much" and the people can report the answer accurately about themselves. A survey measures what people say; it cannot observe behaviour and is poor at explaining why.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-survey-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The decision to inform and the few numbers that would change it.
- The population, how it can be reached, and the expected response rate.
- Where the survey sits in the product cycle (before design, during testing, after release).

## Process
1. **Method check.** For each thing to be learned, can people report it about themselves? "Why" goes to interviews, "can they use it" to a test, what a log already holds to the log.
2. **Analysis first.** For every question: how the answer is analysed and which decision it feeds. No use, no question.
3. **Questions.** Several answers that will make one score, a scale that is changed or translated, or groups that will be compared by a score: `references/measurement.md` before the wording is fixed. Order: screening, behaviour, attitude, personal details last unless they decide who takes part. An open question on a topic stands before the closed ones that would name the answers. As short as the decisions allow; state the expected time.
   Which of many items matter most: people rate nearly everything as important. From about 8 items on, let them choose the most and the least important in small sets: `references/maxdiff.md`, sets and scores with `scripts/maxdiff.py`.
4. **Sampling.** Who is invited, how, and what bias that brings: `choosing-people.md` in the references of `xnm-discovery-plan`. The size for the precision wanted, per group if groups are compared, calculated with `xnm-ux-statistics` and set against how many will answer. A form that shuts nobody out: `including-people.md` in the references of `xnm-discovery-plan`.
5. **Pilot** with a few people from the population: let them say in their own words what each question asks and how they came to their answer. Revise. If the options of a closed question are a guess, ask it openly in the pilot and take them from the answers.
6. **Analysis plan.** Tables per question, cross-tabs named in advance, how open answers will be coded (`xnm-qualitative-analysis`).

## Rules for questions
| Code | Rule | Weak | Strong |
|---|---|---|---|
| SUR-01 | One idea per question | "Rate the speed and accuracy of results." | Two questions |
| SUR-02 | Neutral wording. A corrected question or scale still measures the same: the quality asked about (useful stays useful and does not become easy), the thing it is asked of and the period. A change on purpose is named | "How useful do you find our improved search?" | "How useful or not useful is the search for what you need to do?" |
| SUR-03 | Options complete, not overlapping, with "none" or "does not apply" where real | "Which device do you use?" Phone / Laptop | …plus Tablet, Other, "I don't use it" |
| SUR-04 | Scales balanced, labelled, the same way throughout | Excellent / Very good / Good / Fair | Very poor / Poor / Neither poor nor good / Good / Very good |
| SUR-05 | A specific short period or the last occasion | "How many times did you contact support last year?" | "In the last 30 days, did you contact support?" then how many times |
| SUR-06 | An answer about the future is no forecast | "Would you use it?" as demand | What they did, paid or gave up last time |
| SUR-07 | Nothing required that people may not know or want to say | Income, required | "Prefer not to say" |
| SUR-08 | Standard instruments (SUS, NPS, SEQ) unchanged, or not called by those names | SUS with eight items | All ten, word for word |
| SUR-09 | Personal data only when needed, with the purpose | Date of birth "for statistics" | Age group, and what it is for |
| SUR-10 | The general rating before the particular ones; nothing earlier names the answer to a later question | Ten complaints, then "How satisfied are you?" | The rating first |
| SUR-11 | Where one answer looks better (health, money, diligence), both are made acceptable | "Do you read the terms?" | "Some people read them, others skip them. What did you do last time?" |
| SUR-12 | Ask about the thing itself, not for agreement with a statement: people tend to agree. A standard instrument keeps its form | "The app is easy to use. Agree?" | "How easy or difficult is the app to use?" |
| SUR-13 | Options without a natural order change place from person to person; scales keep theirs | The same brand always first | Order drawn for each person |
| SUR-14 | To measure change, the words, the scale, the place in the questionnaire, the way of asking and the group stay the same. If one has to change, whether old results still compare is judged anew; not shown: a new series (`references/measurement.md`, part 1) | A better wording or scale in the second wave, the line drawn on | The old one kept; or both once in the same wave, each for a random half, and the break marked |
| SUR-15 | A score made of several items comes with its reliability in this data; scores of groups or languages are ranked only if the scale was shown to work alike in them | "Satisfaction: A 4.4, B 3.8, so A is happier" | "A answered 0.6 higher; whether the scale works alike was not checked" |

## Analysing results that are provided
Check completion, speeders and straight-lining; in paid panels and open links also doubled devices, contradictions and open answers that fit any question. A single trap question no longer keeps out programs that answer like people; a known way of inviting does more. Rules for leaving somebody out are fixed before the results are seen, and the number left out is given. Sample size and response rate stand with every figure, ranges beside point values, the whole distribution rather than only a mean. Weak differences are labelled so, and nothing is said about people who were not sampled: "62% of the 214 newsletter subscribers who answered (9% response rate) chose dark mode; subscribers are not typical of all customers", not "customers want dark mode (62%)". To be read beside other data: `xnm-research-synthesis`, with the exact question, who was invited and who answered.

Those who gave up before the question, answers that sound good, and memory: signs and checks in `biases.md` in the references of `xnm-research-review`.

When reviewing a questionnaire, change only what breaks a rule, and say which questions can stay. A corrected question still measures what the decision needs; if the old one measured the wrong thing, say so and name the change.

## Output
```
# Survey – <topic> – <date>
## Decision to inform · what a survey can and cannot answer here
## Questionnaire (question, type, options, why it is asked, how it is analysed)
## Sampling, sample size and known bias
## Pilot notes
## Scores: reliability, and what allows a comparison (only if there are any)
## Analysis plan
## Findings (only when data is provided), with sample sizes and limits
```

**Sources:** Pew Research Center, "Writing Survey Questions" (order, agreement, options, pretest, change over time, two versions for random halves).

---

## File: `references/maxdiff.md`

# MaxDiff: what matters most and least

Read with `xnm-survey-design` when many people are to say which of a list of features, needs, messages or problems matter most to them. In each question a person sees four or five items and picks **the most and the least important**. Rated one by one, nearly everything is "very important"; here nobody can give everything the top mark.

## Does it fit?
| Situation | Take |
|---|---|
| About 8 to 25 items of one kind, a choice to be made between them, 200 or more people can be reached | **MaxDiff** |
| Up to about 7 items | Let people rank them, or pick their top three |
| Fewer people than that | Interviews about real cases. The list can be sorted by hand while talking: the reasons are the result, no scores |
| How good, how satisfied, better than last year | A rating scale. MaxDiff has no absolute level |
| Important **and** badly served today | `opportunity-score.md` in the references of `xnm-persona-jtbd`, or MaxDiff for importance beside a question on satisfaction |
| What a feature does to satisfaction: expected, or a delight | Kano, see `xnm-prioritization` |
| Combinations and prices ("this with that for so much") | Conjoint analysis: a specialist, software made for it, and usually hundreds of people. Not imitated with MaxDiff |
| What people really do | Behaviour. This is what they say |

## Items
The result can be no better than the list. It comes from interviews, tickets and data, not from the team's wish list alone.

| Rule | Weak | Strong |
|---|---|---|
| One thing each | "Fast and safe payment" | Two items |
| All of one kind and one size | "Dark mode" beside "a better experience" | "Change the colours to dark" beside "See the total before paying" |
| Clear without explanation, in the people's words | "Smart sync" | "The list is the same on my phone and my computer" |
| What it gives, without praise | "Lightning-fast search" | "Find an old order in a few seconds" |
| No two that say the same | "Cheaper delivery", "Low shipping costs" | One of them: two take the choices from each other |
| About the same length | One of two words, one of three lines | |

What has to be there anyway (law, safety, access, privacy) is **not** put to the vote. An item that somebody cannot use or does not know: explain it before, or ask only those whom it concerns.

## Building it
1. **The question,** the same throughout and tied to a situation: "When you order for your team: which of these is **most** important to you, which **least**?" One meaning only: important, or likely to make me change, or annoying. Not "best".
2. **Sets.** Four or five items, never more than half of the list. Each person sees each item about three times. Sets for each person = items × 3 ÷ items in a set: 12 items in fours are 9 sets, 20 in fives are 12. More than about 15 tire people: shorten the list.
3. **Balance.** Each item as often as the others, each pair about as often, each in every place, and several versions of the questionnaire. Do not do this by hand, and do not draw at random without checking:
   `python scripts/maxdiff.py design items.txt --out design.csv` (one item a line; 10 versions; `--per-set 5`, `--times 3`). It prints how often items and pairs appear. A survey tool with a MaxDiff question does the same by itself: use its design and its export.
4. **Around it.** One trial set on another subject. Before or after: what the person did lately on the subject, so that groups can be formed. After it one open question on the choice at the top: "What makes this so important to you?"
5. **For an absolute sense,** which MaxDiff cannot give, ask at the end for each of the top items, or a few: "Would you miss it if it were not there?" with a real answer for "no". Specialists build this in as an "anchored" MaxDiff.
6. **Accessible and small screens:** one set for each screen, each item a full line with two choices, usable by keyboard and with a screen reader. Two columns of tiny circles in a table are not.
7. **Pilot** with five to ten people thinking aloud: do they understand each item in the same way, are there sets where everything is alike to them, how long does it take?

**How many people?** At least about 200, and 200 for **each** group that is to be compared, is the rule of thumb of the makers of such software; others say 100 as the least or 300 in all. To calculate it: the score of a person mostly spreads by about 0.5, so 200 people give a margin of about ±0.07 (`ux_stats.py size-mean --sd 0.5 --margin 0.07` in `xnm-ux-statistics`); take the spread from your pilot. Many people do not repair a list that was badly chosen or the wrong people asked: `choosing-people.md` in the references of `xnm-discovery-plan`.

## Scoring
`python scripts/maxdiff.py score design.csv answers.csv` with one row for each person and set: person, version, set, best, worst.

**Score = (times best − times worst) ÷ times shown,** for each person, then the mean: +1 always best, 0 as often best as worst, or never chosen, −1 always worst. The script gives the interval over **people** (sets of one person are not independent), names items that are not told apart, leaves out incomplete answers and says how many, and names answers that look like clicking anywhere. Groups named beforehand: `--by group`.

This count is enough for the order of a balanced list in a whole group. **Not enough** for the score of single persons, for segments looked for in the data, for "which three features together reach most people" (TURF), and for designs with forbidden pairs or uneven sets. That needs a hierarchical Bayes model, in survey software or by a statistician. Never call the count a share of preference.

## Reading it
| Do | Not |
|---|---|
| "Of these 12, people choose 'see the total' most often as most important: +0.46 (0.39 to 0.53)" | "46% want it" |
| Speak of blocks: "the first three are not told apart from each other" | A rank for every item, or the second decimal |
| "Last **in this list**": it may still be wanted. "First": the best of these, perhaps not worth building | "Nobody needs it", "users demand it" |
| Look at best and worst apart. Often both best and worst: people are divided, look at the groups | Only the difference, in which a divided item looks like one nobody cares about |
| Compare groups by the order and the gaps, with intervals | A higher score in group A as "A wants it more": it is higher only against the other items |
| Compare with another survey only if the list was the same. One item more or less changes all scores | Scores from two lists in one chart |

Before a decision: effort, strategy and duties are not in here; the result is **one** column of evidence for `xnm-prioritization`. Set the top against behaviour, and hold on to an item that matters much to a small group, above all for access or safety.

## Hand over
Question and list word for word and where the items came from; who was asked, how many answered, how many were left out and why; sets, versions; the table with best, worst, score and interval; the blocks; groups that were named beforehand; what the reasons say; what it does not say.

**Sources:** items in a set, balance, linking, counting against models, the relative scale and anchoring: Sawtooth Software, "The MaxDiff System Technical Paper" (version 9, 2020), and its "MaxDiff Calculator & Design Guidelines" (three times each, under half the list, 200 people). 300 in all, 8 to 25 items: Qualtrics, "MaxDiff Analysis Technical Overview". 100 as the least, and that it gives no reasons: Bentley University User Experience Center. Ratings tell items apart less well, best-worst takes about three times as long: "How Good Is Best-Worst Scaling?", Quirk's (the magazine of the trade). Normalised best-worst scores rest on the maxdiff model, though a closed-form solution fitted several data sets better: Marley, Islam and Hawkins, Journal of Choice Modelling (2016; summary read). Several of these firms sell such software. The rules for items, the spread of 0.5 and the reading table are our own.

---

## File: `references/measurement.md`

# Can this score be trusted, and may the groups be compared?

Read when several answers are added to one score, when a questionnaire is shortened, changed or translated, when scores are followed over time, or when groups, countries or languages are set side by side. Whether the score measures the right thing at all: `validity.md` (V1) in the references of `xnm-research-review`. Calculations: `scripts/ux_stats.py` of `xnm-ux-statistics`.

**Contents:** 1 Take, change or make a scale, and what happens to older results · 2 Is it steady? · 3 May the groups be compared? · 4 When it cannot be shown · 5 How to report it

Three questions, in this order. A no ends the way:
1. **Does it measure what we mean?** (validity)
2. **Would it give the same again?** (reliability)
3. **Does it measure the same in both groups?** (fair comparison)

A scale can be steady and wrong, like a clock that is always ten minutes fast. It cannot be right and unsteady.

## 1. Take, change or make a scale
| Way | Then |
|---|---|
| **Known questionnaire, word for word** | reliability from its publication is a first sign; it belongs to those people, not to yours. Give your own figure when you have the answers |
| **Known, but changed** (word swapped, item left out, other number of points, other language) | say what was changed. Published averages and marks no longer hold without a check |
| **Own scale** | only if none fits. Write down what is meant and what not; more items than needed; let people explain each one; first round to choose the items, **a second round with other people** to judge the scale |
| **One question** | often enough for something plain and concrete ("How easy was this task?"). Its steadiness can only be shown by asking again |

Items that say the same thing in other words raise the figure and tell nothing new.

**Your own question or scale is changed, and older results exist.** Other labels, another number of points, another order, another period or another thing asked about can each move the figures while nobody's opinion has moved.
1. **Is it the same question still?** Quality asked about, thing and period as before: go on. One of them differs: it is a new question with a new series, and the old results answer the old one.
2. **Is the change worth the break?** A scale that leans to one side is worth correcting; a nicer word seldom is.
3. **Run both once,** in the same wave, each for a random half. The gap between the halves is what the change does, with its interval (`xnm-ux-statistics`). Not both to the same person one after the other: the first answer colours the second. A gap that is not significant does not show that the two are alike; say how large a gap could have been missed.
4. **No such run:** two series, the break marked in the chart and in the text, no "up" or "down" across it. The same for a target or a share such as "top two answers" that was set on the old scale.
5. **Old figures are not recalculated by stretching** (4 points drawn out to 5): that takes the steps to be equally far apart and leaves out what the labels say. Joining series is work for a specialist, and is reported as an estimate.

Example: Excellent / Very good / Good / Fair becomes Very poor / Poor / Neither poor nor good / Good / Very good. It still asks about quality, but "Good" was next to the lowest answer and is now next to the highest. The old share of "Good" and the new one are not to be compared.

## 2. Is it steady?
| What could make it waver | Look at | Script |
|---|---|---|
| the choice of items | do they go together: Cronbach's alpha, or better omega | `scale answers.csv:Q1,Q2,Q3 --reverse Q2 --range 1-5` |
| the day | the same people again, nothing having changed in between: ICC for absolute agreement | `retest answers.csv:first,second` |
| the one who judges | two people judge the same: `two-readers.md` in the references of `xnm-qualitative-analysis` | `agreement` |

Before calculating: one row for each person, missing answers decided on, items worded the other way round turned.

**Reading alpha.**
- It says how closely the items go together. It does **not** show that they measure one thing; two topics in one scale can still give a high figure. That takes a factor analysis with a statistics package.
- It assumes that every item counts the same. Where that is not so it is usually too low, and errors that items share can make it too high. **Omega** does without the first assumption: ask for it when a package is at hand. Two items: the Spearman-Brown figure, which the script adds.
- 0.7 is a habit, not a law. More is needed to judge one person than to compare large groups. Near 1 it often means the same question asked over and over.
- Always with its interval. With 20 people it is so wide that "0.78" says little.
- "Alpha without it" is a hint for reading the item again, not an order to delete. An item goes only if its content can be spared, and the shorter scale is checked with new people.
- Items that together **make up** the thing (price, speed and range make up an offer) need not go together. Alpha is the wrong question there; report them one by one.

**Reading a repeat.** Far enough apart that people forget their answers, near enough that nothing has changed; say which gap and why. The lower end of the interval counts, not the middle. Common words: below 0.5 poor, up to 0.75 moderate, up to 0.9 good; the authors who propose them ask for 30 or more different people. A shift of all lowers the figure on purpose. "Smallest change of one person": below it a rise from 62 to 66 is noise **for that person**; a mean of many people can still have moved.

**A low figure** makes real differences and relations look smaller. So "no effect" with an unsteady scale is not shown.

## 3. May the groups be compared?
Two countries, two languages, young and old, telephone and web, with and without a screen reader: a gap between their scores is a gap in the thing, **or** in how the questions were understood, how the scale was used, how they were asked, or who answered. Go down the list; stop at the first that cannot be answered.

| Ask | Looks like a fault | What helps |
|---|---|---|
| **Same thing meant?** Does the idea exist in both? | "privacy" that means the family in one place and companies in the other | conversations in both groups before the survey; else two studies |
| **Same question?** | translated word for word; "fair" that became "good"; a step missing | two translators apart, a talk about the differences, somebody who decides, a trial with people in **each** language, all of it written down. Translating back and comparing shows little: judge the text in the new language itself |
| **Asked the same way?** | app here, telephone there; read aloud to some; another season | the same, or both ways within each group, so that the way can be told apart |
| **Scale used the same way?** | one group likes the ends, one the middle, one says yes more easily | below |
| **Do the items work the same?** | one item is far lower in one group while the others agree | below |
| **Same kind of people?** | customers of ten years here, newcomers there | compare like with like; name what differs |

**How a scale is used differs between countries.** In a study of 26 of them agreeing, ends and middle were chosen differently by region, and the language of the questionnaire mattered too. What helps, beforehand: ask about the thing instead of agreement; ask what was done, how often, when last; let people choose or rank (`maxdiff.md`). Afterwards: show the whole distribution, not only the mean. **Not:** setting each group's own mean to zero and then comparing the means; that wipes out the very difference asked about.

**Do the items work the same?** (measurement invariance) This needs a model, a statistics package and somebody who knows it, and many people in each group; with 30 each it cannot be settled. What each step allows:

| Shown to be the same | You may compare |
|---|---|
| nothing, or not checked | within each group only: which item is lowest, how it moves over time |
| the same items belong together | that the idea has the same parts |
| and each item counts as much | how the score goes with other things in each group |
| and people of equal opinion give equal answers | **the means** |

The last step is the one that is claimed and seldom checked. In 126 published articles it held fully in a little over half of the checks. If only one or two items fail, a specialist can free them and see whether the result stays; otherwise no comparison of means.

**A first look without a model:** `scale answers.csv:Q1,Q2,Q3 --by language` gives the figure for each group and how far each item stands from the middle of the items. An item that stands elsewhere in one group is read again with people of that group. No such item is **not** a proof.

## 4. When it cannot be shown
Most product teams end here, and that is no failure. In this order:
1. **Compare with something that does not hang on a scale:** done or not, errors, came back, contacts to support.
2. **Compare each group with itself:** before and after, this task against that one, the lowest item. Then set the *movements* side by side, with care.
3. **Say it as it is:** "Answers in A were on average 0.4 higher than in B. Whether A is more satisfied or answers more kindly is not known."
4. No ranking of countries, no target such as "all markets above 4.2", no bonus on it.

The same holds for a mark from outside (an average for a known scale): same words, same moment, similar people, or it is no measure for you.

## 5. How to report it
Name and version of the scale, changes, language, how it was asked · people in each group · the figure for steadiness **in this data**, with interval and kind · what was checked for the comparison, and what not · the sentence that holds.

| Weak | Strong |
|---|---|
| "The scale is validated." | "Known scale, one word changed; alpha here 0.84 (95 % interval 0.80 to 0.88, 5 items, 160 people)." |
| "Alpha is 0.9, so it measures trust." | "The items go together. That it is trust rests on the interviews and on who left afterwards." |
| "Country A 4.4, country B 3.8: people in A are happier." | "A answered 0.6 higher. Not checked whether the scale works alike; both finish the task equally often." |

**Sources:** a changed question, two versions for random halves: Pew Research Center, "Writing Survey Questions"; series broken by a changed scale, and how differently they can be joined: de Jonge, Kamesaka and Veenhoven, Survey Research Methods (2021). What alpha assumes, omega: Daniel McNeish, "Thanks Coefficient Alpha, We'll Take It From Here", Psychological Methods (2018). Two items: Eisinga, te Grotenhuis and Pelzer, International Journal of Public Health (2013). Repeat, ICC for absolute agreement: Qin and others, Quality of Life Research (2019); words for its size, interval, 30 people: Koo and Li, Journal of Chiropractic Medicine (2016). Steps of invariance, what each allows, how often it holds: Putnick and Bornstein, Developmental Review (2016). Use of scales by country: Anne-Wil Harzing, "What if fully agree doesn't mean the same thing across cultures?" (2017), on her study of 26 countries (2006); remedies and effects: Van Vaerenbergh and Thomas, International Journal of Public Opinion Research (2013). Questionnaires in several languages: Cross-Cultural Survey Guidelines, University of Michigan, chapter on translation. The order of questions, the steps for a changed question, the first look by item and part 4 are our own. The examples are invented.

---

## File: `scripts/maxdiff.py`

```python
#!/usr/bin/env python3
"""MaxDiff (best-worst scaling): balanced sets, and count scores with intervals. Standard library only, no network.

  python maxdiff.py design items.txt --out design.csv [--per-set 4] [--times 3] [--versions 10]      one item a line; writes the sets
  python maxdiff.py score design.csv answers.csv [--by group] [--json]                               scores each item

answers.csv: one row for each person and set, columns person, version, set, best, worst (item IDs such as M01), and any column to compare groups by.
Score of an item for one person = (times best - times worst) / times shown, from -1 to 1; then the mean over people, with its interval.
The score compares the items of this list with each other. It does not say whether people want any of them.
What it cannot see: who was asked, whether an item was understood. For scores of single people or segments found in the data a hierarchical Bayes model is needed.
Exit code: 0 done, 2 wrong call or unusable data.
"""
import argparse, collections, csv, itertools, json, math, pathlib, random, sys
from statistics import NormalDist, mean, stdev

LEAST = 10                   # people below which no interval is given


class Bad(ValueError):
    pass


# --- the sets -------------------------------------------------------------------------------------------------------------------
def one_version(k, m, sets, seen, pairs, rnd):
    """One questionnaire: every item as often as the others, give or take one; pairs that met least are put together."""
    mine, out = [0] * k, []
    near = collections.Counter()
    for _ in range(sets):
        chosen = []
        while len(chosen) < m:
            free = [i for i in range(k) if i not in chosen]
            few = min(mine[i] for i in free)
            free = [i for i in free if mine[i] == few]
            chosen.append(min(free, key=lambda i: (sum(near[frozenset((i, j))] for j in chosen), sum(pairs[frozenset((i, j))] for j in chosen), seen[i], rnd.random())))
            mine[chosen[-1]] += 1
        for p in itertools.combinations(chosen, 2):
            near[frozenset(p)] += 1
        out.append(chosen)
    return out, mine, near


def linked(sets, k):
    """Can every item be compared with every other one, directly or by way of others?"""
    reach, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for s in sets:
            if i in s:
                todo += [j for j in s if j not in reach]
                reach |= set(s)
    return len(reach) == k


def design(k, m, times, versions, seed=1, tries=60):
    if not 3 <= m <= 6:
        raise Bad("3 to 6 items in a set; 4 or 5 is usual")
    if 2 * m > k:
        raise Bad("%d items in a set of %d in all: a set should hold at most half of the items. With fewer than about 8 items a plain ranking does" % (m, k))
    if times < 1 or not 1 <= versions <= 200:
        raise Bad("each item at least once for each person, and 1 to 200 versions")
    rnd, sets = random.Random(seed), math.ceil(k * times / m)
    seen, pairs, place, out = [0] * k, collections.Counter(), collections.Counter(), []
    for _ in range(versions):
        best = None
        for _ in range(tries):
            got = one_version(k, m, sets, seen, pairs, rnd)
            if not linked(got[0], k):
                continue
            rank = (max(got[2].values()), sum((pairs[p] + n) ** 2 for p, n in got[2].items()), sum((seen[i] + n) ** 2 for i, n in enumerate(got[1])))
            if best is None or rank < best[0]:
                best = (rank, got)
        if best is None:
            raise Bad("the items cannot be linked with so few sets; show each item more often")
        chosen, mine, near = best[1]
        rnd.shuffle(chosen)
        for s in chosen:                                   # every item about as often in each place
            free, line = list(range(m)), [None] * m
            for i in sorted(s, key=lambda i: rnd.random()):
                at = min(free, key=lambda p: (place[i, p], rnd.random()))
                free.remove(at)
                line[at] = i
                place[i, at] += 1
            s[:] = line
        for i, n in enumerate(mine):
            seen[i] += n
        pairs.update(near)
        out.append(chosen)
    all_pairs = [pairs[frozenset(p)] for p in itertools.combinations(range(k), 2)]
    return out, {"items": k, "in a set": m, "sets for each person": sets, "versions": versions, "shown in all versions": [min(seen), max(seen)], "pairs meet": [min(all_pairs), max(all_pairs)]}


# --- the scores -----------------------------------------------------------------------------------------------------------------
def t_quantile(p, df):
    """Student's t from the normal quantile (Cornish-Fisher expansion); good to about 0.005 from 9 degrees of freedom on."""
    z = NormalDist().inv_cdf(p)
    return z + (z ** 3 + z) / (4 * df) + (5 * z ** 5 + 16 * z ** 3 + 3 * z) / (96 * df ** 2) + (3 * z ** 7 + 19 * z ** 5 + 17 * z ** 3 - 15 * z) / (384 * df ** 3)


def table(path):
    with pathlib.Path(path).open(encoding="utf-8-sig", newline="") as f:
        first = f.readline()
        f.seek(0)
        rows = list(csv.DictReader(f, delimiter="\t" if "\t" in first else ";" if first.count(";") > first.count(",") else ","))
    return [{(k or "").strip().casefold(): (v or "").strip() if not isinstance(v, list) else "" for k, v in r.items()} for r in rows]


def read_design(path):
    rows = table(path)
    if not rows or not {"version", "set", "place", "item", "text"} <= set(rows[0]):
        raise Bad("the design needs the columns version, set, place, item, text, as this script writes them")
    sets, text = collections.defaultdict(list), {}
    for r in rows:
        sets[r["version"], r["set"]].append(r["item"])
        text[r["item"]] = r["text"]
    return dict(sets), text


def by_chance(sets, rnd, rounds=400):
    """Spread of scores that somebody reaches who clicks anywhere: the value that 95 of 100 such people stay below."""
    out = []
    for _ in range(rounds):
        n = collections.Counter()
        for s in sets:
            a, b = rnd.sample(s, 2)
            n[a] += 1
            n[b] -= 1
        out.append(sum(v * v for v in n.values()))
    return sorted(out)[int(0.95 * rounds) - 1]


def people(sets, rows, by=None):
    need = {"person", "version", "set", "best", "worst"} | ({by} if by else set())
    if not rows or not need <= set(rows[0]):
        raise Bad("the answers need the columns %s" % ", ".join(sorted(need)))
    versions = collections.defaultdict(dict)
    for (v, s), items in sets.items():
        versions[v][s] = items
    got, group = collections.defaultdict(dict), {}
    for n, r in enumerate(rows, 2):
        p, key = r["person"], (r["version"], r["set"])
        if not p:
            raise Bad("line %d: no person" % n)
        if key not in sets:
            raise Bad("line %d: version %s, set %s is not in the design" % (n, *key))
        if got[p] and next(iter(got[p]))[0] != key[0]:
            raise Bad("line %d: %s has answers from two versions; is this one person?" % (n, p))
        if key in got[p]:
            raise Bad("line %d: %s answered set %s twice" % (n, p, key[1]))
        if by:
            if group.setdefault(p, r[by]) != r[by]:
                raise Bad("line %d: %s is in two groups" % (n, p))
        if not r["best"] or not r["worst"]:
            continue
        for x in (r["best"], r["worst"]):
            if x not in sets[key]:
                raise Bad("line %d: %s was not shown in this set" % (n, x))
        if r["best"] == r["worst"]:
            raise Bad("line %d: the same item is best and worst" % n)
        got[p][key] = (r["best"], r["worst"])
    full, part, flat, rnd, limit = {}, [], [], random.Random(1), {}
    for p in dict.fromkeys(r["person"] for r in rows):
        v = next(iter(got[p]))[0] if got[p] else None
        if v is None or len(got[p]) < len(versions[v]):
            part.append(p)
            continue
        shown, net, best, worst = collections.Counter(i for s in versions[v].values() for i in s), collections.Counter(), collections.Counter(), collections.Counter()
        for b, w in got[p].values():
            net[b] += 1
            net[w] -= 1
            best[b] += 1
            worst[w] += 1
        if v not in limit:
            limit[v] = by_chance(list(versions[v].values()), rnd)
        if sum(x * x for x in net.values()) <= limit[v]:
            flat.append(p)
        full[p] = {"score": {i: net[i] / shown[i] for i in shown}, "shown": shown, "best": best, "worst": worst, "group": group.get(p, "")}
    return full, part, flat


def score(full, items, confidence=95):
    n, k = len(full), len(items)
    if n < 2:
        raise Bad("no scores from fewer than two people with complete answers")
    values = {i: [p["score"][i] for p in full.values() if i in p["score"]] for i in items}
    if any(len(v) < n for v in values.values()):
        raise Bad("not everybody saw every item, so people cannot be compared item by item")
    width = lambda v, share: t_quantile(1 - share / 2, n - 1) * stdev(v) / math.sqrt(n)
    a, rows = 1 - confidence / 100, []
    order = sorted(items, key=lambda i: -mean(values[i]))
    for r, i in enumerate(order, 1):
        m, shown = mean(values[i]), sum(p["shown"][i] for p in full.values())
        row = {"rank": r, "item": i, "score": m, "best": sum(p["best"][i] for p in full.values()) / shown, "worst": sum(p["worst"][i] for p in full.values()) / shown, "low": None, "high": None, "not told apart from": None}
        if n >= LEAST:
            h = width(values[i], a)
            row["low"], row["high"] = max(-1.0, m - h), min(1.0, m + h)
            tied = []
            for j in order:
                if j != i:
                    d = [x - y for x, y in zip(values[i], values[j])]
                    if abs(mean(d)) <= width(d, a / (k * (k - 1) / 2)):       # all pairs are looked at, so each has to pass a stricter limit
                        tied.append(j)
            row["not told apart from"] = tied
        rows.append(row)
    return rows


def show(rows, text, n, confidence):
    lines = ["%d people" % n]
    for r in rows:
        lines.append("%2d. %s %+.2f%s  best %2.0f %%, worst %2.0f %% of the times shown  %s" % (r["rank"], r["item"], r["score"], "" if r["low"] is None else " (%+.2f to %+.2f)" % (r["low"], r["high"]), 100 * r["best"], 100 * r["worst"], text[r["item"]]))
        if r["not told apart from"]:
            lines.append("      not told apart from: %s" % ", ".join(r["not told apart from"]))
    lines.append("Fewer than %d people: no interval and no order to rely on." % LEAST if n < LEAST else "In brackets the %g %% interval, chance alone. Pairs are compared more strictly, since there are many of them." % confidence)
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    p = sub.add_parser("design")
    p.add_argument("items")
    p.add_argument("--out", required=True)
    for name, value in (("--per-set", 4), ("--times", 3), ("--versions", 10), ("--seed", 1)):
        p.add_argument(name, type=int, default=value)
    p = sub.add_parser("score")
    p.add_argument("design")
    p.add_argument("answers")
    p.add_argument("--by")
    p.add_argument("--confidence", type=float, default=95)
    p.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.do == "design":
            texts = [x.strip() for x in pathlib.Path(a.items).read_text(encoding="utf-8-sig").splitlines() if x.strip()]
            if len({x.casefold() for x in texts}) < len(texts):
                raise Bad("an item stands twice in the list")
            if pathlib.Path(a.out).exists():
                raise Bad("%s exists already; it is not written over, since answers may belong to it" % a.out)
            made, facts = design(len(texts), a.per_set, a.times, a.versions, a.seed)
            with pathlib.Path(a.out).open("w", encoding="utf-8", newline="") as f:
                w = csv.writer(f)
                w.writerow(["version", "set", "place", "item", "text"])
                for v, sets in enumerate(made, 1):
                    for s, line in enumerate(sets, 1):
                        for at, i in enumerate(line, 1):
                            w.writerow([v, s, at, "M%02d" % (i + 1), texts[i]])
            for k, v in facts.items():
                print("%s: %s" % (k, v if not isinstance(v, list) else "%d times" % v[0] if v[0] == v[1] else "%d to %d times" % tuple(v)))
            if facts["pairs meet"][0] == 0:
                print("Some pairs never meet. More versions help.")
            if facts["sets for each person"] > 15:
                print("More than 15 sets tire people. Fewer items, or five in a set.")
            return 0
        if not 50 <= a.confidence < 100:
            raise Bad("the confidence has to lie between 50 and 100 per cent")
        sets, text = read_design(a.design)
        by = a.by.strip().casefold() if a.by else None
        full, part, flat = people(sets, table(a.answers), by)
        groups = {"": full}
        if by:
            groups.update({g or "(none)": {p: v for p, v in full.items() if v["group"] == g} for g in sorted({v["group"] for v in full.values()})})
        out = {g: score(f, list(text), a.confidence) for g, f in groups.items() if len(f) >= 2}
        if not out:
            raise Bad("fewer than two people with complete answers")
        if a.json:
            print(json.dumps({"people": {g: len(groups[g]) for g in out}, "incomplete": part, "like chance": flat, "scores": out}, indent=1, ensure_ascii=False))
        else:
            for g, rows in out.items():
                print(("\n%s = %s: " % (a.by, g) if g else "") + show(rows, text, len(groups[g]), a.confidence))
            print("\nLeft out, answers incomplete: %d" % len(part))
            print("Answers that look like clicking anywhere, still counted: %d%s. They may also be people to whom the items are all the same. Calculate once without them and say whether the order changes." % (len(flat), " (%s)" % ", ".join(flat[:20]) + ("…" if len(flat) > 20 else "") if flat else ""))
            print("The scores compare these items with each other; the last may still be wanted, the first may not be worth building.")
    except (Bad, OSError, UnicodeDecodeError, csv.Error) as e:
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
