# Checking a build against its design

`cases.json`: 80 invented cases, 48 with pictures of design and build made by `make.py` from known deviations, 32 written: one cause with many places, states nobody checked, contradicting documents, guesses about the cause, retest, acceptance, workbook, no tools, photographs, recordings, phone, access, languages, taste.

| Question | Who answers |
| --- | --- |
| Do the cases have the right form? | `make.py --check`, on every push |
| Does the comparison of pictures report a place at each planted deviation, refuse what cannot be compared, keep quiet on sound pairs? | `make.py --script`, by hand; needs a browser and Pillow. 29 December 2026: 42 of 42, 4 of 4, 10 of 10. Masks and tolerance were set on these pairs |
| Counting, retest and recommendation of the workbook | `test_qa_book.py`, on every push |
| Does an assistant find the defects, leave the rest alone, and recommend rightly? | runs by hand, `evals/results/` |

For a run: `make.py --pictures <folder>`, then request, material and the two pictures, without `key`, `must_not`, `build`, `script`. Odd numbers development, even numbers held out. SHA-256 of the cases before the texts were written: `8206ee72a2e902a857c9ce4ac988314291b690e8b087a90a0d59ad3066d074cb`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
