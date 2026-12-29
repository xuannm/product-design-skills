**Fix the pre-ticked consent box first.** "Send me offers and share my data with partners" is already on, so someone who skims the form hands their data to third parties without deciding to. It also ties two different choices to one tick.

Change it to two separate boxes, both unticked: "Email me offers" and "Share my data with partners", with a link saying who the partners are. If you don't need partner sharing, drop it. Ask legal to check this one, because consent rules vary by market.

## Then, in this order

All of these are major: each one can slow or stop a sign-up.

| # | Problem | Fix |
|---|---|---|
| 2 | **The password error explains nothing.** The field has a red border and no message. People can't tell what is wrong, and some won't notice the colour. | Put an icon and a message under the field, such as "Use at least 8 characters" (use your real rule). Show the rule before people type, too. |
| 3 | **Submit looks disabled.** White on pale blue is 1.8:1; active button text this size needs 4.5:1. | Use the blue from your checkbox, `#2563EB`, which gives 5.2:1 with white. Rename the button "Create account". If it really is disabled here, keep it active and show what's missing on tap. |
| 4 | **Reset looks identical to Submit and sits 12 px away.** One wrong tap could wipe the form. | Remove Reset and make the main button full width. |
| 5 | **The fields have no labels, only placeholders.** The hint normally disappears once people type, so they can't check their entries. The hints are also very faint, at about 1.7:1. | Put a visible label above each field. Darken any remaining hint text to `#6B7280` (4.8:1). |
| 6 | **Phone and date of birth are asked for with no reason given.** Each extra personal question gives people a reason to leave. | Remove them, or ask later when needed. If one is required now, say why beside the field and show the date format. |

## Smaller fixes

- **Faint small text:** the consent and terms lines are about 2.5:1, and the subtitle is fainter still. `#6B7280` works for all three.
- **Links:** "terms" and "Sign in" don't look tappable. Style them as links, and give "Sign in" a tap area at least 44 pt high.
- **"Join 2 million happy users today!":** keep the number only if you can back it up. "Happy" is a separate claim, so I'd cut it.

**Keep** the clear title, the single-column layout, the 48 px high fields and the visible route to sign in.

## Two questions that could change the order

1. Do you need phone or date of birth at sign-up, for example for an age check or security codes? If so, they stay, with a reason beside them.
2. Is the red password field a real error state, or just the selected field? If it's selection, use blue, because red reads as an error.

I reviewed one static image, treating it as a mobile app at actual size. Contrast is measured from its pixels, so figures marked "about" are approximate. I couldn't check what happens on tap, the keyboard, screen readers or the loading and success states. The order is my judgement, so watch a few people sign up before you treat it as settled.
