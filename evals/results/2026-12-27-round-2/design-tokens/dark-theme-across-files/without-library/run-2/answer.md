**No, the dark theme isn't ready.** Five of the eight pairs that use tokens in your component list fail WCAG 2.2 AA, and the focus ring has no dark token at all. The fix is small: five token values, all using colours you already have. Next week is realistic if you make those changes and then check them on real screens.

I calculated contrast from the hex values in your files. I haven't seen the built UI.

## Dark theme results

AA needs 4.5:1 for text at these sizes (SC 1.4.3) and 3:1 for input borders and focus indicators (SC 1.4.11).

| Component | Pair | Ratio | Needs | Result |
|---|---|---|---|---|
| Button, primary | on-action / action | 3.68 | 4.5 | **Fail** |
| Button, primary, hover | on-action / action-hover | 3.68 | 4.5 | **Fail** |
| Card | text / surface-raised | 13.34 | 4.5 | Pass |
| Card, date line | text-muted / surface-raised | 3.04 | 4.5 | **Fail** |
| Page, help text | text-muted / surface | 3.67 | 4.5 | **Fail** |
| Error banner | danger-text / danger-surface | 3.34 | 4.5 | **Fail** |
| Input, border | border-input / surface | 3.67 | 3 | Pass |
| Keyboard focus | focus-ring / surface | none | 3 | **Blocker: token missing** |
| Tooltip | #FFFFFF / #374151 (hard-coded) | 10.31 | 4.5 | Pass, but see below |

## Fix before launch

Change these in `theme-dark.json`:

| Token | Now | Change to | New ratio |
|---|---|---|---|
| `focus-ring` | missing | `{ref.blue-300}` | 9.84 on surface, 8.14 on surface-raised |
| `action` | blue-500 | `{ref.blue-600}` | 5.17 with white label |
| `action-hover` | blue-500 | `{ref.blue-700}` | 6.70 with white label |
| `text-muted` | grey-500 | `{ref.grey-400}` | 6.99 on surface, 5.78 on surface-raised |
| `danger-text` | red-600 | `{ref.red-300}` | 8.51 on danger-surface |

- **Focus ring:** what happens today depends on your build. The ring may vanish, which would also fail SC 2.4.7, or it may fall back to the light value. That fallback (blue-600) gets 3.43 on `surface` but only 2.84 on `surface-raised`, so it would fail on cards.
- **Focus ring on buttons:** blue-300 against the new blue-600 button is 2.87. Leave a gap, such as 2 px, so the ring sits against the page and not the button edge.
- **Hover:** `action` and `action-hover` are currently identical, so hover shows no colour change. That isn't an AA failure in itself, but it looks like an oversight. The change above fixes it.
- **Links:** don't use the new `action` for link text. Blue-600 on the dark surface is only 3.43. If you have links, add a separate `link` token; blue-300 would work.

## Light theme: two existing failures

These are probably live already. They don't block dark mode, but you don't meet AA until they are fixed.

| Component | Ratio | Fix |
|---|---|---|
| Card, date line (text-muted / surface-raised) | 4.39 | Set `text-muted` to `{ref.grey-600}`: 6.87 on cards, 7.56 on the page |
| Error banner (danger-text / danger-surface) | 4.42 | Add a darker red to the reference file. For example, `#B91C1C` gives 5.91 |

## Lower priority: tooltip

The tooltip's colours are hard-coded, so it won't change with the theme. Its text is readable in both, but its background is only 1.72 against the dark page and 1.42 against dark cards, so its edge may be hard to see. That isn't an AA text failure. Move it to tokens (`tooltip-surface`, `on-tooltip`) and consider a border in dark mode.

## Before you switch it on

1. Apply the five dark changes and recalculate the pairs.
2. Make the build fail if a token exists in one theme but not the other. That would have caught `focus-ring`.
3. Tab through real screens in dark mode, including controls on cards.
4. Check what the component list doesn't cover: links, placeholders, input error states, selected states, icons, charts, logos and shadows. I can't call those ready from these files.

**One question:** do inputs ever sit on cards? The dark border passes there, but only just (3.04). In light mode it's 4.39, so that's fine.
