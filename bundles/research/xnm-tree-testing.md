# xnm-tree-testing

> Plan and analyse a tree test, where users look for items in a text-only category structure. Use once a structure is proposed or exists, to evaluate it or compare two. Not for discovering how users group content (xnm-card-sorting), designing the structure (xnm-information-architecture) or testing real screens (xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Tree Testing

Use when there is a structure to evaluate and the question is "can people find things in it". Only the tree and the tasks are needed: no layout, no visuals, no content.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-tree-testing.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `study`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The tree: the full hierarchy of categories and subcategories, as text.
- The most important things users come to find, and the user groups.
- Whether the study is a quick qualitative check or a measured comparison.

## Process
1. **Prepare the tree.** Include the whole hierarchy to the depth users would navigate; leave out search, cross-links and visual cues.
2. **Write tasks.** One per key item, phrased as a goal in the user's words without using the labels in the tree. Around 8 to 10 tasks per participant, in random order. Start with an easy warm-up task, which also helps screen out careless answers in an unmoderated study.
3. **Define the correct answers** for each task before running, including every acceptable location.
4. **Participants.** For measured results and for comparing two trees, plan for about 50 per tree as a default; when comparing two trees, state first the smallest difference in success that would change the decision, and calculate the number for it (`xnm-ux-statistics`). 50 per tree suits one rate; between two trees it shows only gaps of about 27 points (50% against 77%, at 80% power). Report direct success, success after backtracking, failure and abandonment separately; for a qualitative check with a moderator, a handful per user group is enough to hear why people go wrong.
5. **Analyse per task,** each user group before the total:
   | Measure | Meaning |
   |---|---|
   | Success rate | Share who ended at a correct location |
   | Directness | Share who got there without backtracking |
   | Time | How long it took |
   | First click | Where people started: a wrong first click often goes with failure |
   | Paths and destinations | Where wrong answers ended, which shows competing labels |
6. **Conclude:** labels that mislead, categories that overlap, items in the wrong place, and the changes to test again.

## Rules
| Code | Rule |
|---|---|
| TT-01 | Task wording never contains the target label or an obvious synonym of it |
| TT-02 | Correct answers are fixed before data is seen |
| TT-03 | Rates are reported with the number of participants and, for measured studies, an interval; people from a panel or an open link: worded as in STAT-10 of `xnm-ux-statistics` |
| TT-04 | A difference between two trees is called a difference only when the sample supports it |
| TT-05 | A tree test evaluates the hierarchy alone: real pages add search, layout and links, so results are confirmed later on a design |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Task that leads | "Where would you find Invoices and receipts?" | "You need proof of what you paid last month for your tax return. Where would you look?" |
| Correct answer | Decided after seeing the results | Every acceptable destination written down before the test |
| Tree | The top two levels only | The full structure to the level where the answer lives, as plain text, with no visual design |
| Reading a result | "70% success, so the label works." | "70% reached it, but only 35% went there directly; most first opened Account and came back: the label under Billing is not expected there." |
| Sample | 6 participants, reported as percentages | Around 50 for a single rate, for a comparison the number calculated for the gap that matters; with fewer, report paths and counts only |

## Output
```
# Tree test – <scope> – <date>
## Tree tested (and alternative, if any)
## Tasks with correct destinations
## Participants and method
## Results per task: success, directness, time, first click, wrong destinations
## Problems found: label, hierarchy or placement
## Recommended changes and what to re-test
```

**Sources:** what success, directness and first click mean: Page Laubheimer, "Tree Testing Part 2: Interpreting the Results" (2024), and few people for reasons, more for figures: "Tree Testing: Evaluate Menu Labels and Categories" (2023), both Nielsen Norman Group. About 50 is our planning default: a rate then carries up to 14 points either way.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
