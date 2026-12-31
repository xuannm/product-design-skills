# Reviewing a rendered design, with points

## What the review rests on
| Seen | The review is called | May say |
|---|---|---|
| Pictures of the running page or the Figma frame, opened by you | rendered review | all below |
| Only code, structure or a description | **static review** | what the code states. Nothing on impression, balance, rhythm, how it looks; no points. List what stays unseen |

For each picture: which version, window, theme, state, and in what it was opened.

## Who reviews
Best: a session of its own, or a person, that gets the brief, the limits, the agreed direction, the pictures and the criteria, and **not** the maker's reasons. First it writes down what it sees within the first seconds, then the rest, and only then may it read the reasons. Where such a session can be started, start it. Where not: **self-review**, called so. No second reviewer is ever invented, and two sessions of one model are not two opinions of two people.

## Order of the review
1. **First seconds:** what is seen first, second, third; what is this; whom is it for; one word for the impression.
2. **Gates**, each `pass`, `fail` or `not checked`: the six lines of `visual-gate.md` (`first`, `readable`, `whole`, `windows`, `family`, `habit`) · main task can be done (`task`) · works by keyboard and touch (`input`) · requirements and facts of the brief kept (`brief`) · the project's own. All are named by key; one left out counts as not checked, and then there is no level and no "done". `not applicable` with `why` only for `windows`, `family`, `input`. A failed gate is not made up for by points.
3. **Points** below, each with what was seen and where.
4. **Findings:** defect (measured, or breaks a requirement), weakness (a principle and its effect), taste (kept apart, no points lost).
5. **Doubt:** how sure, and what would change the judgement.

## Points
Give each line 0 to 4 for what is seen; the weight makes the points (weight × value ÷ 4). 3 is good professional work. 4 is rare and needs a reason.

| Key | Weight | 0 to 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| `composition` | 16 | nothing leads, or the wrong thing; halves fall apart | the right thing leads, the rest is a stack | weight, room and edges are meant; both windows composed | the arrangement itself says what matters |
| `typography` | 16 | hard to read, sizes by accident | readable, usual; roles differ by one step | each job has its setting, numbers and lines set with care, marks whole | the letters carry the voice |
| `hierarchy` | 12 | the main task is not found | found; two things compete | first, second, third are read off the picture, also in grey | also with long, missing and many contents |
| `rhythm` | 10 | distances by accident | even everywhere, nothing groups | few distances with clear jumps; dense or wide as the task needs | the change of pace leads through the page |
| `colour` | 8 | unreadable or loud without reason | fits, says nothing | few colours, each with a job, grounds told apart | the colours could belong to nobody else |
| `consistency` | 8 | each part its own way | small breaks | one family in shape, line, space, states | also where one would not look |
| `direction` | 8 | no idea, or against the brief | an idea in words, hardly in the picture | the idea is seen without being told, and suits people and price | it explains the product |
| `originality` | 6 | could be any product (exchange test) | one element of its own | recognised without its name | and suits only this product |
| `finish` | 6 | things touch, break or hang | clean from far, slips when enlarged | middles, corners, seams, line breaks and stand-ins are right | one enlarges it gladly |
| `usability` | 10 | the main task is hidden, or a state traps | found after a search | next step clear, states understandable, real content holds | mistakes are hard to make |

**Not every line can be judged.** `{"skip": "not applicable", "why": "one window only"}` takes its weight out of the sum. `{"skip": "not checked", "why": "no picture of the phone"}` earns nothing and lowers the share that was seen; below 70 % there are no points. How sure one is of a line: `"sure": "low"`. Versions are compared only on the same lines.

What was measured (contrast, cut text, near edges) goes to the gates and findings, what an eye judges to the points, what is only liked to "taste", what nobody saw to "not checked". Tokens, documents and rules are no points: only the picture is.

A project may set other weights; they add up to 100 and are named in the report (`--weights`, or sheet 04 of `assets/Visual-Review-Config.xlsx`; its exceptions hold too, and its gates are required: `--gates` with that file). Reviews made before with nine criteria (`aesthetics`, `readiness` among them) are still added up with their own weights; the two kinds are not compared. Restraint is not a fault: a form for a public office can earn 4 in `direction` by being plain.

**The level in one word** (correct, polished, distinctive) follows from these lines and is printed with the sum: `levels.md`. It is held against what the screen needs; not every screen has to be distinctive.

Points are an estimate by one reviewer. Differences below about 5 are noise. They are compared only between reviews with the same brief, windows and weights.

`python scripts/visual_score.py review.json` adds up, refuses points without pictures, and shows failed gates before the sum. `python scripts/visual_score.py compare round-1.json round-2.json` says which version to keep and whether another round is worth it.

```json
{"version": "round 1", "reviewer": "separate session", "pictures": ["r1/desktop.png", "r1/mobile.png"],
 "gates": [{"key": "readable", "result": "pass", "evidence": "page_check, BRC-11"}, {"key": "input", "result": "not checked"}],
 "scores": {"composition": {"value": 2, "seen": "the total and four tiles have one size", "where": "desktop, first view"}},
 "findings": [{"id": "F1", "level": "major", "kind": "weakness", "where": "mobile, top", "seen": "the filter comes before the answer"}]}
```
`reviewer`: `separate session`, `person` or `self`. `level`: `critical`, `major`, `minor`, `refinement`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
