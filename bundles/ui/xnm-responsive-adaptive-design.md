# xnm-responsive-adaptive-design

> Design how a screen adapts across window sizes and devices: breakpoints set by content, what reflows, stacks, collapses or changes pattern, and what each input method changes. Use when a design exists for one size only. Not for defining the grid itself (use xnm-layout-grid-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Responsive and Adaptive Design

Use when a design drawn at one size must work at all of them. Adapting is not shrinking: each size keeps the same content and tasks, and changes arrangement and pattern to suit the space and the input.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-responsive-adaptive-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending a person lands somewhere and sees there how it stands, as far as that is confirmed: on its way, done, refused, not known. The earlier place is as it was, and there is a way on. That a request was accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. Nobody has to ask for this, nor for the unusual cases. If what is entered or recorded tells something about a person that others must not learn, the design itself answers it (who can see or hear it, what stays on the device, who gets it), not only a note at the end. Before the result goes out, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the few that matter here, usually three to seven, into the result: as a variant, a working state or a short note, not as another screen for each. Say what a service would have to offer for it, and invent nothing it does not. A first idea gets the most important two or three in one line. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- The screens, at the size they were designed.
- Target devices and window sizes, including split screen, resized windows, zoom to 400 % and both orientations.
- The grid and window classes, if defined.
- Which tasks matter most at each size, from analytics or research if available.

## Process
1. **Rank the content** of each screen; small windows show it in that order.
2. **Find the breakpoints from the content.** Widen and narrow the design until it breaks (lines too long or short, items wrapping badly, tables overflowing) and place a breakpoint there. Then align these with the product's window classes.
3. **Choose how each region adapts:**
   | Technique | What happens | Typical use |
   |---|---|---|
   | Reflow | Columns become rows | Card grids, forms |
   | Resize | Fluid width within limits | Text columns, media |
   | Reposition | A region moves | Sidebar under the content |
   | Reveal or hide behind a control | Secondary content collapses | Filters into a sheet |
   | Change pattern | A different component for the same job | Table to list; tabs to a select; side navigation to a bottom bar |
   | Divide | One screen becomes two steps | List and detail side by side, or one after the other |
   Content and functions are never removed at small sizes; they may be moved one step away.
4. **Adapt navigation by window class:** bottom bar or drawer for compact, rail for medium, permanent side navigation for expanded. Keep the destinations and their order.
   Ask first what people do there on the small screen; a table in which they compare does not become cards (`data-tables.md` in the references of `xnm-data-visualization-design`).
5. **Adapt to input, not only to size.** No swipe, drag or hover is the only way to an act. A large touch screen still needs touch targets; a small window on a desktop still has hover and a keyboard. Decide by capability, not by width.
6. **Handle the hard components:**
   | Component | Small-window approach |
   |---|---|
   | Data table | Priority columns plus a detail view; or cards; horizontal scroll with a fixed first column as a last resort |
   | Long form | One column; steps if long |
   | Dialog | Full-screen sheet |
   | Charts | Fewer ticks and labels, legend below, values on tap |
   | Toolbars | Overflow menu ordered by frequency |
7. **Design for zoom and text size.** At 320 CSS px wide (which is 400 % zoom on a 1280 px window) content reflows to one column with no horizontal scrolling, except for content that needs two dimensions. Enlarged text does not clip.
8. **Respect the device:** safe areas, notches and system bars; the on-screen keyboard not covering the active field; landscape; foldable and split postures where targeted.
9. **Specify** each screen at every window class, with the rule for what happens between them, so that developers build behaviour and not three fixed pictures.

## Rules
| Code | Rule |
|---|---|
| RSP-01 | Breakpoints come from where the content breaks, mapped to the product's window classes |
| RSP-02 | Every size offers the same content and functions; nothing is available on large windows only |
| RSP-03 | Each region has a stated adaptation technique |
| RSP-04 | At 320 CSS px wide there is no horizontal scrolling for one-dimensional content |
| RSP-05 | Touch target and input rules follow the input method available, not the window width |
| RSP-06 | Navigation keeps its destinations and order across window classes |
| RSP-07 | The on-screen keyboard and system areas never cover the active field or primary action |
| RSP-08 | Orientation is not locked unless the task requires it |
| RSP-09 | The spec states behaviour between breakpoints, not only at them |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Breakpoints | "iPhone, iPad, desktop" | 600, 840 and 1200 px, where the card grid and the table actually break |
| Small windows | Export and bulk edit missing on mobile | Both present, in the overflow menu |
| Table | Eight columns squeezed to unreadable widths | Name, status and amount shown; a tap opens the rest |
| Navigation | Side navigation becomes a different set of items in a menu | The same five destinations in a bottom bar |
| Zoom | At 400 % the page scrolls in both directions | One column, no sideways scrolling |
| Spec | Three static mock-ups | Mock-ups plus rules: "cards: 1 column under 600, 2 to 839, 3 above; minimum card width 280" |

## Output
```
# Responsive design – <screen or product> – <date>
## Content priority per screen
## Breakpoints and the reason for each
## Adaptation table: region · compact · medium · expanded · large · technique
## Navigation per window class
## Component adaptations: tables, forms, dialogs, charts, toolbars
## Input capabilities and what they change
## Zoom, text size, safe areas, keyboard, orientation
## Rules between breakpoints (minimum and maximum widths, wrapping)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
