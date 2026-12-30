# Screen flow notation

A screen flow shows what the user sees and what moves them on.

## Divide before drawing
1. List the results people come for: book, change, cancel, get in. Each is a use case with its own flow, name (verb and object) and ID.
2. Steps that several use cases take, such as signing in or paying, are drawn once as a shared part. The others name it and link to it.
3. A main path of more than 6 screens, or a branch of 4 or more, holds another use case. Take it out and link it.
4. Before the flows stands an overview of one page: the use cases in order of use, how they lead to each other, how far each is.

Do not cut by screens or by equal length: a part that ends without a result for the person is not a use case.

## Which form
| Reader and question | Form | Direction |
|---|---|---|
| Who decides: what is there, how far is it | The overview | One landscape page |
| Finding the steps before there are screens | Diagram of boxes, notation below | **Upright:** main path from top to bottom, branches to the side |
| Design team: what does one see and tap | Real screens side by side (wireflow) | **Horizontal:** main path from left to right, branches in one row below their step |
| Developers and testers | The same, with a table: screen, when, what it shows, what follows | Beside the flow |

In real screens an arrow begins at the control that is used, and that control is outlined. A branch ends with words ("Back to step 2", "Goes on in UC-03"), not with a long line back across the page. How it is built in Figma: `flow-pages.md` in the references of `xnm-figma-production`; without that skill these rules are enough.

## Notation for the diagram of boxes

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
- One flow for each use case. More than about 15 boxes: a use case is hidden in it; take it out and link the parts by name.
- Every screen has at least one arrow out. A screen with none is a dead end and must be fixed or marked as an exit.
- Unhappy paths are drawn in the exception style (dashed outline, red) and stay to the side of the main path.
- Number the screens on the main path, so that a review can refer to them.

In Mermaid, use `flowchart TB` with the theme block of the library's diagram style.
