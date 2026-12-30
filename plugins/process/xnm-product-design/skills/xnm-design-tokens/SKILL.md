---
name: xnm-design-tokens
description: "Design a token architecture: tiers (reference, semantic, component), naming, types, values, themes and modes, and how tokens flow from design to code. Use when setting up, checking, comparing or restructuring tokens, or writing CSS or a Figma variable plan from them. Not for the whole system from a look (use xnm-concept-to-system), checking a file for detached styles (use xnm-design-system-lint) or for choosing the colours themselves (use xnm-color-system)."
user-invocable: false
---

# Design Tokens

Use when design decisions must be stored once and used everywhere. A token is a named decision; the architecture decides how a change in one place reaches every product, platform and theme.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-tokens.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Inputs
- The foundations decided so far: colour, type, spacing, radius, elevation, motion values.
- Themes and modes needed: light and dark, density, brands, high contrast.
- Platforms that consume tokens, and the tools between design and code.
- Existing variables, styles and code constants.

## Process
1. **Define the tiers.**
   | Tier | Holds | Example | Used by |
   |---|---|---|---|
   | Reference (primitive) | Raw values with neutral names | `color.blue.600 = #2563EB` | Semantic tokens only |
   | Semantic (alias) | A role, pointing to a reference token | `color.action.primary = {color.blue.600}` | Components and screens |
   | Component | A decision for one component, pointing to a semantic token | `button.primary.background = {color.action.primary}` | That component only |
   Take only the tiers the project needs: raw values and roles are enough for one product. A sound set is called sound; a missing component tier is no fault.
   Components and screens never use reference tokens directly. Add component tokens only where a component must differ from the semantic default or be themed on its own.
2. **Set the naming pattern** and keep it in one order, for example `category.role.variant.state`:
   | Part | Values |
   |---|---|
   | Category | color, space, size, radius, border, shadow, font, motion, z |
   | Role | surface, text, border, action, status |
   | Variant | primary, secondary, danger, subtle, inverse |
   | State | default, hover, pressed, focus, disabled, selected |
   Names say what a token is for, never what it looks like (`color.text.danger`, not `color.red`). Scales use numbers (`space.4`) or sizes (`radius.md`), one choice per category.
3. **List the token types** and their units: colour, dimension, font family, font weight, line height, letter spacing, duration, easing, shadow, border, plus composite types for typography and shadow.
4. **Model themes and modes** as different values for the same semantic names. Reference tokens are shared; a theme is a mapping. Keep the dimensions separate (colour mode, density, brand) so that they combine without a token per combination.
5. **Write the values** with a description for each semantic token: what it is for and what it must not be used for.
6. **Define the pipeline.** One source of truth in a platform-neutral format (JSON in the Design Tokens Community Group format or similar); design-tool variables and code outputs (CSS custom properties, platform resources) are generated from it or synchronised with it, with a stated direction. Units are converted per platform (px to rem, dp, pt).
7. **Plan change.** Tokens are an interface: adding is safe; renaming and removing are breaking changes and follow the deprecation steps in `xnm-design-system-governance`.
8. **Check the set.** With files: `python scripts/token_tool.py check tokens.json --pages <css and html>` finds broken and circular references, tiers that are skipped, names, missing modes, contrast of the named pairs, values written into pages; `diff` shows what a change reaches; `export` writes CSS, JavaScript, plain values and a plan for Figma variables. Exit codes and form of the file stand at its top. What it calls not checked was not checked. Without it, by hand: every semantic token resolves in every theme; no component references a primitive; no two semantic tokens have the same purpose; contrast pairs hold in every theme.

9. **Other forms, Figma, code.** Token files of 2025.10, variables exported from Figma, custom properties of CSS, design beside code, modes and plans: `references/formats-and-figma.md`, with `scripts/token_bridge.py`. What could not be carried over is told.
10. **"What does this change touch?"** Ask or tell apart: the raw value, or the role. Follow the references up to the screens you were given, and name the products you cannot see.

## Rules
| Code | Rule |
|---|---|
| TOK-01 | Components and screens reference semantic or component tokens, never reference tokens or raw values |
| TOK-02 | Every token name follows the one naming pattern, in the same order |
| TOK-03 | Semantic names describe purpose, not appearance |
| TOK-04 | Every semantic token has a value in every theme and mode |
| TOK-05 | Theme dimensions (colour mode, density, brand) combine without duplicating tokens per combination |
| TOK-06 | Each semantic token has a description of intended use |
| TOK-07 | There is one source of truth and a stated direction of synchronisation between design and code |
| TOK-08 | Renaming or removing a token follows a deprecation period with an alias |
| TOK-10 | No token is called unused, safe to delete or safe to rename while a place that may use it was not searched |
| TOK-09 | Component tokens exist only where the component needs its own decision |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Use | `background: #2563EB` in a component | `background: var(--color-action-primary)` |
| Tiers | Components point at `blue.600`; dark mode needs every component edited | Components point at `color.action.primary`; dark mode remaps it once |
| Name | `color.red`, `blueLight2`, `spacing-big` | `color.text.danger`, `color.surface.raised`, `space.6` |
| Themes | `button-bg-dark-compact-brandB` | `button.primary.background`, resolved by mode, density and brand |
| Description | None | "Text on the primary action background. Not for body text on surfaces." |
| Source | Values edited by hand in the design tool and in CSS | One token file; both sides generated from it |
| Change | Token renamed overnight, builds break | Old name kept as an alias for two releases, marked deprecated |

## Output
```
# Token architecture – <system> – <date>
## Tiers and what may reference what
## Naming pattern, with allowed values per part
## Token types and units
## Reference tokens (scales)
## Semantic tokens: name · purpose · value per theme and mode
## Component tokens, with the reason each exists
## Themes and modes: dimensions and how they combine
## Pipeline: source of truth, formats, direction, platform conversions
## Change rules
## Migration: old variable or constant → token
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
