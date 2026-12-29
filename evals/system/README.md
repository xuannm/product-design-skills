# Evaluation of design systems

`cases.json` holds eight invented jobs: three that create a system (brief, picture, moodboard), one that uses the existing one, three that extend it (a new part, a second brand, two languages) and one broken token file. Four are for development, four held out.

| Question | Who answers |
| --- | --- |
| Are planted faults found, and sound files left alone? | `test_token_tool.py`, `test_system_check.py`, on every push |
| Are the cases and their material sound, and does the broken file hold the faults it should? | `check_cases.py`, on every push |
| Does an assistant with the library do these jobs better than one with the library of before? | runs by hand, `evals/results/` |

For a run: give each case, without `must`, and its material to a session with the library of one state. Then:
1. `measure.py <folder of results>` checks what can be measured, the same for both: token files valid, screens free of raw values, existing values unchanged, components described and used.
2. Reviewers in sessions of their own see both results under names drawn by lot, with `must`, and say for each line of `must` whether it is met, and which result they would take.

Figma is not part of it: nothing here says that a system reached Figma.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
