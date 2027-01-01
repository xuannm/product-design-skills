# xnm-design-thinking-plan

> Plan a design-thinking cycle for a whole project or sprint. Use to structure a new project or to find which phase a stalled project skipped. Not for the problem-framing phase alone (xnm-discovery-plan), and not for a quick answer to which skill fits a task (xnm) or for carrying out one design job step by step (xnm-design-workflows).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Thinking Plan

Use when a team wants a user-centred process from problem to shipped result and needs to see the whole path. Design thinking is a hands-on, user-centred approach to solving problems, organised in six phases that fall into three parts: understand, explore, materialise. The phases are not a straight line: findings in a later phase send the team back to an earlier one.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-thinking-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `plan`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
