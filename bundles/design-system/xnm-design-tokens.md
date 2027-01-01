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

## File: `scripts/token_bridge.py`

```python
#!/usr/bin/env python3
"""Bring tokens of another form into a token file, and lay design tokens beside those of the code.

  python token_bridge.py read variables.json --out tokens.json       variables of Figma, as its REST interface or a plugin of the same shape gives them
                                                                     (figma_variables.js of this skill reads them in the file; several answers: name all files)
  python token_bridge.py read theme.css --out tokens.json            custom properties of CSS; :root is the default, [data-theme="dark"] and .dark are modes;
                                                                     the css that token_tool.py writes, with its switches for nested areas, comes back whole
  python token_bridge.py compare design.json code.(json|css) [--map names.json] [--tier primitive=core] [--json table.json]

read keeps names, aliases, modes, descriptions, scopes and names for code, and lists everything it could not carry over. It guesses no tier: groups stay as
they are, and `token_tool.py --tier` says which is which. compare pairs by the name in code and, failing that, by names.json {"design name": "--code-name"};
it never pairs by value alone, because two tokens with one value are still two decisions: such pairs are only offered as "perhaps".
It reads files. Nothing in a design tool or in code is changed. Exit code: 0 all the same, 1 something differs or was left out, 2 wrong call or file.
"""
import argparse, importlib.util, json, pathlib, re, sys

_s = importlib.util.spec_from_file_location("token_tool", pathlib.Path(__file__).resolve().parent / "token_tool.py")
tt = importlib.util.module_from_spec(_s)
_s.loader.exec_module(tt)


def part(name):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", str(name)).lower()).strip("-") or "x"


def put(tree, path, token):
    for p in path[:-1]:
        tree = tree.setdefault(p, {})
        if "$value" in tree:
            raise ValueError("%s is a token and a group at once" % ".".join(path))
    if path[-1] in tree:
        raise ValueError("%s stands twice after the names were made even" % ".".join(path))
    tree[path[-1]] = token


def together(parts):
    """Several answers of figma_variables.js as one. A gap is an error: tokens that are silently missing look like tokens that were deleted."""
    parts = [p["result"] if isinstance(p.get("result"), dict) else p for p in parts]
    out = {"variables": {}, "variableCollections": {}}
    for p in parts:
        meta = p.get("meta", p)
        for k in out:
            out[k].update(meta[k])
    total = max(p.get("total") or 0 for p in parts)
    if total > len(out["variables"]):
        raise ValueError("%d of %d variables are there: run figma_variables.js again with START = next and name all files" % (len(out["variables"]), total))
    return out


def from_figma(data):
    meta = data.get("meta", data)
    vs, cs, left = meta["variables"], meta["variableCollections"], []
    names = {}
    for i, v in vs.items():
        names[i] = [part(cs[v["variableCollectionId"]]["name"])] + [part(x) for x in v["name"].split("/")]
    def value(v, raw, mode):
        if isinstance(raw, dict) and raw.get("type") == "VARIABLE_ALIAS":
            if raw["id"] not in names:
                left.append("%s, %s: points to a variable of another file (%s) that is not in this export" % (v["name"], mode, raw["id"]))
                return None
            return "{%s}" % ".".join(names[raw["id"]])
        if v["resolvedType"] == "COLOR":
            c = [raw["r"], raw["g"], raw["b"]]
            return {"colorSpace": "srgb", "components": [round(x, 4) for x in c], "alpha": round(raw.get("a", 1), 4), "hex": "#%02x%02x%02x" % tuple(round(x * 255) for x in c)}
        return raw
    def kind(v):
        if v["resolvedType"] == "COLOR":
            return "color"
        if v["resolvedType"] != "FLOAT":
            return None
        s = set(v.get("scopes") or [])
        return "dimension" if s and s <= {"WIDTH_HEIGHT", "GAP", "CORNER_RADIUS", "STROKE_FLOAT", "EFFECT_FLOAT", "FONT_SIZE", "LINE_HEIGHT", "LETTER_SPACING", "PARAGRAPH_SPACING", "PARAGRAPH_INDENT"} else "number"
    tree, modes = {}, {}
    for i, v in vs.items():
        c = cs[v["variableCollectionId"]]
        if v.get("remote"):
            left.append("%s: belongs to a library and is only used here" % v["name"])
        k = kind(v)
        if not k:
            left.append("%s: %s has no type in the token format; kept without $type" % (v["name"], v["resolvedType"].lower()))
        elif k == "number":
            left.append("%s: a figure whose scopes do not say that it is a length; kept as number" % v["name"])
        dim, ms = part(c["name"]), c["modes"]
        if len(ms) > 1:
            modes[dim] = [part(m["name"]) for m in ms]
        got = {m["modeId"]: value(v, v["valuesByMode"].get(m["modeId"]), m["name"]) for m in ms}
        if k == "dimension":
            got = {m: {"value": x, "unit": "px"} if isinstance(x, (int, float)) else x for m, x in got.items()}
        first = c.get("defaultModeId", ms[0]["modeId"])
        if got.get(first) is None:
            left.append("%s: has no value in the default mode; left out" % v["name"])
            continue
        tok = {"$value": got[first]}
        if k:
            tok["$type"] = k
        if v.get("description"):
            tok["$description"] = v["description"]
        ext = {"com.figma": {f: v[f] for f in ("scopes", "codeSyntax", "hiddenFromPublishing") if v.get(f)} | {"name": v["name"], "id": i}}
        other = {part(m["name"]): got[m["modeId"]] for m in ms if m["modeId"] != first and got[m["modeId"]] is not None}
        if other:
            ext["xnm.modes"] = other
        tok["$extensions"] = ext
        put(tree, names[i], tok)
    if modes:
        tree["$extensions"] = {"xnm.modes": {d: ms for d, ms in modes.items()}}
    return tree, left


BLOCK = re.compile(r"([^{}]+)\{([^{}]*)\}")


MARK = re.compile(r'\[data-([\w-]+)(?:="?([\w-]+)"?)?\]')


def without_switches(blocks):
    """token_tool.py writes `--x: var(--_theme-light, A) var(--_theme-dark, B)` for what follows two dimensions: here it is A in :root and B in dark again."""
    of = {n: (d, m) for d, m, own in blocks for n, v in own.items() if n.startswith("--_") and v.strip() == "initial" and m}
    out, more = [], []
    for d, m, own in blocks:
        keep = {}
        for n, v in own.items():
            if n in of:
                continue
            at = [(x.start(), x.end(), x.group(1)) for x in re.finditer(r"var\((--_[\w-]+),\s*", v) if x.group(1) in of]
            if not at or at[0][0]:
                keep[n] = v
                continue
            for i, (_, start, name) in enumerate(at):
                part = v[start:at[i + 1][0] if i + 1 < len(at) else len(v)].strip()[:-1]
                if i:
                    more.append(of[name] + ({n: part},))
                else:
                    keep[n] = part
        out.append((d, m, keep))
    return out + more


def css_modes(text):
    """[(dimension, mode, {--name: value})], and what was passed over. Without a mode it is :root. Last: {dimension: name of its first mode}, where :root shares a block with it."""
    text, out, left, first = re.sub(r"(?s)/\*.*?\*/", "", text), [], [], {}
    if "@media" in text:
        left.append("rules inside @media are not told apart from the others; look at them by hand")
        text = re.sub(r"@media[^{]*\{((?:[^{}]*\{[^{}]*\})*)[^{}]*\}", " ", text)
    for sel, body in BLOCK.findall(text):
        sel, own = sel.strip(), dict(re.findall(r"(--[\w-]+)\s*:\s*([^;]+)", body))
        if not own:
            continue
        sels = [s.strip() for s in sel.split(",")]
        marks = [MARK.fullmatch(s) for s in sels if s not in (":root", "html", ":host")]
        if len(marks) < len(sels) and all(marks):
            out += [(x.group(1), x.group(2), {k: v for k, v in own.items() if k.startswith("--_")}) for x in marks if x.group(2)]
            first.update({x.group(1): x.group(2) for x in marks if x.group(2)})
            out.append((None, None, own))
            continue
        m = re.search(r'\[data-([\w-]+)="?([\w-]+)"?\]', sel) or re.search(r"(?:^|[\s,(])\.()(?:theme-|mode-)([\w-]+)", sel) or re.search(r"(?:^|[\s,(])\.()(dark|light|high-contrast|compact|dense)\b", sel)
        if m:
            out.append((m.group(1) or "theme", m.group(2), own))
        else:
            left.append("%s: %d properties in a place of their own; not read" % (sel, len(own)))
    return without_switches(out), left, first


def from_css(text):
    blocks, left, first = css_modes(text)
    base, modes = {}, {}
    for d, m, own in blocks:
        if m is None:
            base.update(own)
    def value(v):
        v = v.strip()
        a = re.fullmatch(r"var\(\s*(--[\w-]+)\s*\)", v)
        return "{css.%s}" % a.group(1)[2:] if a else v
    def kind(v, seen=()):
        a = re.fullmatch(r"var\(\s*(--[\w-]+)\s*\)", v.strip())
        if a:
            return kind(base[a.group(1)], seen + (a.group(1),)) if a.group(1) in base and a.group(1) not in seen else None
        return "color" if tt.colour(v) else "dimension" if re.fullmatch(r"-?\d*\.?\d+(px|rem)", v.strip()) else "duration" if re.fullmatch(r"\d*\.?\d+m?s", v.strip()) else "number" if re.fullmatch(r"-?\d*\.?\d+", v.strip()) else None
    group = {}
    for n, v in base.items():
        k = kind(v)
        tok = {"$value": float(v) if k == "number" else value(v)}
        if k:
            tok["$type"] = k
        else:
            left.append("%s: %s is of a kind this script does not name; kept as text without $type" % (n, v.strip()[:60]))
        group[n[2:]] = tok
    for d, m, own in blocks:
        if m is None or m == first.get(d) and not own:
            continue
        modes.setdefault(d, []).append(m) if m not in modes.get(d, []) else None
        for n, v in own.items():
            if n[2:] not in group:
                left.append("%s: stands only in %s %s, not in :root; left out" % (n, d, m))
                continue
            group[n[2:]].setdefault("$extensions", {}).setdefault("xnm.modes", {})[m] = value(v)
    tree = {"css": group}
    if modes:
        tree["$extensions"] = {"xnm.modes": {d: [first.get(d, "default")] + ms for d, ms in modes.items()}}
    return tree, left


def side(path, tiers):
    """{name in code: (own name, {mode: raw value}, points to)}"""
    if str(path).endswith(".css"):
        tree, left = from_css(pathlib.Path(path).read_text(encoding="utf-8"))
        t = tt.Tokens.__new__(tt.Tokens)
        t.twice, t.all, t.tier, t.left, t.pairs = [], {}, {"css": "semantic"}, [], []
        t.modes = (tree.get("$extensions") or {}).get("xnm.modes") or {}
        t.walk(tree, [], None)
    else:
        t, left = tt.Tokens(path, tiers), []
        left += ["%s uses %s, which is not followed" % x for x in t.left]
    out = {}
    for n in t.all:
        ways = {}
        for m in t.every_mode():
            try:
                chain, raw = t.chain(n, m)
                ways[m or "default"] = raw
            except LookupError as x:
                left.append("%s: %s" % (n, x))
        own = t.all[n]["$value"]
        ref = tt.REF.match(own).group(1) if isinstance(own, str) and tt.REF.match(own) else ""
        code = ((t.all[n].get("$extensions") or {}).get("com.figma") or {}).get("codeSyntax", {}).get("WEB", "")
        m = re.search(r"--[\w-]+", code)
        out[m.group(0) if m else tt.css_name(n, t.tier)] = (n, ways, tt.css_name(ref, t.tier) if ref else "")
    return out, left


def even(v):
    c = tt.colour(v)
    if c:
        return ("c",) + c[:3] + (round(c[3], 2),)
    p = tt.as_px(v) if not isinstance(v, (list, bool)) else None
    return ("n", round(p, 3)) if p is not None else json.dumps(v, sort_keys=True)


def compare(design, code, names):
    rows, taken = [], set()
    for d, (own, ways, ref) in design.items():
        c = names.get(own) or names.get(d) or d
        if c not in code:
            twin = [k for k, x in code.items() if k not in design and {m: even(v) for m, v in x[1].items()} == {m: even(v) for m, v in ways.items()}]
            rows.append({"design": own, "code": "", "state": "only in design", "text": "perhaps %s: the same value, a person decides" % ", ".join(twin[:3]) if twin else ""})
            continue
        taken.add(c)
        _, other, cref = code[c]
        diff = ["%s: %s in design, %s in code" % (m, json.dumps(ways[m]), json.dumps(other[m])) for m in ways if m in other and even(ways[m]) != even(other[m])]
        gone = [m for m in ways if m not in other] + ["%s (design has none)" % m for m in other if m not in ways]
        if diff:
            rows.append({"design": own, "code": c, "state": "other value", "text": "; ".join(diff)})
        elif gone:
            rows.append({"design": own, "code": c, "state": "mode not on both sides", "text": ", ".join(gone)})
        elif bool(ref) != bool(cref) or ref and names.get(ref, ref) != cref:
            rows.append({"design": own, "code": c, "state": "same value, other reference", "text": "%s in design, %s in code: a later change will part them" % (ref or "a raw value", cref or "a raw value")})
        else:
            rows.append({"design": own, "code": c, "state": "same", "text": ""})
    rows += [{"design": "", "code": c, "state": "only in code", "text": ""} for c in code if c not in taken]
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("read"); a.add_argument("file", nargs="+"); a.add_argument("--out", required=True)
    a = sub.add_parser("compare"); a.add_argument("design"); a.add_argument("code"); a.add_argument("--map"); a.add_argument("--json"); a.add_argument("--tier", action="append", default=[])
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "read":
            if pathlib.Path(o.out).exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            texts = [pathlib.Path(f).read_text(encoding="utf-8") for f in o.file]
            if o.file[0].endswith(".css"):
                if len(texts) > 1:
                    raise ValueError("one CSS file at a time")
                tree, left = from_css(texts[0])
            else:
                tree, left = from_figma(together([json.loads(x) for x in texts]))
            pathlib.Path(o.out).write_text(json.dumps(tree, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            n = json.dumps(tree).count('"$value"')
            for x in left:
                print("NOT CARRIED OVER, or changed  " + x)
            print("%s written: %d tokens, %d remarks. Say with --tier which group is which before checking" % (o.out, n, len(left)))
            return 1 if left else 0
        names = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if o.map else {}
        (d, l1), (c, l2) = side(o.design, o.tier), side(o.code, o.tier)
        rows = compare(d, c, names)
        for r in rows:
            if r["state"] != "same":
                print("%-28s %s%s%s" % (r["state"].upper(), r["design"] or r["code"], " = " + r["code"] if r["design"] and r["code"] else "", ": " + r["text"] if r["text"] else ""))
        for x in l1 + l2:
            print("NOT COMPARED                 " + x)
        count = {s: sum(r["state"] == s for r in rows) for s in dict.fromkeys(r["state"] for r in rows)}
        print("%d in design, %d in code. %s. Compared: these two files, no component and no page" % (len(d), len(c), ", ".join("%d %s" % (n, s) for s, n in count.items())))
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps({"rows": rows, "not_compared": l1 + l2}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0 if set(count) <= {"same"} and not l1 + l2 else 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/token_tool.py`

