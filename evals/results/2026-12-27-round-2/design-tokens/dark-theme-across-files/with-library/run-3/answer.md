**No, the dark tokens are not ready.** Six of the nine uses in `components.md` fail or cannot be checked in dark. The fix is small, though: five values in `theme-dark.json`, all using colours you already have. Next week is realistic if those go in and the components are then checked on screen.

The light theme, which I assume is already live, also has two failures.

## Dark theme, every listed use

I calculated these from the resolved hex values. WCAG 2.2 AA needs 4.5:1 for text at these sizes (1.4.3), and 3:1 for input borders and focus rings (1.4.11).

| Use | Colours now | Ratio | Needs | Result |
|---|---|---|---|---|
| Primary button | `#FFFFFF` on `#3B82F6` | 3.68 | 4.5 | **Fail** |
| Primary button, hover | `#FFFFFF` on `#3B82F6` | 3.68 | 4.5 | **Fail** |
| Card text | `#F3F4F6` on `#1F2937` | 13.34 | 4.5 | Pass |
| Card date line | `#6B7280` on `#1F2937` | 3.04 | 4.5 | **Fail** |
| Page help text | `#6B7280` on `#111827` | 3.67 | 4.5 | **Fail** |
| Error banner | `#DC2626` on `#450A0A` | 3.34 | 4.5 | **Fail** |
| Input border | `#6B7280` on `#111827` | 3.67 | 3 | Pass |
| Keyboard focus | `focus-ring` is **not defined** | – | 3 | **Blocker** |
| Tooltip | `#FFFFFF` on `#374151` (hard-coded) | 10.31 | 4.5 | Pass, but see below |

## Fix before launch

Change these five values in `theme-dark.json`:

| Token | Now | Change to | New ratio |
|---|---|---|---|
| `focus-ring` | missing | `{ref.blue-300}` | 9.84 on surface, 8.14 on raised surface |
| `on-action` | `grey-0` | `{ref.grey-900}` | 4.82 on the button |
| `action-hover` | `blue-500` | `{ref.blue-300}` | 9.84 with the new `on-action` |
| `text-muted` | `grey-500` | `{ref.grey-400}` | 6.99 on surface, 5.78 on raised surface |
| `danger-text` | `red-600` | `{ref.red-300}` | 8.51 on the error banner |

- **Focus ring first.** Depending on your build, a missing token could mean no visible ring, which would fail 2.4.7 Focus Visible, or the light value could carry over. That light blue gives 3.43 on the page but only 2.84 on a card, so it is not a safe fallback. Leave a small gap between ring and button, because the new ring matches the button's hover colour.
- **Hover currently does nothing.** `action` and `action-hover` are the same colour in dark. That is not a WCAG failure in itself, but the state is lost.
- **Change `on-action` and `action-hover` together.** Either one alone leaves a failing button state.

**Your decision: dark or white button labels?** I recommend the dark label above: the button stays bright and gets lighter on hover. If the brand needs white, keep `on-action` as `grey-0` and use `blue-600` for `action` (5.17) and `blue-700` for `action-hover` (6.70). Both pass, but the button stands out less from the dark page.

## Tooltip: passes, but bypasses the theme

Its two colours are hard-coded, so it will not change with the theme. Its text is readable, but its background is close to the dark page (1.72) and dark cards (1.42), so its edge may be hard to see. This need not block launch. Give it its own tokens, such as `tooltip-surface` and `on-tooltip`, and add `#374151` to the reference file.

## Light theme: two failures to fix too

| Use | Ratio | Fix |
|---|---|---|
| Card date line, `#6B7280` on `#F3F4F6` | 4.39 | `text-muted` to `{ref.grey-600}`: 6.87 on cards, 7.56 on the page |
| Error banner, `#DC2626` on `#FEF2F2` | 4.41 | Add a darker red, for example `red-700` `#B91C1C`: 5.91 |

Both are close to 4.5, but WCAG does not allow rounding up. The other light uses pass.

## Before you switch it on

1. Add a build check that both themes define the same tokens. It would have caught the missing `focus-ring`.
2. Run the contrast pairs in both themes on every token change.
3. Look at each component in dark on a real screen, including hover and tabbing through with the keyboard.
4. Confirm the error banner also has an icon or wording that says "error", not only red.

**What this does not cover:** I checked only the uses in `components.md`, not the built product. The files show nothing for links, placeholder text, disabled or pressed states, or success and warning colours. If links use `action`, dark links pass on the page (4.82) but fail on cards (3.99). Contrast is also only one part of WCAG 2.2 AA, so passing here does not make the product conformant.

Do you use any of those in the product? If so, send me the token pairs and I'll check them too.
