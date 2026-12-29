# Translation check: strings.csv (DE, FR, AR)

**Not ready to release.** I found 1 critical and 6 major issues, in 6 of the 8 strings. Only `lbl_total` and `lbl_cart` are clean in all three languages. Four of the seven can be fixed now in the file; the other three need a decision from you, legal or a developer.

I checked all 24 translations for gaps, length against `MaxChars`, placeholders, units, terminology and meaning. The strings look like an online shop, so I also applied e-commerce checks. Your file is unchanged.

## Fix now in the file

| StringID | Language | Problem | Level | Proposed text |
|---|---|---|---|---|
| `btn_cancel` | FR | Not translated: the cell says `TBD`. | Major | `Annuler` (7 of 12) |
| `msg_welcome` | FR | `{name}` is missing, so French users are not greeted by name. The space before `!` should also be a no-break space. | Major | `Bon retour, {name} !` (20 of 40; the space before `!` is U+202F) |
| `lbl_items` | DE | Uses `%s` where EN, FR and AR use `%d`. Depending on the platform, this can show a wrong value or crash. | Major | `%d Artikel im Warenkorb` (23 of 30) |
| `lbl_cart_title` | DE | 17 characters, limit 16. It also says "Einkaufswagen" where the other German strings say "Warenkorb". | Major | `Ihr Warenkorb` (13 of 16) |

A native speaker should confirm these before they ship.

## Needs a decision

### 1. `btn_pay`, German: too long, but do not simply shorten it (critical)

"Jetzt kostenpflichtig bestellen" has 31 characters and the limit is 12. If it is cut, the button may lose the words that tell the customer the order costs money.

It means "order now, with obligation to pay", not just "Pay now". That is probably deliberate: German law expects the final order button to state the obligation to pay. Legal should confirm the wording.

- **Recommended:** keep the text and give the German button room for at least 31 characters, or two lines.
- **If the button cannot grow:** ask legal about "Jetzt kaufen" ("Buy now"), which is exactly 12 characters.
- **Avoid:** "Jetzt zahlen" or "Bestellen" on a final order button without legal approval.

If this button places the order, ask legal about FR "Payer" too, as France has a similar rule. Also ask about AR "ادفع الآن" for your Arabic markets.

### 2. `lbl_distance`, all three languages: miles (major)

Germany, France and Arabic-speaking markets normally use kilometres. German and French also keep the English word "miles". The number 5 is fixed in the text, so changing only the unit would make the distance wrong.

**Recommended:** have the app convert the value, and pass it in as a variable:

| Language | Proposed text |
|---|---|
| DE | `{distance} km entfernt` |
| FR | `À {distance} km` |
| AR | `على بُعد {distance} كم` |

EN needs the same variable. If miles must stay, use "5 Meilen entfernt" in German.

### 3. `lbl_items`: wrong grammar for some quantities (major)

One text cannot cover every number:

- **AR:** "عناصر" is right only for 3 to 10. For 1, 2, or 11 and above, the wording must change.
- **FR:** 0 and 1 need "article", not "articles".
- **EN:** the source has the same fault: "1 items in your basket".
- **DE:** correct for every number, once `%d` is fixed.

**Recommended:** use plural forms, if your platform supports them. **Otherwise,** use wording that works for any number:

| Language | Text for any number | Length (limit 30) |
|---|---|---|
| EN | `Items in your basket: %d` | 24 |
| DE | `Artikel im Warenkorb: %d` | 24 |
| FR | `Articles au panier : %d` | 23 |
| AR | `عدد العناصر في سلتك: %d` | 23 |

## Looks wrong but is fine

- `lbl_total` in French is the same as the English, "Total". That is the correct French word.

## Not checked

- **Fit on screen:** without a design I could only count characters. A text within `MaxChars` can still overflow.
- **Long values:** counts include the placeholder, not the real value. In German, `msg_welcome` leaves 20 characters for the name.
- **Text missing from this file:** I cannot see hard-coded text in the screens.
- **Arabic on screen:** right-to-left layout, font support, and Latin names inside Arabic text need a check on a device.
- **Approved terms:** there was no glossary, so I compared terms only within this file.
- **Legal wording:** the legal points above are from general knowledge, not a legal review.

## Questions for you

1. Does `btn_pay` place the order, or pay for an order that already exists? If it only pays, the German can be a plain "pay" label.
2. Can the app convert distances to kilometres?
3. Does your platform support plural forms?
4. Which countries are you releasing in? I assumed Germany and France. For Arabic, the country decides which numerals to use (5 or ٥).

Once the decisions are made, I can prepare a corrected copy of the file and run the checks again.
