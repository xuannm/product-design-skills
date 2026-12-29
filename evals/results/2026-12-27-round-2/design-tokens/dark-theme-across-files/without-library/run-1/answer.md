**No, the dark tokens are not ready.** Five of the eight token pairs in your component list fail WCAG 2.2 AA in dark, and a sixth, keyboard focus, can't be checked because its token is missing. Four small groups of token edits fix all of this using colours you already have, so next week is realistic if you also check the result in the build.

I resolved every token to its hex value and calculated the contrast for each row in `components.md`.

## Dark theme results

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

## Fix before launch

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

## The light theme also has two failures

These don't block dark, but they miss your AA target, and they are live now if the light theme is.

| Component | Ratio | Needs | Fix |
|---|---|---|---|
| Card, date line | 4.39 | 4.5 | `text-muted` → `{ref.grey-600}`: 6.87 on cards, 7.56 on the page |
| Error banner | 4.42 | 4.5 | Add a darker red, such as `#B91C1C`, to `reference.json` for `danger-text`: 5.92 on the banner |

## Can follow later

- **Tooltip:** replace the hard-coded colours with tokens, such as `tooltip-surface` and `on-tooltip`. The text is readable, but the tooltip won't respond to the theme and barely stands out from a dark card (1.42). That isn't an AA text failure, but a border would help.
- **Missing-token check:** add a build check that both themes have the same token names. It would have caught `focus-ring`.

## Check in the build

The tokens alone can't confirm AA. Before switching on, check:

1. **Focus ring on the primary button:** leave a gap of about 2 px between them. Without it, the ring against the button is only 2.87 in dark, and in light the two are the same blue.
2. **States not in your list:** disabled, placeholder, selected, input error, links, and inputs or focus on cards.
3. **Things outside the tokens:** icons, logos, shadows, charts and images on dark backgrounds.

## Two questions for you

1. Is `action` used anywhere besides button backgrounds? This decides which button fix to use.
2. Does the dark theme load on top of light, or replace it? This tells us what the missing focus ring does today.
