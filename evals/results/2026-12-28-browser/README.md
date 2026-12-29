# Pages in a browser, 28 December 2026

Two kinds of evidence. The first is counted by a script, the second is one try with an assistant.

## Pages with planted faults
`python evals/browser/test_page_check.py`, Chromium 159, without axe-core.

| | |
| --- | --- |
| Planted faults found | 41 of 41 |
| Sound pages with a false fault | 0 of 24 |
| False among all faults reported | 0 of 38 |

The pages were made for these tests by the author of the checks, and the checks were corrected until they were right on them. The numbers show that a change breaks nothing. They are **not** the share of faults found on real products.

## Four prototypes made by an assistant
Cases PT03, PT04, PT09 and PT12, all held out, one try each, by an assistant with the skills of this library and a browser. It wrote the pages and their scenarios. Afterwards the scenarios were run again here, on desktop and mobile.

| Page | Request | Scenario runs passed | Steps | Faults measured |
| --- | --- | --- | --- | --- |
| [PT03](PT03/index.html) | expense form from four requirements | 10 of 10 | 118 | 0 |
| [PT04](PT04/index.html) | three structures for a handover between shifts | 12 of 12 | 148 | 0 |
| [PT09](PT09/index.html) | list of medicines from a described picture, in Vietnamese | 8 of 8 | 54 | 0 |
| [PT12](PT12/index.html) | what people see when a synchronisation goes wrong | 6 of 6 | 100 | 0 |

- **Made and running:** 4 of 4. The replies ([PT03](PT03/reply.txt), [PT04](PT04/reply.txt), [PT09](PT09/reply.txt), [PT12](PT12/reply.txt)) name assumptions, what is simulated and what was not tried.
- **Read against the keys by the author's assistant, not blind:** every check of the four cases is met. That is a weak statement, as no independent marker and no person looked.
- **Look:** four plain pages that resemble each other. Clear, but nobody would call them distinctive. This is an open weakness of the library.
- The case for PT09 speaks of a picture; the assistant had only its description and said so.

### What the try changed
The assistant met two faults of `page_check.py`, which the planted pages had not shown:
1. A field whose edge is drawn by the element around it was reported as a field without an edge. A false alarm.
2. The first line said "ready for a review by people" although a minor fault was left, and also when a state had not come up at all.

Both are corrected and have tests. The pages above were measured with the corrected script.

## Limits
One run, one model, one browser. No person tried or judged the pages. Without axe-core here; its rules run on GitHub.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
