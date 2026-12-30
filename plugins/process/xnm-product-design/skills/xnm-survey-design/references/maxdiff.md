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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
