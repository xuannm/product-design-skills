# What a figure allows one to say

Read with `xnm-ux-statistics` when a result is to be explained or doubted: "is it the same?", differences between groups, missing answers, several rows for each person, many comparisons, "we saw no problem". The commands are those of `scripts/ux_stats.py`; where none is named, write the calculation and show it, or use a statistics package.

**Contents:** 1 Significant, and not · 2 "As good as before" · 3 Groups · 4 Missing data · 5 What is one row? · 6 Does the test fit? · 7 Many comparisons · 8 Taking other causes into account · 9 "Nobody had the problem"

## 1. Significant, and not significant
| Often said | What holds |
|---|---|
| "p = 0.03, so 97% sure that B is better" | if there were no difference, and everything else about the study were in order, data like these or more extreme would come up in 3 of 100 studies |
| "The true value lies in this interval with 95% probability" | the method catches it in 95 of 100 studies. In daily use: "values in this range fit the data" |
| "Not significant: no effect" | look at the interval. Narrow around zero: hardly any effect. Wide: nothing is known |
| "It just missed significance" | the border is a convention. Give estimate and interval, and do not change the verdict afterwards |
| "The power was low", reckoned from the result itself | says the same as p once more. Useful is what difference the study was **planned** to find |

- **The size first,** in the unit people know: "8 seconds of 40", "3 more in 100", not "a medium effect". Whether it matters is decided by the least difference worth the effort, set before the data.
- **Small study, large effect:** what becomes significant in a small, noisy study is on average too large, for only large results get over the border. Do not plan or promise with that figure; take the lower end of the interval or repeat.

## 2. "As good as before", "did not get worse"
A missing difference is no proof of equality. It has to be shown:
1. **Set the border before the data:** the largest worsening one would accept, and why. "At most 2 points fewer finish."
2. **Look at the whole interval,** not the middle. Not worse: its bad end is still inside the border. Equal: both ends are.
3. Usual level: the 90% interval, which is a test at 5% on each side (`--confidence 90`); 95% is stricter. Fix it beforehand.
4. Bad end outside: **not shown**, whatever p says. This needs more people than expected, the more the tighter the border.
5. **How many:** `size-compare-rates <base> <base + border> --confidence 90` comes close if in truth nothing changes: base 3%, border 0.5 points gives about 15,600 for each version, 14,400 would do. It gives too few when getting worse moves the share away from 50%. The direct formula, and what a small expected worsening costs: `limits-of-formulas.md` part 5.

Example (invented): errors 3.0% before, 3.3% now, 90% interval of the change −0.2 to +0.8 points. Not significant. With a border of +0.5 it is **not** shown that nothing got worse.

## 3. Does it work differently for groups?
"Works on phones (p = 0.02), not on computers (p = 0.40)" is the most frequent wrong conclusion. **Compare the two effects with each other:**

difference of the effects, with standard error √(SE₁² + SE₂²); for two independent, not too small groups. Where the script gives an interval of 95%, SE is about its width divided by 3.92.

Example (invented, 400 people in each cell): phones 40% to 48%, +8 points, SE 3.5; computers 50% to 53%, +3 points, SE 3.5. Difference 5 points, SE 5.0, interval about −5 to +15. **It is not shown that it works differently.** Best estimate for both is nearer to the overall effect.

- Showing a difference between effects takes far more people than showing the effect. Most tests cannot do it: say so beforehand.
- Few groups, named before, with a reason. Found afterwards: a hypothesis for the next test.
- Absolute or relative? 2% to 4% and 20% to 40% are both "doubled"; +2 and +20 points are not alike. Name the one the decision needs.
- An average over groups can hide that some are harmed. Look at harm for each group also without significance, and call it a sign.

## 4. Missing data
**Ask why it is missing before calculating.** Not how much, but whether those who are missing would have answered differently.

| Missing because | Example | Then |
|---|---|---|
| of chance | a recording failed on one day | leaving out costs precision, not truth |
| of something we know about them | older people skip a page more often | compare within that group, weight, or a model that knows it; a specialist for multiple imputation |
| **of the value itself** | the dissatisfied stop answering; those who failed have no time | no method repairs it. Show the range |

- The data cannot tell the second from the third. Decide by what is known of the course.
- **Test the result:** put the worst plausible value in for all who are missing, then the best (in a comparison: worst for one side, best for the other, and the reverse). The verdict stands both times: missing data do not matter here. It turns: say so in the main sentence.
- **Never** put in the mean, "neutral" or zero quietly: it makes the spread too small. "Failed" for a task given up is no guess but the right value.
- Times: only those who finished have one. State the success rate beside it; a version in which the slow give up looks fast.
- Skipped, not asked, "don't know" and "does not apply" are four things.
- Rules of thumb from clinical trials: little missing (about 5%) and not one-sided, usually harmless; over about 40% on the main measure, only a source of hypotheses. A guide, no licence.
- Say in each result: how many began, how many are in this figure, why the rest are not.

