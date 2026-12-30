# xnm-intranet-review

> Review an intranet or employee portal. Use when employees cannot find things, before an intranet redesign or migration, or to set priorities. Not for a customer-facing site (use xnm-web-audit); for business software in general add the SaaS pack.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Intranet Review

Use when the product is the organisation's internal home. People use an intranet because they must, in short visits, to get something done: find a person, a policy, a form, a tool. Success is time saved, not visits.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-intranet-review.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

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
