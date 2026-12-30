# xnm-intranet-review

> Review an intranet or employee portal. Use when employees cannot find things, before an intranet redesign or migration, or to set priorities. Not for a customer-facing site (use xnm-web-audit); for business software in general add the SaaS pack.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Intranet Review

Use when the product is the organisation's internal home. People use an intranet because they must, in short visits, to get something done: find a person, a policy, a form, a tool. Success is time saved, not visits.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-intranet-review.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
