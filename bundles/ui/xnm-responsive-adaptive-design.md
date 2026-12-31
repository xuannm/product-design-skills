# xnm-responsive-adaptive-design

> Design how a screen adapts across window sizes and devices, and a component to the space it gets: breakpoints set by content, what reflows, stacks, collapses or changes pattern, and what each input method changes. Use when a design exists for one size only, or a component breaks in a narrow column. Not for defining the grid itself (xnm-layout-grid-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Responsive and Adaptive Design

Use when a design drawn at one size must work at all of them. Adapting is not shrinking: each size keeps the same content and tasks, and changes arrangement and pattern to suit the space and the input.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-responsive-adaptive-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- The screens, at the size they were designed.
- Target devices and window sizes, including split screen, resized windows, zoom to 400 % and both orientations.
- The grid and window classes, if defined.
- Which tasks matter most at each size, from analytics or research if available.
- For a component: the places it stands in and the width it gets in each.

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
   **By its own space, not by the window:** the window decides regions and navigation; a component that stands in places of different width (card, table, toolbar, chart) takes its shape from the width it gets there. The same card can have 300 px in a side column on a desktop and 700 px on a tablet. List the places, narrow the component until its content breaks, set the threshold there. Buttons, labels and fields only stretch and wrap. How, example, handover: `references/component-width.md`.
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
| RSP-10 | A component used in places of different width changes shape by the space it gets, not by the window; its thresholds are stated that way |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Breakpoints | "iPhone, iPad, desktop" | 600, 840 and 1200 px, where the card grid and the table actually break |
| Small windows | Export and bulk edit missing on mobile | Both present, in the overflow menu |
| Table | Eight columns squeezed to unreadable widths | Name, status and amount shown; a tap opens the rest |
| Navigation | Side navigation becomes a different set of items in a menu | The same five destinations in a bottom bar |
| Component | "Desktop: wide card", also in a side column of 300 px, where the amount is cut off | "Wide from 448 px of its own space, else narrow": narrow in the side column, wide in the main area |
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
## Components by their own space: places and widths · shapes · thresholds · smallest width
## Input capabilities and what they change
## Zoom, text size, safe areas, keyboard, orientation
## Rules between breakpoints (minimum and maximum widths, wrapping)
```

---

## File: `references/component-width.md`

# Components that follow the space they get

For a component that stands in places of different width. The window decides the page: regions, columns, navigation. The space a component gets decides its shape. A wide window does not mean a wide place.

## Which components need it
| Component | What to do |
|---|---|
| Stands in places of clearly different width and has parts to arrange: card, table, toolbar, chart, filter bar, form group | Work out its shapes, as below |
| Button, label, field, badge, plain text | No threshold: it stretches within limits and wraps |
| Exists once, at page level: top bar, main navigation | Follows the window |

First try without a threshold: fluid width, wrapping, a minimum column width. A threshold is for a change of arrangement that wrapping cannot give.

## Working out the shapes
1. **List the places** and the real width in each: the inner width of the region, without its padding, at every window class, also with a side panel open. Take it from the layout or measure it; an unknown width is a question.
2. **Narrow it slowly with the hardest content:** longest name, largest amount, all actions, longest language. Note the width at which it breaks and what breaks. The threshold lies just above.
3. **Keep few shapes,** two, seldom three. A threshold that no place ever crosses is dropped.
4. **Say what changes** in each shape: order, arrangement, what moves behind a control. Nothing is lost, reading and focus order still match what is seen.
5. **Below the narrowest shape:** the smallest width the component stands. A place narrower than that gets another component, or the page changes.

Pointer, touch and target size follow the input, never the width of the component.

## Example (invented)
An order card: number, status, amount, two actions.

| Window | Place | Space for the card | By window (from 840) | By its own space (from 448) |
|---|---|---|---|---|
| 1440 | side column | 300 | wide shape, amount cut off | narrow shape, fits |
| 1440 | main area | 900 | wide | wide |
| 800 | main area | 700 | narrow, half empty | wide, fits |

Found by narrowing: under about 440 the amount wraps under the status, so the threshold is 448 (28 rem). Narrow: number and status in one line, amount below, actions side by side at the bottom. Wide: all in one row.

## Handover
Per component: places and widths · shapes with their thresholds, measured on the place and not on the window · what changes · smallest width · content it was tried with. The shape follows from the space, so nobody sets it in code; if the design library draws it as a variant, say so there.

For the web this is a size container query:

```css
.order-slot { container: order / inline-size; }
.order-card { display: grid; }
@container order (min-width: 28rem) {
  .order-card { grid-template-columns: 1fr auto auto auto; }
}
```

- The element that is measured is an ancestor; a component cannot ask for its own width. It needs a wrapper.
- `inline-size` makes the wrapper ignore the width of its content: where the parent takes its width from the content (a flex item, `fit-content`) it can shrink to nothing. Give it a width or let it grow.
- The width counted is that inside the padding of the wrapper.
- A threshold in `rem` grows with the text size a user sets, so the narrow shape comes earlier. One in `px` does not.
- The narrow shape stands outside the query, so a browser without support shows that one.

Other platforms: the same rule, by whatever tells a component the space it is given; ask the developers what that is. Not known: name the thresholds and leave the means open.

## Check
Put the component in each of its places, then: just under and just over each threshold · longest content · text at 200 % · page at 400 % zoom · side panel opened and closed · right-to-left if offered. Nothing cut off, nothing lost, focus stays on the same element when the shape changes.

## Sources
Read on 31 December 2026: W3C, [CSS Conditional Rules 5](https://www.w3.org/TR/css-conditional-5/) (draft); MDN, [CSS container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Container_queries); web.dev, [The new responsive](https://web.dev/articles/new-responsive) (page by window, component by container); V. Ayomipo, [Smashing Magazine, 2026](https://smashingmagazine.com/2026/09/stop-treating-css-container-queries-traditional-media-queries/). The points on wrapper, padding, shrinking and `rem` were also tried in Chrome on that day. "Two, seldom three shapes" is judgement; the widths in the example are invented.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
