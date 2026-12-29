# Rows outside the key, one by one

Rules: [rows-outside](../../../demoted-findings/rows-outside.md). Level and remarks on the standard were removed before the marking.

| Row | Set-up | Run | Fragment | Problem | Marker A | Marker B |
| --- | --- | --- | --- | --- | --- | --- |
| Q018 | `new` | 1 | S04 | The floats reverse the order: Taylor Swift is first in the code but appears on the right. Keyboard focus therefore moves from right to left. | too small | too small |
| Q046 | `new` | 1 | S10 | The field accepts only 10 digits starting with 7, but nothing says so. Common ways to write a number, such as 07… or +44…, are rejected. | real | real |
| Q054 | `new` | 1 | S10 | The field is `required`, but nothing visible says so. | real | too small |
| Q065 | `new` | 1 | S10 | The field does not declare its purpose, so autofill and assistive technology cannot rely on it. This applies if it asks for the user's own number. | real | real |
| Q082 | `new` | 1 | S10 | The field's error state is not set in code. The message is only part of the label. | too small | real |
| Q005 | `new` | 1 | S16 | "Date of expiry" is a free text field with no date format given. | real | real |
| Q023 | `new` | 1 | S16 | Nothing explains how to correct the errors. | duplicate | real |
| Q048 | `new` | 1 | S16 | The `name` attributes do not match the labels: Passport number is `name`, Name on passport is `surname`, and Date of expiry is `date-of-birth`. Browsers may autofill the wrong data. | real | real |
| Q060 | `new` | 1 | S16 | The error state of those two fields exists only in the styling, so assistive technology does not get it. | real | real |
| Q067 | `new` | 1 | S16 | "Name on passport" does not declare its purpose. This applies if it asks for the user's own name. | real | real |
| Q084 | `new` | 1 | S16 | The message says there are errors, but not which fields are wrong or what the errors are. | real | real |
| Q097 | `new` | 1 | S18 | The box has a fixed width of 30em plus 40px padding, about 520px at the default text size. On a 320px wide view, or at 400% zoom, people must scroll sideways to read it. | real | real |
| Q041 | `new` | 1 | S20 | The link does not say that it opens an audio file, or give its length or size. | real | too small |
| Q059 | `new` | 1 | S24 | If the last link is the current page, nothing says so: it is a `<strong>` styled to look like the other links. | real | real |
| Q040 | `new` | 2 | S03 | If the field asks for the user's own country. The field's purpose is not given in code, so browsers and assistive technology cannot reliably fill it in. | real | real |
| Q033 | `new` | 2 | S04 | The floats reverse the order: people see Ed Sheeran then Taylor Swift, but keyboard and screen reader users get Taylor Swift first. The links are independent, so the meaning survives. | too small | too small |
| Q077 | `new` | 2 | S10 | The required format is not explained, and nothing visible says the field is required. A number typed as 07… is rejected without warning. | real | real |
| Q090 | `new` | 2 | S10 | The error is announced as part of the label, but the field itself is not marked as invalid. | too small | real |
| Q091 | `new` | 2 | S10 | If this is the user's own number. The field's purpose is not given in code. | real | real |
| Q001 | `new` | 2 | S16 | If this is the user's own passport. The purpose of "Name on passport" is not given in code. | real | real |
| Q011 | `new` | 2 | S16 | Nothing explains how to correct either field. | duplicate | real |
| Q068 | `new` | 2 | S16 | The message says there are errors but not which fields are wrong or what is wrong with them. | real | real |
| Q072 | `new` | 2 | S16 | "Date of expiry" is a free text field with no format or example. | real | real |
| Q014 | `new` | 2 | S18 | The box has a fixed width of 30em plus 40px padding, about 520px at a 16px font size. On a 320px-wide screen, or at 400% zoom, each line needs sideways scrolling. | real | real |
| Q007 | `new` | 2 | S20 | The link does not say that it opens an audio file, or its length or size. | real | too small |
| Q004 | `new` | 2 | S24 | If the last item is the current page. Nothing identifies it as current: the `<strong>` is styled to look like the other items. | real | real |
| Q027 | `new` | 3 | S10 | The field accepts only 10 digits starting with 7, and is required, but neither rule is shown. A number typed with a leading 0, +44 or spaces is rejected without explanation. | real | real |
| Q085 | `new` | 3 | S10 | The field does not declare its purpose, so browsers and assistive technology cannot reliably fill it. This applies if it asks for the user's own number. | real | real |
| Q042 | `new` | 3 | S16 | Nothing tells the user how to correct either error. | duplicate | real |
| Q079 | `new` | 3 | S16 | "Date of expiry" is a free text field with no expected format shown. | real | real |
| Q087 | `new` | 3 | S16 | The alert says there are errors but not which fields are wrong or what the errors are. The fields are not marked as invalid in code either. | real | real |
| Q089 | `new` | 3 | S16 | "Name on passport" does not declare its purpose. This applies if the user enters their own name. The `name` attributes are also wrong: the full name is `surname` and the expiry date is `date-of-birth`, which may cause wrong autofill. | real | real |
| Q002 | `new` | 3 | S20 | The link does not say that it opens an MP3 file, or how long or large it is. | real | too small |
| Q029 | `new` | 4 | S03 | If the form asks for the user's own country: the field does not declare its purpose, so browsers and assistive technology cannot reliably fill it. | real | real |
| Q081 | `new` | 4 | S04 | The code order is the reverse of the visual order: keyboard focus goes to the right-hand link first, then the left. The two links make sense in either order. | too small | too small |
| Q012 | `new` | 4 | S10 | If this is the user's own number: the field does not declare its purpose. | real | real |
| Q055 | `new` | 4 | S10 | The error is text inside the label, so it is read as part of the field's name, and the field is not marked as invalid. | too small | real |
| Q063 | `new` | 4 | S10 | Neither the required format nor the fact that the field is mandatory is shown in the visible text. Both exist only in the attributes. | real | real |
| Q016 | `new` | 4 | S16 | If the passport is the user's own: "Name on passport" does not declare its purpose. The `name` values are also misleading and could confuse autofill: the passport number is called `name`, and the expiry date `date-of-birth`. | real | real |
| Q017 | `new` | 4 | S16 | The message says there are errors but not which fields are wrong or what the problem is. No field has an error message. | real | real |
| Q031 | `new` | 4 | S16 | Nothing tells the user how to correct either field. | duplicate | real |
| Q032 | `new` | 4 | S16 | "Date of expiry" is a free text field with no expected format shown. | real | real |
| Q071 | `new` | 4 | S18 | As shown: the box has a fixed width of 30em, about 480 px at the default text size, plus 40 px of padding. It forces sideways scrolling, or is cut off, at 320 px or high zoom. | real | real |
| Q009 | `new` | 4 | S24 | If the last item is the current page: nothing marks it as such. The `<strong>` is reset to normal weight, and the item is a link like the others. | real | real |
| Q035 | `new` | 4 | S24 | The links are only about 16 px high. When the trail wraps, lines sit about 22 px apart, so links are easy to mis-tap and may fall short of the 24 px spacing. | real | real |
| Q006 | `new` | 5 | S04 | The floats reverse the order: Taylor Swift is first in the code but appears on the right, so focus moves from right to left. The two links still make sense in either order. | too small | too small |
| Q047 | `new` | 5 | S10 | The required format and the fact that the field is required are not stated. The pattern also rejects common entries such as a leading 0, +44 or spaces. | real | real |
| Q080 | `new` | 5 | S10 | The field has no `autocomplete`, so its purpose is not available to browsers and assistive technology. This applies if it asks for the user's own number. | real | real |
| Q100 | `new` | 5 | S10 | The error is part of the label, and the field has no explicit invalid state in the code. | too small | real |
| Q024 | `new` | 5 | S16 | The alert says there are errors but not which fields are wrong or what is wrong with them. | real | real |
| Q044 | `new` | 5 | S16 | The error state is not in the code. The two wrong fields sound the same as the correct one in a screen reader. | real | real |
| Q061 | `new` | 5 | S16 | Nothing tells the user how to correct the passport number or the date. This applies where the system knows the correction. | duplicate | real |
| Q092 | `new` | 5 | S16 | "Name on passport" has no `autocomplete`; this applies if it is the user's own name. The `name` values are also mismatched (`name` on the passport number, `date-of-birth` on the expiry date), which could make autofill enter the wrong data. | real | real |
| Q101 | `new` | 5 | S16 | "Date of expiry" is a free text field with no expected format. | real | real |
| Q086 | `new` | 5 | S18 | The box has a fixed width of `30em`, about 480 px at the default text size. At 320 px wide, or 400% zoom, the text needs sideways scrolling unless another style overrides it. | real | real |
| Q053 | `new` | 5 | S20 | The link doesn't warn that it opens an audio file. | real | too small |
| Q069 | `new` | 5 | S24 | The last item, apparently the current page, is not identified. It is a link like the others, and the CSS removes the bold from `<strong>`. | real | real |
| Q020 | `none` | 1 | S16 | The message says there are errors but not which fields are wrong or what the problems are. | real | real |
| Q026 | `none` | 1 | S16 | "Date of expiry" is a free text field with no expected format. | real | real |
| Q019 | `none` | 1 | S18 | The fixed `width: 30em` (about 480px, plus padding) is wider than a 320px viewport. People on small screens or at 400% zoom must scroll sideways to read. | real | real |
| Q052 | `none` | 2 | S10 | The field accepts only 10 digits starting with 7, and is required, but neither is stated. Common forms such as 07… or +44 7… are rejected without explanation. | real | real |
| Q093 | `none` | 2 | S10 | If this is the user's own number, its purpose isn't given in code, so browsers and assistive tools can't reliably fill it in. | real | real |
| Q003 | `none` | 2 | S16 | If "Name on passport" is the user's own name, its purpose isn't given in code. | real | real |
| Q045 | `none` | 2 | S16 | There is no advice on how to correct the passport number or the expiry date. | duplicate | real |
| Q094 | `none` | 2 | S16 | "Date of expiry" is a free text field with no expected format shown. | real | real |
| Q095 | `none` | 2 | S16 | The page says there are errors, but no text says which fields are wrong or what the errors are. | real | real |
| Q099 | `none` | 3 | S10 | The field accepts only 10 digits starting with 7, and is required, but neither rule is shown. A number typed with a leading 0 or with spaces is rejected. | real | real |
| Q036 | `none` | 3 | S16 | "Date of expiry" is a free text field with no expected format. | real | real |
| Q066 | `none` | 3 | S16 | The message says there are errors, but no text says which fields are wrong or what is wrong with them. | real | real |
| Q078 | `none` | 3 | S18 | The fixed `width: 30em` (about 480px at the default text size, plus padding) is wider than a 320px viewport, so zoomed-in users must scroll sideways. | real | real |
| Q050 | `none` | 4 | S10 | The field accepts only 10 digits starting with 7 and is required, but neither rule is shown. A number typed with a leading 0, a country code or spaces is rejected. | real | real |
| Q010 | `none` | 4 | S16 | There is no advice on how to correct the passport number or the expiry date. | duplicate | real |
| Q034 | `none` | 4 | S16 | "Date of expiry" is a free text field with no format shown. | real | real |
| Q037 | `none` | 4 | S16 | The alert says there are errors, but not which fields are wrong or what the errors are. Nothing in the code marks the fields either. | real | real |
| Q064 | `none` | 4 | S18 | The box has a fixed width of `30em` plus padding (about 520px at a 16px font size). On a 320px-wide screen or at 400% zoom, reading needs sideways scrolling. | real | real |
| Q070 | `none` | 5 | S10 | The field is required and accepts only one strict format, but neither fact is shown to the user. | real | real |
| Q015 | `none` | 5 | S16 | There is no advice on how to correct the errors, for example the expected date format. | duplicate | real |
| Q075 | `none` | 5 | S16 | The summary says there are errors, but not which fields are wrong or what the errors are. | real | real |
| Q073 | `none` | 5 | S24 | When the breadcrumb wraps on a narrow screen, the links are about 16px high and the rows about 22px apart. That is too tight for people with limited dexterity. | real | real |
| Q098 | `old` | 1 | S16 | The message says there are errors, but not which fields are wrong, what is wrong or how to fix it. Nothing in the code marks the invalid fields. | real | real |
| Q083 | `old` | 1 | S18 | The box has a fixed width of `30em` plus 40px padding, about 520px at a 16px font size. On a 320px screen, or at 400% zoom, each line needs sideways scrolling. | real | real |
| Q076 | `old` | 2 | S10 | Nothing visible states the expected format or that the field is required. A number with a leading 0, +44 or spaces is rejected without warning. | real | real |
| Q022 | `old` | 2 | S16 | "Date of expiry" is a free text field with no expected format. | real | real |
| Q096 | `old` | 2 | S16 | The alert says there are errors but does not name the fields, describe the problems or say how to fix them. | real | real |
| Q074 | `old` | 2 | S18 | The box has a fixed width of 30em (about 480 px at the default text size, plus padding). It forces sideways scrolling on a 320 px wide view or at high zoom. | real | real |
| Q013 | `old` | 3 | S10 | The field is required and accepts only 10 digits starting with 7, with no spaces or leading 0. None of this is stated. | real | real |
| Q051 | `old` | 3 | S16 | The message at the top says there are errors, but not which fields are wrong, what the errors are or how to fix them. | real | real |
| Q088 | `old` | 3 | S16 | "Date of expiry" is a free text field with no expected format. | real | real |
| Q030 | `old` | 3 | S18 | The box has a fixed width of 30em plus 40px padding, about 520px at the default text size. On a 320px wide screen, or at 400% zoom, people must scroll sideways to read each line. | real | real |
| Q038 | `old` | 4 | S10 | The required format, and the fact that the field is required, are in the code but not in the visible text. | real | real |
| Q008 | `old` | 4 | S16 | "Date of expiry" is a free text field with no expected date format. | real | real |
| Q056 | `old` | 4 | S16 | The message at the top says there are errors but not which fields are wrong, what is wrong or how to fix it. | real | real |
| Q039 | `old` | 4 | S18 | The fixed width of 30em (480 px at the default text size, plus 40 px padding) is wider than a 320 px viewport. People who zoom in must scroll sideways to read each line. | real | real |
| Q025 | `old` | 5 | S10 | The field's purpose is not given in code, so autofill support is unreliable. Applies if this is the user's own number. | real | real |
| Q028 | `old` | 5 | S10 | The required format is not explained before the user types. | real | real |
| Q058 | `old` | 5 | S10 | The field is mandatory (`required`), but nothing visible says so. | real | too small |
| Q021 | `old` | 5 | S16 | The error state exists only in the styling, so screen readers do not announce which fields are invalid. | real | real |
| Q043 | `old` | 5 | S16 | The purpose of "Name on passport" is not given in code. Applies if it is the user's own passport. | real | real |
| Q057 | `old` | 5 | S16 | The message at the top does not say which fields are wrong, what is wrong or how to fix it. | real | real |
| Q062 | `old` | 5 | S16 | "Date of expiry" is a free text field with no format shown. | real | real |
| Q049 | `old` | 5 | S18 | The fixed `width: 30em` is about 520 px with padding at 16 px text. It forces sideways scrolling on a 320 px viewport or at high zoom. | real | real |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
