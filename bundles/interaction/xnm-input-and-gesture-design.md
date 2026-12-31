# xnm-input-and-gesture-design

> Design how people operate an interface with touch, mouse, keyboard and assistive input: target sizes, gestures and their visible alternatives, hover, focus order, shortcuts. Use when designing for more than one input method or adding gestures. Not for a full accessibility check (xnm-accessibility-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Input and Gesture Design

Use when a design must work under a finger, a mouse, a keyboard and a switch or voice control alike. An interface designed for one input method and patched for the others is slow on all of them.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-input-and-gesture-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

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
