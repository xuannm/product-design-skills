**Dark can't go out with the files as they are.** Three dark tokens lead nowhere and three more make text hard or impossible to read. All of these are one-line fixes, so Thursday can be "yes, once these are in and we have looked at the screens".

I found ten problems: **six only in dark, four that also touch light.** I resolved every token in both themes and measured every colour pair in the component list.

## Only in dark: all six block the release

| # | Token in the dark file | Problem | Change to |
|---|---|---|---|
| 1 | `color.surface.sunken` | Points to `color.neutral.850`, which doesn't exist. Hits the area behind cards, chips and the table header | `{color.neutral.950}` |
| 2 | `color.border.subtle` and `color.border.default` | Point at each other, so neither has a colour. Hits card dividers and table lines | `{color.neutral.700}` and `{color.neutral.600}` |
| 3 | `color.status.warning.text` | Missing. The warning banner has no text colour | Add `{color.amber.200}` (10.2) |
| 4 | `color.status.success.bg` | Uses the pale `color.green.100` under pale text: contrast **1.18**, unreadable | `{color.green.900}` (10.2) |
| 5 | `color.action.primary.hover` | Turns lighter under a white label: 2.63 | `{color.brand.700}`, as in light (7.2) |
| 6 | `color.text.link` | Follows the button colour, too dark on a dark page: 2.81 | `{color.brand.300}` (7.8) |

Normal text needs 4.5 (WCAG 2.2 AA). For 6, change only the dark file; the same link is fine in light (5.00).

## Also in light, which is live

| # | Where | Problem | Change to |
|---|---|---|---|
| 7 | Core: `color.red.700` | **Two colours in one token.** The `components` numbers give `#DE5B52` (the same as `color.red.500`); the `hex` says `#A5281F`. What people see depends on which one your export reads | Set `components` to `[0.6471, 0.1569, 0.1216]` to match the hex |
| 8 | Both themes: `shape.chip-radius` | Points to `duration.slow`, a time (320 ms), not a radius. Chips probably come out square, or the export fails | `{radius.full}` |
| 9 | Core: `space.6` | 18px, between `space.5` (20) and `space.7` (32). Almost certainly meant to be 24. It is the card padding | `24px`, after the check below |
| 10 | List: Text field, border, error | Uses `color.status.warning.border`, so errors get an amber border with a red message | `color.status.danger.border` |

**Number 7 matters most here.** If your export reads the numbers, these are too weak today:

- Danger button on hover, both themes: 3.67
- Error message and danger banner text, light only: 3.44

With the hex they are 7.18 and 6.74. **It blocks dark too**, because of the danger button.

## "Nobody complains" about light

That doesn't clear 7–10. The live code may have the right values typed in by hand, or people may simply not have reported it. Look at four things in the live app:

1. Danger button on hover: does it get darker (right) or lighter (wrong)?
2. Chips: round or square?
3. Card padding: 24 or 18?
4. Text field with an error: red or amber border?

Where live is already right, correcting the file changes nothing for users. Where it is wrong, the fix will be visible. Number 9 needs the most care: if live really is 18, going to 24 shifts every card, so release it as a planned change.

## What to say on Thursday

> Dark is not ready as delivered. Seven fixes are required, 1 to 7, each a small file change; number 7 also corrects light. After that we check the screens and it can go. Three more, 8 to 10, affect both themes; we are checking what is live before we change them.

If the export stops on number 8, that one becomes required too.

## Checked and fine

- With all ten fixed, every token resolves and all active text reaches at least 4.67 in light and 4.98 in dark.
- Disabled button labels are faint in both themes (about 1.9). They have no required minimum.
- `color.text.on-action` and `color.text.on-danger` are both white on purpose, as far as I can tell. Don't merge them.

**What the files can't show:** real screens, images and icons on dark, whether shadows still separate layers there, and states missing from the list (for example, there is no pressed state for the danger button). Walk through the main screens in dark before you say yes.

*You didn't name the industry, so no industry-specific rules were applied. If Osier serves a regulated field such as health or finance, have a specialist check that part.*
