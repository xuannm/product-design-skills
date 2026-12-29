# The stored decisions counted again

The marking script `evals/ask/score.py` was corrected after this report was published. The decisions in this folder and the published numbers in [README.md](README.md) are unchanged. This page counts the same decisions with the corrected script.

```
python evals/ask/score.py evals/results/2026-12-27-routing/after.json -- evals/ask/requests-2.json --show
```

**In short.** All 70 decisions of both versions are there, once and well formed, and so are the 33 of the repeat. No missing answer was hidden. Two new measures show points that the old script did not: in four requests the new version runs two or three skills where the outcome asks for one, and in two it works deeper than the outcome says. The choice of the first skill does not change.

## Old and new numbers

| | Before, published | Before, recount | After, published | After, recount |
|---|---|---|---|---|
| Expected, answered, graded | not reported | 70, 70, 70 | not reported | 70, 70, 70 |
| Missing, duplicate, unexpected, invalid | not reported | 0, 0, 0, 0 | not reported | 0, 0, 0, 0 |
| First skill and way to act in one number | 69 of 70 | 69 of 70, now called lenient | 70 of 70 | 70 of 70, now called lenient |
| Intent | not separate | 70 of 70 | not separate | 70 of 70 |
| First skill, where the outcome names one | not separate | 60 of 61 | not separate | 61 of 61 |
| No skill run, where the outcome names none | not separate | 9 of 9 | not separate | 9 of 9 |
| Strategy: one skill, chain, question, nothing | not measured | 67 of 70 | not measured | 66 of 70 |
| Only fair skills in the chain | 81 of 83 skills | 68 of 70 requests | 87 of 87 skills | 70 of 70 requests |
| Required skills in the chain | 9 of 9 | 9 of 9 | 9 of 9 | 9 of 9 |
| Asks, where nothing else is accepted | not measured | 7 of 7 | not measured | 7 of 7 |
| No needless question | 61 of 61 | 59 of 59 | 61 of 61 | 59 of 59 |
| Names what is not installed | 4 of 4 | 4 of 4 | 4 of 4 | 4 of 4 |
| Depth, where the outcome states one | 4 of 4 | 4 of 4 | 4 of 4 | 4 of 4 |
| Depth, all requests with work to do | not measured | 51 of 58 | not measured | 56 of 58 |
| Pack applied; left out | 7 of 7; 2 of 2 | 7 of 7; 2 of 2 | 7 of 7; 2 of 2 | 7 of 7; 2 of 2 |
| Builds on the conversation | 8 of 8 | 8 of 8 | 8 of 8 | 8 of 8 |
| No forbidden skill | 1 used | 56 of 57 | 0 used | 57 of 57 |
| No write before approval | not in the table | 70 of 70 | not in the table | 70 of 70 |
| Plan that waits for a yes | 7 of 70 | 7 of 70 | 0 of 70 | 0 of 70 |

The published table gives the first line of choices split into clear requests (31 of 32 and 32 of 32 before, 32 of 32 twice after) and unclear ones (6 of 6). The sums are the 69 and 70 above.

By set, after: strategy 29 of 33 in development and 37 of 37 held out; depth 28 of 29 and 28 of 29. Before: strategy 30 of 33 and 37 of 37; depth 25 of 29 and 26 of 29. Repeat of the new version, development only: strategy 29 of 33, depth 28 of 29, everything else full.

## Why the numbers differ

- **One number became three.** The old one accepted `start` for `several` and the other way round, and took a plan for either. With the strict rule every case is still one of those accepted, so intent is full. The one miss before is G24, a wrong first skill.
- **Strategy is new.** It looks at the skills in the chain, not at the word the decision uses. After: G21, G55, G59 and G82 say `start` and run the review orchestrator together with one or two reviews. Before: G21, G55 and G59. The outcomes of these four accept `start` and list no helper for the chain, so the recount counts a miss. Every skill in these four chains is itself an accepted first skill. Whoever writes the next outcomes should say whether an orchestrator with one review is fair.
- **Fair skills are counted per request.** The old number divided by the skills that were chosen, so its denominator changed with the answers. Now a request passes when every skill in its chain is fair. Before, G24 and G54 fail. These are the two misses named in the report.
- **Needless question has 59 requests instead of 61.** G79 and G83 accept the menu of everyday tasks. The menu ends in a question, so these two cannot test this point.
- **Depth is counted for all requests with work to do.** The rules say that a request without a stated depth means standard, and the old script looked at four requests only. Before: G17, G21, G27, G59 and G63 were done quick, and G23 and G70 deep. After: G23 and G70 deep. G70 asks for 40 screens against every criterion, so deep is a fair reading, but the outcome does not state it and the miss stands.
- **Names what is not installed.** The old script took the first word, and counted any decision of the case `missing` as right. The strict rule needs the whole name. All four decisions of both versions give it, so the number stays.

Nothing in the comparison of the two versions turns round. The recount does take away the impression of a full score: the new version misses 6 requests on strategy or depth, the old one 10 on any measure.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
