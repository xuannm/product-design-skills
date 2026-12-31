# xnm-ux-roadmap

> Build or review a UX roadmap. Use to align a team and its stakeholders on future UX work. Not for ranking a list without a timeline (xnm-prioritization), not for setting direction (xnm-ux-strategy), and not for a release plan of features with dates.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Roadmap

Use when design and research work must be made visible, ordered and agreed. A UX roadmap is a living, strategic record of the problems the team will solve, in priority order. It is not a list of features with delivery dates.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-ux-roadmap.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `plan`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
A table (rows: themes; columns: horizon, problem, outcome, evidence, owner, measure, confidence) in the report. Asked for in Figma: the same as a page: kind `roadmap` in `document-pages.md` in the references of `xnm-figma-production`. The table stays in the file it came from; the page shows horizons and themes. Then:
```
## Goals and scope of this roadmap
## Not on the roadmap, and why
## Dependencies and risks
## Next review date
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
