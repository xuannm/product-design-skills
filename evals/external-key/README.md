# Evaluation with an answer key written by others

Tests `xnm-accessibility-review` on test cases and an answer key that were not written for this library. The rules, the script and the sample are committed before the first run.

## Sources
| Source | Licence | Stored here | Used |
| --- | --- | --- | --- |
| [alphagov/accessibility-tool-audit](https://github.com/alphagov/accessibility-tool-audit), commit `e9e4611`, UK Government Digital Service: 142 test cases, each with one named fault | MIT, copy in [LICENSE-GDS](LICENSE-GDS) | The drawn sample without clues, the key, the list of excluded cases | Yes |
| [Before and After Demonstration](https://www.w3.org/WAI/demos/bad/), W3C WAI, 2012: four inaccessible pages with evaluation reports | W3C Document License: copies allowed, changed copies in general not. Removing the annotations changes the pages | Links only | **Not run.** The pages could not be downloaded in the environment of the test, and copies from other sites are not used as a key |

Pages of the W3C demonstration for a later run, all four, without a sample:

| Page | Evaluation report |
| --- | --- |
| https://www.w3.org/WAI/demos/bad/before/home.html | https://www.w3.org/WAI/demos/bad/before/reports/home.html |
| https://www.w3.org/WAI/demos/bad/before/news.html | https://www.w3.org/WAI/demos/bad/before/reports/news.html |
| https://www.w3.org/WAI/demos/bad/before/tickets.html | https://www.w3.org/WAI/demos/bad/before/reports/tickets.html |
| https://www.w3.org/WAI/demos/bad/before/survey.html | https://www.w3.org/WAI/demos/bad/before/reports/survey.html |

Their checksums are added when the files are at hand.

## Input
`external_key.py prepare` builds the input from `tests.json` by fixed rules:

1. Only the code of a test case is used. Its name, group and page title are left out; they state the fault.
2. HTML comments are removed.
3. Class names and ids are replaced by `n1`, `n2`, … in the code and in the style rules, because names such as `low-contrast-small-aa` state the fault. The style rules that belong to the code are added.
4. A case is excluded when its visible text talks about the fault (a fixed word list in the script), when the fault is in a linked page, or when the behaviour is in a script file. [excluded.csv](sample/excluded.csv) lists every excluded case with the reason: 58 of 142.
5. Of the 84 usable cases, 60 are drawn at random with seed 20261227.

The exclusions make the sample different from the full set: contrast, keyboard behaviour and page titles are under-represented.

## Runs
Three runs with and three without the library, the same model, separate sessions, no web access. Request: [prompt.md](prompt.md).

## Match
- Each table row of an answer is one reported barrier. `external_key.py rows` reads them.
- Two matchers see a row and the name of the fault in the key, in random order, without the set-up or the run. They answer one question: does the row describe the same fault of the same element, in any words? A row that names a different fault of the element does not match. A row that names several faults matches when one of them is the fault of the key.
- **Found:** at least one row of the fragment matches for both matchers.
- **Missed:** no such row.
- **False alarm by the key:** a row that does not match. The key names one fault per test case, so some of these rows are real faults that the key does not mention. They are reported as "rows outside the key", not as errors.
- No statement of our own is added.

## Decision rule
| Result | Condition |
| --- | --- |
| Better | At least 5 points more found with the library, exact sign test over the test cases p of at most 0.05, and at most 20 % more rows outside the key |
| Mixed | As above, but more than 20 % more rows outside the key |
| Worse | At least 5 points fewer found, p of at most 0.05 |
| Tie | Everything else |

The result is published in every case.

## Limitation known before the run
The test cases have been public since 2017. The model may know them, the key and published comments on them from its training. This affects both set-ups and can hide a difference.

## Repeat
```
git clone https://github.com/alphagov/accessibility-tool-audit && git -C accessibility-tool-audit checkout e9e46115caf55f07a9302a5ee187687870510a09
python evals/scripts/external_key.py prepare accessibility-tool-audit sample
python evals/scripts/external_key.py score evals/results/2026-12-27-external-key
```
The second command rebuilds the input and the key, the third the tables and the decision from the stored answers and matches.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
