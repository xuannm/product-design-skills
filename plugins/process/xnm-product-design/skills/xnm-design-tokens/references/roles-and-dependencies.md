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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
