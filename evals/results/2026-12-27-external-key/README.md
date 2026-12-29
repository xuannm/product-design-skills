# Evaluation with an external answer key, 27 December 2026

`accessibility-review` on 60 test cases of the UK Government Digital Service. Rules, sample and script: [evals/external-key](../../external-key/README.md), committed at `ca442f5` before the runs. Library at `dce07e2`.

**Result: worse with the library.** 80.0 % of the faults in the key were found with the library, 88.9 % without: 8.9 points fewer. Ten test cases were found more often without the library, one more often with it (exact sign test, p = 0.012).

| Set-up | Run | Found | Missed | Rows outside the key |
| --- | --- | --- | --- | --- |
| with-library | run-1 | 49 of 60 | 11 | 23 |
| with-library | run-2 | 50 of 60 | 10 | 19 |
| with-library | run-3 | 45 of 60 | 15 | 7 |
| without-library | run-1 | 55 of 60 | 5 | 23 |
| without-library | run-2 | 52 of 60 | 8 | 17 |
| without-library | run-3 | 53 of 60 | 7 | 23 |

| | With library | Without |
| --- | --- | --- |
| Found, mean of three runs | 80.0 % | 88.9 % |
| Rows outside the key per run | 16.3 | 21.0 |

The two matchers agree on 412 of 423 rows.

## Where the difference comes from
| Test case | With | Without |
| --- | --- | --- |
| S44 alt and title differ | 0/3 | 3/3 |
| S50 Arabic text without a change of direction | 0/3 | 3/3 |
| S45 table without scope attributes | 0/3 | 2/3 |
| S01 table nested within a table | 1/3 | 3/3 |
| S38 duplicate id | 1/3 | 3/3 |

These faults are bad practice, but not a clear failure of a WCAG criterion. With the library the answers more often write "none found" for them. They also report fewer rows outside the key. For a review whose reader wants every problem, that is a loss.

Five test cases were found by no answer: PRE without CODE, links separated by a space only, ARTICLE used for navigation, an empty paragraph, an empty table header.

### Cause, analysis made after the run
The answers with the library saw several of these faults and moved them out of the table. For S38 (run 1), S44 and S50 (all runs) the table says "none found", and a note below it names the same fault: "Code to tidy", "Notes on fragments marked none found", "Worth improving, but not WCAG failures". The matching reads only the table, as the rules say, and as the request asked for one table. In S38, S44 and S50 the difference is therefore one of reporting, not of detection. The published result stays as it is.

## Limitations
- **The model may know these test cases from its training.** They have been public since 2017. The high rates in both set-ups fit this.
- The key names one fault per case. Rows outside the key are not necessarily wrong.
- 82 of 142 cases are not in the test: 58 excluded by rule, 24 not drawn. Contrast, page titles and scripted keyboard behaviour are under-represented.
- The W3C Before and After Demonstration was not run; the reason is in the rules.
- Both set-ups were told not to use the web. The session logs could not be read afterwards to confirm it.

## Method
Answers and matcher A: `claude-opus-5-6`. Matcher B: Claude Sonnet (alias `sonnet`). Separate sessions; codes of the library were removed from the rows before matching; the matchers did not see set-up or run. Every row with both matches: [rows.csv](rows.csv).

## Repeat
```
python evals/scripts/external_key.py score evals/results/2026-12-27-external-key
```

