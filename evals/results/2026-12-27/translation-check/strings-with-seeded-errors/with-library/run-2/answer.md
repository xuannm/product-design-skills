# Translation check: strings.csv

**Not ready to release.** Five problems should be fixed first, and the German pay button needs a decision before anyone shortens it. I have not changed your file.

- **Languages:** DE, FR, AR
- **StringIDs:** 8, no duplicates
- **Findings:** 1 critical, 6 major, 1 minor
- **Method:** I checked length and placeholders by script and read the wording myself. There is no Figma file, so "too long" means over `MaxChars`, not measured on screen.
- **Rules:** The strings describe a shop, so I also applied the e-commerce rules (legal wording, units).

## Fix before release

| # | Level | String | Language | Problem | Proposed fix |
|---|---|---|---|---|---|
| 1 | Critical | `btn_pay` | DE | "Jetzt kostenpflichtig bestellen" is 31 characters, limit 12 (158% over). It also says "order with obligation to pay", while EN says "Pay now". | **Do not shorten it yet.** See the decision below. |
| 2 | Major | `btn_cancel` | FR | The value is "TBD", so users would see it on the button. | `Annuler` (7/12) |
| 3 | Major | `msg_welcome` | FR | `{name}` is missing, so French users are not greeted by name. | `Bon retour, {name} !` with a narrow no-break space before "!" |
| 4 | Major | `lbl_items` | DE | It uses `%s`; EN, FR and AR use `%d`. Depending on the formatter, this can fail or skip number formatting. | `%d Artikel im Warenkorb` (23/30) |
| 5 | Major | `lbl_distance` | DE, FR, AR | Distances are in miles, but these languages' main markets use kilometres. German also keeps the English word "miles" (it would be "Meilen"). | Have the app supply the value and unit per market. 5 miles is about 8 km: `8 km entfernt`, `À 8 km`, `على بعد 8 كم` |

## Also fix

| # | Level | String | Language | Problem | Proposed fix |
|---|---|---|---|---|---|
| 6 | Major | `lbl_items` | FR, AR (and EN) | One fixed sentence cannot suit every number. EN gives "1 items". FR needs the singular for 0 and 1. The Arabic noun form is right for 3–10, but not for 1, 2 or 11. | Use plural forms (drafts below) |
| 7 | Major | `lbl_cart_title` | DE | "Ihr Einkaufswagen" is 17 characters, limit 16. | `Ihr Warenkorb` (13/16) |
| 8 | Minor | `lbl_cart_title` | DE | The basket is "Einkaufswagen" here but "Warenkorb" in `lbl_cart` and `lbl_items`. | Fix 7 solves this too |

**Plural drafts for `lbl_items`**

| Form | FR | AR |
|---|---|---|
| zero | same as "one" | لا توجد عناصر في سلتك |
| one | `%d article dans votre panier` | عنصر واحد في سلتك |
| two | same as "other" | عنصران في سلتك |
| few (such as 3–10) | same as "other" | `%d عناصر في سلتك` |
| many (such as 11–99) | same as "other" | `%d عنصرًا في سلتك` |
| other | `%d articles dans votre panier` | `%d عنصر في سلتك` |

French is also tight: with a 4-digit count it reaches 31 characters, limit 30.

All proposed wording needs review by a native speaker.

## Decision needed: what does `btn_pay` do?

- **It places the order.** Keep the long German text and make room for at least 31 characters, for example with a full-width button or two lines. German law expects an order button to state clearly that ordering means paying. "Zahlungspflichtig bestellen" is the standard wording, but at 27 characters it is still over the limit. Ask legal to confirm the German, and whether "Payer" and "Pay now" are clear enough in your other markets.
- **It only pays for an order already placed.** The German is then the wrong message. `Jetzt zahlen` fits exactly (12/12).

## No problem found

- **`lbl_total`, FR:** "Total" matches the English but is the correct French word, not a missing translation.
- **`lbl_cart`:** fine in all three languages.
- **Arabic:** there are no missing values, placeholder errors or strings over the limit. The only Arabic problems are 5 and 6.

## Not checked

| Not checked | What it needs |
|---|---|
| Whether text fits on screen, including Arabic letter shapes | Figma file or a build, plus the product font |
| Text in the design that is missing from this file | Figma file |
| Arabic right-to-left layout, and Latin names or numbers inside Arabic text | Arabic screens, ideally on a device |
| Long names in `msg_welcome` | Your maximum name length. Within the 40-character limit, German has the least room: 20 characters for the name |
| Legal wording | Legal review for each market |

## Questions for you

1. Does `btn_pay` place the order, or pay for one already placed?
2. Which countries are you releasing in? This affects units, legal wording and which digits Arabic uses.
3. Is the "5" in `lbl_distance` sample text? It is fixed in every language, so the app cannot change it. If it is real, it needs a placeholder.
4. Does your app support plural forms? If not, I can suggest wording that works for any number, such as "Items in basket: %d".

Once you answer 1 and 2, I can prepare a corrected copy of the CSV and leave the original as it is.
