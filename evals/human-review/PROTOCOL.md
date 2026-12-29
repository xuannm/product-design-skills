# Human review: how the pack is made

Six pairs of stored answers, one written with and one without the library, for reviewers who do not know which is which. The rules below are committed before the pairs are drawn.

## Selection
1. Eligible: every case in `evals/results/2026-12-27` and `evals/results/2026-12-27-round-2` that has a stored first run in both set-ups.
2. Order the cases by the SHA-256 value of `<skill>/<case>` (UTF-8, hexadecimal, ascending). Take the first six.
3. Take `run-1` of each set-up. No answer is exchanged because of its quality, length or marks.

## Removal of clues
`make_pack.py` applies one function to both answers of a pair.

1. The title of the report is removed; it often names the kind of review.
2. Lines and sentences that name a skill, plugin, pack, library, flag or script of the library, or that say which set of checks was applied, are removed.
3. Finding codes are removed. IDs that occur in the input files stay.
4. A table column that is empty after this step is removed.
5. Nothing else is changed; findings, order, layout and length stay as written.

## Order
The position in a pair (Report 1, Report 2) and the order of the pairs are drawn at random. The key is written to `key.json`. **The key and this file are not sent to reviewers.** Reviewers receive the folder `pack/` only.

## Test for clues
- A script searches the pack for names and codes of the library.
- Assistants without access to the repository guess for every pair which report used a library, and name the clue. The rate of right guesses is published. Structure and length cannot be hidden without changing the answers.

### Results of the test, 27 December 2026
| | Right guesses, 3 assistants × 6 pairs | Names or codes found |
| --- | --- | --- |
| First version of the pack | 18 of 18 | A flag, titles of reports, "I applied e-commerce checks", a damaged table |
| After more rules (titles, statements about applied checks) | 18 of 18 | None |

The assistants were told that one report of each pair used a library with checklists and severity levels. In the second version they name structure as the clue: a count by severity, "To verify", a section on what was not checked, exact statistical tests. In pairs 1 and 2 they were little more than half sure. **The pack is free of names and codes, but a person who knows the library can recognise its form.** The guide for reviewers therefore does not mention a library, and the form asks whether anything told them how a report was made. Reviewers who know the library should not take part.

## Result
Each form is stored as received, without the name of the reviewer. All answers are published, also when reviewers prefer the report without the library.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
