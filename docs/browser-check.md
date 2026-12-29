# Checking a page in a browser

`xnm-browser-check` opens a prototype or a page in a real browser, runs its flows, takes pictures and measures faults. It is optional: no other skill needs it.

## Ask for it
| Who | Says |
| --- | --- |
| Designer | "Is any text cut on small phones?" |
| Design lead | "Check this before handover, all states." |
| Design manager | "What in this version would stop people from finishing?" |
| Developer | "Here is my fix. Which of last week's faults are gone?" |
| QA engineer | "Run the scenarios in all sizes and give me the report." |

**Vietnamese:** "Mở bản này lên xem có chỗ nào bị vỡ trên điện thoại không."
**Vietnamese:** "Bật chế độ tối, kiểm tra chữ có đọc được không."
**Vietnamese:** "Chỉ xem và liệt kê lỗi, đừng sửa file."
**Vietnamese:** "Mình sửa rồi, kiểm tra lại mấy lỗi lần trước."

"Check" and "review" change nothing. A correction is made only when you ask for one.

## Set up
Once, on a computer with Python 3.9 or newer:
```
pip install playwright
playwright install chromium
```
An installed Chrome or Edge is used when there is no Chromium. For the accessibility rules of axe-core as well: `npm install axe-core` in the folder you work in.

The two scripts lie in the skill, in `scripts/`:
```
python page_run.py index.html --view desktop,mobile --scenarios scenarios.json
python page_check.py index.html --set quick
python page_check.py index.html --config check.json --retest old/report.json
```

## How it works
```mermaid
flowchart TD
  A["Page"] --> B["page_run.py: own folder only, no network"]
  B --> C["Sizes, themes, languages, states"]
  C --> D["Pictures and scenarios: run.json"]
  C --> E["page_check.py: measurements"]
  E --> F["One finding for each cause: report.json, report.md"]
  F --> G["Assistant looks at the pictures"]
  G --> H["People decide"]
```

```mermaid
flowchart TD
  M["Something was noticed"] --> N{"Measured the same way every time"}
  N -- "yes" --> O["Fault, with value and place"]
  N -- "it depends" --> P["Observation: look at it"]
  N -- "cannot be measured here" --> Q["Inconclusive: a person looks"]
  N -- "a matter of taste" --> R["Suggestion"]
```

```mermaid
flowchart TD
  S["Fault"] --> T{"Was a correction asked for"}
  T -- "no" --> U["Report, file unchanged"]
  T -- "yes" --> V["Change the cause"]
  V --> W["Same check, same size, same state"]
  W -- "gone, nothing new" --> X["Resolved"]
  W -- "still there, or a new fault" --> Y{"Third round"}
  Y -- "no" --> V
  Y -- "yes" --> Z["Name the conflict and who decides"]
```

## What is checked
40 checks: layout, cut text, overlap, contrast, names, keyboard and focus, size of targets, motion, longer languages, Vietnamese letters, right to left, equal things that differ, and places where composition or finish may be weak. All of them, with their limits and the configuration of a project: [catalogue](../plugins/process/xnm-product-design/skills/xnm-browser-check/references/checks.md). Scenarios and evidence: [format](../plugins/process/xnm-product-design/skills/xnm-browser-check/references/scenarios.md).

| Set | For | Looks at |
| --- | --- | --- |
| `quick` | a first idea | the gravest faults |
| `standard` | everyday work | two sizes, all common checks |
| `comprehensive` | handover | four sizes, large text, longer texts, less motion |

A [report made from a page with planted faults](examples/browser-check/report.md) shows the form.

| Level | Means |
| --- | --- |
| critical | Somebody cannot finish the main task |
| major | It is hard, or some people are left out |
| minor | A blemish |

## When something is not there
```mermaid
flowchart TD
  B{"Browser that can be driven"} -- "yes" --> C["Run and measure"]
  B -- "only a preview" --> D["Look, and say: nothing measured"]
  B -- "no" --> E{"Code or picture"}
  E -- "code" --> F["What the code shows for sure"]
  E -- "picture" --> G["What can be seen,<br/>estimates called estimates"]
```

Without axe-core its rules read `unverified`. That is no pass.

## What it cannot tell
- That a page is accessible. A scan finds a part of the barriers; the report lists what people still have to check.
- That a page is good, or right for the brand.
- Anything about millimetres, brightness, a real device or another browser.

A finding that was meant so: record it as an exception with reason and person. A finding that is wrong: send the page and the line of `report.json`, so that it becomes a test.

## For other libraries
```mermaid
flowchart TD
  L["Library for one field"] -- "own sizes, states, limits, events" --> E["Scripts of this skill"]
  E -- "run.json, report.json" --> J["Its own judgement"]
```

Nothing of a field is built in here, and nothing here needs such a library. [How to add to it](../plugins/process/xnm-product-design/skills/xnm-browser-check/references/checks.md#another-library-can-add-to-this).

## For maintainers
| File | Is |
| --- | --- |
| `evals/browser/test_page_run.py` | Tests of the runner, and the scenarios of the three examples |
| `evals/browser/test_page_check.py` | Pages with planted faults and sound pages; `--axe` adds the tests with axe-core |
| `evals/browser/cases.json` | What an assistant should do, 64 cases, form checked without a browser |

**A new check:** an entry in `checks.json`, its measurement in `measure.js` or `page_check.py`, a page that has the fault, and a sound page that looks like it. Then the table in `references/checks.md`.

| Message | Do |
| --- | --- |
| playwright is not installed | Set up, above |
| refused: an address | The page loads from the network. Put the file beside the page, or allow the origin with `--allow-origin` |
| The page is empty | It may need its server. Start it and give its address on this computer |
| Results differ from run to run | Give `ready`, and `clock` for scenarios that wait |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
