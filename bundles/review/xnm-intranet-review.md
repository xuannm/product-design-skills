# xnm-intranet-review

> Review an intranet or employee portal. Use when employees cannot find things, before an intranet redesign or migration, or to set priorities. Not for a customer-facing site (xnm-web-audit); for business software in general add the SaaS pack.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Intranet Review

Use when the product is the organisation's internal home. People use an intranet because they must, in short visits, to get something done: find a person, a policy, a form, a tool. Success is time saved, not visits.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-intranet-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Access, designs or screenshots; the sitemap; search logs and analytics if any.
- Employee groups: office, remote, frontline without a desk or a company device, new joiners, managers.
- Who owns the content, and the publishing model.

## Process
1. List the top employee tasks (from logs, help-desk requests, interviews).
2. Walk each task for two or three employee groups; record steps and where it broke, with the role, access rights and device used; record a time only when it was measured on the live site, not estimated from screenshots or a structure. Tell apart "could not find it", "no permission" and "broken link".
3. Apply the checks.

## Checks
| Code | Check | Level |
|---|---|---|
| INTR-01 | The top tasks (find a person, book leave, expenses, pay information, IT help, a policy) are reachable from the home page in a step or two | M |
| INTR-02 | The structure follows tasks and topics, not the organisation chart | M |
| INTR-03 | People search works by name, role, team and skill, and profiles show how to contact and where the person sits in the organisation | M |
| INTR-04 | Search covers the systems employees think of as the intranet, shows the source of each result, and ranks current policies above old ones | M |
| INTR-05 | Each policy and form has one current version, with owner and date, and old versions are removed or marked | M |
| INTR-06 | Every page has an owner and a review date; orphaned content is flagged | M |
| INTR-07 | News is separated from task content; required reading is distinguished from optional; it does not push tools off the home page | m |
| INTR-08 | Content is targeted by role, location and language where it differs, and the person can see beyond their own targeting | m |
| INTR-09 | Links to tools and applications are complete, named as employees call them, and sign-in is single | M |
| INTR-10 | Frontline and mobile employees can reach what they need on a phone, without a company laptop | M |
| INTR-11 | New joiners have a clear starting point | m |
| INTR-12 | Labels avoid internal project names and abbreviations a new employee would not know | m |
| INTR-13 | Accessible to employees with disabilities to the same standard as a public site | M |
| INTR-14 | Feedback and help routes exist on every page and someone answers | m |
| INTR-15 | Measures are defined by task (time to find, help-desk contacts avoided), not by page views | m |

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- Employee data in logs and profiles is personal data: report in aggregate.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Structure | "Navigation is confusing." | "The top level is the four departments; an employee looking for the leave policy must know which department owns it (INTR-02)." |
| Content | "Content is outdated." | "Three versions of the leave policy are live, none dated, none with an owner (INTR-05, INTR-06)." |
| People search | "Search doesn't work." | "A person is found only by exact full name; not by team, role or first name (INTR-03)." |
| Measure | "Increase page views." | "Time to find the expenses form; help-desk requests about where things are." |
| Audience | Office staff only | Walked for a frontline employee on a phone, with no company laptop |

## Output
```
# Intranet review – <scope> – <date>
Source · What was checked · What could not be judged
Summary: C · M · m
## Top issues
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works (keep)
## To verify
```
Add: task walks per employee group, and a governance table (content area, owner, review date, state).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
