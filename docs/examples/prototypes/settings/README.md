# Settings of a rowing club app

An invented example. [Prototype](index.html) · [scenarios](scenarios.json) · [what is checked](check.json)

## Brief
"Tidewater" sends members of a rowing club messages about crews, weather and news. They change their name, address and alerts in the settings. Support says: they are not sure whether something was saved.

## Requirements
| Nr. | Requirement |
| --- | --- |
| REQ-1 | Name and email address can be changed, saved and cancelled |
| REQ-2 | A wrong address is named at the field |
| REQ-3 | Turning alerts off switches off the three kinds below it, and says so |
| REQ-4 | A save that fails keeps what was typed |
| REQ-5 | Leaving with changes asks first |
| REQ-6 | Signing out other devices is confirmed first |

## Open it
Save the folder and double-click `index.html`. `?fail` makes the first save fail. `#alerts` and `#security` open the other parts.

To run the scenarios, from the top folder of the repository:
```
python plugins/process/xnm-product-design/skills/xnm-browser-check/scripts/page_run.py docs/examples/prototypes/settings/index.html --view desktop,mobile --scenarios docs/examples/prototypes/settings/scenarios.json
python plugins/process/xnm-product-design/skills/xnm-browser-check/scripts/page_check.py docs/examples/prototypes/settings/index.html --config docs/examples/prototypes/settings/check.json
```

## What should happen
- A change can be saved and stays
- Turning alerts off disables the three kinds
- Cancel brings the old value back
- A wrong address is named at the field
- A failed save keeps the changes and can be repeated
- Leaving with changes asks first
- Signing out other devices is confirmed first

## Evidence
| | |
| --- | --- |
| Run | 2026-12-28, Chromium 159.0.8154.112, desktop and mobile: passed. [All steps](evidence/run.json) |
| Version | sum of the files `8c36c779f81d`; a changed file makes this evidence out of date |
| Looked at | by the assistant that made it |
| Seen by a designer, tried with users | no |

![One state of the prototype](evidence/change-and-save-mobile-saved.jpg)
![Another state](evidence/failed-save-desktop-not-saved.jpg)

## Limits
Saving waits 900 ms and stores nothing. Email addresses are checked for their form only.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
