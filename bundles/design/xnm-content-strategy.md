# xnm-content-strategy

> Plan the content of a product or site as a system. Use when content is inconsistent, outdated or nobody owns it, or before a redesign or migration. Not for writing interface copy (use xnm-ux-writing), a glossary in several languages (use xnm-terminology-manager), or how content is structured and labelled (use xnm-information-architecture).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Content Strategy

Use when the problem is the content itself: too much, too old, duplicated, off-voice, or with no owner. Content strategy decides what content should exist, for whom, in what form, and who keeps it alive.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-content-strategy.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- The content, or access to inventory it; analytics and search logs if any.
- Audiences and their top tasks (`xnm-persona-jtbd`); business goals.
- Who creates, approves and publishes today; the publishing system and its limits; languages.

## Process
1. **Inventory and audit.** List every item: title, type, location, owner, date, format. Audit a sample or all against criteria: accurate, current, used, findable, readable, on-voice, accessible, duplicated. Mark each keep, improve, merge, remove.
2. **Audiences and tasks.** For each audience, the questions they arrive with and the action they need to take.
3. **Core strategy statement.** One sentence: what content we produce, for whom, to help them do what, so that the organisation gains what. Use it to say no.
4. **Gap analysis.** Content needed for the top tasks that does not exist; content that exists for no task.
5. **Content model.** Content types, the fields of each, how they relate, and what is reused; this feeds `xnm-information-architecture` and the publishing system.
6. **Voice and standards.** Voice in three or four traits with do and do-not examples; reading level; terminology (`xnm-writing-review` keeps the glossary); accessibility and translation rules.
7. **Governance.** Owner per content type, workflow (create, review, approve, publish), review dates, and the rule for removing content.
8. **Measures.** How success is judged per content type (task completion, contacts avoided, search success), with `xnm-ux-metrics-heart`.
9. **Plan.** What to fix first, by user impact and effort (`xnm-prioritization`).

## Rules
| Code | Rule |
|---|---|
| CST-01 | Every content type has a named owner and a review date |
| CST-02 | Every item serves a stated audience task or a stated organisational need; otherwise it is proposed for removal. Before proposing, check inbound links, any duty to keep the item and its owner; an item whose need is not known is "To verify", not removed |
| CST-03 | Audit judgements cite the criterion and the evidence |
| CST-04 | One source for each fact; duplicates are merged or linked |
| CST-05 | Legal, regulated and safety content keeps its approver in the workflow |
| CST-06 | The plan covers upkeep, not only launch |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Audit note | "Old content, needs refresh." | "Updated 2021, states the old fee, 14 visits in 90 days, duplicates page X: merge into X." |
| Core statement | "Great content for everyone." | "Short how-to answers for new customers, so that they finish setup without contacting support." |
| Ownership | "Marketing" | A named role per content type, with a review date |
| Voice | "Friendly and professional." | Three traits, each with a do and a do-not example from the product |
| Plan | Launch content only | Who updates, how often, and the rule for removing a page |

## Output
```
# Content strategy – <product> – <date>
## Audit summary (counts by keep / improve / merge / remove) and the criteria
## Audiences, tasks and the core strategy statement
## Gaps and surplus
## Content model (types, fields, relations)
## Voice and standards
## Governance: owners, workflow, review cycle
## Measures · Prioritised plan
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
