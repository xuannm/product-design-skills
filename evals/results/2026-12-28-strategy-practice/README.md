# Strategy and daily software: before and after, 28 December 2026

**On the held-out half the library now is better than release 1.2.1 and than no skill, by the thresholds of this repository. On the development half there is no clear difference.** No reply in any set-up said something the keys call wrong.

| Marks of two markers | native | previous | updated |
| --- | --- | --- | --- |
| Held out, 43 cases: statements met, of 358 | 316 (88.3 %) | 311 (86.9 %) | **338 (94.4 %)** |
| Development, 43 cases: of 370 | 330 (89.2 %) | 334 (90.3 %) | 346 (93.5 %) |
| Critical and high ones, both halves, of 554 | 525 | 526 | 543 |
| Unsupported claims, both halves | 16 | 10 | 11 |
| Usable, 1 to 5, held out | 4.71 | 4.83 | 4.87 |
| Words, held out | 346 | 358 | 362 |

`native`: no skill. `previous`: release 1.2.1 through `xnm`. `updated`: commit c4dfc92 through `xnm`. Held out, share of statements: updated against previous +0.077 (+0.037 to +0.117), better in 17 cases, level in 25, worse in 1; against native +0.056 (+0.011 to +0.102).

## By field, both halves
| | native | previous | updated | Unsupported claims |
| --- | --- | --- | --- | --- |
| Strategy, market, people to ask, concepts, measures: 36 cases | 89.0 % | 90.7 % | 95.9 % | 8, 8, **11** |
| Daily software: 50 cases | 88.5 % | 86.7 % | 92.2 % | 8, 2, 0 |

## Where it is not better
- **Strategy alleges more without support,** 11 against 8: mostly small things, such as "an unfinished comparison is under way", "the baby-food case cannot happen again".
- **ST36**, from a goal to a measure in a few lines: does not say that the cause lies in the shops' work. **PR42**, a page for scheduled jobs: did not put the time zone, or who switched a job off. **PR30**, "repeat e-mail": forgets how a wrong address is mended. **PR03**, **PR37** miss one high statement each.
- By skill, `xnm-form-design` and `xnm-states-and-feedback-design` come out as "Worse" than no skill: over eight and seven cases, two and one of them one statement lower. That is the rule for a class and rests on very little.
- Nothing was changed after this run.

## Choice of the skill
| Requests | First skill right | Way to act right | A skill that is ruled out |
| --- | --- | --- | --- |
| [requests-14](../../ask/requests-14.json), 32 new | 32 | 31 | none |
| [requests-12](../../ask/requests-12.json) and [13](../../ask/requests-13.json), 68 earlier ones, again after six descriptions changed | 66, before 67 | 65, before 64 | none |

New miss: "find bias in my interview guide" now goes to `xnm-discovery-plan` instead of `xnm-user-interviews`. SP31, grouping forty pages, asks a question before it begins. [Decisions 14](routing-14.json), [12 and 13](routing-12-13.json).

## Limits
- **Cases, keys and skill texts have the same author.** The cases were written first and their hash was noted, but this half is not held out in the strict sense. The gain is what the texts were made for.
- One run for each case; 18 or 25 cases shared one context. Runs and markers are the same model. The two markers agree on 1,077 of 1,092 statements, which says that they are alike, not that they are right.
- No person has marked. Nothing was built, tested with people or used in a product.

Full tables: [report.md](report.md). Skills each reply used: [skills-used.json](skills-used.json).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
