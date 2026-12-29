**No, the dark theme is not ready.** Of the nine uses in `components.md`, five fail WCAG 2.2 AA in dark, and a sixth, keyboard focus, has no dark token at all. The fix is small: five values in `theme-dark.json`, all using colours you already have. Next week is realistic if you make those changes and check the built screens.

**The light theme also fails in two places.** If it is already live, those are current problems.

## Results for every use you listed

Text at 14 and 16 px regular needs 4.5:1 (WCAG 1.4.3). Input borders and focus rings need 3:1 (1.4.11).

| Use | Needs | Light | Dark |
|---|---|---|---|
| Primary button | 4.5 | 5.17 pass | **3.68 fail** |
| Primary button, hover | 4.5 | 6.70 pass | **3.68 fail** |
| Card text | 4.5 | 16.12 pass | 13.34 pass |
| Card date line | 4.5 | **4.39 fail** | **3.04 fail** |
| Page help text | 4.5 | 4.83 pass | **3.67 fail** |
| Error banner | 4.5 | **4.42 fail** | **3.34 fail** |
| Input border on page | 3 | 4.83 pass | 3.67 pass |
| Focus ring on page | 3 | 5.17 pass | **No token** |
| Tooltip (fixed colours) | 4.5 | 10.31 pass | 10.31 pass |

## Must fix before switching on dark

1. **`focus-ring` is missing.** Depending on your build, the ring may disappear, or fall back to the light value. Without a visible ring, keyboard users lose their place (2.4.7). The light value would reach 3.43:1 on the page but only 2.84:1 on a card.
2. **White text on the primary button is too weak**, in both default and hover.
3. **`text-muted` is too dark.** It still has the light theme's value, `grey-500`.
4. **`danger-text` is too dark.** It also still has the light value, `red-600`, so error messages are hard to read.

### Proposed changes to `theme-dark.json`

| Token | Now | Change to | Result |
|---|---|---|---|
| `focus-ring` | missing | `{ref.blue-300}` | 9.84 on page, 8.14 on card |
| `on-action` | `grey-0` | `{ref.grey-900}` | 4.82 on the button |
| `action-hover` | `blue-500` | `{ref.blue-300}` | 9.84 with the new `on-action` |
| `text-muted` | `grey-500` | `{ref.grey-400}` | 6.99 on page, 5.78 on card |
| `danger-text` | `red-600` | `{ref.red-300}` | 8.51 on the banner |

Change `on-action` and `action-hover` together: white text on `blue-300` would be only 1.80:1. This also fixes the hover state, which is currently identical to the default.

**Design choice:** this gives dark text on the blue button. To keep white text, use `blue-600` for `action` and `blue-700` for `action-hover` (5.17 and 6.70). The button then stands out less from the dark background, especially on hover (2.65:1 on the page). I recommend the dark text.

## Fix in the light theme

- **Card date line:** change `text-muted` to `{ref.grey-600}`. That gives 6.87 on cards and 7.56 on the page.
- **Error banner:** the palette has no suitable red between `red-600` and `red-950`. Add a `red-700`, for example `#B91C1C`, and use it for `danger-text`. That gives 5.92 on the banner.

## Not AA contrast failures, but worth fixing

- **The tooltip bypasses the tokens.** It is readable, but it won't change with the theme, and its box is only 1.72:1 against the dark page. Add `tooltip-surface` and `on-tooltip` to both themes.
- **Focus on the primary button needs a gap.** In light, the ring and button are the same blue. With the proposed dark values they are only 2.04:1 apart. Leave about 2 px of page colour between them.
- **Input borders have little margin on cards in dark:** 3.04:1 against a minimum of 3. If inputs appear on cards, use `grey-400` (5.78). In light the same case is fine at 4.39.

## Before release

1. Apply the dark changes, then recheck the pairs in both themes.
2. Make the build fail if a token exists in one theme but not the other.
3. Tab through real screens in dark, including buttons and inputs on cards.
4. Check that the error banner also has an icon or the word "Error", so colour is not the only signal (1.4.1).

**What this does not cover:** I checked the token files and the listed uses, not built screens. The list has no links, text typed in inputs, placeholders, icons, selected or disabled states, or success and warning colours. Passing these pairs is therefore not full AA conformance.

## Two questions

1. Do any of those unlisted cases exist in the product? If so, send me the pairs and I'll check them.
2. Is the light theme already live? If it is, I would ship its two fixes without waiting for dark.
