# Requests about translations

This library writes and reviews source texts. Everything about other languages belongs to the library Globalization Skills with its one plugin `xnm-globalization`. It is optional and works alone; this library works without it.

## Is it there?
It is, when one of its skills can be loaded. The name in this table, in a catalogue or in a list of marketplaces is no proof. Skills of the same names in a plugin of Product Design Skills mean that this library is an older version beside a new one: use one of the two, and tell the user once to update.

## Who does what
| The user wants | With `xnm-globalization` | Without it |
|---|---|---|
| Translations, one language or several | `xnm-localization-project`, then `xnm-translation` | Prepare the texts with `xnm-writing-review` and give the request file; for a few harmless words also a draft, marked as unchecked |
| To know whether a translation is right | `xnm-translation-qa` | Say that this check is missing. Name what can be seen without knowing the language: missing texts, changed variables, text that is cut |
| A spreadsheet against the design | `xnm-translation-check` | `xnm-ui-pixel-qa` for cut text on the screens given; the sheet is not checked |
| Whether translated text fits | `xnm-visual-qa` | `xnm-ui-pixel-qa` for the pictures given |
| One word for one thing | in several languages `xnm-consistency-checker` | in the source language always `xnm-writing-review` |
| A glossary | in several languages `xnm-terminology-manager` | in the source language the glossary of `xnm-writing-review` |
| What a changed text means for its translations | `xnm-change-detection` | The list of changed texts, with "translations not looked at" |
| Which words brands use in a market | `xnm-competitor-benchmark` | `xnm-design-benchmark-research`, with wording as the topic |
| Where a translation project stands | `xnm-glob`, `xnm-release-readiness` | Count what the files show; no statement on quality |

Without the plugin, say in one sentence what it would add and how to get it: "The plugin `xnm-globalization` from `xuannm/globalization-skills` does this." Do the part that is possible first. Nothing is installed without a yes.

## A design with texts in several languages
1. The texts are written or reviewed here, and get IDs, roles and notes.
2. The request goes over: `xnm-writing-review` makes the file.
3. Translation and its checks run there.
4. The result comes back; `xnm-writing-review` compares it with the request.
5. The design is looked at again with the real texts: `xnm-ui-pixel-qa`, for right-to-left languages `xnm-rtl-ltr-bidi-review`.
6. In a field with rules of its own, its pack is applied to the translated texts too. A checked translation is no statement on those rules.

If step 3 is missing, the plan stops there and says so. Steps 5 and 6 are not reported as done.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
