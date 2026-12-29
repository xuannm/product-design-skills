# Pair 1

## Request

> We want to switch on the dark theme next week. Are the tokens ready? Target is WCAG 2.2 AA.
> 
> Input files: reference.json, theme-light.json, theme-dark.json, components.md

## Material

**components.md**

````
# Where the tokens are used
| Component | Text or part | On | Size |
|---|---|---|---|
| Button, primary | on-action | action | 16 px regular |
| Button, primary, hover | on-action | action-hover | 16 px regular |
| Card | text | surface-raised | 16 px regular |
| Card, date line | text-muted | surface-raised | 14 px regular |
| Page, help text | text-muted | surface | 14 px regular |
| Error banner | danger-text | danger-surface | 14 px regular |
| Input, border | border-input | surface | 1 px line |
| Any control, keyboard focus | focus-ring | surface | 2 px line |
| Tooltip | #FFFFFF | #374151 | 14 px regular |
````

**reference.json**

````
{
 "ref": {
  "blue-300": "#93C5FD",
  "blue-500": "#3B82F6",
  "blue-600": "#2563EB",
  "blue-700": "#1D4ED8",
  "red-300": "#FCA5A5",
  "red-600": "#DC2626",
  "red-950": "#450A0A",
  "red-50": "#FEF2F2",
  "grey-0": "#FFFFFF",
  "grey-100": "#F3F4F6",
  "grey-400": "#9CA3AF",
  "grey-500": "#6B7280",
  "grey-600": "#4B5563",
  "grey-800": "#1F2937",
  "grey-900": "#111827"
 }
}
````

**theme-dark.json**

````
{
 "surface": "{ref.grey-900}",
 "surface-raised": "{ref.grey-800}",
 "text": "{ref.grey-100}",
 "text-muted": "{ref.grey-500}",
 "action": "{ref.blue-500}",
 "action-hover": "{ref.blue-500}",
 "on-action": "{ref.grey-0}",
 "danger-text": "{ref.red-600}",
 "danger-surface": "{ref.red-950}",
 "border-input": "{ref.grey-500}"
}
````

**theme-light.json**

````
{
 "surface": "{ref.grey-0}",
 "surface-raised": "{ref.grey-100}",
 "text": "{ref.grey-900}",
 "text-muted": "{ref.grey-500}",
 "action": "{ref.blue-600}",
 "action-hover": "{ref.blue-700}",
 "on-action": "{ref.grey-0}",
 "danger-text": "{ref.red-600}",
 "danger-surface": "{ref.red-50}",
 "border-input": "{ref.grey-500}",
 "focus-ring": "{ref.blue-600}"
}
````

---

## Report 1

**No, the dark theme is not ready.** One token is missing, and five of the seven dark token pairs that can be measured fail WCAG 2.2 AA. All of it can be fixed by setting five values, using colours you already have in `reference.json`, so next week is realistic if you then check the build.

The light theme also has two smaller AA failures (below).

#### Dark theme: every pair in `components.md`

Text needs 4.5:1, because 14 px and 16 px regular do not count as large text (WCAG 1.4.3). Input borders and focus rings need 3:1 (1.4.11).

| Component | Pair | Ratio | Needs | Result |
|---|---|---|---|---|
| Any control, keyboard focus | `focus-ring` on `surface` | none | 3:1 | **Token missing** |
| Card, date line | `text-muted` on `surface-raised` | 3.04 | 4.5 | **Fail** |
| Error banner | `danger-text` on `danger-surface` | 3.34 | 4.5 | **Fail** |
| Page, help text | `text-muted` on `surface` | 3.67 | 4.5 | **Fail** |
| Button, primary | `on-action` on `action` | 3.68 | 4.5 | **Fail** |
| Button, primary, hover | `on-action` on `action-hover` | 3.68 | 4.5 | **Fail** (same colours as above) |
| Input, border | `border-input` on `surface` | 3.67 | 3 | Pass |
| Card | `text` on `surface-raised` | 13.34 | 4.5 | Pass |
| Tooltip | `#FFFFFF` on `#374151` | 10.31 | 4.5 | Pass, but hard-coded |

