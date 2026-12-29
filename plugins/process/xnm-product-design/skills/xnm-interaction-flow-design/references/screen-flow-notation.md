# Screen flow notation

A screen flow shows what the user sees and what moves them on. It is drawn portrait: the main path runs from top to bottom, branches go to the side.

| Element | Drawn as | Label |
|---|---|---|
| Entry point | Small filled circle, or a rounded tag when there are several | Where the user comes from |
| Screen | Rectangle with rounded corners | The screen's name as a noun: `Delivery address` |
| State of the same screen | Rectangle with a second line in the label | `Delivery address · error` |
| Dialog or sheet | Rectangle with a dashed outline, attached to its screen | Its title |
| Decision made by the system | Diamond | A question with a yes or no answer |
| User action | Arrow | Verb phrase: `taps Continue` |
| System event | Dashed arrow | `payment confirmed`, `session times out` |
| Exit | Ring with a dot | Where the user lands |

Rules:
- One flow per task. More than about 15 boxes: split by sub-task and link the parts by name.
- Every screen has at least one arrow out. A screen with none is a dead end and must be fixed or marked as an exit.
- Unhappy paths are drawn in the exception style (dashed outline, red) and stay to the side of the main path.
- Number the screens on the main path, so that a review can refer to them.

In Mermaid, use `flowchart TB` with the theme block of the library's diagram style.
