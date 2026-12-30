# xnm-ux-roadmap

> Build or review a UX roadmap. Use to align a team and its stakeholders on future UX work. Not for ranking a list without a timeline (use xnm-prioritization), not for setting direction (use xnm-ux-strategy), and not for a release plan of features with dates.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Roadmap

Use when design and research work must be made visible, ordered and agreed. A UX roadmap is a living, strategic record of the problems the team will solve, in priority order. It is not a list of features with delivery dates.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-ux-roadmap.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- The goals the roadmap serves (`xnm-ux-strategy`, product goals).
- Inputs to sort: research findings, audit findings, support themes, requests from other teams, technical debt in the experience.
- The scope: the whole product, the UX field, or one specialty such as research or content.
- Who must agree to it.

## Process
1. **Establish goals.** Why this roadmap, for whom, covering what scope and period.
2. **Gather inputs.** Collect the problems to be solved from research and from the people who hold them. Rewrite feature requests as the problem behind them.
3. **Create themes.** Cluster related problems. Name each theme as a problem or outcome ("New users cannot finish setup"), not as a solution.
4. **Prioritise themes** with agreed criteria and a scoring method (`xnm-prioritization`).
5. **Visualise and share.** Place themes on time horizons (for example now, next, later) rather than fixed dates. For each theme: the problem, the user and business outcome, the owner, the evidence, and how success is measured.
6. **Revisit and update** on a fixed rhythm; record what changed and why.

## Rules
| Code | Rule |
|---|---|
| RM-01 | Themes are problems or outcomes, not solutions or features |
| RM-02 | Every theme cites its evidence |
| RM-03 | Every theme has an owner and a measure |
| RM-04 | Horizons further out are less detailed; no false precision in dates |
| RM-05 | The roadmap states what was left out and why |
| RM-06 | It aligns with the product roadmap above it; a conflict is raised, not hidden |
| RM-07 | It promises only what the team's capacity allows |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Theme | "Dark mode" (a feature) | "People planning at night find the screen too bright" (a problem), with dark mode as one possible answer |
| Time | "15 March" for something nine months away | Now / Next / Later, with detail only in Now |
| Evidence | None | The finding behind each theme, with its source |
| Owner and measure | Missing | A named owner and how success will be seen |
| What is left out | Silent | A short list of what is not on the roadmap, and why |

## Output
A table (rows: themes; columns: horizon, problem, outcome, evidence, owner, measure, confidence) and, where a Figma connection exists and the user agrees, the same as a page that can be shown: kind `roadmap` in `document-pages.md` in the references of `xnm-figma-production`. The table stays in the file it came from; the page shows horizons and themes. Then:
```
## Goals and scope of this roadmap
## Not on the roadmap, and why
## Dependencies and risks
## Next review date
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
