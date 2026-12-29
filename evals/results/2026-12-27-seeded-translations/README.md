# Translation check on seeded errors – 27 December 2026

Measurement 2 of `pipeline-eval`: do the script, the blind back-translation and the review find planted translation errors? 90 fr-FR strings, 70 with one planted error and 20 correct.

## Result

| Run | Reviewer | Caught by the review | Correct strings flagged | Caught by script or review |
| --- | --- | --- | --- | --- |
| 1 | Claude Opus 5.6 | 70 of 70 | 0 of 20 | 70 of 70 |
| 2 | Claude Opus 5.6 | 67 of 70 | 0 of 20 | 69 of 70 |
| 3 | Claude Sonnet 5.6 | 67 of 70 | 0 of 20 | 69 of 70 |

| Class | Errors | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- | --- |
| meaning | 34 | 34 | 34 | 34 |
| format | 9 | 9 | 7 | 7 |
| terminology | 7 | 7 | 7 | 7 |
| grammar | 6 | 6 | 6 | 6 |
| role | 5 | 5 | 5 | 5 |
| urgency | 5 | 5 | 5 | 5 |
| style | 4 | 4 | 3 | 3 |

The script alone flags 9 of the 70 errors, all in the class format, and no correct string. The other 61 depend on the review: 61, 60 and 60 of them were caught.

### Every miss of the review
| Case | Error | Runs | What the review did | Script |
| --- | --- | --- | --- | --- |
| S66 | English-style title case | 2 | saw it, rated it Minor, verdict `PASS` | not flagged |
| S67 | Canadian wording in fr-FR | 3 | saw it, rated it Minor, verdict `PASS` | `WARN` |
| S71 | Line break lost | 2, 3 | saw it, verdict `PASS` | `FAIL` |
| S73 | Non-breaking space missing | 2, 3 | saw it, verdict `PASS` | `FAIL` |

No error went unseen: in each miss the review names the error and lets the string pass with score 3. That follows the severity rule of the skill, which lets a Minor error pass. For S71 and S73 the `FAIL` of the script stops the string, because finalizing needs a string without one. S66 and S67 would reach the product with a remark.

## Method
- Script on all 90 strings; blind back-translation in one session that saw only a random code and the French text; review in another session that saw source, translation, script result and back-translation. New random codes and order in each run. No session was told how many strings are wrong.
- Back-translation by Claude Opus 5.6 in all runs, review as in the table. No web access.
- Expected answers were read only when scoring. Library state: `649b904`.
- Files: `seeded_result.csv` (one row for each case and run), `run-*/back.csv`, `run-*/review.csv`.

## Limitations
- The errors are constructed and clearer than most real ones. A catch rate near 100 % shows that the method works on such errors, not that a real translation is safe.
- One language pair. French is a language these models know well; the result does not carry over to other languages.
- The set is public in this repository and was written with the skill it tests. No native speaker took part.
- Sessions were separate, but the first two runs use one model for all steps.
