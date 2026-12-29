# Texts in several languages

This library writes and reviews the texts of a product and prepares them for translation. Translating, checking translations, terms in several languages and translation memory live in a library of their own, [globalization-skills](https://github.com/xuannm/globalization-skills). It is optional.

## With and without it
| | This library alone | With `xnm-globalization` |
| --- | --- | --- |
| Write and review texts, in any language, with [the voice of the brand](brand-voice.md) | yes | yes |
| Read voice, words and limits from your Excel files | yes | yes, also terms by language, memory, markets |
| Prepare texts for translation: IDs, roles, notes, limits | yes, as a file | yes, handed over at once |
| Translate, any language | a few words as a draft, marked as unchecked | yes, with checks in separate sessions |
| Is a translation right? | no; missing texts, changed variables and cut text are named | yes |
| Rules of a field, such as money or health | with its pack | with its pack, also on the translated texts |

Nothing here installs, reads or downloads the other library by itself. When a request needs it, the answer says so and does the part that is possible.

## Installing it as well
```
/plugin marketplace add xuannm/globalization-skills
/plugin install xnm-globalization@globalization-skills
```
The order does not matter. For other apps see its README.

## What to say
- "Write the texts for this screen, then prepare them for Vietnamese and German."
- "These came back from translation. Is everything there?"

**Vietnamese:** "Rà lại câu chữ rồi chuẩn bị file để dịch sang tiếng Nhật."

**Vietnamese:** "Bản dịch đã về, kiểm tra xem có thiếu câu nào không."

## How the texts travel
```mermaid
flowchart TD
  W["Texts written or reviewed here"] --> R["Request file<br/>localization-request/1"]
  R --> Q{"xnm-globalization installed"}
  Q -- "yes" --> T["Translated and checked there"]
  Q -- "no" --> F["The file is yours.<br/>Nothing is called translated"]
  T --> B["Result file<br/>localization-result/1"]
  B --> C["Compared with the request here"]
  C --> D["Design looked at again with the real texts"]
```

The two formats are copies of the contracts of globalization-skills. `tools/companion.py --check` finds out when they no longer agree. A new number of a contract is a decision, not an update by itself.

## Coming from the sixteen plugins
Twelve skills and one command moved. Names, tables and statuses are the same.

| Skill | Was in | Is in |
| --- | --- | --- |
| `xnm-translation`, `xnm-translation-qa`, `xnm-terminology-manager`, `xnm-context-builder`, `xnm-glob`, `xnm-consistency-checker`, `xnm-change-detection`, `xnm-visual-qa`, `xnm-competitor-benchmark`, `xnm-pipeline-eval`, `xnm-release-readiness` | `xnm-ux-writing` | `xnm-globalization` |
| `xnm-translation-check`, command `xnm-check-translations` | the earlier review plugin, now part of `xnm-product-design` | `xnm-globalization` |

1. Replace the old plugins of this library by `xnm-product-design`: [coming from the sixteen plugins](../README.md#coming-from-the-sixteen-plugins).
2. If you translate, install `xnm-globalization`. If you do not, you are done.
3. Archives uploaded by hand: replace the old ones. An old `xnm-ux-writing` beside `xnm-globalization` gives two skills of the same name.

To go back, install the archives you had before and remove `xnm-globalization`.

## Older measurements
The runs of 27 December 2026 on translations and consistency stay under `evals/results/`, unchanged. They describe the skills as they were before the move, at the commits named in each report. Requests for routing written at that time stay as well: they hold for all libraries together. How requests are routed since the move: `evals/ask/requests-5.json`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
