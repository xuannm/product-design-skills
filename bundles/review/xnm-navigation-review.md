# xnm-navigation-review

> Review the navigation of an app or site. Use when people get lost, when menus have grown without a plan, or before a navigation redesign. Not for the underlying category structure (xnm-information-architecture and xnm-tree-testing) or for search (xnm-search-ux-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Navigation Review

Use when the structure may be sound but the way it is exposed fails. Navigation is the visible part of the information architecture: it must show what the product contains, where the person is, and how to move.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-navigation-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