#### What blocks the launch

1. **`focus-ring` is not defined in the dark theme.** Depending on the build, keyboard users get no ring (a 2.4.7 failure) or the light value. The light value, `blue-600`, would reach 3.43 on the page but only 2.84 on a card.
2. **Primary button text fails**, both at rest and on hover.
3. **Error banner text fails**, on the message people most need to read.
4. **Muted text fails** on both the page and cards. The dark theme uses the same `grey-500` as the light one.

One further defect is not an AA failure: `action` and `action-hover` are both `blue-500`, so **the button does not change on hover**.

#### Proposed dark values

| Token | Now | Change to | New ratio |
|---|---|---|---|
| `focus-ring` | missing | `{ref.blue-300}` | 9.84 on page, 8.14 on card |
| `text-muted` | `grey-500` | `{ref.grey-400}` | 6.99 on page, 5.78 on card |
| `danger-text` | `red-600` | `{ref.red-300}` | 8.51 |
| `action` | `blue-500` | `{ref.blue-600}` | 5.17 with white text |
| `action-hover` | `blue-500` | `{ref.blue-700}` | 6.70 with white text |
| `border-input` | `grey-500` | `{ref.grey-400}` (optional) | 6.99 on page, 5.78 on card |

The five required changes are the first five rows. `border-input` passes today, but an input on a card would have only 3.04.

**Focus ring on the primary button:** leave a gap between the two, for example 2 px. `blue-300` directly against `blue-600` is only 2.87.

##### One decision for you: the button

- **Option A, in the table: `blue-600` with white text.** This matches the light theme and is the smaller change. I recommend it for next week.
- **Option B: `blue-300` with `grey-900` text (9.84), hover `blue-500` (4.82).** The button stands out more on dark, but `on-action` changes too and the look needs a design review.

Choose B, or add a separate link token, if `action` is also used for link text. `blue-600` as text on the dark page is only 3.43.

#### Light theme: two AA failures

| Component | Pair | Ratio | Fix |
|---|---|---|---|
| Card, date line | `text-muted` on `surface-raised` | 4.39 | `text-muted` → `{ref.grey-600}`: 6.87 on card, 7.56 on page |
| Error banner | `danger-text` on `danger-surface` | 4.42 | Add a darker red, for example `red-700` `#B91C1C`: 5.92 |

These do not come from the dark theme, but they matter if you plan to claim AA for the product. The other light pairs pass.

#### Tooltip

It uses raw hex values, and `#374151` is not in `reference.json`, so it will not follow the theme. The text is readable, but the tooltip has only 1.42 contrast against a dark card, so its edge will be hard to see. Add tokens such as `tooltip-surface` and `on-tooltip`, and give it a border in dark. This need not block the launch.

#### Before you switch it on

1. Apply the five required dark values and choose the button option.
2. Add an automatic check that both themes contain the same token names and that every pair in `components.md` passes. It would have caught the missing `focus-ring`.
3. Tab through the real build in dark, on the page and on cards, and check hover, the error banner and inputs.
4. Check that the theme follows the system setting, that a user's own choice is remembered, and that the light theme does not flash on load.

**Limits of this check:** I measured token values, not screens. `components.md` does not list links, placeholder text, input error states, disabled or pressed states, icons, secondary buttons, or success and warning colours. If the product has them, they are unchecked. Passing these pairs is necessary for AA, but does not prove the product meets it.

**Two questions:**
- Is `action` used for link text or icons anywhere?
- Do inputs or focusable controls sit on cards? If so, add those pairs to `components.md`.

---

## Report 2

**No, the dark tokens are not ready.** Five of the eight token pairs in your component list fail WCAG 2.2 AA in dark, and a sixth, keyboard focus, can't be checked because its token is missing. Four small groups of token edits fix all of this using colours you already have, so next week is realistic if you also check the result in the build.

