# xnm-design-tokens

> Design a token architecture: tiers (reference, semantic, component), naming, types, values, themes and modes, and how tokens flow from design to code. Use when setting up, checking, comparing or restructuring tokens, or writing CSS or a Figma variable plan from them. Not for the whole system from a look (xnm-concept-to-system), checking a file for detached styles (xnm-design-system-lint) or for choosing the colours themselves (xnm-color-system).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Tokens

Use when design decisions must be stored once and used everywhere. A token is a named decision; the architecture decides how a change in one place reaches every product, platform and theme.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-tokens.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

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

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/formats-and-figma.md`

# Forms of token files, variables in Figma, design beside code

## The format of the Design Tokens Community Group
Stable since 2025.10 (28 October 2025; https://www.designtokens.org/TR/2025.10/). A report of a community group, no W3C standard. Look whether a newer one exists before you claim a match.

| Point | In 2025.10 | Older files often have |
|---|---|---|
| colour | object: `colorSpace`, `components`, optional `alpha`, `hex` | `"#0066ff"` |
| dimension | object: `value` and `unit`, **px or rem only**, also for 0 | `"16px"` |
| duration | object, ms or s | `"200ms"` |
| curve | four numbers, first and third from 0 to 1 | a word |
| names | no `{ } .` inside, not beginning with `$`; small and large letters differ | `text.small` as one name |
| value of a group itself | `$root` | |
| put out of use | `$deprecated`: true or a text | a word in the description |
| reference | `{group.token}`; also `$ref`, and `$extends` for groups | |
| modes | in a resolver file of its own | own extensions, one file for each theme |
| own data | `$extensions`: whoever changes the file keeps what they do not know | |

`token_tool.py` reads the new and the short forms, `$root` and `$deprecated`. `$ref`, `$extends` and resolver files it does not follow, and says so (TKN-13). "Fits the format" is said only for what was checked, with the version.

## Bringing in and laying side by side
| Call | Does |
|---|---|
| `token_bridge.py read variables.json --out t.json` | variables as the REST interface of Figma gives them (`variables/local`), or a plugin in the same shape: names, aliases, modes, scopes, names for code. `scripts/figma_variables.js` reads them in the file, where a tool runs code there; several answers: name all files |
| `token_bridge.py read theme.css --out t.json` | custom properties; `:root`, `[data-theme=…]`, `.dark` |
| `token_bridge.py compare design.json code.css --map names.json` | same · other value · same value but other reference · mode on one side only · only here, only there |

Read the lines NOT CARRIED OVER to the user: aliases into another file, texts and switches without a type, figures that may be lengths. **Nothing lost** is said only when there are none. Then the round: read, export, compare with where it came from.

The same value under two names is offered as "perhaps", never joined by itself. Same value without the reference is a difference: the next change will part them. A table of names (design, code, who leads) is kept once, not twice.

## Variables in Figma
| Take | For |
|---|---|
| a collection of raw values | one mode; not published for use |
| a collection of roles | modes for what changes **together**, such as light and dark |
| another collection | what changes for another reason: density, brand, platform |
| scopes | a colour for text is offered for text only |
| name for code | the name the code really has |
| styles | type and shadows: what variables do not hold as one |

**Do not multiply.** Brand, light and dark, density, platform in one collection need a mode for each combination. Cut by the reason for the change: 3 brands, 2 themes and 2 densities are 7 modes in three collections, not 12 in one. Where two reasons meet in one value (brand and dark both change the ground), chain them: role → colour of the brand → raw value; or take modes for the pairs of these two only.

**Limits of the plan** decide with. In December 2026 the page of Figma that compares plans names up to 10 modes for each collection in Professional, 20 in Organization, no limit with extended collections in Enterprise (https://help.figma.com/hc/en-us/articles/360040328273); such numbers change, look before planning. The REST interface for variables is tied to plan and rights as well. What cannot be read is "not checked".

**Contrast comes with the pairs.** Figma does not say which colour of text stands on which ground. After reading, write the pairs into the token file (`xnm.pairs`) and run the check for every mode: a pair that holds in light can fail in dark. Without pairs contrast is "not checked".

**From styles by look to roles:** list the styles with their uses; for each use ask what it is for; style → role; what has no role is a mistake or a missing role; bind by area, compare pictures; then put the old styles out of use.

---

## File: `scripts/figma_variables.js`

// Reads the variables that belong to a Figma file, with all modes, and changes nothing. Run it with the tool that runs plugin code in a file
// (such as use_figma). Save what comes back as JSON for: python token_bridge.py read variables.json --out tokens.json
// One answer of such a tool holds about 64 000 bytes. If `next` is not null, run it again with START = next, save that answer in a second file
// and give all files to token_bridge.py together. Variables of a library that this file only uses are not in it: read the library file itself.
const START = 0;
const BYTES = 45000;
const list = await figma.variables.getLocalVariablesAsync(), sets = await figma.variables.getLocalVariableCollectionsAsync();
const variableCollections = {}, variables = {};
for (const c of sets) variableCollections[c.id] = { name: c.name, modes: c.modes.map(m => ({ modeId: m.modeId, name: m.name })), defaultModeId: c.defaultModeId };
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
let used = size(variableCollections), next = null;
for (let i = START; i < list.length; i++) {
  const v = list[i];
  // Name each field: a variable copied as a whole comes out empty.
  const r = { name: v.name, resolvedType: v.resolvedType, variableCollectionId: v.variableCollectionId, valuesByMode: v.valuesByMode, scopes: v.scopes, codeSyntax: v.codeSyntax, description: v.description, hiddenFromPublishing: v.hiddenFromPublishing, remote: v.remote };
  if (!Object.keys(r.codeSyntax || {}).length) delete r.codeSyntax;
  for (const k of ["description", "hiddenFromPublishing", "remote"]) if (!r[k]) delete r[k];
  used += size(r) + v.id.length + 4;
  if (i > START && used > BYTES) { next = i; break; }
  variables[v.id] = r;
}
return { meta: { variables, variableCollections }, total: list.length, next };

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
