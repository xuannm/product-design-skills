# Built as designed?

Compare what was built with the approved design, keep the defects over several builds, and see whether enough was looked at to recommend acceptance.

## What to say
| You have | You say |
| --- | --- |
| Two pictures | "Left is the design, right is the build. What is different, and does it matter?" |
| A test environment | "Here is our test page and the design. Go through it on phone and desktop." |
| A recording | "Does the panel move as specified?" |
| A new build | "Here is the list from last time and the new pictures. What is mended, what came back?" |
| A date | "Is it enough to accept the screen?" |
| Your own list in Excel | "Add these to our list, with our columns." |

**Vietnamese:** "Ảnh trái là thiết kế, ảnh phải là bản dựng, đánh số chỗ lệch giúp mình."
**Vietnamese:** "Build mới đây, lỗi nào hết, lỗi nào còn, có lỗi nào quay lại không?"

## The way
```mermaid
flowchart TD
  B["Baseline: which design,<br/>which build, same conditions"] --> C{"Comparable"}
  C -- "no" --> N["Says which picture is needed"]
  C -- "yes" --> D["Places that differ"]
  D --> L["Looked at: defect, content,<br/>rendering, agreed deviation"]
  L --> F["One finding for one cause,<br/>marked on a copy"]
  F --> W["Workbook or your list"]
  W --> R["New build: retest"]
  R --> W
  W --> A["Recommendation.<br/>People accept"]
```

In words: first it is settled which design and which build are compared, and whether window, theme, language and state fit. If not, you hear which picture is missing. Places that differ are looked at one by one; content, rendering and agreed deviations are no defects. One cause is one finding, marked on a copy of the picture and kept in the workbook or in your own list. With a new build the open ones are tested again. At the end stands a recommendation; people accept.

## The scripts
| Script of `xnm-design-build-parity` | Does |
| --- | --- |
| `image_compare.py` | finds the places in which two pictures differ; refuses pairs of different size; leaves out what you mask. Needs Pillow |
| `annotate.py` | numbers and frames on a copy, and a page with the findings |
| `qa_book.py` | the workbook, its count, and what changed between two states of it |

On 42 planted deviations in 34 pairs of invented screens the comparison reported a place at each of them, refused the 4 pairs that do not fit, and was silent on 10 sound pairs, some with other content under a mask or another density: `python evals/build-check/make.py --script`. The deviations are plain, and the tolerance was set on these pairs. It finds places, not defects.

The workbook: [empty](../templates/build-check/Design-Implementation-QA.xlsx) · [example](../templates/build-check/Design-Implementation-QA.example.xlsx) · [how to fill it in](../templates/build-check/README.md).

## What you will not get
A percentage of likeness. A colour judged from a photograph. "Closed" on somebody's word. An order placed in a real shop to see the confirmation. A release: that is decided by the person responsible.

## How it was tested
[80 cases](../evals/build-check/README.md), 48 of them with pictures. In the 40 held-out ones two markers saw 127 of 134 statements met, 121 with an earlier state, 116 without skills; planted differences were found by all three. [Results and limits](../evals/results/2026-12-29-figma-and-build/README.md). Real products: not run.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
