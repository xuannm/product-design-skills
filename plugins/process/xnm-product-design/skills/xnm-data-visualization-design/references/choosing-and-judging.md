# Choosing and judging a chart

Rules for the cases the table in the skill does not settle: which form, does it mislead, is it good. An ordinary bar or line chart needs only rules 4 to 7.

**When two rules pull apart,** the earlier line wins: 1 true and readable by everybody · 2 answers the question · 3 as exact as the decision needs · 4 easy to read · 5 looks good or is remembered.

## Rules
| Code | When | Do | Unless | Check |
|---|---|---|---|---|
| DVZ-21 | the main value needs a form | carry it by the highest that is free: position on one scale, length, angle, area, strength of colour. Kinds: place, then hue, then shape | the reader needs the pattern among many values (matrix, map: colour may win) or the parts of one whole (stack, small pie, labelled) | say which: exact value or pattern |
| DVZ-22 | size stands for a value | put the value into the area; the radius follows its square root | – | twice the value, twice the area |
| DVZ-23 | a rate, an average or a small group is shown | name the base and the number of cases; few cases: show each as a dot | – | can a reader tell 4 of 5 from 400 of 500? |
| DVZ-24 | groups are joined, classes or a period chosen, values smoothed | make the choice another reasonable way: by group, other class width, one period earlier | – | the conclusion turns: show both, or say it at the chart |
| DVZ-25 | the axis does not start at zero | dots or a line, not bars; fit the range to the change that matters and state it | – | a sign for the break does not repair it: read the size of the change off the picture, compare with the figures |
| DVZ-26 | uncertainty could change the decision | a dot with an interval, a forecast with a band, and say what the band is | lay readers: counts, "3 of 10". No interval known: say so, draw none | averages with intervals are not bars |
| DVZ-27 | lines or kinds are too many to follow | one in question: colour it, the rest grey. Whole courses compared: small charts, same scale | few lines compared at the same moment stay together | each can be named without going back to a key |
| DVZ-28 | a rare, dense or interactive form is tempting | first two simple charts | they cannot answer it, and readers return often or get one line on how to read it | the finding and any warning are visible without hover or click |
| DVZ-29 | two things move together | say "together with" | a study shows the cause | no "because" in title, arrow or note |

Calculation behind these: `xnm-ux-statistics`. Periods, targets and totals: parts 6 and 7 of `dashboards.md`.

## More questions, more forms
| Question | Form | Not when |
|---|---|---|
| What changed between two moments? | two joined dots per item, or slopes | only the change counts: sorted bars of the difference |
| How far from the target? | bar with a mark; many units: difference from zero, sorted | target and value differ in period or selection |
| Who rose or fell in rank? | lines of rank, one or two in colour | distances matter: rank hides them |
| How did the mix change? | 100 % columns, the part in question on the baseline; many periods: a line per share | the total changed too: show it beside |
| What made up the change? | waterfall | the parts do not add up |

## Judge it
Go down the order of priority; a fault high up is not made good further down, and there is no total score. For line 2, somebody who does not know the chart says in one sentence what it shows, without the title: it should be the intended sentence. Nobody there: say that the reading is your own. A finding names the place, what a reader would wrongly believe, and the repair. Good as it is: say so.

## Sources
The findings behind the rules; the rest is judgement from practice.
- DVZ-21: Cleveland and McGill 1984, repeated by Heer and Bostock 2010, https://homes.cs.washington.edu/~jheer/files/2010-MTurk-CHI.pdf; kinds and amounts, Munzner, https://cs.ubc.ca/~tmm/talks/vad/VAD-marks.pdf; the exception, partly the authors' judgement, Bertini and others 2020, https://arxiv.org/abs/2008.11310
- DVZ-25: Correll and others 2020, lines enlarge a change as bars do, https://arxiv.org/abs/1907.02035
- DVZ-26: Correll and Gleicher 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC6214189; counts, Franconeri and others 2021, https://www.psychologicalscience.org/publications/visual-data-communication.html
- DVZ-27: Javed and others 2010, https://cs.au.dk/~elm/pdf/multilinevis.pdf
- Showing it to somebody else: makers overrate what others see, Xiong and others 2020, https://visualcognition.psych.northwestern.edu/publications/XiongCurse2020.pdf
