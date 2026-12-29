# Routing: xnm-ask before and after the change of 27 December 2026

Question: does the shorter navigator still choose the right skill, and does it stop waiting for a yes?

**Answer.** The choice was already right almost every time, and it stayed right. What changed is the behaviour around it: no plan waits for a confirmation any more, and less text is loaded. The numbers show no better choice of skills, because there was hardly any room for one.

## Results
70 requests of [requests-2.json](../../ask/requests-2.json). The held-out requests were run once, after the last change to the routing text.

| | Before (`af18339`) | After (`543294a`) |
|---|---|---|
| First skill and way to act, clear requests, development | 31 of 32 | 32 of 32; repeat 32 of 32 |
| The same, held out | 32 of 32 | 32 of 32 |
| Unclear requests, both sets | 6 of 6 | 6 of 6 |
| Needless question | 0 of 61 | 0 of 61 |
| Plan that waits for a yes | 7 of 70 | 0 of 70 |
| Skills in the chain that were fair | 81 of 83 | 87 of 87 |
| Required skills in the chain | 9 of 9 | 9 of 9 |
| Field pack applied when it should be; left out when it should be | 7 of 7; 2 of 2 | 7 of 7; 2 of 2 |
| Depth, reuse of the conversation, missing plugin named | 4 of 4, 8 of 8, 4 of 4 | the same |
| A skill the outcome forbids | 1 (G54) | 0 |
| Words of routing text loaded per request | 3,629 | median 1,925, mean 2,401, most 5,495 |

Between the two runs of the new text on the development requests, the first skill was the same in 56 of 57 (counted with the companion library's requests).

**Misses.** Before: G24 chose a skill for another field, because the requirement named no field. G54 added a review of persuasion although the request ruled out marketing advice. After: none.

## How it was run
- One assistant read the command, the list of installed skills and the skill folders, and wrote its decision for each request with the opening of its reply ([run-prompt.md](../../ask/run-prompt.md)). It did not know which version it had. It did not do the work, so this says nothing about the quality of the results.
- About 30 requests were decided in one session, each on its own. The first set of 14 requests asks for a session per request; that set was not run here.
- `python evals/ask/score.py evals/results/2026-12-27-routing/after.json -- evals/ask/requests-2.json --show` repeats the marking. Raw decisions: [before](before.json), [after](after.json), [repeat](after-repeat.json).

## Limits
- The same person's assistant wrote the outcomes, the routing text and the marking script, and one model made all decisions. The outcomes accept several skills where several are fair, which makes a miss rarer.
- The files that come with a request were described in a sentence, not attached.
- All descriptions were visible in full. An assistant that cuts long lists of skills short has to use the skill index; that was not tested.
- Results near 100% mean that these requests no longer separate good from very good. New ones have to be harder.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
