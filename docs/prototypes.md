# Prototypes you can click

Say what you want to try, give what you have, and get something that opens in a browser. You need no code and no design file.

## Ask for one
| You have | You say |
| --- | --- |
| An idea | "Make something I can click through before the meeting." |
| Requirements | "Turn this PRD into a prototype. Mark what you assumed." |
| A screenshot | "Rebuild this screen so that I can try it." |
| An API or state logic | "Show me every state people can see, and let me switch between them." |
| A prototype | "Add pick-up to the delivery screen, leave the rest." |
| A project in code | "Add this to our project, with our components." |

**Vietnamese:** "Làm cái prototype chạy được cho mình xem trước."
**Vietnamese:** "Từ screenshot này làm lại cho mình bấm thử được."
**Vietnamese:** "Chỉnh đẹp hơn nhưng giữ nguyên các bước."
**Vietnamese:** "Mở lên, bấm thử luồng chính rồi chụp cỡ điện thoại và máy tính."

## Open it, change it, pass it on
- **Open:** double-click the HTML file. It needs no network. "Start again" or a new load brings back the beginning.
- **Change:** say what is wrong in your own words, with the screen. Name the version if there are several.
- **Pass on:** send the file. Developers also need its scenarios and the list of what is simulated: "Prepare this for the developers."

## What happens
```mermaid
flowchart TD
  A["Request and material"] --> B["Smallest path that answers the question"]
  B --> C["Prototype"]
  C --> D{"Can a browser be driven here"}
  D -- "yes" --> E["Open, click through, take pictures"]
  D -- "no" --> F["Code or numbered screens,<br/>called not run"]
  E --> G{"Something broken"}
  G -- "yes" --> H["Correct the cause"]
  H --> E
  G -- "no" --> I["File, what works, what is simulated"]
```

Any step can be the first one. A small change to a file does not start at the requirements.

```mermaid
flowchart TD
  O["Scenario: what to do, what must be seen"] --> P["Fresh browser, one size"]
  P --> Q["Action"]
  Q --> S["Is the expected thing visible"]
  S -- "no" --> T["Failed, with picture"]
  S -- "yes, more steps" --> Q
  S -- "yes, last step" --> U["Passed"]
```

## What the words mean
| You read | It means | It does not mean |
| --- | --- | --- |
| written, not run | The file exists | that it works |
| opened | It came up without errors | that the buttons work |
| scenario passed | These steps gave the expected result, in the sizes named | that other ways work too |
| looked at | The assistant saw the pictures | that a designer finds it good |
| approved | A named person said so | |

## Where it works
| Assistant | Makes the file | Runs it itself |
| --- | --- | --- |
| Claude Code, Codex | yes | yes, with Python, `playwright` and a browser: [setup](browser-check.md#set-up) |
| Claude and ChatGPT on the web or desktop | yes, as a file or in the preview | depends on the session. It says when it did not |
| Any other chat | as text to save, or as numbered screens | no |

## Three examples
Each has a brief, requirements, the prototype, scenarios and the evidence of a run. All are invented.

| Example | Shows |
| --- | --- |
| [Settings](examples/prototypes/settings/README.md) | saving, cancelling, a failed save, a question before leaving |
| [Stock of a tool library](examples/prototypes/inventory/README.md) | search, filter, sorting, details, loading, empty, error |
| [Roof vent of a greenhouse](examples/prototypes/remote-command/README.md) | a command to a system: requested, moving, confirmed, refused, no answer, not reachable |

## Limits
- Payments, messages and saving are simulated. What the real system does is for engineering to confirm.
- A prototype is no production code, also when it looks finished.
- A browser on a computer is no phone. For sessions with people, try it on their device.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
