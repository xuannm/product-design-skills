# Evaluation of writing

`cases.json` holds 70 invented jobs with what has to be true of the text: 20 with the voice of three invented brands, 20 on tone by situation, 15 in other languages, 15 reviews of which four texts are good and have to stay.

| Question | Who answers |
| --- | --- |
| Can the voice of a brand be read from a workbook, and are the cases sound? | `check_writing.py`, on every push |
| Does the assistant write what has to be true, better than with the library of before? | sessions by hand, `evals/results/` |

For a run a session gets the cases without `must`, and the brands as workbooks. Marking is done by sessions of their own that see both answers without names. Whether a text is beautiful, or whether people like it, is not measured.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
