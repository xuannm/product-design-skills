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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
