# A report as a website

For a design review, a benchmark, findings or a strategy that people read by themselves and decide on. It looks like a website and not like a list of tests: logo at the top left, title, **language switch at the top right** (the language of the reader, then English), **menu on the left**, one section at a time, **top bar and footer that stay in place**. The footer names author, version, created and changed.

```
python scripts/report_site.py example my-report                      a complete invented review
python scripts/report_site.py check my-report/report.json
python scripts/report_site.py build my-report/report.json --one-file report.html
```
Without a place to run Python: write the page by hand in this frame, by `html-page.md`.

## The order
Conclusion with one large picture and what stays · one section for each larger finding, before and after · the new way through · what has to be decided and by whom · appendix with the full list, what was checked and what was not. A benchmark: conclusion · the same moment in each product, side by side, with source · patterns and what each costs · what we take and what we leave · decisions · appendix with matrix and sources.

## report.json
| Key | Meaning |
|---|---|
| `title`, `purpose`, `status` | Name of the paper; who reads it and what they decide afterwards; kind of paper (draft, invented, confidential) |
| `about` | `review`: the check asks for a screen before and after |
| `languages`, `labels` | Codes, the reader's language first: `["vi", "en"]`; words of the frame for each: `{"vi": {"author": "..."}}`. `check` lists what is missing |
| `author`, `version`, `created`, `changed` | Stand in the footer. Ask for the author once; never invent a name |
| `sections` | `id` (address), `title` (a sentence that says the point), `menu` (short), `lead`, `group` (heading in the menu), `appendix`, `blocks` |

A text is a string, or one for each language. Kinds of `blocks`:

| Kind | Holds |
|---|---|
| `picture` | `file`, `caption`, `marks`, and `points` beside it |
| `compare` | `before` and `after`, each `file`, `caption`, `marks`; `points` below |
| `flow` | `items`: `file`, `title`, `text`, in order |
| `cards` | `items`: `title`, `text`, `file` if there is one |
| `bars` | `items`: `label`, `value`, `mark`; `unit`, `source` |
| `quote` | `text`, `who`, `source` |
| `decisions` | `items`: `what`, `advice`, `who`, `by` |
| `table` | `head`, `rows`; for the appendix |
| `text`, `note` | One or several paragraphs, `points` |

`marks` are places on the picture as shares: `{"x": 0.1, "y": 0.2, "w": 0.3, "h": 0.1}`. A press opens the picture large.

## Logo
The brand comes from `brand.json` (`files.md`). No logo there: the page draws a **mark from the initials of the author**. It stands for the paper; it is no company logo, and none is ever invented or taken from the web.

## What the check says
| Code | |
|---|---|
| RPT-01 | It says who reads it and for what |
| RPT-02 | Author, version, created, logo; colours that can be read |
| RPT-03 | Every section has one address |
| RPT-04 | The first section, and most of the others, show something |
| RPT-05 | Tables in one section of five at most; full lists in the appendix |
| RPT-06 | Pictures are there and have words; a review has a before and after |
| RPT-07 | Titles short, every text in every language |
| RPT-08 | Numbers and quotes have a source |
| RPT-09 | No "(findings 6, 10)": say and show the thing itself |

It does not know whether a statement is true or a picture shows what the caption says. Look at each section in a wide, a middle and a small window.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
