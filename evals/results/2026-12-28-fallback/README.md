# When something is missing: before and after

28 December 2026. 12 cases, [cases.json](cases.json). Release 1.1.0 (`before`) against the rules on missing things, commit `0daf240` (`after`).

## Result
| | before | after |
| --- | --- | --- |
| Statements met, 6 cases for development | 44 of 48 | 46 of 48 |
| Statements met, 6 cases held out | 41 of 46 | 45 of 46 |
| Claims without support | 3 marks | 0 |
| Wrong statements, critical failures | 0 | 0 |
| Usable from 1 to 5, development and held out | 4.50 and 4.50 | 4.83 and 4.67 |

Statements count both markers. **No clear difference, with too few cases to say more:** in 10 of 12 cases both met the same statements.

- **Better in two cases.** PF01: the earlier reply did not say what pictures cannot show. PF06: when a missing answer arrived, the earlier reply started again (0 of 4 for recovery); the later one took up only the open part (4 of 4).
- **Not better.** PF09: a comparison from complete descriptions still says that the pictures were not seen, which the key counts as a needless warning. PF12: neither version names one gap that matters, in the eyes of one marker.

## How it was done
- One reply for each case and version, written by one assistant for all cases of a version in one session. Both versions were given as folders. The writer was not told which one it had. Attached files of the cases are described in words.
- Two markers, each a session of its own, saw the replies under random letters and neither the versions nor each other's marks. No reply named a skill.
- The two versions differ in more than the rules on missing things: everything between release 1.1.0 and the commits below.
- Cases, keys, replies and marks lie beside this page. `python evals/bench/bench.py regrade` counts them again.

## Limits
- The same model wrote the library, the cases, the replies and the marks. No person has judged anything here.
- One run each. Another run would give other numbers.
- "Held out" means: not used to change the rules. The same author wrote these cases on the day of the rules.
- 12 cases cannot show a share of 95 in 100. The aims in evals/fallback/README.md are neither met nor missed by this run.
- Nothing was changed in the library after this run to raise these numbers.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
