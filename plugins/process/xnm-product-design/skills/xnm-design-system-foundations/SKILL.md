---
name: xnm-design-system-foundations
description: "Start, reset or cut a design system for a team: inventory what exists in the interface, decide scope, architecture (one library or several, layers, owners), principles and the first release, make the case for it, and keep its facts in a configuration file. Use before building tokens and components, when a system has stalled, or for questions such as one library or several. Not for a first system from one look or a few screens (use xnm-concept-to-system), running an established system, its audit or health (use xnm-design-system-governance) or checking a file against one (use xnm-design-system-lint)."
user-invocable: false
---

# Design System Foundations

Use when a team decides to build a design system, or when one exists and is not used. A design system is a product with users (designers and developers) and a cost; it starts from what the products already contain and from the problems that repetition causes.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-design-system-foundations.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- The products and platforms the system should serve, and the teams that build them.
- Access to the screens (design files, live product, screenshots) and, where possible, the component code.
- The problems that prompt the work: inconsistency, slow delivery, accessibility defects, a rebrand, several brands.
- People and time available, and who sponsors the work.

## Process
1. **Take an interface inventory.** Collect every instance of each kind of element from the real products and group them:
   | Category | Collect |
   |---|---|
   | Colour | Every value in use, by role |
   | Type | Every size, weight and line height |
   | Spacing and layout | Spacing values, grids, breakpoints |
   | Buttons, links | Every visual variant |
   | Form controls | Inputs, selects, checkboxes, switches, validation styles |
   | Navigation | Bars, tabs, menus, breadcrumbs |
   | Feedback | Alerts, toasts, dialogs, loaders, empty states |
   | Data display | Tables, lists, cards, tags |
   | Icons, imagery, motion | Sets and styles in use |
   Count the variants. The count is the evidence: "37 button styles, 11 greys".
2. **State the problems and the goals** in terms a sponsor recognises: time to build a screen, defects of consistency and accessibility, cost of a rebrand; and how each will be measured.
3. **Decide the scope.** Which products and platforms first; which layers:
   | Layer | Holds |
   |---|---|
   | Foundations | Tokens: colour, type, space, size, radius, elevation, motion |
   | Components | Reusable parts with their specifications and code |
   | Patterns | Solutions that combine components for a recurring task |
   | Guidance | Principles, content and accessibility rules, how to contribute |
4. **Settle the character.** A system that starts new needs an agreed direction (`xnm-art-direction`); an existing one has a character that is found and named, not replaced.
   **Write three to five design principles** that settle real disagreements. A principle is useful when its opposite is also reasonable and when it tells two designers which of two options to choose.
5. **Choose what to build first** from the inventory: the elements used most, that vary most, and that carry the most risk (forms, buttons, colour and type). Plan a first release small enough to ship in weeks and to be adopted by one real product team.
6. **Choose the operating model:** a central team, contributors from product teams, or a mix; who decides; who maintains code and design libraries. See `xnm-design-system-governance`.
7. **Decide what is shared and what is not.** One source of truth for tokens; components in design and in code named and structured alike; products may extend but not fork silently.
8. **Plan adoption** with the first team: migration path, support, and how feedback returns.
9. **Write the roadmap** in releases, each with what ships, who adopts it and what is measured.

For a first system made from one agreed look or a few screens, use `xnm-concept-to-system`; this skill is for the programme around it.

## Rules
| Code | Rule |
|---|---|
| DSF-01 | The system starts from an inventory of the real products, with counts |
| DSF-02 | Goals are stated as measurable changes and have a baseline |
| DSF-03 | Scope names the products, platforms and layers included, and what is excluded |
| DSF-04 | Each principle settles a choice; platitudes are removed |
| DSF-05 | The first release is adopted by a real product team before the second is planned in detail |
| DSF-06 | Design and code use the same names and structure for the same thing |
| DSF-07 | Ownership, decision rights and maintenance are assigned to named roles |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Start | A new component library drawn from scratch | An inventory showing 37 button styles reduced to 4 |
| Goal | "Consistency" | "A standard form screen built in 1 day, down from 4; zero contrast defects in new screens" |
| Principle | "Simple, clear, delightful" | "Clarity over density: when in doubt, show less per screen" |
| Scope | "Everything, all platforms" | "Web app first: tokens and 12 components; mobile in release 3" |
| First release | 80 components after a year, unused | 12 components in 8 weeks, live in the billing team's screens |
| Sources | Design names `Button/Primary`, code names `CtaMain` | `Button`, variant `primary`, in both |

## Output
```
# Design system foundations – <organisation or product> – <date>
## Inventory summary: category · variants found · proposed number
## Problems, goals, baselines and measures
## Scope: products, platforms, layers; exclusions
## Principles, each with the choice it settles
## First release: contents, adopting team, date
## Operating model and ownership
## Shared sources and naming
## Adoption plan
## Roadmap by release
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