## 5. What is one row?
Six tasks by ten people are not 60 people. Visits of one person, colleagues of one firm, pupils of one class are more alike than strangers. Counted as separate, the interval becomes too narrow and chance looks like a result.
- **Simplest way out:** one figure for each person (or firm), then calculate with those.
- Split by firm, city or shop: these are the cases. Eight shops are eight, with 5,000 customers too.
- Shares or averages with several rows per person: delta method, bootstrap over **persons**, or a mixed model; with a package.
- Tasks are a choice too: a result from three tasks holds for these three (`comparing-designs.md` in the references of `xnm-usability-test-plan`).

## 6. Does the test fit?
Look at the values as a picture first.
| See | Do |
|---|---|
| a long tail to the right (time, money) | logarithm or median for times; for money the **mean** often decides, since it makes the sum: bootstrap interval, which is too narrow as well with few people and a long tail (`limits-of-formulas.md` part 6) |
| single extreme values | a fault shown in the data: out, with the rule and the number. Otherwise in; calculate with and without, show both if the verdict turns |
| most answers at one end of the scale | the scale no longer tells people apart; show the distribution, "no difference" says little |
| few steps, one question of 1 to 5 | show shares for each step. A mean may stand beside it; t-tests usually bear it with more than a few dozen people; with few, a rank test |
| unequal spread or group sizes | Welch, which the script uses |

Do not let a test for normality choose the test: with few people it sees nothing, with many it sees everything.

## 7. Many comparisons
Twenty comparisons without any true difference give on average one that is "significant" at 5%.
1. **Name one main question** before the data. It needs no correction.
2. Several of equal rank, and one false alarm would be costly: **Holm.** Order the p values; compare the smallest with 0.05 / m, the next with 0.05 / (m − 1), and so on; stop at the first that fails. Example, four comparisons: 0.004, 0.020, 0.030, 0.200 against 0.0125, 0.0167, 0.025, 0.05: only the first holds.
3. Many, to find candidates for a further look: control the share of false finds (Benjamini-Hochberg), and call them candidates.
4. Count **all** that were looked at, also measures, cuts of the data and moments of looking.

## 8. Taking other causes into account
"Adjusted for age and device" sounds safe. What goes in is decided by what came first, not by what improves the figure.

| It is | Example: does the course lead to staying? | In? |
|---|---|---|
| a **common cause** of both | keenness at the start | yes, and if it was not recorded, the doubt stays |
| a **step on the way** | uses more functions after the course | no, it takes away the effect looked for |
| a **result of both** | answered the survey for active users | no, and do not select by it either: it makes connections that are not there |

Draw it with arrows before calculating. Adjusting never makes an experiment out of watched data: `without-a-split.md` in the references of `xnm-ab-test-plan`.

## 9. "Nobody had the problem"
Nothing seen in n people: at 95% it may still hit up to about **3 / n**. None of 30: up to about 1 in 10. None of 12: up to about 1 in 5 (for small n reckon 1 − 0.05^(1/n)).

The other way round: a problem that hits 1 in 10 is missed by five people in about 6 of 10 rounds (0.9⁵ = 0.59). So "tested with five, no problem" is weak where a rare one is dear. That holds only if the test **could** have shown it: these people, this device, this task.

"Not there" needs all three: looked for on purpose, by a method that would have found it, in enough of the people it would hit. Otherwise write "not seen", with where one looked.

**Sources:** meaning of p, intervals, power, comparing groups: Greenland and others, "Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations", European Journal of Epidemiology (2016). Too large effects from small studies: Gelman and Carlin, "Beyond Power Calculations", Perspectives on Psychological Science (2014). Equality and borders: Daniël Lakens, "Equivalence Tests", Social Psychological and Personality Science (2017). Difference of two effects: Altman and Bland, "Interaction revisited", BMJ (2003). Missing data, worst and best case, the 5 and 40 per cent: Jakobsen and others, BMC Medical Research Methodology (2017), for clinical trials. Rows finer than the split: Deng, Knoblich and Lu, "Applying the Delta Method in Metric Analytics" (2018). Holm, Benjamini-Hochberg, 3 / n and part 8 are textbook knowledge, not read again for this page; part 6 is common practice. All examples are invented.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
