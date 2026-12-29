**No, not yet.** The dark theme fails WCAG 2.2 AA on 5 of the 8 themed pairs in `components.md`, and `focus-ring` has no dark value. All of it can be fixed in `theme-dark.json` with colours you already have, so next week is realistic if you make the changes below and retest.

I resolved every token to its hex value and calculated the contrast ratios. I haven't seen the rendered UI.

## Dark theme results

| Component | Pair | Ratio | Needs | Result |
|---|---|---|---|---|
| Button, primary | on-action / action | 3.68 | 4.5 | **Fail** |
| Button, primary, hover | on-action / action-hover | 3.68 | 4.5 | **Fail** |
| Card | text / surface-raised | 13.34 | 4.5 | Pass |
| Card, date line | text-muted / surface-raised | 3.04 | 4.5 | **Fail** |
| Page, help text | text-muted / surface | 3.67 | 4.5 | **Fail** |
| Error banner | danger-text / danger-surface | 3.34 | 4.5 | **Fail** |
| Input, border | border-input / surface | 3.67 | 3.0 | Pass |
| Keyboard focus | focus-ring / surface | none | 3.0 | **Token missing** |
| Tooltip | #FFFFFF / #374151 | 10.31 | 4.5 | Pass, but hard-coded |

Text needs 4.5:1 (criterion 1.4.3) because 14 and 16 px regular don't count as large text. Borders and focus rings need 3:1 (1.4.11).

## Fix before launch

Change these five values in `theme-dark.json`:

| Token | Now | Change to | New ratio |
|---|---|---|---|
| `focus-ring` | missing | `{ref.blue-300}` | 9.84 on surface, 8.14 on surface-raised |
| `on-action` | grey-0 | `{ref.grey-900}` | 4.82 on the button |
| `action-hover` | blue-500 | `{ref.blue-300}` | 9.84 with the new on-action |
| `text-muted` | grey-500 | `{ref.grey-400}` | 6.99 on surface, 5.78 on surface-raised |
| `danger-text` | red-600 | `{ref.red-300}` | 8.51 |

- **Focus ring:** this is the most serious gap. Depending on how your build handles a missing token, keyboard users may see no ring at all (2.4.7), or the light blue-600 may carry over. That gives 3.43 on the page but only 2.84 on cards, which fails. Leave a gap between the ring and the button, because the ring and the hover fill would both be blue-300.
- **Hover:** `action` and `action-hover` are both blue-500 today, so hovering changes nothing. That isn't an AA failure in itself, but it looks like an oversight. The change above fixes it.

**Your decision: dark or white button labels?** I recommend the dark label above, because the button also stands out well from the page (4.82). To keep white labels, leave `on-action` as it is and use blue-600 for `action` and blue-700 for `action-hover`. The labels then pass at 5.17 and 6.70, but the button is dimmer against the page (3.43, and 2.65 on hover).

## The light theme has two failures too

These are separate from the dark launch, but they miss the same target:

| Component | Ratio | Suggested fix |
|---|---|---|
| Card, date line | 4.39 | `text-muted` to grey-600: 6.87 on cards, 7.56 on the page |
| Error banner | 4.41 | A darker red such as `#B91C1C`: 5.91. This needs a new reference colour |

## Can follow later

**Tooltip:** it uses fixed hex values, so it won't change with the theme. The text is readable, but its background is close to dark cards (1.42), so its edge may be hard to see. Give it its own tokens, and consider a border.

## Check before you switch it on

1. Tab through every control in the dark theme, on both the page and cards.
2. Check what the table doesn't list: links, placeholder text, disabled, pressed and selected states, input error borders, icons, charts, logos and shadows. **Do any of these use tokens or hard-coded colours?**
3. Make sure the error banner doesn't rely on red alone. Its background barely differs from the page (1.10), so it needs an icon or clear wording.
4. Add a build check that both themes define the same tokens and that each listed pair meets its ratio. It would have caught the missing `focus-ring`.

Passing these contrast checks doesn't make the whole product AA compliant; it covers only the colour pairs listed here.
