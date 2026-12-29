# Evaluation of technology, states and tables

| Question | Material | Who answers |
| --- | --- | --- |
| Are limits respected, unknown things left open, alternatives found, changes followed? | [technical](../bench/cases/technical-2026-12.json), 36 cases, 18 held out | an assistant, marked without names with [bench](../bench/README.md) |
| Are answers of services read rightly, loading and tables decided by the task, states found in proportion? | [states](../bench/cases/states-2026-12.json), 52 cases, 26 held out, among them complete designs | the same |
| Do the workbooks open, count and keep what is in them? | tests beside the scripts; with `--office` the formulas are calculated by LibreOffice | `tools/check_repo.py`, on every push |
| Is every copy of a workbook what the script writes? | `check_templates.py` | on every push |
| Is the right skill chosen? | [requests-13](../ask/requests-13.json), 28 requests, 14 held out | an assistant |

The cases were written by the author of the skill texts, who knew both halves; the held-out half was not run before the texts were frozen. Work in a real Figma file is not covered here: `NOT RUN`.

Results: the held-out half in [held out](../results/2026-12-28-held-out/README.md). The development half: NOT RUN.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
