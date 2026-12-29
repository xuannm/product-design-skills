**Dark cannot go out as it is.** I found ten faults: six only in dark, four that also touch light. Each is a small edit, so Thursday is realistic if they go in before then and someone looks at the real screens in dark.

I checked every reference, compared both themes, and calculated the contrast of every pair in the component list (target for text: 4.5:1).

## Only in dark: these block the release

| # | Token in `theme.dark.json` | Problem | Change to |
|---|---|---|---|
| 1 | `color.surface.sunken` | Points to `color.neutral.850`, which does not exist. Hits the area behind cards, chips and table headers | `{color.neutral.950}` |
| 2 | `color.border.subtle` and `color.border.default` | They point at each other, so neither has a colour. Card dividers and table lines disappear | `{color.neutral.700}` and `{color.neutral.600}` |
| 3 | `color.status.warning.text` | Missing. The warning banner has no text colour of its own | add `{color.amber.200}` (10.19) |
| 4 | `color.status.success.bg` | `{color.green.100}` is a light colour under light text: contrast 1.18, unreadable | `{color.green.900}` (10.24) |
| 5 | `color.action.primary.hover` | `{color.brand.400}` under white text: the label drops to 2.63 on hover | `{color.brand.700}` (7.21) |
| 6 | `color.text.link` | Follows the button colour, too dark on a dark page: 2.81 | `{color.brand.300}` (7.83) |

For no. 6, change only the dark theme. The same alias is fine in light (5.00), and changing `color.brand.600` instead would alter the live buttons.

## Also in light: already live

| # | Where | Problem | Change to | What users of light will notice |
|---|---|---|---|---|
| 7 | `shape.chip-radius`, both themes | Points to `{duration.slow}`, an animation time (320 ms), not a radius | `{radius.full}` | Chips become fully round. They are probably square now |
| 8 | `color.red.700`, core | Holds two different colours: `components` is `#DE5B52` (the same as `red.500`), `hex` is `#A5281F` | `components: [0.6471, 0.1569, 0.1216]` | Depends on which one your build reads. If it is `components`, error text is now at 3.44 and the danger button on hover at 3.67, both too weak |
| 9 | `space.6`, core | 18px, between `space.5` = 20 and `space.7` = 32. Almost certainly meant to be 24 | `24px` | Card padding grows by 6px on every side |
| 10 | Text field, border, error, in `components.csv` | Uses `color.status.warning.border`, so an error looks amber while its message is red | `color.status.danger.border` | The error border turns red |

"Nobody complains" fits these four: they look slightly off, not broken.

## What to say on Thursday

"Dark is not ready today. Six fixes in the dark theme and four shared ones, then a look at the real screens, and it can go."

- **Fix 7, 8 and 10 together with dark**, because they show there too.
- **Decide on 9 separately.** It changes the layout of every live card. If you want no visible change in light now, dark can ship with 18px.
- **Tell the light teams** before 7, 9 and 10 go live, since people will see them.

I applied all ten to a copy and checked again: every reference resolves, both themes have the same names, and all text except disabled is at 4.5:1 or better.

**Looks odd but is fine:**
- `color.surface.raised` and `color.surface.default` are both white in light; dark needs them apart.
- Disabled labels are faint (about 1.9), which the contrast rule allows.
- The primary button is only 2.81 against the dark page, but its label is clear at 5.00.

I only saw the files, so I can't tell what light really shows today for 7 and 8. Look at one chip and one error message in the live product and you will know.
