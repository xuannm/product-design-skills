**Not ready to release.** Five strings need fixing first: `lbl_items`, `msg_welcome`, `btn_cancel`, `btn_pay` and `lbl_cart_title`. A sixth, `lbl_distance`, needs a decision from you.

I checked all 8 strings in DE, FR and AR for missing text, placeholders, length against MaxChars, terminology, plurals and units.

## Fix before release

| # | String | Lang | Problem | Fix |
|---|---|---|---|---|
| 1 | `lbl_items` | DE | The placeholder is `%s`, but EN, FR and AR use `%d`. Depending on the platform, this can crash or show a wrong value. | `%d Artikel im Warenkorb` (23/30) |
| 2 | `lbl_items` | AR | There is one form for every count. `عناصر` is only right for 3–10, so 1, 2, 11 and 100 items read as wrong grammar. | Add plural forms (see below) |
| 3 | `msg_welcome` | FR | `{name}` is missing, so French users never see their name. | `Bon retour, {name} !` (20/40), with a non-breaking space before `!` |
| 4 | `btn_cancel` | FR | The text is still `TBD`, and users would see it. | `Annuler` (7/12) |
| 5 | `btn_pay` | DE | 31 characters against a limit of 12, so it will be cut off or break the button. | Depends on what the button does (see below) |
| 6 | `lbl_cart_title` | DE | 17 characters against a limit of 16. It also says "Einkaufswagen" where the other strings say "Warenkorb". | `Ihr Warenkorb` (13/16) fixes both |

### `btn_pay` in German: don't just shorten it
The long text looks deliberate. In Germany, a button that places a paid consumer order must clearly state the obligation to pay (§ 312j BGB).

- **If the button places the order:** use `Jetzt kaufen` (12/12), or widen the button and keep the long text. `Jetzt kaufen` is commonly used for this, but have legal confirm it.
- **If the order already exists and this only pays for it:** `Jetzt zahlen` (12/12) or `Bezahlen` (8/12).

France has a similar rule. If the button places the order, ask legal about `Payer` too.

### `lbl_items`: plural forms
This needs plural support in the code, not only new text. Suggested Arabic, for a native speaker to confirm:

| Form | Example counts | Text |
|---|---|---|
| zero | 0 | `سلتك فارغة` |
| one | 1 | `عنصر واحد في سلتك` |
| two | 2 | `عنصران في سلتك` |
| few | 3–10 | `%d عناصر في سلتك` |
| many | 11–99 | `%d عنصرًا في سلتك` |
| other | 100 | `%d عنصر في سلتك` |

- **FR** needs a singular for 0 and 1: `%d article dans votre panier`.
- **EN** has the same fault: "1 items in your basket".
- **DE** is fine, because "Artikel" is the same in both forms.
- **If plurals can't be added in time,** a label such as `السلة: %d` avoids the grammar problem in Arabic.

## Decide before release

**`lbl_distance`, all languages.** Two problems:

- **Unit:** Germany, France and most Arabic-speaking markets use kilometres. The translations are correct as language, but the unit is wrong for those users.
- **Fixed number:** "5" is written into the text. If this is a live distance, every user will see 5. Use placeholders for the value and unit, and convert the value in code.

If the distance really is fixed, 5 miles is about 8 km: `8 km entfernt`, `À 8 km`, `على بعد 8 كم`.

## Smaller points

- **`lbl_items` FR is tight:** it is 29/30 with `%d` counted as two characters. It reaches 30 at three digits and goes over at four.
- **`msg_welcome` with long names:** the fixed text leaves about 20 characters for the name in DE, 26 in the corrected FR and 24 in AR. Decide how longer names wrap or shorten.
- **`msg_welcome` AR:** a Latin-script name inside Arabic text can push the `!` to the wrong side. Isolate the name's text direction in code and test with a name like "Anna".

## No problems found
`lbl_total` and `lbl_cart` are fine in all three languages. So are `btn_pay` AR, `btn_cancel` DE and AR, `msg_welcome` DE and `lbl_cart_title` FR and AR.

## Not checked
- **Fit on screen:** without a design, I could only count characters. A string within its limit can still overflow, depending on font and button width.
- **Arabic layout:** mirroring, alignment and font rendering need a build or screenshots.
- **Native review:** a native speaker should approve the new wording, Arabic above all.

## Questions for you
1. Does `btn_pay` place the order, or pay for an existing one?
2. Is the distance in `lbl_distance` live or fixed?
3. Does your string format support plural forms?

I haven't changed the CSV. Once you answer these, I can prepare a corrected version.