```python
#!/usr/bin/env python3
"""Check a token file, compare two states of it, count the values a product really uses, and write what design and code need.

  python token_tool.py check tokens.json [--pages a.html b.css ...] [--json report.json]
  python token_tool.py inventory a.html b.css ... [--tokens tokens.json]
  python token_tool.py diff old.json new.json [--pages a.html ...]
  python token_tool.py export tokens.json --to css|js|flat|figma [--out file]

The file is JSON in the form of the Design Tokens Community Group (format 2025.10, and the older short forms "#0066ff" and "16px"): groups, `$value`, `$type`, `$description`, references
"{semantic.color.text.default}". Three groups at the top are the tiers: primitive, semantic, component. Another file can say
which of its groups is which: --tier primitive=core,base --tier semantic=alias.
At the root, `$extensions` may hold  "xnm.modes": {"theme": ["light", "dark"], "density": ["comfortable", "compact"]}  (the first
is the default) and  "xnm.pairs": [{"text": "semantic.color.text.default", "on": "semantic.color.surface.page", "min": 4.5}].
A token holds its other values in `$extensions`: {"xnm.modes": {"dark": "{primitive.color.grey.100}"}}. A colour that is meant
to stay the same in every theme says {"xnm.same": true}.

Read of 2025.10: $value, $type (also from the group), $root, $deprecated, aliases in braces, colours in srgb. Not followed, and said so as TKN-13: $ref, $extends,
resolver files. Colours in other spaces are kept and called not checked. Files in another form, and code beside design: token_bridge.py.
CSS: a mode is a mark on any element, <html data-theme="dark"> or <section data-theme="dark" data-brand="b">. Areas may lie in each other in any order and depth, and
the first mode has its mark too (data-theme="light"), for a light area in a dark page. Names that begin with --_ are switches of the file: use none of them in a component.
It reads and writes files here and talks to no design tool: a plan for Figma is a file, not a change in Figma.
Exit code: 0 nothing failed, 1 something failed, 2 wrong call or file.
"""
import argparse, collections, json, pathlib, re, sys

REF = re.compile(r"^\{([^{}]+)\}$")
PART = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LOOKS = {"red", "blue", "green", "yellow", "orange", "purple", "pink", "grey", "gray", "black", "white", "brown", "teal", "light", "dark", "bold", "big", "small"}
TIERS = ("primitive", "semantic", "component")
NAMED = {"white": "#ffffff", "black": "#000000", "transparent": "#00000000"}


def colour(value):
    """(r, g, b, a) or None when this script cannot read the notation."""
    if isinstance(value, dict):      # the form of 2025.10: {"colorSpace": "srgb", "components": [0, 0.4, 1], "alpha": 1, "hex": "#0066ff"}
        c = value.get("components")
        if value.get("colorSpace") != "srgb" or not isinstance(c, list) or len(c) != 3 or not all(isinstance(x, (int, float)) and 0 <= x <= 1 for x in c):
            return None
        return tuple(round(x * 255) for x in c) + (float(value.get("alpha", 1)),)
    v = NAMED.get(str(value).strip().lower(), str(value).strip())
    m = re.fullmatch(r"#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", v)
    if m:
        h = m.group(1)
        h = "".join(c * 2 for c in h) if len(h) < 5 else h
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (int(h[6:8], 16) / 255 if len(h) == 8 else 1.0,)
    m = re.fullmatch(r"rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)(?:[\s,/]+([\d.]+%?))?\s*\)", v)
    if m:
        a = m.group(4)
        return tuple(int(m.group(i)) for i in (1, 2, 3)) + (1.0 if a is None else float(a[:-1]) / 100 if a.endswith("%") else float(a),)
    return None


def contrast(text, ground):
    if text[3] < 1:
        text = tuple(text[i] * text[3] + ground[i] * (1 - text[3]) for i in range(3)) + (1.0,)
    def light(c):
        x = [v / 255 for v in c[:3]]
        x = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in x]
        return 0.2126 * x[0] + 0.7152 * x[1] + 0.0722 * x[2]
    a, b = sorted((light(text), light(ground)), reverse=True)
    return (a + 0.05) / (b + 0.05)


class Tokens:
    def __init__(self, path, tiers=()):
        def once(pairs):
            keys = [k for k, _ in pairs]
            twice = sorted({k for k in keys if keys.count(k) > 1})
            self.twice += twice
            return dict(pairs)
        self.twice, self.all, self.tier, self.left = [], {}, {}, []
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"), object_pairs_hook=once)
        if not isinstance(data, dict):
            raise ValueError("%s: the file does not hold an object" % path)
        ext = data.get("$extensions") or {}
        self.modes, self.pairs = ext.get("xnm.modes") or {}, ext.get("xnm.pairs") or []
        groups = {t: [t] for t in TIERS}
        for entry in tiers:
            name, _, values = entry.partition("=")
            if name not in groups or not values:
                raise ValueError("--tier %s: write primitive=, semantic= or component= and the group" % entry)
            groups[name] = values.split(",")
        for t, names in groups.items():
            for g in names:
                self.tier[g] = t
        self.walk(data, [], None)

    def walk(self, node, path, kind, old=None):
        kind, old = node.get("$type", kind), node.get("$deprecated", old)
        for k in ("$ref", "$extends"):
            if k in node:
                self.left.append((".".join(path) or "file", k))
        if "$value" in node:
            self.all[".".join(path)] = dict(node, **({"$type": kind} if kind else {}), **({"$deprecated": old} if old else {}))
            if "$ref" in json.dumps(node["$value"]):
                self.left.append((".".join(path), "$ref"))
            return
        for k, v in node.items():
            if (not k.startswith("$") or k == "$root") and isinstance(v, dict):
                self.walk(v, path + [k], kind, old)

    def tier_of(self, name):
        return self.tier.get(name.split(".")[0], "")

    def own(self, name, mode=None):
        t = self.all[name]
        other = (t.get("$extensions") or {}).get("xnm.modes") or {}
        return other.get(mode, t["$value"]) if mode else t["$value"]

    def dims(self, name):
        """The dimensions in which this token itself holds other values."""
        own = set((self.all[name].get("$extensions") or {}).get("xnm.modes") or {})
        return {d for d, ms in self.modes.items() if own & set(ms)}

    def chain(self, name, mode=None):
        """Names passed on the way to the raw value, and that value; raises LookupError with the reason."""
        seen = [name]
        value = self.own(name, mode)
        while isinstance(value, str) and REF.match(value):
            nxt = REF.match(value).group(1)
            if nxt in seen:
                raise LookupError("circle: " + " > ".join(seen + [nxt]))
            if nxt not in self.all:
                raise LookupError("%s points to {%s}, which does not exist" % (seen[-1], nxt))
            seen.append(nxt)
            value = self.own(nxt, mode)
        return seen, value

    def every_mode(self):
        return [None] + [m for ms in self.modes.values() for m in ms[1:]]


def inner_refs(value):
    if isinstance(value, dict):
        return [r for v in value.values() for r in inner_refs(v)]
    if isinstance(value, list):
        return [r for v in value for r in inner_refs(v)]
    m = REF.match(value) if isinstance(value, str) else None
    return [m.group(1)] if m else []


def reached(t):
    """{token: the dimensions that change it, itself or through what it points to in any mode}. A circle is caught by check before."""
    got = {}
    def of(n):
        if n not in got:
            got[n] = set(t.dims(n))
            other = (t.all[n].get("$extensions") or {}).get("xnm.modes") or {}
            for r in inner_refs([t.all[n]["$value"], *other.values()]):
                got[n] |= of(r) if r in t.all else set()
        return got[n]
    return {n: of(n) for n in t.all}


def css_blocks(t, order, lines):
    """[(selector, lines)]. A property with var() is worked out where it is declared and inherited as a result, so what depends on a mode is declared again at each mark.

    Changed by nothing: :root. Changed in one dimension and by nothing else: one block for each mode, the first one together with :root.
    Follows others: once, at every mark of the dimensions that reach it. Changes itself and follows another dimension: there too, with a switch for each mode, because
    an element that is marked for the brand only has to know the nearest theme, and no selector can say "nearest". A switch that is `initial` lets the fallback of its
    var() through, one that is empty gives nothing."""
    dims = reached(t)
    itself = {n: next((d for d in t.modes if d in t.dims(n)), None) for n in order}
    crossed = [n for n in order if itself[n] and len(dims[n]) > 1]
    pairs = lambda n, m=None: [l[:-1].split(": ", 1) for l in lines(n, t.own(n, m))]
    switch = lambda d, m: "--_" + re.sub(r"[^\w-]", "-", "%s-%s" % (d, m))
    first, rest, follow = [(":root", [l for n in order if not dims[n] for l in lines(n, t.own(n))])], [], {}
    for d, ms in t.modes.items():
        plain, needs = [n for n in order if itself[n] == d and n not in crossed], any(itself[n] == d for n in crossed)
        for i, m in enumerate(ms):
            part = ["%s: %s;" % (switch(d, x), "initial" if x == m else "") for x in ms] if needs else []
            part += [l for n in plain for l in lines(n, t.own(n, m if i else None))]
            (rest if i else first).append(((":root, " if not i else "") + '[data-%s="%s"]' % (d, m), part))
    for n in order:
        if not dims[n] or itself[n] and n not in crossed:
            continue
        if n in crossed:
            ms = t.modes[itself[n]]
            ways = [dict(pairs(n, m if i else None)) for i, m in enumerate(ms)]
            part = ["%s: %s;" % (p, " ".join("var(%s, %s)" % (switch(itself[n], m), w.get(p, ways[0].get(p, "initial"))) for m, w in zip(ms, ways))) for p in dict.fromkeys(p for w in ways for p in w)]
        else:
            part = lines(n, t.own(n))
        follow.setdefault(", ".join([":root"] + ["[data-%s]" % d for d in t.modes if d in dims[n]]), []).extend(part)
    return [b for b in first + rest + list(follow.items()) if b[1]]


def css_name(name, tiers):
    p = name.split(".")
    return "--" + "-".join(x for x in (p[1:] if p[0] in tiers else p) if x != "$root")


SIZE_PROPS = r"font-size|border-radius|gap|row-gap|column-gap|padding(?:-\w+)*|margin(?:-\w+)*"


def css_of(path):
    """(line, property, value) of the declarations of a CSS or HTML file; definitions of custom properties are left out."""
    text = pathlib.Path(path).read_text(encoding="utf-8")
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    if str(path).lower().endswith((".html", ".htm")):
        keep = [m.span(1) for m in re.finditer(r"(?is)<style[^>]*>(.*?)</style>", text)] + [m.span(1) for m in re.finditer(r'(?is)\sstyle="([^"]*)"', text)]
        out = [c if c == "\n" else " " for c in text]
        for a, b in keep:
            out[a:b] = text[a:b]
            if b < len(out) and out[b] == " ":
                out[b] = ";"
        text = "".join(out)
    text = re.sub(r"(?s)/\*.*?\*/", blank, text)
    for m in re.finditer(r"(?<![\w-])(--)?([a-zA-Z][a-zA-Z-]*)\s*:\s*([^;{}]+)(?=[;}])", text):
        if not m.group(1):
            yield text.count("\n", 0, m.start(2)) + 1, m.group(2).lower(), m.group(3).strip()


RAW_COLOUR = re.compile(r"#[0-9a-fA-F]{3,8}\b|(?:rgb|hsl|oklch|oklab)a?\([^)]*\)")


def raw_values(prop, value):
    bare = re.sub(r"var\([^()]*(?:\([^()]*\)[^()]*)*\)", " ", value)
    for m in RAW_COLOUR.finditer(bare):
        yield "color", m.group(0).lower()
    if re.fullmatch(SIZE_PROPS, prop):
        for m in re.finditer(r"(?<![\w.#-])-?(\d*\.?\d+)(px|rem|em)\b", bare):
            if float(m.group(1)):
                yield ("font-size" if prop == "font-size" else "radius" if prop == "border-radius" else "space"), m.group(1) + m.group(2)


def as_px(value):
    if isinstance(value, dict) and "value" in value:
        value = "%s%s" % (value["value"], value.get("unit", "px"))
    m = re.fullmatch(r"(-?\d*\.?\d+)(px|rem)?", str(value).strip())
    return None if not m else float(m.group(1)) * (16 if m.group(2) == "rem" else 1)


def wrong_form(kind, value):
    """What is certainly no value of this type. Older forms that tools still write, such as "16px" or "#0066ff", are let through."""
    if isinstance(value, str) and REF.match(value):
        return ""
    if kind == "dimension" and as_px(value) is None and not (isinstance(value, dict) and inner_refs(value)):
        return "is a dimension and holds %s: a number with px or rem is wanted" % json.dumps(value)
    if kind == "color" and not isinstance(value, (str, dict)):
        return "is a color and holds %s" % json.dumps(value)
    if kind == "number" and (isinstance(value, bool) or not isinstance(value, (int, float))):
        return "is a number and holds %s" % json.dumps(value)
    if kind == "duration" and not re.fullmatch(r"\d*\.?\d+(ms|s)", "%s%s" % (value.get("value"), value.get("unit")) if isinstance(value, dict) else str(value)):
        return "is a duration and holds %s: a number with ms or s is wanted" % json.dumps(value)
    if kind == "cubicBezier" and not (isinstance(value, list) and len(value) == 4 and all(isinstance(x, (int, float)) for x in value) and 0 <= value[0] <= 1 and 0 <= value[2] <= 1):
        return "is a cubicBezier and holds %s: four numbers, the first and third from 0 to 1" % json.dumps(value)
    return ""


def check(t, pages=()):
    found = []
    def say(code, level, where, text):
        found.append({"code": code, "level": level, "where": where, "text": text})
    for k in t.twice:
        say("TKN-01", "fail", k, "the key stands twice in one group; only the last one counts")
    for where, what in t.left:
        say("TKN-13", "fail", where, "uses %s, which this script does not follow: what hangs on it was neither checked nor written. Resolve it first with a tool that can" % what)
    if not t.all:
        say("TKN-01", "fail", "file", "no token: nothing holds a $value")
    known = {m for ms in t.modes.values() for m in ms}
    seen_css = {}
    values = {}
    for name, tok in t.all.items():
        tier, parts = t.tier_of(name), name.split(".")
        if not tier:
            say("TKN-02", "fail", name, "belongs to no tier: put it into primitive, semantic or component, or use --tier")
        if [p for p in parts if not PART.match(p) and p != "$root"]:
            say("TKN-03", "fail", name, "name: small letters, figures and hyphens only")
        if tier == "semantic" and LOOKS & {w for p in parts[1:] for w in p.split("-")}:
            say("TKN-03", "fail", name, "a semantic name says what it is for, not how it looks: " + ", ".join(sorted(LOOKS & {w for p in parts[1:] for w in p.split("-")})))
        c = css_name(name, t.tier)
        if c in seen_css:
            say("TKN-03", "fail", name, "has the same name in code as %s: %s" % (seen_css[c], c))
        seen_css.setdefault(c, name)
        own = (tok.get("$extensions") or {}).get("xnm.modes") or {}
        for m in own:
            if m not in known:
                say("TKN-05", "fail", name, "has a value for the mode %s, which the file does not declare" % m)
        if len(t.dims(name)) > 1:
            say("TKN-05", "fail", name, "changes in more than one dimension (%s): split it, or the combinations multiply" % ", ".join(sorted(t.dims(name))))
        if not tok.get("$type"):
            say("TKN-07", "fail", name, "has no $type")
        for value in [tok["$value"]] + list(own.values()):
            odd = wrong_form(tok.get("$type"), value)
            if odd:
                say("TKN-07", "fail", name, odd)
            refs = inner_refs(value)
            for r in refs:
                if r not in t.all:
                    say("TKN-04", "fail", name, "points to {%s}, which does not exist" % r)
                    continue
                to = t.tier_of(r)
                if t.all[r].get("$deprecated") and not tok.get("$deprecated"):
                    say("TKN-14", "warn", name, "points to %s, which is marked as deprecated%s" % (r, ": " + t.all[r]["$deprecated"] if isinstance(t.all[r]["$deprecated"], str) else ""))
                if tier == "component" and to == "primitive":
                    say("TKN-06", "fail", name, "goes past the semantic tier to {%s}" % r)
                if tier == "primitive" or tier == "semantic" and to == "component":
                    say("TKN-06", "fail", name, "points %s to {%s}" % ("from the lowest tier" if tier == "primitive" else "up", r))
                if isinstance(value, str) and t.all[r].get("$type") and tok.get("$type") and t.all[r]["$type"] != tok["$type"]:
                    say("TKN-07", "fail", name, "is %s and points to %s, which is %s" % (tok["$type"], r, t.all[r]["$type"]))
            if not refs and tier in ("semantic", "component") and tok.get("$type") in ("color", "dimension"):
                say("TKN-06", "warn", name, "holds a raw value (%s): give the value a primitive, or say why not" % json.dumps(value))
        if tier == "semantic" and not tok.get("$description"):
            say("TKN-08", "warn", name, "has no description of what it is for")
        for mode in t.every_mode():
            try:
                chain, raw = t.chain(name, mode)
                values[name, mode] = raw
                if tok.get("$type") == "color" and not colour(raw):
                    say("TKN-07", "warn", name, "colour not read by this script: %s. Contrast is not checked" % json.dumps(raw))
            except LookupError as x:
                if str(x).startswith("circle"):
                    say("TKN-04", "fail", name, str(x))
    themes = t.modes.get("theme", [])
    for mode in themes[1:]:
        for name, tok in t.all.items():
            if t.tier_of(name) == "semantic" and tok.get("$type") == "color":
                try:
                    chain, _ = t.chain(name, mode)
                except LookupError:
                    continue
                ext = [(t.all[n].get("$extensions") or {}) for n in chain]
                if not any(mode in (e.get("xnm.modes") or {}) for e in ext) and not ext[0].get("xnm.same"):
                    say("TKN-05", "fail", name, "has no value for %s. If it is meant to stay, say so: \"xnm.same\": true" % mode)
    same = collections.defaultdict(list)
    for name in t.all:
        if t.tier_of(name) == "semantic" and all((name, m) in values for m in t.every_mode()):
            same[t.all[name].get("$type"), name.split(".")[1] if "." in name else "", json.dumps([values[name, m] for m in t.every_mode()], sort_keys=True)].append(name)
    for names in same.values():
        if len(names) > 1:
            words = [str(t.all[n].get("$description", n)).strip().lower() for n in names]
            say("TKN-09", "fail" if len(set(words)) < len(words) else "note", names[0], "has the same value in every mode as %s%s" % (", ".join(names[1:]), ": and the same purpose. Keep one" if len(set(words)) < len(words) else ". Two purposes, or one"))
    used = {r for tok in t.all.values() for v in [tok["$value"]] + list(((tok.get("$extensions") or {}).get("xnm.modes") or {}).values()) for r in inner_refs(v)}
    idle = [n for n in t.all if t.tier_of(n) == "primitive" and n not in used]
    if idle:
        say("TKN-10", "note", "%d primitives" % len(idle), "nothing points to them: " + ", ".join(idle[:8]) + (" ..." if len(idle) > 8 else ""))
    ratios = []
    if not t.pairs and any(x.get("$type") == "color" for x in t.all.values()):
        say("TKN-11", "not checked", "contrast", "the file names no pairs of text and ground (xnm.pairs)")
    for p in t.pairs:
        a, b, least = p.get("text", ""), p.get("on", ""), p.get("min", 4.5)
        if a not in t.all or b not in t.all:
            say("TKN-11", "fail", "%s on %s" % (a, b), "a token of this pair does not exist")
            continue
        for mode in [None] + themes[1:]:
            ca, cb = colour(values.get((a, mode))), colour(values.get((b, mode)))
            label = mode or (themes[0] if themes else "default")
            if not ca or not cb or cb[3] < 1:
                say("TKN-11", "not checked", "%s on %s, %s" % (a, b, label), "a colour that cannot be read, or a ground that lets something through")
                continue
            r = contrast(ca, cb)
            ratios.append({"text": a, "on": b, "mode": label, "ratio": round(r, 2), "min": least})
            if r < least:
                say("TKN-11", "fail", "%s on %s, %s" % (a, b, label), "%.2f to 1, needs %s" % (r, least))
    names = set(seen_css)
    for page in pages:
        text = pathlib.Path(page).read_text(encoding="utf-8")
        local = set(re.findall(r"(--[\w-]+)\s*:", text))
        for line, prop, value in css_of(page):
            for kind, raw in raw_values(prop, value):
                say("TKN-12", "fail", "%s:%d" % (page, line), "%s: %s is written into the page%s" % (prop, raw, nearest(t, values, kind, raw)))
            for v in re.findall(r"var\(\s*(--[\w-]+)", value):
                if v not in names and v not in local:
                    say("TKN-12", "fail", "%s:%d" % (page, line), "%s is no token and is not defined in the page" % v)
                elif v in seen_css and t.tier_of(seen_css[v]) == "primitive":
                    say("TKN-12", "warn", "%s:%d" % (page, line), "%s uses the primitive %s directly" % (prop, v))
    return found, ratios


def nearest(t, values, kind, raw):
    """A token that already holds this value, or the closest one."""
    best = None
    for (name, mode), v in values.items():
        if mode or t.tier_of(name) != "semantic":
            continue
        if kind == "color" and t.all[name].get("$type") == "color" and colour(raw) and colour(v):
            d = max(abs(x - y) for x, y in zip(colour(raw)[:3], colour(v)[:3]))
        elif kind != "color" and t.all[name].get("$type") == "dimension" and as_px(raw) is not None and as_px(v) is not None and kind.split("-")[0] in name:
            d = abs(as_px(raw) - as_px(v))
        else:
            continue
        if best is None or d < best[0]:
            best = (d, name)
    return "" if best is None else "; %s holds it" % best[1] if best[0] == 0 else "; closest: %s" % best[1]


def inventory(pages, t=None):
    """How often each value stands in the files. Counting shows what is there, not what is right."""
    counts = collections.defaultdict(collections.Counter)
    for page in pages:
        for _, prop, value in css_of(page):
            for kind, raw in raw_values(prop, value):
                counts[kind]["#%02x%02x%02x" % colour(raw)[:3] if kind == "color" and colour(raw) and colour(raw)[3] == 1 else raw] += 1
            if prop == "font-family":
                counts["font-family"][re.split(r",", value)[0].strip("\"' ")] += 1
            if prop == "box-shadow" and value != "none" and not value.startswith("var("):
                counts["shadow"][value] += 1
    near, cs = [], [c for c in counts["color"] if colour(c)]
    for i, a in enumerate(cs):
        for b in cs[i + 1:]:
            if max(abs(x - y) for x, y in zip(colour(a)[:3], colour(b)[:3])) <= 8:
                near.append([a, b])
    result = {"files": len(pages), "values": {k: dict(v.most_common()) for k, v in counts.items() if v}, "nearly_equal_colours": near}
    if t:
        have = {}
        for name in t.all:
            try:
                have.setdefault(json.dumps(t.chain(name)[1]).strip('"').lower(), name)
            except LookupError:
                pass
        px = {as_px(json.loads(k)) if k.startswith("{") else as_px(k): n for k, n in have.items()}
        cols = {colour(k): n for k, n in have.items() if colour(k)}
        result["without_token"] = {k: [v for v in vs if not (colour(v) in cols if k == "color" else v.lower() in " ".join(have) if k in ("font-family", "shadow") else as_px(v) in px)] for k, vs in result["values"].items()}
    return result


def diff(a, b, pages=()):
    modes = a.every_mode()  # a dimension that is new in b, such as a second brand, changes nothing for those who do not use it
    fresh = [m for m in b.every_mode() if m not in modes]
    def end(t, n, modes=modes):
        try:
            return [t.chain(n, m)[1] for m in modes]
        except LookupError as x:
            return [str(x)]
    gone, new = [n for n in a.all if n not in b.all], [n for n in b.all if n not in a.all]
    renamed = {}
    for g in gone:
        like = [n for n in new if n not in renamed.values() and end(a, g) == end(b, n) and a.all[g].get("$type") == b.all[n].get("$type") and a.tier_of(g) == b.tier_of(n)]
        if len(like) == 1:
            renamed[g] = like[0]
    changed = {n: {"before": end(a, n), "after": end(b, n)} for n in a.all if n in b.all and end(a, n) != end(b, n)}
    lost = {css_name(n, a.tier): n for n in gone}
    moved = {css_name(n, a.tier): n for n in changed}
    places = collections.defaultdict(list)
    for page in pages:
        for line, prop, value in css_of(page):
            for v in re.findall(r"var\(\s*(--[\w-]+)", value):
                n = lost.get(v) or moved.get(v)
                if n:
                    places[n].append("%s:%d %s" % (page, line, prop))
    return {"added": [n for n in new if n not in renamed.values()], "removed": [g for g in gone if g not in renamed], "perhaps_renamed": renamed, "changed": changed, "other_value_in_new_modes": [n for n in a.all if n in b.all and n not in changed and fresh and len({json.dumps(v) for v in end(b, n, [None] + fresh)}) > 1], "places": dict(places),
            "breaking": bool(gone)}


def export(t, to):
    order = sorted(t.all, key=lambda n: TIERS.index(t.tier_of(n)) if t.tier_of(n) in TIERS else 9)
    def css(v):
        if isinstance(v, dict) and "colorSpace" in v:
            c = colour(v)
            return "color(%s %s / %s)" % (v["colorSpace"], " ".join(map(str, v.get("components", []))), v.get("alpha", 1)) if not c else "#%02x%02x%02x" % c[:3] if c[3] == 1 else "rgb(%d %d %d / %g)" % c
        if isinstance(v, dict) and "value" in v:
            return "%s%s" % (v["value"], v.get("unit", ""))
        if isinstance(v, list):
            return "cubic-bezier(%s)" % ", ".join(map(str, v)) if len(v) == 4 and all(isinstance(x, (int, float)) for x in v) else ", ".join('"%s"' % x if " " in str(x) else str(x) for x in v)
        m = REF.match(v) if isinstance(v, str) else None
        return "var(%s)" % css_name(m.group(1), t.tier) if m else str(v)
    def lines(name, value):
        c = css_name(name, t.tier)
        if isinstance(value, dict) and "value" not in value and "colorSpace" not in value:
            if t.all[name].get("$type") == "shadow":
                return ["%s: %s;" % (c, " ".join(css(value.get(k, "0")) for k in ("offsetX", "offsetY", "blur", "spread", "color")))]
            return ["%s-%s: %s;" % (c, re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), k), css(v)) for k, v in value.items()]
        return ["%s: %s;" % (c, css(value))]
    if to == "css":
        return "".join("%s {\n%s}\n" % (sel, "".join("  %s\n" % l for l in part)) for sel, part in css_blocks(t, order, lines))
    if to == "js":
        return "export const tokens = " + json.dumps({".".join(n.split(".")[1:]): "var(%s)" % css_name(n, t.tier) for n in order if t.tier_of(n) != "primitive"}, indent=2) + ";\n"
    if to == "flat":
        return json.dumps({(m or "default"): {n: t.chain(n, m)[1] for n in order} for m in t.every_mode()}, indent=1) + "\n"
    kinds = {"color": "COLOR", "dimension": "FLOAT", "number": "FLOAT", "fontWeight": "FLOAT", "duration": "FLOAT", "fontFamily": "STRING"}
    plan = {"note": "A plan. Nothing in Figma was changed by writing it.", "collections": [], "styles": [], "left_out": []}
    where = {}
    for n in order:
        kind, dims = t.all[n].get("$type"), t.dims(n)
        value = t.all[n]["$value"]
        if kind in ("typography", "shadow"):
            plan["styles"].append({"name": "/".join(n.split(".")[1:]), "kind": "TEXT" if kind == "typography" else "EFFECT", "value": value})
        elif kind not in kinds:
            plan["left_out"].append({"token": n, "why": "Figma variables have no type for %s" % kind})
        else:
            dim = sorted(dims)[0] if dims else None
            where[n] = (t.tier_of(n).capitalize() + (" " + dim if dim and t.tier_of(n) != "primitive" else ""), t.modes[dim] if dim else ["value"])
    def fig(n, mode):
        v = t.own(n, mode)
        m = REF.match(v) if isinstance(v, str) else None
        if m:
            return {"alias": "/".join(m.group(1).split(".")[1:]), "collection": where.get(m.group(1), ("",))[0]}
        if isinstance(v, dict) and "colorSpace" in v:
            return css(v)
        if kinds[t.all[n]["$type"]] == "FLOAT":
            return as_px(v) if as_px(v) is not None else float(re.sub(r"[^\d.]", "", css(v)) or 0)
        return v[0] if isinstance(v, list) else v
    for cname in dict.fromkeys(w[0] for w in where.values()):
        members = [n for n in where if where[n][0] == cname]
        modes = where[members[0]][1]
        plan["collections"].append({"name": cname, "modes": modes, "variables": [
            {"name": "/".join(n.split(".")[1:]), "type": kinds[t.all[n]["$type"]], "description": t.all[n].get("$description", ""), "codeSyntax": {"WEB": "var(%s)" % css_name(n, t.tier)},
             "hiddenFromPublishing": t.tier_of(n) == "primitive", "values": {m: fig(n, None if i == 0 else m) for i, m in enumerate(modes)}} for n in members]})
    return json.dumps(plan, indent=1) + "\n"


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    c = sub.add_parser("check"); c.add_argument("file"); c.add_argument("--pages", nargs="*", default=[]); c.add_argument("--json")
    i = sub.add_parser("inventory"); i.add_argument("pages", nargs="+"); i.add_argument("--tokens")
    d = sub.add_parser("diff"); d.add_argument("old"); d.add_argument("new"); d.add_argument("--pages", nargs="*", default=[])
    x = sub.add_parser("export"); x.add_argument("file"); x.add_argument("--to", choices=["css", "js", "flat", "figma"], required=True); x.add_argument("--out")
    for s in (c, i, d, x):
        s.add_argument("--tier", action="append", default=[])
    try:
        a = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if a.job == "check":
            t = Tokens(a.file, a.tier)
            found, ratios = check(t, a.pages)
            order = {"fail": 0, "warn": 1, "not checked": 2, "note": 3}
            for f in sorted(found, key=lambda f: (order[f["level"]], f["code"])):
                print("%-11s %s  %s: %s" % (f["level"].upper(), f["code"], f["where"], f["text"]))
            n = collections.Counter(f["level"] for f in found)
            print("%d tokens, %d modes, %d contrast pairs measured, %d pages. %d failed, %d warnings, %d not checked, %d notes" % (len(t.all), sum(map(len, t.modes.values())), len(ratios), len(a.pages), n["fail"], n["warn"], n["not checked"], n["note"]))
            if a.json:
                pathlib.Path(a.json).write_text(json.dumps({"file": a.file, "tokens": len(t.all), "findings": found, "contrast": ratios}, indent=1) + "\n", encoding="utf-8")
            return 1 if n["fail"] else 0
        if a.job == "inventory":
            print(json.dumps(inventory(a.pages, Tokens(a.tokens, a.tier) if a.tokens else None), indent=1, ensure_ascii=False))
            return 0
        if a.job == "diff":
            r = diff(Tokens(a.old, a.tier), Tokens(a.new, a.tier), a.pages)
            print(json.dumps(r, indent=1, ensure_ascii=False))
            return 1 if r["breaking"] else 0
        t = Tokens(a.file, a.tier)
        broken = [f for f in check(t)[0] if f["code"] in ("TKN-01", "TKN-02", "TKN-04", "TKN-05", "TKN-13") and f["level"] == "fail"]
        if broken:
            print("not written: %d faults that would go into every platform, such as %s: %s" % (len(broken), broken[0]["where"], broken[0]["text"]))
            return 1
        text = export(t, a.to)
        if a.out:
            pathlib.Path(a.out).write_text(text, encoding="utf-8")
            print("%s written: %d tokens%s" % (a.out, len(t.all), ". A plan, nothing in Figma was changed" if a.to == "figma" else ""))
        else:
            print(text, end="")
        return 0
    except (OSError, ValueError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
