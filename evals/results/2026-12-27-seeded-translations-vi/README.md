# Translation check on seeded errors, vi-VN – 27 December 2026

One run of measurement 2 of `xnm-pipeline-eval` on the Vietnamese set: 80 strings, 64 with one planted error and 16 correct. Method as in the [fr-FR measurement](../2026-12-27-seeded-translations/README.md).

**No native speaker has confirmed the set or the vi-VN locale pack.** An answer counted as right may be wrong, and the errors may be easier than real ones. The result shows that the method runs for Vietnamese; it is no proof of quality for this language.

## Result
| | Caught |
| --- | --- |
| Review | 62 of 64 |
| Script or review | 62 of 64 |
| Script alone | 8 of 64 |
| Correct strings flagged as errors | 0 of 16 |

| Class | Errors | Caught by the review |
| --- | --- | --- |
| meaning | 31 | 31 |
| format | 10 | 9 |
| terminology | 6 | 6 |
| grammar | 5 | 5 |
| role | 4 | 4 |
| urgency | 4 | 4 |
| style | 4 | 3 |

### Every miss
| Case | Error | What the review did | Script |
| --- | --- | --- | --- |
| V43 | English-style title case | saw it, rated it Minor, verdict `PASS` | not flagged |
| V69 | Space before the question mark | saw it, rated it Minor, verdict `PASS` | not flagged |

Both strings would reach the product with a remark. In the French set the script stops a spacing error; it has no spacing rule for Vietnamese.

Two correct strings, V58 and V76, received a suggestion on wording, not counted as errors.

## Method
- Script on all strings; blind back-translation in one session that saw a random code and the Vietnamese text only; review in another session. Claude Opus 5.6 in both. No web access.
- Library state `4237fb9`. The cases were committed at `0643c66`, before the run. Expected answers were read only when scoring.
- One run, one model: no statement about variation between runs.
- The author of the set also wrote the locale pack that the review reads.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
