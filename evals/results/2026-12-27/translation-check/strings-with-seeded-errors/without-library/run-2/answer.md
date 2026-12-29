**Not ready to release.** Five things must be fixed first: one placeholder that is still "TBD", two broken variables and two German strings over the limit. The distance string and the plurals also need a decision.

I checked all 8 strings in DE, FR and AR for missing text, variables, length against `MaxChars`, terminology, units and plurals. The Arabic and the suggested translations need a native speaker's review.

## Fix before release

| # | String | Lang | Problem | Fix |
|---|---|---|---|---|
| 1 | `btn_cancel` | FR | The text is "TBD", so users would see that on the button. | `Annuler` (7/12) |
| 2 | `lbl_items` | DE | Uses `%s`; the English, French and Arabic use `%d`. Depending on the platform, this can show a wrong value or crash. | `%d Artikel im Warenkorb` |
| 3 | `msg_welcome` | FR | `{name}` is missing, so French users are not greeted by name. | `Bon retour, {name} !` |
| 4 | `btn_pay` | DE | 31 characters, limit 12. **Do not simply shorten it**; see below. | Decision needed |
| 5 | `lbl_cart_title` | DE | 17 characters, limit 16. It also says "Einkaufswagen" where the other strings say "Warenkorb". | `Ihr Warenkorb` (13/16) |

### `btn_pay` in German: check with legal
"Jetzt kostenpflichtig bestellen" ("order now with obligation to pay") looks like deliberate legal wording. For online consumer orders, German law (§ 312j BGB) requires the final order button to state clearly that the order costs money.

- **If this button places the order:** keep the wording and give the button more room, by raising the limit or allowing two lines. If it must stay at 12 characters, ask legal about `Jetzt kaufen` (exactly 12).
- **If the order is already placed and this only starts payment:** `Jetzt zahlen` (exactly 12) matches the English.

If it does place the order, have legal check the French `Payer` too, because the same EU rule applies there.

## Decide before release

**`lbl_distance`: miles in all three languages.** Users in Germany, France and most Arabic-speaking countries expect kilometres. The "5" is also fixed text, so every user would see the same distance unless this is only sample copy. Ideally, the app supplies the converted number and unit through a variable. If the text really is fixed, 5 miles is about 8 km:
- DE: `8 km entfernt`
- FR: `À 8 km`
- AR: `على بعد 8 كم`

**`lbl_items`: one form for every number.** This gives wrong grammar for some counts:
- **EN and FR:** "1 items" and "1 articles" are wrong. French also uses the singular for 0.
- **DE:** no problem, because "Artikel" is the same in both forms.
- **AR:** `عناصر` is right for 3–10, but not for 1, 2 or 11, for example.

The proper fix is plural forms in the app. If that cannot make this release, a label with the number last avoids most of the problem, for example `العناصر في سلتك: %d` in Arabic.

## Smaller points

- **`lbl_items`, FR:** it fits up to 999 items. A 4-digit number goes over the limit of 30.
- **`msg_welcome`:** long names can exceed 40 characters. The German leaves the least room, 20 characters for the name. Decide whether to cut or wrap.
- **`msg_welcome`, FR:** use a non-breaking space before "!", so it cannot wrap onto a line alone.
- **`msg_welcome`, AR:** test with a name in Latin letters, such as "Anna", to check that the comma and "!" stay in the right place.

`lbl_total` and `lbl_cart` have no problems. "Total" is correct French, not a missed translation.

## Not checked

Without a design file, I could not check whether text fits on screen, wraps or is cut off, or whether the Arabic layout is mirrored correctly. `MaxChars` counts characters, not width, so passing it does not prove that a string fits.

## Questions for you

1. Does `btn_pay` place the order, or only start payment for an existing one?
2. Is "5 miles" sample text, or is it what the app will show?
3. Does your app support plural forms?

With those answers, I can prepare a corrected CSV.
