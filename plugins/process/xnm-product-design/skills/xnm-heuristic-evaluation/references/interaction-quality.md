# Rating how something behaves

For "does this flow work", comparisons of two versions, and rounds of correction. Not for look (rubric of `xnm-visual-design-review`).

**What the rating rests on:** a running thing that was tried; a prototype with simulated answers; a written behaviour; pictures. Say which. A text that names a state does not show that the state works, and no rating shows what people really do.

**Critical failures come first and are not made up for by points:** entered work lost without a word; "done" where nothing is confirmed; a heavy action that can happen twice by accident; no way to finish the main task; what is shown contradicts what is; a needed control some of the intended people cannot use; an assumption handed on as a rule.

0 missing or contradictory · 1 serious gaps · 2 the main path works, important gaps · 3 professional, the exceptions that matter here are dealt with · 4 robust, fitting, easy also the hundredth time.

| Key | Weight | 3 looks like |
|---|---|---|
| `task` | 15 | the task can be finished, and one knows when it is |
| `logic` | 15 | every state has a way in and out; what is shown is what is |
| `paths` | 12 | other ways in, back, stop, and the exceptions that occur here |
| `errors` | 12 | slips are hard, mistakes cheap, nothing entered is lost |
| `feedback` | 10 | sent, accepted and completed are told apart |
| `effort` | 10 | nothing asked twice, nothing to remember; protective steps only where it is heavy |
| `consistency` | 8 | the same thing works the same everywhere |
| `accessibility` | 8 | keyboard, focus and messages thought through; tested or "not tested". Never called conformance |
| `continuity` | 5 | after a break one goes on where one was |
| `specification` | 5 | others can build and test it from what is written |

What cannot occur here gets no value and a reason: a switch needs no rule for two devices. Rate: `python scripts/interaction_check.py rate review.json` of `xnm-interaction-flow-design`:
```json
{"reviewer": "separate session", "critical": ["'Paid' appears before the bank has answered"],
 "scores": {"task": {"value": 3, "seen": "booking cancelled in two presses"}, "continuity": {"value": null, "why": "one press, nothing to go back to"}}}
```
All ten keys are needed, each with a value and what was seen, or without one and why.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
