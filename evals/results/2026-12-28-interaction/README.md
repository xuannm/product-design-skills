# Behaviour: do the new texts lead to better answers? Two rounds

**In short: not shown.** Round 1: ten of sixteen votes for the library of before. After a correction, round 2: eight to eight. Eight of the twenty development cases of [cases.json](../../interaction/cases.json), drawn by lot; two readers, both AI of one maker, without names and with sides changed. The held-out cases were not touched. No prototype was built and no person took part.

| Counted by both readers together | Round 1: before, new | Round 2: before, new |
| --- | --- | --- |
| Votes | 10 : 6 | 8 : 8 |
| Things that must be there, of 38 | 36, 38 | 37, 37 |
| Exceptions handled, of 18 | 18, 14 | 18, 18 |
| Forbidden things done | 0, 0 | 1, 0 |
| Critical failures | 0, 0 | 0, 0 |
| Invented statements about service or rules | 6, 0 | 7, 2 |
| Contradictions inside an answer | 4, 3 | 13, 4 |
| Mean of eight criteria, 0 to 4 | 2.93, 2.87 | 2.95, 2.93 |
| Accessibility, 0 to 4 | 2.56, 1.94 | 2.56, 2.75 |
| Words for each answer | 736, 661 | 736, 555 |

The answers of before are the same in both rounds. That one reader counted four contradictions in them and later thirteen came out shows how far such counts carry. In round 2 one reader chose the new answer in seven of eight, the other in one of eight: the first values truth and measure, the second the longer table. That is a matter of what one wants, not a win. The aim of 3.6 is not reached by either state.

## What was wrong in round 1
- The list of what can happen in the middle left out that an app is removed, that storage is full, and that a mail never arrives. Two cases missed exactly that.
- More requests now go to `xnm-interaction-flow-design`, which said nothing about keyboard, spoken changes and focus; the skill on states, chosen before, did.

Both were corrected in general words (`behaviour.md`, rule IXF-15). Because round 2 used the same eight cases, the better count of exceptions there is no proof for others.

Cost: before 148,000 tokens and 154 seconds for eight answers; round 1 166,000 and 310; round 2 162,000 and 167. The new skill reads more.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
