# Questions a practised designer asks

For a review or a design of ordinary software. Go to the lines whose **thing is on the screen**; take the three to seven that would hurt here. Never hand over the list. What the material does not show is a question or "not checked", not a fault.

| On the screen | Ask first | Then | Look up |
|---|---|---|---|
| **list with a filter** | is a new or changed thing still to be seen? does its state still fit the filter after the action? | back from a detail: same place? | `after-the-action.md` (I) |
| **boxes in front of rows** | this page or all? what do the others that are not seen get? | some not allowed? some fail? | `data-tables.md` (D) |
| **save** | where does one land, how does one see it? | twice pressed, no answer, somebody else was faster | `behaviour.md` (I) |
| **delete, archive, send** | can it be taken back? how? | is the question needed? where is the focus afterwards? | `after-the-action.md` (I) |
| **"Done"** | done, or only accepted? | how does one learn the end? | `behaviour.md` (I) |
| **form** | what is set beforehand, and is it right for most? | very long, one letter, pasted; missing thing in the middle | `controls.md` (F), `form-cases.md` (F) |
| **long form** | what if somebody comes to the desk, the session ends, one presses back? | where is the draft? | `after-the-action.md` (I) |
| **search** | Enter, Escape, no mouse? | without accents, codes, late answers, nothing because of the filter | `search-behaviour.md` (Q) |
| **dialog** | does one need what is behind it? what if it is closed half-way? | dialog on dialog | `where-it-opens.md` (I) |
| **short message** | would it matter if one missed it? | heard by a screen reader? on another page? | `where-it-opens.md` (I) |
| **numbers** | nothing, zero, not known, out of date: told apart? | of what is the sum? | `data-and-recovery.md` (S) |
| **live or renewed data** | does it disturb somebody who works or reads? | how old is it? what if it stops? | `loading.md` (S) |
| **menu, tabs** | where am I, how do I get back? | another role; opened by a link | `where-it-opens.md` (I) |
| **schedule, job** | who notices that it failed? | whose time? missed runs? | `scheduled-work.md` (I) |
| **"for you", suggested, automatic** | what if the guess is wrong? | without data, after a no, why this | `adaptive.md` (I) |
| **wide table** | what do people compare on the phone? | which column stays? | `data-tables.md` (D) |
| **swipe, drag, hover** | who does not find it or cannot do it? | another way by one press (WCAG 2.2, 2.5.1 and 2.5.7) | `xnm-input-and-gesture-design` |
| **pictures** | fails, any proportion, other language? | in words | `images.md` (W) |

In the references of: I `xnm-interaction-flow-design` · D `xnm-data-visualization-design` · F `xnm-form-design` · Q `xnm-search-ux-review` · S `xnm-states-and-feedback-design` · W `xnm-spec-writer`.

## Going through one action
What does the person want, and what do they know now? → at once → at the end → fails → broken off → back again → somebody else → none, one, many → small window, no pointer, no sight → the service cannot do it. In the head; written down is only what changes the design.

## How sure is a rule?
| Label | May say |
|---|---|
| Standard, Platform | must, with clause or link, looked up for the version |
| Technical limit of the project | cannot, with who said so |
| Research | tends to, with the study and its conditions |
| Judgement | usually, because … |
| Guess | to be tried: … |

**The project decided otherwise?** Its approved decision stands. Say once what it costs, whom, and how to find out. Only access, safety, law, loss of money or data are raised again. Its own component or wording goes before ours.

**It is good as it is.** Then say so and what carries it. **Two ways are right:** say on what it hangs, recommend one for the likelier case.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
