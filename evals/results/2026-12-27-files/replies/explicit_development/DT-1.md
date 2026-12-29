**Not ready yet.** Nine things need fixing first. All are small edits, but three would break or leave gaps in the CSS, and four make text hard or impossible to read in dark. Light is close to fine, which is why this is easy to miss.

I checked every reference, compared the two themes name by name, and calculated the contrast of every text and background pair in the list. The target is 4.5:1 for text.

## 1. Fix first: the CSS will have holes

| Token | Problem | Change | Theme |
|---|---|---|---|
| `color.surface.sheet` | The Sheet background uses it, but it exists in no file | In `components.csv`, use `color.surface.raised` | both |
| `font.size.sm` | Written as the text `"14px"`; every other size is a value plus a unit. `typography.label` depends on it, so the conversion may fail or skip it | `{ "value": 14, "unit": "px" }` | both |
| `color.status.info.border`, `color.status.success.border` | Only in light. No listed component uses them yet, but in dark they would be undefined or keep the light value | Add to dark: `{color.blue.400}` and `{color.green.400}`, the same step warning and danger use | dark |

## 2. Fix next: hard or impossible to read in dark

| Where | Problem | Change | Dark contrast |
|---|---|---|---|
| Chip, `sits_on` | `color.neutral.50` is a core colour and never switches: near-white text on the same near-white | `color.surface.sunken` | 1.00 → 16.12 |
| Banner success, text | `color.green.700` is a core colour: dark green on dark green | `color.status.success.text` | 1.96 → 10.24 |
| Link, label | Fixed value `#2E7D5B` | `color.text.link` | 2.81 → 7.79 |
| `color.text.muted` in the dark theme | `{color.neutral.400}` is too weak on cards (Card meta text) | `{color.neutral.300}` | 3.89 → 5.72 |

The first three are errors in the component list, not in the themes. In light, the Chip and the banner stay identical and the link moves by a shade nobody will notice (`#2E7D5B` to `#287D55`).

## 3. Settle before the names are in code

- **Table, cell padding:** `15px` is not a token. Use `space.4` (16px), unless 15 was deliberate.
- **`space.cardGap` (18px) and `radius.Card_Small` (6px):** they break your naming pattern, and no listed component uses them. Delete them if nobody needs them. Otherwise rename them now to `space.card-gap` and `radius.card-small`; after the build, a rename is a breaking change.

## Questions the developer will ask

- **Which text style goes where?** The `typography.*` tokens exist, but no row in the list uses one.
- **What does a pressed danger button look like?** There is no `color.action.danger.pressed`, while primary and secondary both have a pressed colour.

## Leave as it is

- `color.surface.default` and `color.surface.raised` are both white in light. They differ in dark, so keep both.
- Disabled button text is low in contrast (about 1.9). Disabled controls are exempt from the contrast rule.

I applied the fixes from sections 1 and 2, plus `space.4`, to a copy and checked again: every reference resolves, both themes have the same names, and all text except disabled reaches at least 4.5:1. **Once these are in and the two questions are answered, it can go to the developer.** I only had the files, so look at one real screen in dark before release.
