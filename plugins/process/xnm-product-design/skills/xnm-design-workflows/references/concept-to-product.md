# From an agreed concept to a system and all its screens

Read this when a concept is agreed on and the whole interface with its design system is to be made from it. No concept yet: ask for one, or for examples to follow; do not invent a look and call it agreed. A system that is there and only looked after: `xnm-design-system-governance`.

**Contents:** The steps · Why in this order · Rules

| Step | Does | Runs | The user |
|---|---|---|---|
| 1 Read | What is the concept's own and has to stay, what it does not show (states, sizes, themes, hard cases) | `xnm-concept-to-system`, steps 1 and 2 | says what must not be lost |
| 2 Choose the base | Use the system that is there, extend it, or make one; what each costs | `xnm-concept-to-system`, its modes | **decides** |
| 3 Ground | Colour, type, space, shape, motion, with the themes that are wanted | `xnm-design-tokens`, `xnm-color-system`, `xnm-typography-system`, `xnm-layout-grid-design` | comments, agrees |
| 4 First parts | Only the components the screens of step 5 need | `xnm-component-spec`, `xnm-figma-production` | looks at them in use, not in a list |
| 5 Proof | Two or three of the hardest screens, real content, made only of steps 3 and 4 | `xnm-figma-production`; the loop with comments of `topic-life.md` | **comments until it is right** |
| 6 All screens | Flow by flow, every state; missing parts are added to the system, not to the screen | WF-13 for each flow | agrees, flow by flow |
| 7 Check | Parts and values are the system's, states are complete, one family | `xnm-design-system-lint`, `xnm-abnormal-case-finder`, WF-05 | decides what is mended |
| 8 Documents | | `official-documents.md` of `xnm-spec-writer` | releases |

**Why in this order.** A concept shows the best day. Step 5 meets the long name, the empty list, the error and the second theme while three screens have to be changed and not a hundred.

## Rules
- A list of all flows and screens stands before step 6, with its number: the user sees how large it is and may cut it.
- A screen that needs an exception shows that a part or a value is missing, or that the screen is wrong. Decide which; change it in one place.
- What the concept promises and the technology may not carry is asked in step 1, not found in step 8.
- The concept changed on the way: say what and why, beside the picture that was agreed on.
- Large: one flow is brought to step 7 first, then the others follow.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
