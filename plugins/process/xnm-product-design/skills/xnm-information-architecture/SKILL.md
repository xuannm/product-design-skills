---
name: xnm-information-architecture
description: "Design the structure of a product or site: categories, labels, hierarchy, navigation model. Use when starting or restructuring a product. The studies that feed and test it are xnm-card-sorting and xnm-tree-testing. Not for reviewing menus on screens (use xnm-navigation-review), search (use xnm-search-ux-review), which content should exist (use xnm-content-strategy), business entities (use xnm-domain-model) or the steps of one task (use xnm-interaction-flow-design)."
user-invocable: false
---

# Information Architecture

Use when the question is how content and functions should be organised, named and reached. Information architecture is the structure and labelling of the content; navigation is the interface that exposes part of that structure. They are designed in that order.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-information-architecture.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project research
If the project keeps research (this conversation, its instructions, its files), look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. No research: go on, without a question and without a word about it. How to look it up and word it: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- The content and functions, or access to the existing product to inventory them. Content types and their fields come from `xnm-content-strategy`; use them as they are.
- Users, their roles and permissions, and their main tasks (`xnm-persona-jtbd`, analytics, search logs, support data).
- Constraints: platform, content system, languages, addresses that must stay valid.
- For a review: the current structure and the evidence that something is wrong.

## Process
1. **Inventory.** List every item: content or function, place, owner, use, who may see it. Mark duplicates, outdated and missing items. Sources that contradict each other are recorded as a conflict with an owner.
2. **Top tasks.** The few things most users come to do. Fix the list before drawing a structure. A high number of visits alone does not make a top task: check how people arrive.
3. **Criteria.** Write them down, with their weight, before the first structure exists: top tasks reached, support by evidence, room for growth, cost of the change. Add project criteria where needed.
4. **Two or three structures** that differ in the organising scheme (topic, task, audience, sequence, or facets). The same tree with other labels is not a second structure. One scheme per level.
5. **Compare and choose.** Fill in one table, criteria in rows, structures in columns, each cell with its evidence or "assumption". Choose one, and record for each other structure the criterion on which it lost and what would bring it back.
6. **Labels.** Users' words, from `xnm-card-sorting`, search logs and interviews. Keep a synonym list: preferred label, words users type or say, words not to use, source.
7. **Facets.** Where one item has several properties people choose by (size, date, place), do not build a deep tree: keep a short tree and define facets. For each facet: name, values, one or several values allowed, source of the value, what happens to items without a value.
8. **Roles and permissions.** One structure for all, with a table of item by role: sees, sees but locked, does not see. Hidden items leave no empty group. Decide what a person sees who follows a link to an item without permission.
9. **Languages.** Test labels in the longest language and at the narrowest width before they are fixed. A label may need another word, not a smaller font.
10. **Navigation model.** Read `references/navigation-models.md`. Decide which part of the structure is shown where: global, local, contextual links, breadcrumbs, footer.
11. **Cross-links** for items that belong in two places: one home, links from the others.
12. **Restructuring an existing product:** read `references/restructuring.md` and deliver the migration map.
13. **Test plan.** `xnm-tree-testing` for hierarchy and labels, with the tasks on which the structures differed; a first-click test (`first-click.md` in the references of `xnm-usability-test-plan`) or a usability test on the navigation design.

## Check the structure by calculation
Where code can run, put the sitemap into a text file (one item per line, indented) or a CSV (`id,label,parent`) and run `python scripts/ia_check.py sitemap.txt [tasks.txt]`. It prints depth, items per level and per group, duplicate and near-duplicate labels, groups with one child, items without a parent, and the depth of each top task. Numbers only, no verdict. Copy its "Not checked" lines into the report.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Category | "Resources", "Solutions", "More" | Labels that say what is inside: "Pricing", "Help with an order" |
| Alternatives | One tree, or three trees that differ in wording | "By task", "by topic" and "by topic with facets", compared on the same four criteria |
| Rejected structure | "We preferred option B." | "By audience lost on top tasks: 9 of 14 interviewees belong to two audiences. It returns if accounts are separated." |
| Mixed schemes | Top level: Products, For teachers, How to, 2024 | One scheme per level, the other offered as a facet or a second route |
| Evidence | "We think users expect…" | "11 of 16 card-sort participants grouped these; the search log has 'refund', not 'reimbursement'." |
| Conflict | The higher number wins | "Analytics and card sort disagree on Prices; both routes are kept until the tree test, tasks 3 and 4." |

## Review checklist
| Code | Check | Level |
|---|---|---|
| IA-01 | Categories at one level follow one organising scheme and do not overlap | M |
| IA-02 | Labels are in users' words, distinct, and free of internal jargon | M |
| IA-03 | Every top task of the fixed list has one named home in the structure, at level 1 or 2 (start page = level 0). A home at level 3 or deeper is a finding, unless level 1 holds a direct link to it. No fixed list: "Not checked" | M |
| IA-04 | Count each group. Finding: more than 10 items in one group without an order or sub-headings the user can see; a group with one child; a path deeper than 4 levels. Limits of the project replace these numbers when written down before the check | m |
| IA-08 | An item that fits two places has one home and is linked from the other | m |
| IA-09 | The structure rests on evidence; untested parts are marked | m |
| IA-10 | For each role it is written which items are seen, locked or hidden, and what a link without permission shows | M |
| IA-11 | Each facet has values from one source, a rule for several values and a rule for items without a value | m |
| IA-12 | Labels were checked in the longest language at the narrowest width | m |

IA-05 and IA-06 (location, same behaviour of the navigation) belong to `xnm-navigation-review`: NAVG-04, NAVG-05, NAVG-06. IA-07 (search) belongs to `xnm-search-ux-review`: SRX-04, SRX-07, SRX-08.

## Where the numbers come from
| Number | Label | Source |
|---|---|---|
| Home of a top task at level 1 or 2; path of at most 4 levels; 10 items without order | Judgement | Starting points. Greater depth made search on the web slower, and a middle course between depth and breadth did best in Larson and Czerwinski 1998, https://doi.org/10.1145/274644.274649 (summary read; its structures differ from these limits) |
| Two or three structures | Judgement | Enough to compare |

## Output
```
# Information architecture – <product> – <date>
## Inventory summary (kept, merged, removed, missing, conflicts)
## Top tasks and criteria, with the date they were fixed
## Structures compared (table) and the choice
## Rejected alternatives: criterion on which each lost, what would bring it back
## Proposed structure (indented sitemap) with the scheme and the evidence for each choice
## Labels and synonyms, with source
## Facets · Roles and permissions
## Navigation model
## Migration map (for a restructuring)
## Findings (for a review): code, level, location, problem, evidence, proposal
## Test plan
## Not checked
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
