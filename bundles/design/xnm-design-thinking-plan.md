# xnm-design-thinking-plan

> Plan a whole project or sprint as a design-thinking cycle. Use to structure a new project or to find which phase a stalled project skipped. Not for the problem-framing phase alone (use xnm-discovery-plan), and not for a quick answer to which skill fits a task (use xnm) or for carrying out one design job step by step (use xnm-design-workflows).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Thinking Plan

Use when a team wants a user-centred process from problem to shipped result and needs to see the whole path. Design thinking is a hands-on, user-centred approach to solving problems, organised in six phases that fall into three parts: understand, explore, materialise. The phases are not a straight line: findings in a later phase send the team back to an earlier one.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-thinking-plan.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
