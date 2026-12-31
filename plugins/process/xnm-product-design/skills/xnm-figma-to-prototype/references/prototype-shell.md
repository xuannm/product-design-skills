# Prototype shell for a study or a demonstration

`prototype-shell.html` beside this page is a complete example (invented): a plan, a session, results, a demo, a check. **Copy the file and replace its parts 1, 3, 4 and 5.** Parts 2 and 6 are the workspace of the researcher; they stay as they are. Do not write a console of your own. One file, nothing from the network.

## What the researcher gets
| Page | For |
|---|---|
| **Plan** (opens first) | Topic, why this study, what will be decided and by whom, research questions, what is expected, method and why this one, who takes part, tasks, what is measured with its aim, words before and after, limits |
| **Session** | Tasks with the words to read aloud on the left, the prototype in the middle, situation, time, result, ease and notes on the right |
| **Results** | For each task how many did it alone, median time and ease; every run in a table; CSV, JSON, copy |
| **Demo** | One story, step by step, the same every time; arrow keys; never counted as a result |
| **Check** | What can be tested without a person: gaps in the plan, ways without a screen, dead controls, missing words |
| **About** | Build, what is simulated, each screen with the frame it comes from |

The top bar holds the logo (the team's, or a mark from the initials of the author) and the language switch at the right; the footer stays in place and names author, version, created and changed. Ask for the author once.

**Room decides what is seen.** Wide window: all three columns stay open, nothing covers the prototype. Middle: prototype and one column. Small, or the participant's device: one at a time, and three quick taps in the top left corner (or Shift + I) bring the controls back. "Second window" puts the controls on another screen of the same computer.

## What to replace
| Part | Holds |
|---|---|
| 1 | Colours and type of the product. The workspace keeps its own quiet look; `--lab-accent` may take the colour of the team |
| 3 | Screens: `<section data-screen="name" data-from="frame">`. `data-go` leads on, `data-out` answers "Not part of this test", `data-name` names a control in the log, `data-t` marks a text for other languages |
| 4 | `STUDY`: plan, tasks, situations, demo, what is faked, languages, size of the device |
| 5 | Behaviour of the screens, and `productReset` that clears everything a person left |

- **Plan:** from `xnm-usability-test-plan` or what the user said. What nobody decided stays empty; the page shows "Not decided yet" and Check names it. Never fill in a reason, a number of people or an aim.
- **Situations** are what the researcher changes around the person (connection, role, an empty account, a message that comes in). Each is a switch with **all its values, the one that holds now, and one sentence on what will be seen and how it goes back**. A button that only says "Scenario 3" leaves the researcher guessing.
- **Languages:** the team's language first, then English. A text is a string or `{en: '...', xx: '...'}`; words of the workspace for another language go into `UI`.
- `success` is the name of a screen or a function. `rec('error', 'what')` counts an error.
- Addresses: `?task=T1` starts a task, `?demo` the demo, `?plain` shows only the screen.

## What is kept
Times, screens, names of controls, places of taps, results, notes. Typed text is never kept, only its length. Results stay in this browser until they are deleted; export them after each day.

## Not covered
No sound or screen recording, no several devices in one table, no proof of a real device. Gestures of several fingers and long presses are written in part 5 with pointer events and tried on the device itself.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
