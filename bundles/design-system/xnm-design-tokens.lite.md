# xnm-design-tokens

> Design a token architecture: tiers (reference, semantic, component), naming, types, values, themes and modes, and how tokens flow from design to code. Use when setting up, checking, comparing or restructuring tokens, or writing CSS or a Figma variable plan from them. Not for the whole system from a look (xnm-concept-to-system), checking a file for detached styles (xnm-design-system-lint) or for choosing the colours themselves (xnm-color-system).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Tokens

Use when design decisions must be stored once and used everywhere. A token is a named decision; the architecture decides how a change in one place reaches every product, platform and theme.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-tokens.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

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
   | Component | A decision for one component, pointing to a semantic token; named `component.variant.property.state` | `button.primary.background = {color.action.primary}` | That component only |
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
6. **Define the pipeline.** One source of truth in a platform-neutral format (JSON in the Design Tokens Community Group format or similar); design-tool variables and code outputs (CSS custom properties, platform resources) are generated from it or synchronised with it, with a stated direction. Units are converted per platform (sizes: px to dp or pt; text to the unit that follows the person's setting: rem on the web, sp on Android, text styles that scale on iOS).
7. **Plan change.** Tokens are an interface: adding is safe; renaming and removing are breaking changes and follow the deprecation steps in `xnm-design-system-governance`.
8. **Check the set.** With files: `python scripts/token_tool.py check tokens.json --pages <css and html>` finds broken and circular references, tiers that are skipped, names, missing modes, contrast of the named pairs, values written into pages; `diff` shows what a change reaches; `export` writes CSS, JavaScript, plain values and a plan for Figma variables. Exit codes and form of the file stand at its top. What it calls not checked was not checked. Without it, by hand: every semantic token resolves in every theme; no component references a raw value (reference token); no two semantic tokens have the same purpose; contrast pairs hold in every theme.

9. **Other forms, Figma, code.** Token files of 2025.10, variables exported from Figma, custom properties of CSS, design beside code, modes and plans: `references/formats-and-figma.md`, with `scripts/token_bridge.py`. What could not be carried over is told.
10. **Hard questions between tokens:** one role or two, no token fits, a component token or not, what may point to what, a nested theme with wrong colours, brand and mode on the same token, right value with the wrong meaning: `references/roles-and-dependencies.md`.
11. **"What does this change touch?"** Ask or tell apart: the raw value, or the role. Follow the references up to the screens you were given, and name the products you cannot see.

## Rules
| Code | Rule |
|---|---|
| TOK-01 | Components and screens use semantic or component tokens, never reference tokens or raw values, save for listed exceptions with an end (a colour that is content, a logo, a data scale) |
| TOK-02 | Every token name follows the pattern of its tier, in the same order |
| TOK-03 | Semantic names describe purpose, not appearance |
| TOK-04 | Every semantic token has a value in every theme and mode |
| TOK-05 | Theme dimensions (colour mode, density, brand) combine without a token per combination; where two set the same token, the order is written and people's own settings come last and win |
| TOK-06 | Each semantic token has a description of intended use |
| TOK-07 | There is one source of truth and a stated direction of synchronisation between design and code |
| TOK-08 | Renaming or removing a token follows a deprecation period with an alias |
| TOK-10 | No token is called unused, safe to delete or safe to rename while a place that may use it was not searched |
| TOK-11 | A changed purpose is a new token; an old name never gets a new meaning |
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
| Change | Token renamed overnight, builds break | Old name kept as an alias, marked deprecated, until the stated major and day |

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

## File: `references/roles-and-dependencies.md`

# Roles, references and conflicts between tokens

Read when the tiers stand and the hard questions begin: one role or two, no token fits, a nested theme shows wrong colours, brand and dark mode want the same token. Forms of files and Figma: `formats-and-figma.md`.

**Contents:** 1 a new role or not · 2 a component token · 3 what may point to what · 4 nested themes on the web · 5 two dimensions want the same token · 6 a token's life · misuse · good when

## 1. A new role, or one that exists?
Equal values prove nothing. Ask in this order:

1. **Would one ever change without the other?** In another theme, brand, density, or because the job changes. Yes: two roles, also when both are the same grey today.
2. **Can someone who did not write it choose rightly from name and description alone?** No: the two are too close. Join them, or say the difference in the name.
3. **Is it a purpose, or a place?** "Background of a selected row" is a purpose. "Background of the left column in billing" is a place: use a role that exists.

| Too few roles | Too many roles |
|---|---|
| people use a role against its meaning because it has the right colour | people guess, and each team guesses differently |
| a theme cannot change one thing without another | a theme has to fill in values nobody can tell apart |
| split along the place where it hurts | join the pair nobody could explain; the old name becomes an alias |

**Roles come in sets.** A background brings the text, icon and line that may stand on it, and the states of what can be pressed. A new background without its partners will be filled with guesses: accept the set or not at all.

**No role fits:** first look whether the need is new (a purpose nobody had), the design departs (use what is there), or the name hides the token (repair the description). Until it is decided: build with the nearest **right meaning**, not the nearest colour, and register the need. A raw value is allowed only in a place listed as an exception, with an end: content that is itself a colour, a logo, a drawing, a data scale with its own rule.

## 2. A component token, when
| Yes | No |
|---|---|
| the part must be themed alone (a brand has square buttons and round fields) | "every property should have a token" |
| the value is a decision of this part and used by several of its pieces (height of a row, gap to its icon) | it passes on a role and never differs |
| teams outside need a supported place to change it | one state on one screen |

Each component token is a promise to keep. Turning an inside value into a token later is easy; taking one back breaks others.

## 3. What may point to what
- Role → raw value. Component → role. Never upwards; never from a role to a component.
- **Role → role** only when the second *is by definition* the first ("background of a menu is the raised background"), so that a change must follow. For "happens to be equal" point both to the raw value.
- **Two steps of reference are easy to follow, more need a reason:** each hides one more place where a theme can step in. A chain between brand and mode (part 5) is such a reason.
- **Never through a component of another kind:** a field that takes `button.radius` changes when buttons do. Take out the role both mean.
- **Computed values** (a mix for hover, transparency) count as references: name base, rule and result; measure the contrast of the *result* on every background it may lie on. Pressed and hover by one rule save tokens until a very light or very dark brand comes: give the rule limits and allow a set value.
- Before a value is moved, count what hangs on it (`token_tool.py diff --pages`), in every mode.

## 4. Inherited too early: nested themes on the web
A custom property that contains `var()` is worked out **on the element that declares it**; children inherit the result, not the reference.

```css
:root { --blue: #1d4ed8; --action: var(--blue); }
.brand-b { --blue: #047857; }      /* --action inside .brand-b is still #1d4ed8 */
```
So a part of the page with another theme (dark band, preview of a brand, embedded part) has to declare **all roles that depend on what it changes**, on its own element:

```css
:root, .brand-b { --action: var(--blue); }
```
**Redeclaring sets the area to the mapping you wrote.** If a mode is set higher up (`[data-theme=dark]` on the page), the brand area falls back to light unless that mode's mapping is repeated for it:

```css
:root, .brand-b { --action: var(--brand-action-light); }
[data-theme="dark"], [data-theme="dark"] .brand-b { --action: var(--brand-action-dark); }
```
A light area inside a dark page needs a mark of its own for light. And such selectors only know *some* dark ancestor, not the **nearest** mark: in dark > light > brand the last rule still says dark.

**`token_tool.py export --to css` does all this**, in any order and depth, with marks on one element or on several: `<section data-theme="light" data-brand="b">`. Every mode has its mark, the first too. A token that changes in one dimension stands in a block for each mode; one that only follows others is declared again at every mark that reaches it; one that changes itself *and* follows another dimension gets a switch for each mode, which hands the nearest theme down:

```css
:root, [data-theme="light"] { --_theme-light: initial; --_theme-dark: ; }
[data-theme="dark"]         { --_theme-light: ; --_theme-dark: initial; }
:root, [data-theme], [data-brand] {
  --action: var(--_theme-light, var(--brand-action-light)) var(--_theme-dark, var(--brand-action-dark));
}
```
`initial` lets the second part of `var()` through, empty gives nothing. So the empty properties are no leftovers: look whether they are still there after the project's build has made the file smaller. Not covered: roles that a product adds in its own CSS (declare them at the same marks), a theme set by `prefers-color-scheme` alone (set the mark from it), and marks inside a shadow root, which a style sheet of the page does not reach (the theme around it is inherited).

Sign of this fault: raw values change in the area, buttons do not. Other platforms and design tools resolve by their own rules: try one nested area on each before the architecture is called done. What leaves the area in the document (menus, dialogs, tooltips drawn at the end of the page) loses its theme unless it is handed on.

## 5. Two dimensions want the same token
Brand and dark mode both change the background of a button. "Later one wins" is a rule for files, not a decision.

1. **Say who owns the token.** Exactly one dimension sets it directly.
2. **The other comes in through a layer between:** mode sets `action → {brand.action.dark}`, the brand fills `brand.action.light` and `.dark`. Each brand gives two values, no combination is written twice.
3. **The pair really interacts** (one brand's dark needs its own hue): a value for that pair only, listed with its reason. More than a few: the layer between lacks a slot.
4. **Needs of people go last, so they win:** high contrast, larger text, reduced motion, the system's forced colours outrank brand and mood. A brand may not override them.

Write the order once, in words.

**What to try, when all combinations are too many:** every value of every dimension once · all pairs of two dimensions that set the same token · the hardest brand (lightest, darkest, nearest to a status colour) in each mode with increased contrast · the densest view with the largest text · one area nested in another. Parts to try it on: button, field with an error, selected row, dialog, chart. The rest is "not checked", and is said.

## 6. A token's life
| Stage | Means |
|---|---|
| proposed | purpose, set, values in all modes, two places that need it |
| in use | described; whoever finds it knows when not to use it |
| changed value | same purpose: a repair, but look at contrast and at every place of a much used role |
| changed purpose | **a new token.** The old name with a new meaning breaks silently |
| deprecated | points to its successor. Split into two: no automatic successor; each place is decided |
| removed | after the way of `change-and-migration.md` of `xnm-design-system-governance` |

## Misuse: right value, wrong meaning
| Seen | Shows when | Repair |
|---|---|---|
| danger red as decoration | the brand changes, or people read an alarm | role for the purpose |
| text role on a line or fill | dark mode, high contrast | the role of that kind |
| disabled grey for quiet text | contrast is measured: disabled is exempt, quiet text is not | the quiet text role |
| space token used as a size | density changes, the picture shrinks | size role |
| token chosen by its number | a scale is redrawn | purpose |

## Good when
A new theme is values only · two people choose the same token for ten cases without asking · no role is explained by its colour · each exception has a place and an end · the nested area was tried.

Sources, read on 31 December 2026: `var()` replaced before inheritance: [W3C, CSS custom properties](https://www.w3.org/TR/css-variables-1/). Order of sets and modes, last one wins, aliases resolved at the end, no mode refers to another: [Design Tokens resolver, 2025.10, draft page](https://www.designtokens.org/tr/drafts/resolver/); brand and theme as an open question there: [issue 381](https://lists.w3.org/Archives/Public/public-design-tokens-log/2026Jan/0027.html). Purpose first, raw values only where no role exists, component tokens for their component: [Spectrum](https://spectrum.adobe.com/page/design-tokens). Tests and limits without a source are our judgement.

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
