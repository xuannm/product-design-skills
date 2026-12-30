# xnm-input-and-gesture-design

> Design how people operate an interface with touch, mouse, keyboard and assistive input: target sizes, gestures and their visible alternatives, hover, focus order, shortcuts. Use when designing for more than one input method or adding gestures. Not for a full accessibility check (use xnm-accessibility-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Input and Gesture Design

Use when a design must work under a finger, a mouse, a keyboard and a switch or voice control alike. An interface designed for one input method and patched for the others is slow on all of them.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-input-and-gesture-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Inputs
- Platforms and devices, and which input methods each supports.
- The screens and their interactive elements; any gestures planned.
- Context of use: one-handed, on the move, at a desk for hours, with gloves or wet hands.

## Process
1. **List the input methods** to support and the primary one per platform: touch, mouse or trackpad, keyboard, stylus, game or remote controller, voice control, switch access, screen reader gestures.
2. **Size and space the targets.**
   | Guide | Value |
   |---|---|
   | Comfortable touch target | 44 × 44 pt on iOS, 48 × 48 dp on Android, about 9 mm on any screen |
   | Smallest acceptable pointer target (WCAG 2.2, AA) | 24 × 24 CSS px, or enough spacing around a smaller one |
   | Spacing between touch targets | At least 8 dp/pt |
   The visible shape may be smaller than the target. Frequent and primary actions go where the hand rests: the lower half of a phone, the edges and corners of a pointer screen.
3. **Design each gesture with its alternative.** Tap needs none. Every other gesture needs a visible control that does the same thing:
   | Gesture | Typical use | Visible alternative |
   |---|---|---|
   | Swipe on an item | Reveal actions, dismiss | A menu or buttons on the item |
   | Drag | Reorder, move | "Move up / down" or a menu |
   | Pinch | Zoom | Zoom buttons |
   | Long press | Context menu | A "more" button |
   | Pull | Refresh | A refresh control |
   | Multi-finger or path gesture | Shortcuts | A single-pointer control |
   Do not take over gestures the platform owns (edge swipes for back, system panels).
4. **Make gestures discoverable and forgiving:** a visible hint (a handle, a peeking edge), movement that follows the finger, a threshold before commit, and release-to-cancel when the pointer moves away.
5. **Design for pointer.** Hover reveals nothing that is needed and unavailable otherwise; hover states confirm what is clickable; context menus duplicate visible actions; cursors match the action.
6. **Design for keyboard.** Every action is reachable in a logical focus order that follows reading order; focus is always visible and never hidden behind sticky parts; dialogs trap focus and return it on close; arrow keys move within a composite control (tabs, menus, grids) and Tab moves between controls.
7. **Add shortcuts** for frequent actions in tools used for hours: follow platform conventions, show them in menus and tooltips, provide a list, and let single-key shortcuts be turned off or remapped.
8. **Several ways at once:** the last one used leads (a mouse moved shows hover, a key pressed shows focus); changing the way loses no selection and no text; for voice, remote or rotary control say what is chosen now and how to get out.
9. **Check the combinations:** touch on a laptop, keyboard on a tablet, zoom at 200 %, a screen reader changing what gestures mean.

## Rules
| Code | Rule |
|---|---|
| INP-01 | Touch targets meet the platform's comfortable size; no pointer target is below 24 × 24 CSS px without spacing |
| INP-02 | Every gesture other than tap has a visible single-pointer alternative |
| INP-03 | Dragging has an alternative that needs no dragging |
| INP-04 | An action fires on release, and moving away before release cancels it |
| INP-05 | Nothing necessary is available on hover only |
| INP-06 | Every function works with the keyboard alone, in an order that follows the layout |
| INP-07 | Keyboard focus is always visible and not covered by other content |
| INP-08 | Custom gestures do not override system gestures |
| INP-09 | Shortcuts follow platform conventions, are listed, and single-character ones can be turned off |
| INP-10 | Shaking, tilting or other device motion is never the only way to do something |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Target | 20 px icon buttons side by side | 24 px icons in 48 dp targets with 8 dp between |
| Swipe | Swipe left is the only way to delete | Swipe left, or open the item menu and choose Delete |
| Reorder | Drag only | Drag handle, plus "Move up" and "Move down" in the menu and with the keyboard |
| Hover | Row actions appear only on hover | Actions visible on focus and in a "more" menu; shown on touch |
| Focus | Outline removed "because it is ugly" | A 2 px focus ring with 3:1 contrast, designed for the brand |
| Shortcuts | Undocumented single letters that fire while typing | `?` opens the list; single-key shortcuts off in text fields and can be disabled |

## Output
```
# Input and gesture design – <product or screen> – <date>
## Input methods per platform, primary first
## Target sizes and spacing used
## Gesture table: gesture · where · result · visible alternative · hint · cancel behaviour
## Pointer behaviour: hover, context menu, cursor
## Keyboard: focus order per screen · composite controls and their keys · focus management in dialogs
## Shortcut list
## Combinations checked and open issues
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
