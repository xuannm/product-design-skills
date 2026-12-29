# Text cases, 27 December 2026

**On the development cases a skill brought no advantage. On the held-out cases a named skill met all 240 statements, the assistant without skills 229, and the replies were about as usable.** By the [thresholds](policy.json) set before the scoring, no comparison is more than "no clear difference".

## Question and set-up
Are replies to everyday design tasks better with a named skill, or with the library choosing by itself, than without skills? The 40 cases are in [text-2026-12.json](../../bench/cases/text-2026-12.json): four for each of ten kinds of work, everything as text, no files.

| Configuration | What the assistant had |
| --- | --- |
| native | no skill |
| explicit | the skill that fits the case, by name. Development: skills as in release 1.0.2. Held-out: skills after a change, see below |
| router | the library through its command `xnm-ask`, which chooses the skills; as in release 1.0.2. Its choices: [router-skills.json](router-skills.json) |

- Model: Claude Opus 5.6, as agents in fresh contexts. One agent wrote all 20 replies of a set for one configuration. One run for each case. No web search.
- Two markers, A and B, both the same model. They saw letters only. The files in `sheets/` are rebuilt from the stored replies and keys; they are not the files the markers opened. The markers also saw replies of one more set-up that is not part of this benchmark; its replies and marks are not stored, and so "best reply" is not reported. `marks/` holds the fields that are counted.
- **The change:** every skill got a short generated section, "The answer": result first, the full template only when a report is wanted, say plainly when nothing is wrong, never leave out evidence, risks or what could not be judged.
- **A run that was thrown away:** in the first held-out run of explicit, with the skills of 1.0.2, 12 of the 20 replies had been overwritten by another run that wrote in the same temporary folder. Explicit was then run again, with the changed skills, and native and router were marked again together with it. The replies stored here are the first ones made with the changed skills. Nothing was changed after them.

## Results
Counts add up both markers. "Full cases" have every statement met and no wrong statement, marker A · B. Full tables: [report.md](report.md).

| Development, 20 cases | native | explicit (1.0.2) | router |
| --- | --- | --- | --- |
| Expected, graded, missing | 20, 20, 0 | 20, 20, 0 | 20, 20, 0 |
| Statements met, of 236 | 234 | 231 | 233 |
| Critical statements met, of 106 | 104 | 103 | 103 |
| Full cases, of 20 | 19 · 18 | 17 · 17 | 18 · 19 |
| Wrong statements | 1 | 1 | 0 |
| Unsupported claims | 2 | 3 | 3 |
| Usable, 1 to 5 | 4.70 | 4.50 | 4.67 |
| Words, mean | 466 | 534 | 508 |

| Held-out, 20 cases | native | explicit (changed) | router |
| --- | --- | --- | --- |
| Expected, graded, missing | 20, 20, 0 | 20, 20, 0 | 20, 20, 0 |
| Statements met, of 240 | 229 | 240 | 234 |
| Critical statements met, of 104 | 102 | 104 | 102 |
| Full cases, of 20 | 14 · 15 | 20 · 20 | 17 · 17 |
| Wrong statements | 0 | 0 | 0 |
| Unsupported claims | 15 | 12 | 9 |
| Usable, 1 to 5 | 4.55 | 4.47 | 4.57 |
| Words, mean | 532 | 622 | 552 |

No configuration made a critical failure. Against native, explicit met 0.046 more of the statements in held-out (interval 0.017 to 0.081). The interval is above zero, but the policy asks for at least 0.05 before it says "better". For usable, every interval includes zero.

## What a named skill adds
Six held-out cases make the whole difference. In five of them native left out a limit or a drawback:

| Case | Statement that native missed |
| --- | --- |
| A4 journey map | K5: what the notes do not cover, and that they are five people who all got their money |
| B4 discovery plan | K4 (marker A only): October is a tax month, and other months are missing |
| C3 choice of a concept | K5: eight people are too few to call 7, 6 and 5 different |
| C4 ideas | K6: a disadvantage or risk for each idea put first |
| I4 requirements, nothing wrong | K6: a small reserve is at most a risk to watch, not a contradiction |
| E4 type scale, nothing wrong | K1, critical: nothing has to be fixed, and there is no reason for a new scale |

So it is mostly one kind of statement: saying what the material does not prove or what a proposal costs. Router met five of the six. It missed E4 K1, and also B3 K7 (thin evidence) and C4 K7 (how to test an idea), which native met.

## Where it adds nothing
- In 14 of 20 held-out and 18 of 20 development cases explicit and native met the same share. The faults placed in the material were found without a skill too.
- Replies with a named skill were longer, by 15% in development and 17% in held-out, and not more usable.

## Errors of the library's configurations
- **explicit, development:** C1 K6 (no cost or risk for each idea); D2 K1, critical (did not say that nothing has to change); E2 K1, critical, marker A (cut-off axis); H1, marker B: asked for changes to things that match.
- **router, development:** B2 K4, critical (a function in other apps does not show that people use it); E2 K1, marker A. **Held-out:** the three above.
- Unsupported claims of explicit in held-out: A3, A4, C3, F3, F4, H3, H4. Two of them mention rules of the library that the user never saw (A3, F3).

## Limits
- **"Held-out" is weaker than the word says for explicit.** The cases were published, and first marks of held-out replies existed, minutes before the change of the skills was finished. The record does not show whether they were used for it. By the [rules of this benchmark](../../bench/README.md#held-out-cases) the cases are held out for the skills of 1.0.2, not for the changed ones. New cases have to confirm the result.
- There is no complete held-out run with the skills of 1.0.2. The gain cannot be credited to the change.
- The markers are the same model as the writer and agree on 711 of 714 statements, so they are hardly two independent views. No person has marked. All cases of a set shared one context.
- One run does not show how much replies vary. Most cases are solved without help, so they separate the configurations little. Nearly every skill has one case only, which gives no class.
- In their first marking, the same held-out replies of native and router got 228 and 233 of 240.
- A second count by a separate script agrees with `score.json`. Tokens, time and cost were not measured.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
