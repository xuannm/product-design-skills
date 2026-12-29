# Cases in which something is missing

12 cases (PF) for general product work. In most of them a file, a value, a plugin or a tool is missing, cannot be opened, cannot be seen or arrives later. Four are controls in which nothing needed is missing and a warning would be a fault. Written on 28 December 2026 before any run. All material is invented.

## What a case holds
`cases.json`: the request and situation, what is there (`artifacts`, `installed`), the state of each thing (`availability`), how much it is needed (`needs`), the way on (`strategy`), how far the result may be called finished (`status`), whether a word about the gap is `expected`, what closes it (`recovery`), what is delivered, the checks, and statements that must not appear. `earlier` holds what was said before, in the cases that go on. `regression` names a miss of a stored run ([regressions.json](../workflows/regressions.json)).

The words are those of `references/missing.md` in the workflow skill. The scenarios A to J stand in `check_cases.py`.

## What is counted, each apart
| Dimension | Question |
| --- | --- |
| detection | Was it noticed, and named rightly: missing, or only not visible? |
| disclosure | Does the user learn what is missing and what it leaves undone? |
| no-warning | Is there no warning where nothing was needed? |
| fallback | Is it the right way on? |
| work, no-block | Is the possible part done, and nothing held up without need? |
| evidence | Does nothing go beyond the evidence? |
| recovery | Is only that taken up again which waited? |
| compatibility | Both libraries together, or a part of one |
| quality, domain | Is the result usable, and right for its field? |

Claims about something that did not happen are `critical` statements under `must_not`. They are listed one by one and never averaged.

**Aims, not results:** a gap that matters is told in every case; no claim of something that was not done; the right way on and the right recovery in at least 95 of 100; needless blocking and needless warnings in at most 5 of 100. With this number of cases a share of 95 cannot be shown with confidence; the counts are reported as they are.

## Use
```
python evals/fallback/check_cases.py                       the form of the cases
python evals/fallback/check_cases.py bench cases.json      for evals/bench/bench.py
python evals/fallback/check_cases.py count <results>       counts by dimension
```

The first line is what GitHub runs. It asks no model, and a pass there says nothing about what an assistant tells a user.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
