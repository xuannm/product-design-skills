# Stock of a tool library

An invented example. [Prototype](index.html) · [scenarios](scenarios.json) · [what is checked](check.json)

## Brief
A neighbourhood lends tools. Volunteers at the desk must find out within seconds whether something is in, and when it comes back.

## Requirements
| Nr. | Requirement |
| --- | --- |
| REQ-1 | Search by name or number |
| REQ-2 | Filter by status, sort by a column, also on a phone |
| REQ-3 | Details without leaving the list |
| REQ-4 | Loading, an empty stock, nothing found and an error each say what can be done |

## Open it
Save the folder and double-click `index.html`. `?show=error` and `?show=none` show the error and the empty stock.

To run the scenarios, from the top folder of the repository:
```
python plugins/process/xnm-product-design/skills/xnm-browser-check/scripts/page_run.py docs/examples/prototypes/inventory/index.html --view desktop,mobile --scenarios docs/examples/prototypes/inventory/scenarios.json
python plugins/process/xnm-product-design/skills/xnm-browser-check/scripts/page_check.py docs/examples/prototypes/inventory/index.html --config docs/examples/prototypes/inventory/check.json
```

## What should happen
- Loading is announced, then the list appears
- Search finds by name and by number
- A filter that leaves nothing explains itself and can be undone
- Sorting by a column, and back (only in: desktop, laptop, wide)
- Sorting on a small screen (only in: mobile, small-mobile)
- Details open, and the focus comes back after closing
- After an error the list can be loaded again
- An empty stock says what to do

## Evidence
| | |
| --- | --- |
| Run | 2026-12-28, Chromium 159.0.8154.112, desktop and mobile: passed. [All steps](evidence/run.json) |
| Version | sum of the files `a6f201c73d74`; a changed file makes this evidence out of date |
| Looked at | by the assistant that made it |
| Seen by a designer, tried with users | no |

![One state of the prototype](evidence/detail-desktop-detail.jpg)
![Another state](evidence/filter-and-nothing-found-mobile-nothing-found.jpg)

## Limits
24 tools, no paging. Nothing can be lent or returned.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
