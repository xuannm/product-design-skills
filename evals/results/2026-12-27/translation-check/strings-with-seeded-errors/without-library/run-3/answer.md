# Translation check: `strings.csv` (DE, FR, AR)

**Not ready for release.** Five strings need a fix first, and the distance string needs a decision from you. I checked all 8 strings in the 3 languages (24 translations).

## Fix before release

| # | String | Language | Problem | Suggested fix |
|---|---|---|---|---|
| 1 | `lbl_items` | DE | The placeholder is `%s`, but the English has `%d`. Depending on the platform, this can crash or show a wrong value. | `%d Artikel im Warenkorb` (23/30) |
| 2 | `btn_cancel` | FR | The text is still `TBD`, so French users would see "TBD" on the button. | `Annuler` (7/12) |
| 3 | `btn_pay` | DE | 31 characters, limit 12. It will be cut off or break the button. | See "German pay button" below |
| 4 | `msg_welcome` | FR | `{name}` is missing, so French users are not greeted by name. | `Bon retour, {name} !` (20/40), with a non-breaking space before `!` |
| 5 | `lbl_cart_title` | DE | 17 characters, limit 16. It also says "Einkaufswagen", while the other German strings say "Warenkorb". | `Ihr Warenkorb` (13/16) fixes both |

### German pay button

Do not shorten this one on length alone. If the button places the order, German law (§ 312j BGB) requires its label to make the obligation to pay clear. The long wording may be deliberate.

- **The button places an order for goods:** `Jetzt kaufen` (12/12) fits exactly and is a widely used label. Ask legal to confirm it.
- **The order is already placed and this only pays for it:** `Bezahlen` (8/12).
- **Legal wants the long wording:** the button must allow at least 31 characters, for example by using two lines.

France has a similar rule. If this button places the order, ask legal to confirm `Payer` too.

## Decide before release

**`lbl_distance`, all languages: "5 miles" is typed into the text.**

- If this is a live value, every user will see 5. Use a placeholder such as `{distance}`.
- Germany, France and most Arabic-speaking countries use kilometres. Ideally, code converts and formats the number and unit for each region, and the strings become `{distance} entfernt`, `À {distance}` and `على بعد {distance}`.
- If you keep miles, the German should say `5 Meilen entfernt` (17/20), because "miles" is still in English.

## Check with your developers

- **Plurals in `lbl_items`:** there is only one form per language.
  - Arabic is the main problem. `عناصر` is right for 3 to 10 items, but 1, 2, and 11 or more need other forms. For example, 11 to 99 needs `%d عنصرًا في سلتك`.
  - English and French are wrong for 1 item ("1 items", "1 articles"). French also uses the singular for 0.
  - German is fine, because "Artikel" does not change.
- **Long names in `msg_welcome`:** the 40-character limit leaves about 20 characters for the name in German, 24 in Arabic and 26 in the corrected French. Decide what happens to longer names.
- **French `lbl_items`:** it fits up to 999 items. From 1,000 it goes over 30 characters.
- **Arabic layout:** test `{name}` with a Latin name and `%d` with real numbers on a right-to-left screen, so that the order and punctuation display correctly.

## No problems found

- `lbl_total` and `lbl_cart` in all three languages
- `btn_cancel` in DE and AR
- `lbl_cart_title` in FR and AR
- `btn_pay` in AR
- `msg_welcome` in DE and AR (placeholder and length)

There are no empty cells, and no translation other than the two German ones is over its limit.

## Not checked

- **Fit on screen.** There is no Figma file, so I only compared character counts with `MaxChars`. A text within its limit can still overflow, depending on the font and the width of the box.
- **Context.** The file does not say where each string appears, so I judged the wording on its own.
- **Native review.** Have a native speaker approve the new wording, especially the Arabic.

## Questions for you

1. Does `btn_pay` place the order, or pay for an order that already exists?
2. Is "5 miles" a live value, and should these markets see kilometres?
3. Does your string system support plural forms?

If you answer 1 and 2, I can give you the final text for every string that needs a change.
