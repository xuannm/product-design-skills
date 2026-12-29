# Evaluation of behaviour

| Question | Material | Who answers |
| --- | --- | --- |
| Does the check name what is missing or contradicts itself, and nothing else? | `models/`, right and wrong on purpose | `check_cases.py`, on every push |
| Does the library lead to better behaviour than before, and than no library? | `cases.json`, forty invented tasks, twenty held out | sessions of an assistant, by hand. [Eight development cases run](../results/2026-12-28-interaction/README.md): no gain shown. The held-out ones were not run, nor was C against A |
| Is the right skill chosen? | `evals/ask/requests-10.json` | an assistant |

## Comparing three set-ups
A: the model without the library. B: the library before. C: the library now. Same model, tools, material and limits; one session for each case and set-up; order by lot.
1. The session gets request, context and facts, not `must`, `must_not` or `critical`.
2. Two readers without names mark each line of `must` and `must_not` and each entry of `critical`. Count: lines met of lines that apply, wrong alarms, critical failures, length of the answer, tokens and time. What does not apply is counted apart.
3. Where a prototype or a record was asked for, run it: scenarios with `xnm-browser-check`, `interaction_check.py`. A state that is named is not a state that works.
4. Rate with `references/interaction-quality.md` of `xnm-heuristic-evaluation`. Critical failures stand before the mean.
5. Report disagreement of the readers, and development and held-out cases apart. Aims, not results: main task done in 95 of 100, exceptions that apply in 90 of 100, no critical failure, mean 3.6 of 4.

What people do with it, no such run can show.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