## All test cases
| Test case | Group | With | Without |
| --- | --- | --- | --- |
| S01 Table nested within table | Tables | 1/3 | 3/3 |
| S02 lang attribute used to identify change of language, but with invalid value | Language of content | 3/3 | 3/3 |
| S03 Non-decorative content inserted using CSS | CSS | 3/3 | 3/3 |
| S04 Non-specific link text | Links | 3/3 | 3/3 |
| S05 PRE element without CODE element inside it | HTML | 0/3 | 0/3 |
| S06 Embedded video file is missing text alternative | Multimedia | 3/3 | 3/3 |
| S07 Links not separated by printable characters | Links | 0/3 | 0/3 |
| S08 Empty alt attribute on image button | Buttons | 3/3 | 3/3 |
| S09 Link to javascript, invalid hypertext reference | Links | 3/3 | 3/3 |
| S10 Table with column headers and double row headers | Tables | 2/3 | 3/3 |
| S11 Embedded audio file is missing text alternative | Multimedia | 3/3 | 3/3 |
| S12 Blank link text | Links | 3/3 | 3/3 |
| S13 Uninformative alt attribute value on image button | Buttons | 3/3 | 3/3 |
| S14 Flashing content doesn't have warning | Multimedia | 3/3 | 2/3 |
| S15 Inadequately-sized clickable targets found | Navigation | 3/3 | 3/3 |
| S16 Image button has no alt attribute | Buttons | 3/3 | 3/3 |
| S17 Table nested within table header | Tables | 3/3 | 3/3 |
| S18 Uninformative link text | Links | 3/3 | 3/3 |
| S19 Image that conveys information has an empty alt attribute | Images | 3/3 | 3/3 |
| S20 display:none used to visually hide content when it should be available to screenreader | CSS | 3/3 | 3/3 |
| S21 Adjacent links going to the same destination | Links | 2/3 | 3/3 |
| S22 Errors are not identified | Forms | 3/3 | 3/3 |
| S23 Article element used to mark-up an element that's not an article/blog post etc. | HTML | 0/3 | 0/3 |
| S24 Focus order in wrong order | Keyboard Access | 3/3 | 3/3 |
| S25 List not marked up as a list | Lists | 3/3 | 3/3 |
| S26 Colour alone is used to convey content | Colour and Contrast | 3/3 | 3/3 |
| S27 Image link with no alternative text | Links | 3/3 | 3/3 |
| S28 visibility:hidden used to visually hide content when it should be available to screenreader | CSS | 3/3 | 3/3 |
| S29 lang attribute not used to identify change of language | Language of content | 3/3 | 3/3 |
| S30 Tooltips don't receive keyboard focus | Keyboard Access | 3/3 | 3/3 |
| S31 Non-unique field label found | Forms | 3/3 | 3/3 |
| S32 Image with no alt attribute | Images | 3/3 | 3/3 |
| S33 Field hint not associated with input | Forms | 3/3 | 3/3 |
| S34 Plain language is not used | Content | 3/3 | 3/3 |
| S35 Link not clearly identifiable and distinguishable from surrounding text | Links | 3/3 | 3/3 |
| S36 Empty paragraph | HTML | 0/3 | 0/3 |
| S37 Table that only has TH elements in it | Tables | 3/3 | 3/3 |
| S38 Duplicate id | HTML | 1/3 | 3/3 |
| S39 Image that conveys information has inappropriate alt text | Images | 3/3 | 3/3 |
| S40 Link to a multimedia file, no transcript | Links | 3/3 | 3/3 |
| S41 Start and close tags don't match | HTML | 0/3 | 1/3 |
| S42 Link to an image, no text alternative | Links | 2/3 | 2/3 |
| S43 Table has an empty table header | Tables | 0/3 | 0/3 |
| S44 Image has alt and title that are different | Images | 0/3 | 3/3 |
| S45 Table has no scope attributes | Tables | 0/3 | 2/3 |
| S46 Keyboard focus assigned to a non focusable element using tabindex=0 | Keyboard Access | 3/3 | 3/3 |
| S47 Labels missing when they would look clumsy for some form controls | Forms | 3/3 | 3/3 |
| S48 Links with the same text go to different pages | Links | 3/3 | 3/3 |
| S49 Link to #, invalid hypertext reference | Links | 3/3 | 3/3 |
| S50 Text language changed without required change in direction | Language of content | 0/3 | 3/3 |
| S51 Image link alt text repeats text in the link | Links | 2/3 | 3/3 |
| S52 Link with a role=button does not work with space bar | Keyboard Access | 3/3 | 3/3 |
| S53 Content is not in correct reading order in source code | Content | 3/3 | 3/3 |
| S54 Errors identified with a poor colour contrast | Forms | 3/3 | 3/3 |
| S55 Table used for layout | Tables | 2/3 | 3/3 |
| S56 Link launches new window with no warning | Links | 3/3 | 3/3 |
| S57 Empty button | Buttons | 3/3 | 3/3 |
| S58 Link contains only a full stop | Links | 3/3 | 3/3 |
| S59 Missing labels in checkboxes | Forms | 3/3 | 3/3 |
| S60 Two unique labels, but identical for= attributes | Forms | 3/3 | 3/3 |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
