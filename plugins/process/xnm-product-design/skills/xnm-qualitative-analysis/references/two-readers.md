# Two people read the same data

Read with `xnm-qualitative-analysis` when a wrong reading would be costly: money, safety, exclusion, a decision hard to undo, a result that will be disputed. For a quick round of findings it is not needed; one person reads, a second looks at the conclusions (`xnm-research-review`).

## Which way
| | A. Compare the reading | B. Compare the codes |
|---|---|---|
| For | Most product work, open questions, reflexive analysis | A fixed code book, counts, several people sharing the coding |
| What is compared | What each found important and why | Which code each gave to the same passage |
| Result | A richer or corrected reading, and what stayed open | Code definitions that hold, and a figure for each code |
| Not allowed | A figure of agreement | Claiming that agreement makes it true: two people can share one blind spot |

**Who:** at least one of the two did not build the design and has no wish for a certain result. Best, only one of them held the interviews. Different knowledge helps (support and design). Both have consent and data protection on their side: participants agreed that this person may see it.

**An assistant** can be one reader if its reading is marked as such and a person reads the same passages. Two runs of one assistant are not two readers.

## A. Compare the reading, about half a day for six interviews
1. **Choose.** All, if there are few. Otherwise two or three that differ most, plus the one that fits the expected result worst. Write down why these.
2. **Alone.** Each reads to the end without speaking to the other and writes, for each source: the three things that weigh most for this person, with the passage; what surprised; what the person took back or contradicted; one sentence on "what is going on here".
3. **Side by side.** Put both sheets into one table before anyone explains:

   | Passage | Reader 1 | Reader 2 | Kind of difference | What we do |
   |---|---|---|---|---|
   | P3, line 41: "I just let it run." | Trusts the automatic plan | Has given up on changing it | Meaning | Line 38 speaks of three failed tries: given up. Look for it in the others |
   | P5, line 12 | not noted | Shares one password with two colleagues | Overlooked | Added; touches security |
4. **Talk about the differences**, beginning with the biggest for the decision. First the passage aloud with what stands around it, then the readings. Nobody wins by rank.
5. **Read the rest** with what was learned, and go back to what was read before.

| Kind of difference | What to do |
|---|---|
| **Overlooked** by one | Add it. If one overlooks much, both read more |
| **Meaning:** same passage, two readings | Look for what the person said elsewhere. If it stays open, report both, or ask the person |
| **Weight:** both saw it, one finds it minor | Say by which measure: how many, how bad, for whom |
| **Boundary:** the same thing under two names | Agree on a definition |
| **Standpoint:** the reading follows what somebody hoped for | Say so openly, and look for passages against it |

## B. Compare the codes
1. **Units first.** Fix what gets a code: an answer, a paragraph, a sentence. If each cuts the text differently, nothing can be compared. One way: the first person cuts and codes, the second gets the same pieces without the codes.
2. **Code book** with both limits for each code (`coding.md`). Few codes: beyond about 20 to 40, agreement usually falls. Do not drop one that matters only to make the figure better.
3. **Pilot** on one interview, talk, repair the definitions. This round does not count.
4. **Set the limit now**, before the comparison, stricter where a mistake costs more.
5. **Alone** on the same share: often 10 to 25 % of the units, drawn at random or so that every group is in it. No talking until both are done.
6. **Calculate for each code.** Count the units: both gave it, only the first, only the second, neither. `python scripts/ux_stats.py agreement 18 3 2 40` in `xnm-ux-statistics` gives per cent and Cohen's kappa. More than two people, or gaps: Krippendorff's alpha with a statistics package.
7. **Look at every difference**, not only at the figure. Repair the definition, then test it on **other** passages: the ones just discussed prove nothing.
8. **Code the whole again** with the final book, also what was done before. New people are checked in the same way.

**Reading the figure.** Per cent alone flatters: when a code is rare, two people agree almost always by both not giving it. With 1 unit coded by both, 2 only by the first, 2 only by the second and 58 by neither, agreement is 94 % and kappa 0.30. Many ask for 0.8 or more; the usual words for lower values ("substantial" from 0.61) are a convention. A rare code gives a shaky figure whatever it is: show the four counts. Never one average over all codes, which hides the weak ones.

## When you do not agree
Talk with the text in front of you; then a third person who has read the passage; then leave it open and report it so. It is not settled by the more senior person, and not by a vote on what the participant meant. A difference that would change the decision goes into the main part of the report.

## What to write in the report
Who read and what they had to do with the product; how much both read and how it was chosen; way A or B; for B the figure for each code before the talk, the statistic and the limit set beforehand; which differences changed the result; what stayed open. "Two researchers analysed the data" says none of this.

**Sources:** units, share coded by both, pilot, limits, figures for each code, ways to settle and the arguments against figures: Cliodhna O'Connor and Helene Joffe, "Intercoder Reliability in Qualitative Research: Debates and Practical Guidelines", International Journal of Qualitative Methods (2020). Why agreement is no goal in reflexive analysis: Braun and Clarke, see `coding.md`. Way A and the kinds of difference are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
