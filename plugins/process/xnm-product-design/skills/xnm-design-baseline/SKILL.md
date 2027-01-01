---
name: xnm-design-baseline
description: "Freeze a design in Figma as a named baseline: version name, a saved Figma version, an inventory of every frame, and a baseline record. Use each time a design is released for review, development or sign-off. Not for listing what changed since the last one (xnm-design-change-log) or the document that announces it (xnm-design-release-notes)."
user-invocable: false
---

# Design Baseline

Use when a design reaches a point that others will rely on: a review, a handover to development, a sign-off. A baseline is a design that has a name, a date, a content that can no longer shift silently, and a record of what it contains. Everything said later about "what changed" is measured against it.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-baseline.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The Figma file and the pages or sections that are in scope of the baseline.
- The reason for the baseline (review, handover, sign-off) and who it is for.
- The previous baseline record, if there is one.
- The team's rules for versions and approvals, if they exist.

## Process
1. **Fix the scope.** List the pages and sections that belong to the baseline and those that do not (explorations, archive, component playground). Only frames marked ready are included; say how readiness is marked in this file (a section, a status, a naming prefix).
2. **Name the baseline** by one scheme and keep it for the life of the project:
   | Part | Rule | Example |
   |---|---|---|
   | Product or feature | Short, stable | `Checkout` |
   | Version | `major.minor`: major when flows or scope change, minor for changes inside existing screens | `2.1` |
   | Purpose | `review`, `dev`, `signoff` | `dev` |
   | Date | ISO date | `2026-03-14` |
   Full name: `Checkout 2.1 dev 2026-03-14`. A baseline name is never reused.
3. **Check that the file is fit to freeze:** frames named, no unnamed "Frame 123" in scope, no hidden leftovers inside frames, every in-scope frame reachable from the flow or listed as a state, texts final or marked as placeholder, open comments either resolved or listed as open items.
4. **Take the inventory.** For every in-scope frame record what `references/inventory-format.md` defines: node ID, page, name, size, every text with its node ID, the components used, the frames it links to, and an image of the frame. The inventory is what the next baseline is compared with, so it must be complete and taken by reading the file, never from memory. Where a tool runs code in the file: `scripts/figma_inventory.js`, once for each page and again while `next` is not empty, then `python scripts/inventory_join.py inventory.json --baseline "<name>" part-1.json part-2.json`, which stops when a frame is missing.
   Then check the flow of what was just recorded, where code can run: `python scripts/screen_flow_check.py inventory.json`. From the frames and their links alone it lists screens that no path of links reaches, screens with no way out that are not ends, groups of screens that a path enters and that lead only to each other with no end among them, and links that point outside the baseline. Mark the entry frames with `"start": true` and the intended last frames with `"end": true` in the inventory to make the result exact (a frame marked as an end stays an end when it has links out, such as "Back to home"; an app whose screens all link to each other is not reported as a loop; with no end marked at all, loops are listed as not checked and are not problems); with no start marked the first frame is taken and the report says so. The script sees prototype links only: a screen reached by a system event or a deep link that nobody drew as a link is listed as not reachable, so read each line with the designer before treating it as a defect. A check that could not run is printed under "Not checked" with the reason: copy those lines into the report, never count them as passed. List what remains as open items of the baseline.
5. **Save the version in Figma,** after the user approves: a named version in the file's version history with the baseline name as title and the scope and reason in the description. Where the plan offers branches, a baseline is taken on the main file after merging.
6. **Write the baseline record:** name, date, author, Figma file and version link, scope, frame count, what it supersedes, open items, who must approve. Store the record and the inventory outside the design tool as well (a document store or a repository), so that they survive file reorganisation.
7. **State what is frozen and what is not.** After the baseline, in-scope frames change only through a recorded change; see `xnm-design-change-log`. Work in progress continues elsewhere in the file or on a branch.
8. **Announce it** to the people who rely on it, with the link to the version, not to the live file.

## Rules
| Code | Rule |
|---|---|
| DBL-01 | Every baseline has a unique name built by the project's one scheme |
| DBL-02 | The scope lists what is in and what is out; only frames marked ready are in |
| DBL-03 | The inventory covers every in-scope frame and is read from the file at the moment of the baseline |
| DBL-04 | Frames are identified by node ID, never by name alone |
| DBL-05 | A named version is saved in the design tool, and the record links to that version |
| DBL-06 | Nothing is written to the Figma file without the user's approval |
| DBL-07 | The record and inventory are also stored outside the design tool |
| DBL-08 | Open comments and placeholder content are listed as open items, not hidden |
| DBL-09 | People are pointed to the saved version, not to the live file |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Name | "final", "final v2", "final FINAL" | `Checkout 2.1 dev 2026-03-14` |
| Scope | "The whole file" | "Pages Checkout and Errors; sections marked Ready. Out: Explorations, Archive" |
| Identity | Frames tracked by name; a rename looks like delete plus add | Frames tracked by node ID; a rename is recorded as a rename |
| Record | A chat message "design is ready" | A record with version link, 42 frames, 3 open items, approvers |
| Link | The live file, which changes the next day | The saved version |
| Loose ends | 14 open comments nobody mentions | "Open items: delivery-slot wording (comment by PM), empty basket illustration is a placeholder" |

## Output
```
# Baseline record – <baseline name>
## Purpose and audience
## File, version link, author, date
## Scope: included pages and sections · excluded
## Inventory summary: pages · frames · states · components used (the full inventory is the attached JSON)
## Supersedes: <previous baseline>
## Readiness check: result per item
## Open items
## Approvals needed and given
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
