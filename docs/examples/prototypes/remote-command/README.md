# Roof vent of a greenhouse

An invented example. [Prototype](index.html) · [scenarios](scenarios.json) · [what is checked](check.json)

## Brief
A gardener opens a roof vent from a tablet. The command goes over a radio link; the motor answers late, refuses in strong wind, or not at all. Input was a list of messages from engineering, not a screen.

## Requirements
| Nr. | Requirement |
| --- | --- |
| REQ-1 | The screen shows the last reported position, never the wish |
| REQ-2 | Requested, moving, confirmed, refused, no answer and not reachable are told apart |
| REQ-3 | A refusal gives its reason and can be repeated |
| REQ-4 | While a command runs no second one can be sent |
| REQ-5 | Without a connection no position is claimed |

## Open it
Save the folder and double-click `index.html`. The page simulates the motor. `?sim=external` hands the motor to a scenario, which sends `vent-moving`, `vent-confirmed`, `vent-refused` and `vent-offline`.

To run the scenarios, from the top folder of the repository:
```
python plugins/process/xnm-product-design/skills/xnm-browser-check/scripts/page_run.py docs/examples/prototypes/remote-command/index.html --view desktop,mobile --scenarios docs/examples/prototypes/remote-command/scenarios.json
python plugins/process/xnm-product-design/skills/xnm-browser-check/scripts/page_check.py docs/examples/prototypes/remote-command/index.html --config docs/examples/prototypes/remote-command/check.json
```

## What should happen
- Open is shown only when the vent reports it
- A refusal keeps the last position and can be repeated
- Silence is neither success nor failure
- Without a connection no position is claimed and nothing can be sent
- The built-in simulation runs from closed to open

## Evidence
| | |
| --- | --- |
| Run | 2026-12-27, Chromium 159.0.8154.112, desktop and mobile: passed. [All steps](evidence/run.json) |
| Version | sum of the files `509ad0df04dc`; a changed file makes this evidence out of date |
| Looked at | by the assistant that made it |
| Seen by a designer, tried with users | no |

![One state of the prototype](evidence/confirmed-desktop-requested.jpg)
![Another state](evidence/timeout-mobile-timeout.jpg)

## Limits
The limit of 8 seconds and all messages are invented. Engineering would have to give the real ones. The pattern fits any system that answers later.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
