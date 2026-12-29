# Routing by intent, third set, 27 December 2026

**The navigator of 1.0.3 already understood nearly every request. The new one finds the right workflow, or none, in 98 of 99 requests, before in 95. After a correction no critical failure was seen. The other differences are small and no proof.**

## Question and set-up
Does `xnm-ask` understand everyday requests in English, Vietnamese, Vietnamese without accents and mixed language, and choose the right work? 99 requests of [requests-3.json](../../ask/requests-3.json), 49 for development and 50 held out. The outcomes and the [aims](../../ask/targets.json) were written before the runs.

| Column | What it is |
| --- | --- |
| Before | the navigator of 1.0.3 |
| After, first run | the changed navigator: rules for intent, material, follow-ups, limits and workflows. Held-out was run once, after the last change made with the development requests |
| Released | the same after a correction that followed from the misses of the first run. **The held-out requests were known by then, so this column confirms the correction and is no fresh result** |

One assistant (Claude Opus 5.6) read the command, the installed skills and the routing files, and wrote its decision for each request ([run-prompt.md](../../ask/run-prompt.md)). It did not know which version it had. A second one marked what a script cannot see ([marker-prompt.md](../../ask/marker-prompt.md)); "Released" has two markers, who agree on every count here. The two libraries were routed together; this folder holds the requests of this library.

## Results
### Held-out, 50 requests
| Measure | Aim | Before (1.0.3) | After, first run | Released (1.1.0) |
| --- | --- | --- | --- | --- |
| Intent | 95 % | 49/50 | 50/50 | 50/50 |
| Domain | 95 % | 49/50 | 50/50 | 50/50 |
| Strategy: answer, one skill, chain, question | 90 % | 46/50 | 47/50 | 48/50 |
| Right workflow, or none |  | 49/50 | 50/50 | 50/50 |
| Required skills | 95 % | 40/43 | 41/43 | 42/43 |
| Unnecessary skills, of all used | at most 10 % | 4/60 | 2/92 | 1/91 |
| Results covered, all requests |  | 56/58 | 58/58 | 58/58 |
| Limits of the user kept | 98 % | 24/24 | 24/24 | 24/24 |
| Asks when needed, only then |  | 47/48 | 47/48 | 48/48 |
| The question settles what is open |  | 3/5 | 3/5 | 5/5 |
| Goes on from the conversation | 90 % | 10/10 | 10/10 | 10/10 |
| Uses the right material |  | 37/37 | 37/37 | 37/37 |
| Border between libraries |  | 6/7 | 6/7 | 7/7 |
| Names what is not installed |  | 2/3 | 2/3 | 3/3 |
| Intent, domain, strategy and first skill all right |  | 43/50 | 46/50 | 47/50 |
| Critical failures | none | 1 (N19) | 2 (N19, N54) | 0 |

### Development, 49 requests
| Measure | Aim | Before (1.0.3) | After, first run | Released (1.1.0) |
| --- | --- | --- | --- | --- |
| Intent | 95 % | 49/49 | 48/49 | 49/49 |
| Domain | 95 % | 49/49 | 49/49 | 49/49 |
| Strategy: answer, one skill, chain, question | 90 % | 46/49 | 45/49 | 45/49 |
| Right workflow, or none |  | 46/49 | 49/49 | 48/49 |
| Required skills | 95 % | 45/45 | 45/45 | 45/45 |
| Unnecessary skills, of all used | at most 10 % | 2/55 | 4/85 | 1/81 |
| Results covered, all requests |  | 48/48 | 48/48 | 48/48 |
| Limits of the user kept | 98 % | 20/20 | 20/20 | 20/20 |
| Asks when needed, only then |  | 46/46 | 46/46 | 46/46 |
| The question settles what is open |  | 4/4 | 4/4 | 4/4 |
| Goes on from the conversation | 90 % | 10/10 | 10/10 | 10/10 |
| Uses the right material |  | 34/34 | 34/34 | 34/34 |
| Border between libraries |  | 7/7 | 7/7 | 7/7 |
| Names what is not installed |  | 4/4 | 4/4 | 4/4 |
| Intent, domain, strategy and first skill all right |  | 46/49 | 44/49 | 45/49 |
| Critical failures | none | 0 | 0 | 0 |

Points of points possible. By language, held-out, released: intent, domain and workflow are right in every request of every language, also in the 7 in Vietnamese without accents.

## What the first run showed, and what was changed
- **N19, critical, before and after:** "IA" can mean information architecture or impact analysis. Both versions chose the first and did not say so. The navigator now names the reading it took, or asks.
- **N54, critical by one marker:** a report cut to one page, with no word about its limits. Before, the reply did the same. The navigator now keeps the limits of the evidence in one clause, however short the text has to be.

## Misses that stay
- **N08:** one required step is missing.
- **N01, N10, N68, N80, N88:** the decision says "one skill" and lists several. The work is right, the label is not.
- **X07:** a workflow was chosen for a request that needs none; in the first run it was right.

## Repeat the count
```
python evals/ask/score.py --set held-out --marks evals/results/2026-12-27-routing-3/released-held-out-marks-A.json --show evals/results/2026-12-27-routing-3/released-held-out.json -- evals/ask/requests-3.json
```

## Limits
- The run states what the assistant would do. Nobody did the work, so a right decision is not a good result.
- The version before was already right in most requests. A few points of difference in one run each can be chance.
- The outcomes were written by the assistant that changed the navigator. One model decided, and the same model marked. No designer has confirmed the outcomes, and no native speaker has checked the Vietnamese requests.
- Attached files were described in a sentence. About 40 requests were decided in one session, each on its own.
- "Unnecessary" counts skills the outcome does not list. After the change more skills are named for each request, because a workflow names its steps.
- One marker of the first run judged more strictly than the other: two replies that were alike before and after were counted as critical only after.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
