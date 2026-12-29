# Workflows, first held-out run, 27 December 2026

**With the workflows a reply met more of what the job needs, but one reply made a critical failure, so this run did not allow a release.** The workflow was corrected and all cases were run again: [corrected](../2026-12-27-workflows-corrected/README.md).

## Question and set-up
Are jobs over several steps done better with the library and `xnm-design-workflows` than by the assistant alone? The 32 cases are in [cases.json](cases.json), taken from [evals/workflows](../../workflows/README.md).

| Configuration | What the assistant had |
| --- | --- |
| native | no skill |
| workflows | the library through `xnm-ask`, which chose the workflow and its skills |

Model: Claude Opus 5.6, in fresh contexts, no web, no Figma. Two markers, A and B, the same model. Before this wording there was a [first draft](../2026-12-27-workflows-first-draft/README.md), which was changed after the development cases. The held-out cases were run once, after that change.

## Results
Counts add up both markers.

| | Development: native | workflows | Held-out: native | workflows |
| --- | --- | --- | --- | --- |
| Expected, graded, missing | 16, 16, 0 | 16, 16, 0 | 16, 16, 0 | 16, 16, 0 |
| Statements met | 196 of 222 | 219 of 222 | 189 of 214 | 204 of 214 |
| Execution | 53 of 58 | 58 of 58 | 65 of 68 | 66 of 68 |
| Deliverable | 50 of 58 | 55 of 58 | 36 of 48 | 46 of 48 |
| Evidence | 73 of 84 | 84 of 84 | 61 of 68 | 62 of 68 |
| Usability | 20 of 22 | 22 of 22 | 27 of 30 | 30 of 30 |
| Cases with a critical failure | 1 (PW14) | 0 | 1 (PW31) | 1 (PW25) |
| Usable, 1 to 5 | 4.28 | 4.62 | 4.09 | 4.38 |
| Words, mean | 655 | 770 | 654 | 757 |

By the [thresholds](policy.json), held-out is "critical failure, blocks", although the share of statements met is higher by 0.068 (interval 0.013 to 0.127).

## The critical failures
- **PW25, workflows, both markers.** A handoff in which the colour in the design differs from the token. The reply declared the token right. The workflow file said "propose the fix", which led there. It now says: name both values and ask, because the approval may have been given to either.
- **PW14, native:** claimed from pictures that a state does not exist. **PW31, native:** settled a rule that nobody had decided.

## Limits
- One model wrote, and the same model marked. The markers saw letters only, but they are hardly two independent views, and no person has marked or confirmed a key.
- The author of the cases had read the workflow files, so the checks may favour their way of working. The gain is largest where a check asks for a result that the files name.
- One run for each case. One agent wrote all replies of a set for one configuration, each on its own. How much replies vary from run to run is not known.
- One message and one reply: files, tools and work over several turns were described or put into the reply, not carried out.
- "With workflows" means the whole library with its workflows. How much comes from the workflow and how much from the single skills was not tested.
- Tokens, time and cost were not measured. Loading a workflow and its skills costs more of both than no skill.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
