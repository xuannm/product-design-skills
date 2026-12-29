# Scenarios and evidence

## A scenario
A JSON file. Each scenario starts in a fresh browser, so none depends on another.
```json
{
  "ready": ".list-item",
  "scenarios": [
    {"id": "save", "title": "A change can be saved", "views": ["desktop", "mobile"], "start": "#profile", "clock": true,
     "steps": [
       {"do": "type", "target": {"label": "Full name"}, "text": "Ines Moreau"},
       {"do": "click", "target": {"role": "button", "name": "Save"}},
       {"do": "advance", "ms": 1000},
       {"expect": "visible", "target": {"text": "Changes saved."}},
       {"shot": "saved"}
     ]}
  ]
}
```

| Field | Meaning |
|---|---|
| `ready` | The page counts as loaded when this element is visible. Optional |
| `start` | Added to the address: `#part` or `?state=error` |
| `views` | Only in these sizes. Without it: in all that were asked for |
| `clock` | `true` stops the time of the page; `advance` moves it. Waiting times of any length then pass at once and always in the same way |
| `within` | On a step: how many seconds it may take, 3 without it |
| `errors_expected` | `true` when an error in the console belongs to the case |

**Actions** (`do`): `click`, `tap`, `double-click`, `hover`, `focus`, `type` with `text`, `clear`, `select` with `value`, `check`, `uncheck`, `press` with `key`, `go` with `to`, `back`, `reload`, `advance` with `ms`, `emit` with `event` and `detail`.

**Expectations** (`expect`): `visible`, `hidden`, `text`, `contains`, `value`, `count`, `enabled`, `disabled`, `checked`, `unchecked`, `focused`, `attribute` with `name`, `address`, `title`, `state` with `key`. The value stands in `is`.

**Targets**, exactly one: `{"role": "button", "name": "Save"}`, `{"label": "Email"}`, `{"text": "Saved"}`, `{"testid": "total"}`, `{"css": ".total"}`. Names count exactly; `"exact": false` allows a part. `"in"` holds another target to search in, `"nth"` counts from 0. Take the first kind that works: a target that people can name also shows that the control has a name. There is no way to click at a coordinate.

**State.** When the page keeps `window.prototypeState = {...}`, `{"expect": "state", "key": "saved.name", "is": "Ines"}` reads it. Use it beside what can be seen, not in its place.

**Events from outside.** `emit` sends a `CustomEvent` to the window. It stands for anything that does not come from the user: an answer of a system, a message, a changed condition.

## Good scenarios
- One goal of the user each, with the way that goes wrong beside the way that works.
- After every action the result that a person would notice. A click that raised no error shows nothing.
- The names on the screen, not the structure of the code.

## The evidence
`run.json` holds: page, a sum over all files the page used, time, browser and version, settings, every step with what was expected and what was seen, errors, missing files, refused addresses, names of the pictures, `levels` and `not_verified`.

| Status | Meaning |
|---|---|
| `passed` | All that was asked for ran, and every expectation held |
| `failed` | At least one expectation did not hold, or the page reported an error |
| `partial` | Something could not be run; the rest passed |
| `blocked` | The page did not come up |
| `skipped` | A step after a failed one, or a scenario made for another size |
| `unverified` | No browser here. Nothing was opened |

The sum changes with the files. Evidence with another sum belongs to another version.

## When it does not run
| Message | Do |
|---|---|
| playwright is not installed | `pip install playwright`, then `playwright install chromium`, if the user agrees to install |
| no browser could be started | An installed Chrome or Edge is used too; otherwise as above |
| `refused: https://…` | The page loads something from the network. Put the file beside the page, or allow the origin on purpose with `--allow-origin` |
| 2 elements fit | Name the target more exactly, or say in which part it stands with `in` |
| something else lies on top of it | Often a real fault. Look at the picture of the step |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
