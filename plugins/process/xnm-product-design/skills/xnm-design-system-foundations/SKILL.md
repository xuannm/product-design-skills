---
name: xnm-design-system-foundations
description: "Start, reset or cut a design system for a team: inventory of the interface, scope, architecture (one library or several, layers, dependencies, owners), foundations that fit each other, principles, first release, the case for it, and a configuration file with its facts. Use before building tokens and components, or when a system has stalled. Not for a first system from one look or a few screens (xnm-concept-to-system), running an established system, its audit or health (xnm-design-system-governance) or checking a file against one (xnm-design-system-lint)."
user-invocable: false
---

# Design System Foundations

Use when a team decides to build a design system, or when one exists and is not used. A design system is a product with users (designers and developers) and a cost; it starts from what the products already contain and from the problems that repetition causes.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-system-foundations.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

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
   **Let the foundations fit each other:** order in which they are decided, equal in number or equal to the eye, where an optical correction lives: `references/foundations-together.md`.
5. **Choose what to build first** from the inventory: the elements used most, that vary most, and that carry the most risk (forms, buttons, colour and type). Plan a first release small enough to ship in weeks and to be adopted by one real product team.
6. **Choose the operating model:** a central team, contributors from product teams, or a mix; who decides; who maintains code and design libraries. See `xnm-design-system-governance`.
7. **Decide what is shared and what is not.** One source of truth for tokens; components in design and in code named and structured alike; products may extend but not fork silently. One library or several, how many layers, who owns what, building on somebody else's library: read `references/architecture.md`. What each layer answers for, what may depend on what, too much or too little abstraction, where others may extend: `references/layers.md`. Facts that stand nowhere (which side leads, who decides, agreed exceptions), or a configuration file of the project: read `references/design-config.md`.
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
| DSF-08 | Dependencies run one way, from what changes often to what changes seldom; no shared part knows a product |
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
