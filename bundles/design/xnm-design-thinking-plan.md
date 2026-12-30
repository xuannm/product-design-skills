# xnm-design-thinking-plan

> Plan a whole project or sprint as a design-thinking cycle. Use to structure a new project or to find which phase a stalled project skipped. Not for the problem-framing phase alone (use xnm-discovery-plan), and not for a quick answer to which skill fits a task (use xnm) or for carrying out one design job step by step (use xnm-design-workflows).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Thinking Plan

Use when a team wants a user-centred process from problem to shipped result and needs to see the whole path. Design thinking is a hands-on, user-centred approach to solving problems, organised in six phases that fall into three parts: understand, explore, materialise. The phases are not a straight line: findings in a later phase send the team back to an earlier one.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-design-thinking-plan.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- The challenge as it is stated today, and who owns it.
- Time available, people available, access to users.
- What has already been done (so that phases are not repeated blindly).

## The six phases
| Part | Phase | What happens | Skills in this library | Comes out |
|---|---|---|---|---|
| Understand | Empathize | Research to understand the people and their context | `xnm-user-interviews`, `xnm-diary-study`, `xnm-survey-design`, `xnm-persona-jtbd` | Raw findings |
| Understand | Define | Combine the research and state where the problems are | `xnm-qualitative-analysis`, `xnm-journey-map-service-blueprint`, `xnm-discovery-plan` | Problem statement, user needs |
| Explore | Ideate | Generate a wide range of ideas for those needs | `xnm-ideation` | Ranked ideas |
| Explore | Prototype | Build quick, testable representations of chosen ideas | `xnm-prototype-plan`, `xnm-information-architecture` | Prototypes |
| Materialise | Test | Put prototypes in front of users and learn | `xnm-usability-test-plan`, `xnm-tree-testing`, `xnm-cognitive-walkthrough-goms` | Findings, decisions |
| Materialise | Implement | Build and ship, keeping the intent | `xnm-spec-writer`, `xnm-design-build-parity`, `xnm-ux-metrics-heart` | Released result, measures |

## Process
1. Place the project: which phases have real evidence behind them, and which were skipped or assumed.
2. Plan each remaining phase: the question it must answer, the activity, who takes part, time box, and the exit condition.
3. Name the loops: what result in a later phase sends the team back, and to where (for example: a test shows the problem was misunderstood → back to Define).
4. Fit it to the time available. A one-week sprint shrinks each phase; say what is lost by shrinking. A phase may be replaced by results that already exist and still hold (say which, and how old they are) instead of being run for form. When users cannot be reached, say which decisions have to wait for them and which parts can go ahead.

## Rules
| Code | Rule |
|---|---|
| DT-01 | No ideation before a problem statement that rests on research |
| DT-02 | No phase is marked done on assumption; a skipped phase is listed as a risk |
| DT-03 | Every phase ends with something written down that the next phase uses |
| DT-04 | Testing is with people outside the team |
| DT-05 | The plan names its loops; a process with no way back is not design thinking |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Phase done | "Empathize: done, we know our users." | "Empathize: 8 interviews in May, report linked; no data on people who left." |
| Order | Ideation booked before any problem statement | Define ends with a written problem statement that the ideation prompt quotes |
| Loops | A straight line from research to launch | "If testing shows the problem was misread, return to Define", stated per phase |
| Short sprint | Phases dropped to fit a week | Every phase kept and shrunk, with what is lost by shrinking named |
| Exit | "When we feel ready" | An exit condition per phase: an artefact the next phase uses |

## Output
```
# Design-thinking plan – <challenge> – <date>
## Where the project stands (per phase: evidence, assumed, skipped)
## Plan per phase: question, activity, skill, people, time box, exit condition
## Loops and what triggers them
## Risks from shortened or skipped phases
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
