**For Thursday: dark can't go out as it is, but it is a short list.** I found ten problems: six only in dark, four that also touch light. The six dark ones are small edits in `theme.dark.json`. I applied all ten fixes to a copy: every reference resolves, and all text that isn't disabled reaches 4.5:1 in both themes.

A fair answer for Thursday: "Yes, once these are in and we have seen it on real screens."

## Dark only: must be fixed before release

| # | Token in `theme.dark.json` | What is wrong | Change to |
|---|---|---|---|
| 1 | `color.surface.sunken` | Points to `color.neutral.850`, which doesn't exist. Hits the chip, the table header and the area behind cards | `{color.neutral.950}` |
| 2 | `color.border.subtle` and `color.border.default` | They point at each other, so neither has a colour. Card dividers and table lines disappear, or the build fails | `{color.neutral.700}` and `{color.neutral.600}` |
| 3 | `color.status.warning.text` | Missing; light has it. The warning banner has no text colour of its own | Add `{color.amber.200}` (10.2:1) |
| 4 | `color.status.success.bg` | Set to the light `{color.green.100}` under light green text: **1.2:1, unreadable** | `{color.green.900}` (10.2:1) |
| 5 | `color.action.primary.hover` | `{color.brand.400}` under a white label: 2.6:1. The button text fades when you point at it | `{color.brand.700}` (7.2:1), as in light |
| 6 | `color.text.link` | Follows the button colour, which is too dark for text on a dark page: 2.8:1 | `{color.brand.300}` (7.8:1) |

The replacements in 1 and 2 are my choice, following the steps light uses. The files don't say what he intended.

## Also touches light

| # | Where | What is wrong | Change to | What happens in light |
|---|---|---|---|---|
| 7 | `shape.chip-radius`, both themes | Points to `{duration.slow}`, an animation time (320 ms), not a corner size | `{radius.full}` | Browsers ignore such a value, so chips probably have square corners today. They will turn round |
| 8 | `color.red.700`, core | Holds two different colours: `hex` says #A5281F, `components` says #DE5B52 (the value of `red.500`) | `components` `[0.6471, 0.1569, 0.1216]` | Depends on which one your build reads. If it is `components`, error text is now 3.4:1 and the label on a hovered danger button 3.7:1. Both are too weak, and both get fixed |
| 9 | `space.6`, core | 18px, between `space.5` (20) and `space.7` (32). Almost certainly meant to be 24 | 24px | **Every card gets 6px more padding on each side.** This is the one visible layout change |
| 10 | `components.csv`, Text field border, error | Uses `color.status.warning.border` (amber), while the message below it is red | `color.status.danger.border` | The error border turns from amber to red |

"Nobody complains" fits with these: each one looks like a slightly odd design, not like a fault.

## What to decide
**Number 9 is the only real decision.** Light has presumably looked like this for a year. You can release dark without it and change the padding later, with a look at the card screens. Numbers 7, 8 and 10 are safe to do now, but tell whoever looks after light, because people may notice.

## Check before you say yes
- **See what is live in light:** chip corners, error text colour, card padding. I only have the files, so I can't tell which of these the build has already worked around.
- **Look at the primary button in dark.** Its label is fine (5.0:1), but the purple shape is weak against the page (2.8:1), and 1.9:1 on hover after fix 5. Not a fault in the tokens, but judge it by eye.
- **Missing in both themes:** there is no pressed or disabled colour for the danger button, and no disabled background for the secondary one. This doesn't block dark if light already lives without them.
