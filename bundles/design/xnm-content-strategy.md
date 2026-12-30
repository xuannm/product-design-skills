# xnm-content-strategy

> Plan the content of a product or site as a system. Use when content is inconsistent, outdated or nobody owns it, or before a redesign or migration. Not for writing interface copy (use xnm-ux-writing), a glossary in several languages (use xnm-terminology-manager), or how content is structured and labelled (use xnm-information-architecture).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Content Strategy

Use when the problem is the content itself: too much, too old, duplicated, off-voice, or with no owner. Content strategy decides what content should exist, for whom, in what form, and who keeps it alive.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-content-strategy.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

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
