**No, the dark theme is not ready.** One token is missing, and five of the seven dark token pairs that can be measured fail WCAG 2.2 AA. All of it can be fixed by setting five values, using colours you already have in `reference.json`, so next week is realistic if you then check the build.

The light theme also has two smaller AA failures (below).

## Dark theme: every pair in `components.md`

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

## What blocks the launch

1. **`focus-ring` is not defined in the dark theme.** Depending on the build, keyboard users get no ring (a 2.4.7 failure) or the light value. The light value, `blue-600`, would reach 3.43 on the page but only 2.84 on a card.
2. **Primary button text fails**, both at rest and on hover.
3. **Error banner text fails**, on the message people most need to read.
4. **Muted text fails** on both the page and cards. The dark theme uses the same `grey-500` as the light one.

One further defect is not an AA failure: `action` and `action-hover` are both `blue-500`, so **the button does not change on hover**.

## Proposed dark values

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

### One decision for you: the button

- **Option A, in the table: `blue-600` with white text.** This matches the light theme and is the smaller change. I recommend it for next week.
- **Option B: `blue-300` with `grey-900` text (9.84), hover `blue-500` (4.82).** The button stands out more on dark, but `on-action` changes too and the look needs a design review.

Choose B, or add a separate link token, if `action` is also used for link text. `blue-600` as text on the dark page is only 3.43.

## Light theme: two AA failures

| Component | Pair | Ratio | Fix |
|---|---|---|---|
| Card, date line | `text-muted` on `surface-raised` | 4.39 | `text-muted` → `{ref.grey-600}`: 6.87 on card, 7.56 on page |
| Error banner | `danger-text` on `danger-surface` | 4.42 | Add a darker red, for example `red-700` `#B91C1C`: 5.92 |

These do not come from the dark theme, but they matter if you plan to claim AA for the product. The other light pairs pass.

## Tooltip

It uses raw hex values, and `#374151` is not in `reference.json`, so it will not follow the theme. The text is readable, but the tooltip has only 1.42 contrast against a dark card, so its edge will be hard to see. Add tokens such as `tooltip-surface` and `on-tooltip`, and give it a border in dark. This need not block the launch.

## Before you switch it on

1. Apply the five required dark values and choose the button option.
2. Add an automatic check that both themes contain the same token names and that every pair in `components.md` passes. It would have caught the missing `focus-ring`.
3. Tab through the real build in dark, on the page and on cards, and check hover, the error banner and inputs.
4. Check that the theme follows the system setting, that a user's own choice is remembered, and that the light theme does not flash on load.

**Limits of this check:** I measured token values, not screens. `components.md` does not list links, placeholder text, input error states, disabled or pressed states, icons, secondary buttons, or success and warning colours. If the product has them, they are unchecked. Passing these pairs is necessary for AA, but does not prove the product meets it.

**Two questions:**
- Is `action` used for link text or icons anywhere?
- Do inputs or focusable controls sit on cards? If so, add those pairs to `components.md`.
