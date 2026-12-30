# xnm-navigation-review

> Review the navigation of an app or site. Use when people get lost, when menus have grown without a plan, or before a navigation redesign. Not for the underlying category structure (use xnm-information-architecture and xnm-tree-testing) or for search (use xnm-search-ux-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Navigation Review

Use when the structure may be sound but the way it is exposed fails. Navigation is the visible part of the information architecture: it must show what the product contains, where the person is, and how to move.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-navigation-review.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- Designs or the live product on each device type; the sitemap if one exists.
- Top tasks; analytics on menu use and exits if available.

## Process
1. Inventory every navigation element per template: global, local, contextual, utility, breadcrumbs, footer, tab bar, in-page links.
2. Walk the top tasks from the home screen and from a deep entry page (arriving from a search engine or a link).
3. Apply the checks on each device type.

## Checks
| Code | Check | Level |
|---|---|---|
| NAVG-01 | The main navigation is visible on large screens; hiding it behind a single icon is justified only by space | M |
| NAVG-02 | Menu labels are in users' words, distinct from each other, and say what is behind them | M |
| NAVG-03 | The number of top-level items can be scanned; items are ordered by importance or a rule users can see | m |
| NAVG-04 | The current location is marked in the navigation and in a page title that matches the link clicked | M |
| NAVG-05 | A person arriving deep in the product can tell where they are and move up or across (breadcrumbs or a visible parent) | M |
| NAVG-06 | Navigation is in the same place and behaves the same way across the product | M |
| NAVG-07 | Links look like links and controls look clickable; nothing that is not interactive looks as if it were | M |
| NAVG-08 | Large menus: opened on click or tap or with a tolerant hover, grouped with headings, no diagonal traps, closable | m |
| NAVG-09 | Mobile: the main destinations are reachable in one or two taps; a tab bar or visible menu for the few main sections; touch targets meet the platform minimum | M |
| NAVG-10 | Back works as expected everywhere, including after overlays, filters and steps of a flow | M |
| NAVG-11 | Local navigation shows siblings and children of the current section | m |
| NAVG-12 | Contextual links lead to related content and are named for their destination, not "click here" | m |
| NAVG-13 | The footer carries the expected utility links and is not the only route to something important | m |
| NAVG-14 | Navigation is operable by keyboard and screen reader: landmarks, a skip link, expanded and collapsed states announced, focus visible | M |
| NAVG-15 | Sticky headers and bars do not cover content or focus, and leave enough room on small screens | m |
| NAVG-16 | No link leads to a dead end, an error page, or a different site without warning | M |

Popup, side part, page or new tab, entries without a right, bars that stay: `where-it-opens.md` in the references of `xnm-interaction-flow-design`. A bar that stays has to earn its height.

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- A labelling or grouping problem that comes from the structure is passed to `xnm-information-architecture`; findability claims need `xnm-tree-testing` or a usability test.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Label | "The menu is unclear." | "'Solutions', 'Products' and 'Offerings' overlap; a visitor looking for prices has three plausible places (NAVG-02)." |
| Location | "Users get lost." | "No item is marked as current, and the page title differs from the link that led here (NAVG-04)." |
| Hidden menu | "Use a mega menu." | "On a 1440 px screen all navigation sits behind one icon, though seven items would fit (NAVG-01)." |
| Back | "Back is broken." | "Back from the filter overlay leaves the site instead of closing the overlay (NAVG-10)." |
| Structure problem | Reported as a navigation finding | Passed to `xnm-information-architecture`: the grouping itself is the cause |

## Output
```
# Navigation review – <scope> – <date>
Source · What was checked · What could not be judged
Summary: C · M · m
## Top issues
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works (keep)
## To verify
```
Add: the navigation inventory per template and the task walks (path taken, where it broke).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
