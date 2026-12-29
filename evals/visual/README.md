# Evaluation of visual work

Three questions, answered apart.

| Question | Material | Who answers |
| --- | --- | --- |
| Is a weak design measured as weak where it can be measured, and is the corrected one free of it? | `pairs/` | `check_cases.py --render`, on every push |
| Are three concepts in three colours called one? | `pairs/colour-only-*.html` | `check_cases.py`, on every push |
| Does the library lead to better interfaces than before? | `cases.json`, twelve invented products, and `cases-2.json`, twenty-four more for composition and letters | sessions of an assistant, by hand; results under `evals/results/` |

Which skill is chosen for a request is another matter: `evals/ask/requests-6.json`.

## Comparing two states of the library
1. Give each case, without `must`, to a session with the library of one state: same model, tools, time and files. Six development cases may be looked at while the skills are changed. The six held-out ones may not.
2. `python evals/visual/shoot.py <folder of built pages> --out <pictures>` takes the same pictures of both.
3. Two reviewers in sessions of their own see for each case the brief, `must` and two sets of pictures called left and right. Sides are drawn by lot and written down. They get no text of the makers.
4. They choose left, right or none, give reasons, name failed gates, and give points by `references/rubric.md` of `xnm-visual-design-review`.
5. Votes are stored as `votes-*.json` with the sides. Report: preference, disagreement, criteria, failed gates, rounds, cost, development and held-out apart.

A third set-up, the model without the library, is compared in the same way. Keep equal and write down: model, brief, tools, fonts, windows, limits. Record also tokens, time, rounds, faults measured in the browser, and where the reviewers disagree. Aims for a later run, not results: composition, typography, hierarchy and consistency 3.6 of 4, rhythm, direction and usability 3.5, originality 3.4, no more failed gates than before.

One run with twelve cases and one family of models shows large differences only. Preference of a model is not that of the people who will use the thing.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
