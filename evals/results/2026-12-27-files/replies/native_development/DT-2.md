**For Thursday: dark can't go out as it is.** Six things are wrong in dark only, and four more affect both themes, which means they are already in your live light theme. All ten are small edits. Once nine of them are in (all but number 8) and someone has looked through the real screens in dark, it can go out.

I followed every reference, compared the two themes and calculated the contrast for each pair in the component list. I only had the files, not the running product.

## Dark only: all six block the release

| # | Token (dark theme) | Problem | Fix |
|---|---|---|---|
| 1 | `color.surface.sunken` | Points to `color.neutral.850`, which doesn't exist. Hits the chip, the table header and the area behind cards. | `{color.neutral.950}` |
| 2 | `color.border.subtle` and `color.border.default` | They point to each other, so neither has a colour. Card dividers and table lines disappear, or the build fails. | `{color.neutral.700}` and `{color.neutral.600}` |
| 3 | `color.status.warning.text` | Missing in dark. The warning banner has no text colour of its own. | Add `{color.amber.200}` (contrast 10.19) |
| 4 | `color.status.success.bg` | Points to `color.green.100`, a light green, under light green text. Contrast **1.18**, unreadable. | `{color.green.900}` (10.24) |
| 5 | `color.action.primary.hover` | Points to `color.brand.400`. White label on it: **2.63**. The button becomes unreadable when you point at it. | `{color.brand.700}` (7.21) |
| 6 | `color.text.link` | Uses the button colour. On the dark page: **2.81**, where 4.5 is needed. Fine in light (5.00). | `{color.brand.300}` (7.83 on the page, 5.68 on cards) |

## Both themes: light is affected too

| # | Token | Problem | Fix |
|---|---|---|---|
| 7 | `shape.chip-radius` | Points to `duration.slow`, an animation time of 320 ms, in both theme files. | `{radius.full}` in both |
| 8 | `space.6` | It is 18px, but sits between `space.5` (20) and `space.7` (32). Almost certainly meant to be 24. It is the card padding. | 24px, see the note below |
| 9 | `color.red.700` | Holds two different colours: the `components` numbers give `#DE5B52` (the same as `red.500`), the `hex` says `#A5281F`. Which one you get depends on the tool. | Set `components` to `[0.6471, 0.1569, 0.1216]` |
| 10 | Text field, border, error (`components.csv`) | Uses `color.status.warning.border`, so an error gets an amber border with a red message. | `color.status.danger.border` |

**Why nobody complained about light:** these four fail quietly. Depending on the build, a 320 ms radius may be ignored or become a large round number that looks right. Card padding of 18px just looks a bit tight.

Number 9 could matter more. In light, `color.red.700` is the text of error messages and the danger banner. If your build reads `components`, that text has a contrast of 3.44 instead of 6.74. It also colours the danger button on hover in both themes (3.67 instead of 7.18).

**Before you touch light:**

- Look at what the live product shows today for 7, 9 and 10. Someone may have corrected them by hand in the code.
- Changing `space.6` makes every card in light 6px roomier on each side. It's right, but visible, so release it on purpose and check tight layouts. It doesn't have to hold up dark.

## Look at these on a real dark screen

They are not errors in the files:

- The primary button stands out only weakly from the dark page (2.81) and gets darker on hover. Its label is readable, so this is a matter of taste.
- `shadow.high` has the same colour as the dark page, so the sheet's shadow won't show there. Only its lighter background sets it apart.

I tried fixes 1 to 7 and 10 on a copy. Every reference then resolves, both themes have the same names, and all text pairs in the list reach 4.5, except the disabled button label, which is exempt.

**What you can say on Thursday:** "Dark is not ready today. We found six faults in dark and four that are also in light. All have a known fix. Dark goes out once 1 to 7, 9 and 10 are in and we've checked the screens. The card padding follows as its own change."
