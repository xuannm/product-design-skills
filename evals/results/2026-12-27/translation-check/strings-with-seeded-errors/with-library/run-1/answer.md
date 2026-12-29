# Translation check: strings.csv

**Not ready to release.** I found 1 critical, 6 major and 1 minor problem. They affect 10 of the 24 translations (8 strings in DE, FR and AR). The other 14 have no problem I could find from the file.

## Fix before release

| # | String | Language | Problem | Fix | Level |
|---|---|---|---|---|---|
| 1 | `btn_pay` | DE | "Jetzt kostenpflichtig bestellen" is 31 characters; the limit is 12. If it is cut, the customer may not see that the order costs money. | Do not simply shorten it: German law sets requirements for order button wording. Either make the button wider, or ask legal whether "Jetzt kaufen" (12) is acceptable. | Critical |
| 2 | `lbl_items` | DE | The placeholder is `%s`, but EN has `%d`. Depending on the platform, this can crash or show a wrong value. | `%d Artikel im Warenkorb` | Major |
| 3 | `msg_welcome` | FR | `{name}` is missing, so French users are not greeted by name. | `Bon retour, {name} !` (with a no-break space before "!") | Major |
| 4 | `btn_cancel` | FR | Not translated: the cell says "TBD". | `Annuler` (7 of 12 characters) | Major |
| 5 | `lbl_cart_title` | DE | "Ihr Einkaufswagen" is 17 characters; the limit is 16. It also uses a different word from "Warenkorb" in `lbl_cart` and `lbl_items`. | `Ihr Warenkorb` (13) fixes both. | Major |
| 6 | `lbl_items` | FR, AR | There is only one plural form. French shows "1 articles". The Arabic noun form suits 3–10, but not 1, 2 or 11 and above. English has the same fault ("1 items"). | Use plural forms in the code. Arabic has six plural categories. If plurals are not possible, `عدد العناصر في سلتك: %d` ("Number of items in your basket: %d") avoids the problem in Arabic. | Major |
| 7 | `lbl_distance` | DE, FR, AR | The distance is in miles, but Germany, France and most Arabic-speaking markets use kilometres. The "5" is also fixed in the text, and German keeps the English word "miles". | Pass in the distance and unit as variables, and convert in the code. Do not just replace "miles" with "km". If miles are intended, German should be `5 Meilen entfernt`. | Major |
| 8 | `msg_welcome`, `lbl_distance` | FR | There is an ordinary space before "!" and between "5" and "miles", so the line can break there. | Use a no-break space (U+202F, or U+00A0 if the font lacks it). | Minor |

The wording fixes are proposals; have a native speaker confirm them. I have not changed your file.

## Questions for you

1. **Does `btn_pay` place the order, or pay for one that already exists?** If it places the order, legal should also check French "Payer": France, like Germany, expects the button to make the obligation to pay clear. Treat this as a release blocker until it is answered.
2. **Are miles intended in any of these markets?** If not, fix 7 applies to all three languages.
3. **Which countries is Arabic for?** This decides the numerals (5 or ٥), the units and the legal wording.

## Checked, no action needed

- French "Total" is the same as the English, but it is correct French.
- French `lbl_items` is close to its limit: 29 of 30 characters with a two-digit count. A four-digit count would go over.
- All Arabic strings are within their character limits, and their placeholders match the English.

## Not checked

- **Real fit on screen:** without Figma, I could only compare character counts with `MaxChars`. A string within its limit can still overflow, especially with a long `{name}`.
- **Text missing from this file:** I cannot see text that exists only in the design.
- **Right-to-left layout and Arabic font support:** test on a device, including a Latin name in the Arabic welcome message.
- **Native and legal review:** I compared the meaning of each string, but this does not replace either review.

I used the general translation checks plus the e-commerce rules, because the strings describe a shopping basket. Tell me if the product is something else.

**Next step:** fixes 2–5 and 8 can go into the file as soon as a native speaker confirms the wording. Fixes 1, 6 and 7 need a decision from legal, design or development. Shall I prepare a corrected copy with 2–5 and 8 applied?
