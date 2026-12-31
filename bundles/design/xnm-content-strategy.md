# xnm-content-strategy

> Plan the content of a product or site as a system. Use when content is inconsistent, outdated or nobody owns it, or before a redesign or migration. Not for writing interface copy (xnm-ux-writing), a glossary in several languages (xnm-terminology-manager), or how content is structured and labelled (xnm-information-architecture).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Content Strategy

Use when the problem is the content itself: too much, too old, duplicated, off-voice, or with no owner. Content strategy decides what content should exist, for whom, in what form, and who keeps it alive.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-content-strategy.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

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
