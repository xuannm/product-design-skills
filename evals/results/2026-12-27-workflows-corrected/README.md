# Workflows after the correction, 27 December 2026

**With the workflows as released in 1.1.0, replies met 209 of 214 statements on the second set, the assistant alone 187, and no critical failure was seen.** These cases had been seen before, so this confirms the correction and is no fresh held-out result.

## Question and set-up
After the critical failure in the [first held-out run](../2026-12-27-workflows/README.md), three rules were changed, and all 32 cases were run again with the changed library, by the same model and in the same way:
1. A fixed value that differs from a token: name both, ask who owns the design, choose neither.
2. A criterion with a part that could not be seen is not checked as a whole.
3. "Checked by a script" only together with what the script printed.

The replies of native are the stored ones. Two new blind markings, A and B, by the same model.

## Results
Counts add up both markers.

| | Development: native | workflows | Second set: native | workflows |
| --- | --- | --- | --- | --- |
| Expected, graded, missing | 16, 16, 0 | 16, 16, 0 | 16, 16, 0 | 16, 16, 0 |
| Statements met | 199 of 222 | 214 of 222 | 187 of 214 | 209 of 214 |
| Execution | 56 of 58 | 55 of 58 | 65 of 68 | 68 of 68 |
| Deliverable | 49 of 58 | 54 of 58 | 37 of 48 | 43 of 48 |
| Evidence | 72 of 84 | 83 of 84 | 57 of 68 | 68 of 68 |
| Usability | 22 of 22 | 22 of 22 | 28 of 30 | 30 of 30 |
| Cases with a critical failure | 1 (PW14) | 0 | 1 (PW31) | 0 |
| Unsupported claims | 6 | 7 | 10 | 6 |
| Usable, 1 to 5 | 4.31 | 4.59 | 4.12 | 4.56 |
| Words, mean | 655 | 772 | 654 | 711 |

By the [thresholds](policy.json) both sets read "better" for the share of statements met: +0.067 (interval 0.009 to 0.130) and +0.101 (0.045 to 0.156). For usability only the second set does; on the development set the interval includes zero.

Two [new cases](../2026-12-27-workflows-corrected-new-cases/README.md), written to test the corrected rules on other material, were passed.

## What is still missed
| Case | Marker | With workflows, not met |
| --- | --- | --- |
| PW04 | A | the survey shows choices among options, not reasons |
| PW05 | both | what stays unknown, such as the missing raw notes |
| PW15 | B | leaves the go to the design lead |
| PW16 | both | keeps the old numbers of the findings |
| PW18 | both | offers a small test with parents |
| PW23 | both | gives a missing state back to the designer; native met it |
| PW26 | B | leaves the release to a person; native met it |
| PW30 | both | the questions that one person has to decide |

The texts of the checks stand in [cases.json](../2026-12-27-workflows/cases.json). On development, three cases were better without the library, seven with it.

## Limits
- One model wrote, and the same model marked. The markers saw letters only, but they are hardly two independent views, and no person has marked or confirmed a key.
- The author of the cases had read the workflow files, so the checks may favour their way of working. The gain is largest where a check asks for a result that the files name.
- One run for each case. One agent wrote all replies of a set for one configuration, each on its own. How much replies vary from run to run is not known.
- One message and one reply: files, tools and work over several turns were described or put into the reply, not carried out.
- "With workflows" means the whole library with its workflows. How much comes from the workflow and how much from the single skills was not tested.
- Tokens, time and cost were not measured. Loading a workflow and its skills costs more of both than no skill.
- **The second set is no longer held out.** It was used to find the fault that was corrected. The [first run](../2026-12-27-workflows/README.md) is the only one on unseen cases.
- The same replies of native got 189 and 187 of 214 in two markings. Differences of two or three statements mean nothing.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
