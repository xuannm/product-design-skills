# Do the visual skills lead to better interfaces? Three rounds

**In short:** no at first, perhaps in the end. The first two versions of the new texts made pages that reviewers liked less than those of the library before. After the texts were cut and ordinary requests went back to the short way of working, the new state was preferred in 16 of 24 votes. That is a tendency, not proof: twelve invented products, one family of models as maker and as reviewer, and the third try against the same earlier pages.

## What was compared
The twelve products of [cases.json](../../visual/cases.json), built once with the library of before and once with each version of the new one: same model, tools and files, a session of its own for two products each. The pictures were taken the same way. In each round two reviewers in sessions of their own saw both sets without names, sides by lot; the second saw them the other way round.

| | Round 1: long texts | Round 2: "the idea serves" added | Round 3: texts cut, short way for ordinary pages |
| --- | --- | --- | --- |
| Votes for before : new | 14 : 10 | 18 : 6 | 8 : 16 |
| of them held-out products | 7 : 5 | 8 : 4 | 4 : 8 |
| Points before : new, of 100 | 76.5 : 74.1 | 78.5 : 74.3 | 73.9 : 77.4 |
| Lines of the brief met, before : new, of 82 | 76 : 70 | 76 : 69 | 73 : 76 |
| Both reviewers chose the same | 8 of 12 | 10 of 12 | 8 of 12 |
| Failed gates, new | 0 | 1 product, named by both | 0 |

In round 3 both reviewers preferred the new state for six products (B02, B03, B04, B06, B10, B11) and the old one for two (B01, B07); they disagreed on four. Six to two can be chance.

By criterion, round 3 (0 to 4, before : new): aesthetics 2.79 : 3.08, direction 3.25 : 3.42, composition 3.00 : 2.96, letters 3.04 : 3.00, colour 2.96 : 3.04, consistency 2.83 : 2.96, originality 2.92 : 3.38, usability 2.88 : 2.92, readiness equal. The gain is in originality and overall impression; composition and letters did not move.

Points of the unchanged earlier pages went from 73.9 to 78.5 between the rounds. That is how much a reviewer differs from another, and the difference between the states is smaller.

## What was learned and changed
- Long instructions about ideas led to pages that explained their idea and hid the task. The texts were cut to what changes a decision, and an idea has to serve the task.
- Only the reasons and pictures of the six development products were read while changing. Of the held-out ones only the counts were seen, and those three times.
- For two products (B01, B07) the page of before stayed the better one in all votes of round 3; both start with a choice of direction or a strong idea. The pictures are in [pictures/](pictures/), before on the left, round 3 on the right.

## Cost
Building took 203,000 to 225,000 tokens and 269 to 460 seconds for two products before, 191,000 to 233,000 and 294 to 542 in round 3; 217,000 to 254,000 in round 2 and 230,000 to 259,000 in round 1. Rounds of correction: 1 to 4 each, about the same.

## Measured in the browser
Of 16 pages before, one had text with too little contrast; of 16 in round 3, none had a fault. The check had first reported a button that the keyboard could not reach (B06). It could: two deep places on the page had got the same name. The script and its tests were corrected, then both states were measured again.

## Choice of the skill
The ten requests of [requests-6.json](../../ask/requests-6.json), decided in a session of its own before the short way was changed back: first skill 10 of 10, way to act 10 of 10, nothing forbidden in 7 of 7. [Decisions](routing-decisions.json). They were not run again after the change.

## What this does not show
- What people think, buyers or designers. No person has voted.
- That the look is professional: no designer's work was among the pages.
- Use of a page, other models, longer projects, or Figma.
- Some letters named in the products (Libre Franklin, Work Sans, JetBrains Mono) were not installed; both states used others.

Votes: `votes-round-N-reviewer-M.json`. In rounds 2 and 3 "after" stands for the version of that round.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
