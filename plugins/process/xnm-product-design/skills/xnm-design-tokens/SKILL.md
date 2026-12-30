---
name: xnm-design-tokens
description: "Design a token architecture: tiers (reference, semantic, component), naming, types, values, themes and modes, and how tokens flow from design to code. Use when setting up, checking, comparing or restructuring tokens, or writing CSS or a Figma variable plan from them. Not for the whole system from a look (use xnm-concept-to-system), checking a file for detached styles (use xnm-design-system-lint) or for choosing the colours themselves (use xnm-color-system)."
user-invocable: false
---

# Design Tokens

Use when design decisions must be stored once and used everywhere. A token is a named decision; the architecture decides how a change in one place reaches every product, platform and theme.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-design-tokens.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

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
