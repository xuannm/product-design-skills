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