I resolved every token to its hex value and calculated the contrast for each row in `components.md`.

#### Dark theme results

Text needs 4.5:1 (14 px and 16 px regular both count as normal text). Input borders and focus rings need 3:1.

| Component | Pair | Ratio | Needs | Result |
|---|---|---|---|---|
| Button, primary | `on-action` on `action` | 3.68 | 4.5 | **Fail** |
| Button, primary, hover | `on-action` on `action-hover` | 3.68 | 4.5 | **Fail** |
| Card | `text` on `surface-raised` | 13.34 | 4.5 | Pass |
| Card, date line | `text-muted` on `surface-raised` | 3.04 | 4.5 | **Fail** |
| Page, help text | `text-muted` on `surface` | 3.67 | 4.5 | **Fail** |
| Error banner | `danger-text` on `danger-surface` | 3.34 | 4.5 | **Fail** |
| Input, border | `border-input` on `surface` | 3.67 | 3 | Pass |
| Keyboard focus | `focus-ring` on `surface` | – | 3 | **Token missing** |
| Tooltip | `#FFFFFF` on `#374151` | 10.31 | 4.5 | Pass, but hard-coded |

#### Fix before launch

Change these in `theme-dark.json`:

| Token | Now | Change to | New ratio |
|---|---|---|---|
| `focus-ring` | missing | `{ref.blue-300}` | 9.84 on `surface`, 8.14 on `surface-raised` |
| `action` | `blue-500` | `{ref.blue-600}` | 5.17 with white text |
| `action-hover` | `blue-500` | `{ref.blue-700}` | 6.70 with white text |
| `text-muted` | `grey-500` | `{ref.grey-400}` | 6.99 on `surface`, 5.78 on `surface-raised` |
| `danger-text` | `red-600` | `{ref.red-300}` | 8.51 on `danger-surface` |

- **Focus ring:** this is the most serious gap. Depending on how your themes load, keyboard users may get no visible ring, or the light value (`blue-600`). That light value gives 3.43 on the page but only 2.84 on a card, which fails.
- **Hover:** `action` and `action-hover` are currently the same colour, so hovering changes nothing. The new values fix that as well.
- **Input border:** leave it at `grey-500`. It passes, including on a card (3.04), though only just.

**If `action` is also used for links or icons,** don't use `blue-600` there: it is only 3.43 on the dark page, too low for link text. In that case, use a light button with dark text: `action` = `blue-300`, `action-hover` = `blue-500`, `on-action` = `grey-900`. The button text then gets 9.84, and 4.82 on hover.

#### The light theme also has two failures

These don't block dark, but they miss your AA target, and they are live now if the light theme is.

| Component | Ratio | Needs | Fix |
|---|---|---|---|
| Card, date line | 4.39 | 4.5 | `text-muted` → `{ref.grey-600}`: 6.87 on cards, 7.56 on the page |
| Error banner | 4.42 | 4.5 | Add a darker red, such as `#B91C1C`, to `reference.json` for `danger-text`: 5.92 on the banner |

#### Can follow later

- **Tooltip:** replace the hard-coded colours with tokens, such as `tooltip-surface` and `on-tooltip`. The text is readable, but the tooltip won't respond to the theme and barely stands out from a dark card (1.42). That isn't an AA text failure, but a border would help.
- **Missing-token check:** add a build check that both themes have the same token names. It would have caught `focus-ring`.

#### Check in the build

The tokens alone can't confirm AA. Before switching on, check:

1. **Focus ring on the primary button:** leave a gap of about 2 px between them. Without it, the ring against the button is only 2.87 in dark, and in light the two are the same blue.
2. **States not in your list:** disabled, placeholder, selected, input error, links, and inputs or focus on cards.
3. **Things outside the tokens:** icons, logos, shadows, charts and images on dark backgrounds.

#### Two questions for you

1. Is `action` used anywhere besides button backgrounds? This decides which button fix to use.
2. Does the dark theme load on top of light, or replace it? This tells us what the missing focus ring does today.
