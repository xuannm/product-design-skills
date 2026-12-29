# State coverage of a design

Which states, errors and unusual cases does this design have to show, which does it show, and which has nobody looked at?

| File | For |
| --- | --- |
| [Design-State-Coverage.xlsx](Design-State-Coverage.xlsx) | your project, empty |
| [Design-State-Coverage.example.xlsx](Design-State-Coverage.example.xlsx) | a filled example; the project is invented |

On GitHub, open a file and choose **Download raw file**. The same two files are inside the installed plugin. If your assistant cannot open them there, download the file and attach it to the chat, or say: "Make me a table with these columns."

## Begin
1. One row for each screen in `01-Screens`.
2. What can happen goes into `03` to `06`, each case once. Or say: "Fill in the state coverage for these screens."
3. Look, then set *Coverage status*. `10-Summary` counts by itself.

## How it counts
| Word | Means |
| --- | --- |
| Present | seen, complete |
| Partial | seen, something is lacking |
| Missing | the place was read, it is not there |
| Not applicable | cannot happen here |
| Not checked | nobody has looked, or only a picture was there |
| Blocked by missing information | cannot be judged until somebody answers |

- **Looked at** = (Present + Partial + Missing + Not applicable) / all listed. It tells how far the review is.
- **Designed** = Present / all that apply. Not checked, Blocked, Partial and Missing stay in the denominator: what nobody has seen never counts as good.
- The **verdict** goes by the critical cases first. 99 of 100 with a critical one missing is "Not ready".
- 100 % means: of what was listed. The list may lack something.

You may add rows, columns and sheets of your own, and move columns. No macros, no links to other files. No passwords or personal data in it.

More: [When things do not go as drawn](../../docs/states.md)

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
