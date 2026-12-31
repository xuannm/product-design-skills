# Finish

The last look, enlarged, after the arrangement is right. Take the three places the eye meets first; correct what you see, not every line below.

| Place | Right when |
|---|---|
| Small picture and label | one middle for the eye: an uneven shape sits off the middle of its box; more than one icon uneven: `drawing-and-balance.md` in the references of `xnm-iconography-design`; the stroke is as heavy as the letters beside it |
| Padding of a button | sides about twice the height above and below; with a picture on one side a little less there |
| Button without a ground | its word stands on the edge of the fields and texts above, not its invisible box; the area to press may reach beyond |
| Corner inside a corner | inner = outer less the distance; from about 16 pixels apart they are free |
| Mixed line | text of different size stands on one baseline, not on one middle; units smaller, with a fixed space |
| Large title, number or button text | edge, middle and spacing are right for the eye: `optical-setting.md` in the references of `xnm-typography-system` |
| Table | words left, numbers right or at the decimal, the heading over its column, one line height in all rows |
| Fields in a row | same height, labels on one line, buttons end with the fields |
| Picture | the thing itself is not cut; faces and horizons at like height in a row; one treatment for all. Which picture, and what moves: `imagery-and-motion.md` in the references of `xnm-art-direction` |
| No picture | a drawn stand-in or nothing. An empty box is unfinished |
| Line, ground, shadow | one of them parts two things, not two. Shadow only for what lies above. Choosing and drawing them: `surfaces.md` |
| Shades of one ground | told apart from far away, or the same |
| Seams between parts | a line, colour or shape that crosses goes through or ends on purpose |
| Pictures of one family | one stroke, one corner, one fill, one angle |

**Meant or by accident?** Three like cases make a rule, one is a slip. Something odd that carries the idea stays.

**Effects** (see-through grounds, gradients, texture, glow): take one away and look. Nothing missed: it goes. When they are right: part 4 of `surfaces.md`.

## What the browser draws
Only for something that runs in a browser. The aim is that these parts belong to the page, not that each is restyled: the system's own look is right until it clashes with the ground or the brand. A colour comes from the roles the project has. What is changed is ours to check, in light and in dark.

| Part | Right when |
|---|---|
| Light or dark | `color-scheme` names the theme the page shows, and changes with a switch. This comes first: it turns fields, lists, date pickers and scrollbars dark together. Without it they stay white on a dark page |
| Tick, radio, slider, progress | `accent-color` takes the main colour of the theme; seen on, off, half (a tick for some of many) and disabled. Rebuilt only when the design needs what this cannot do; then all states and the keyboard are ours too |
| Fields and lists | they take the typeface of the page; seen filled in by the browser, refused, disabled and with the list open. The open list and the calendar belong to the system |
| Selected text | left alone on screens for work and reading. Coloured for a brand: ground and text set together, text 4.5:1, and the marked place told from the page around it at 3:1, also on coloured parts |
| Writing mark | follows the text. `caret-color` only when it is lost on the ground |
| Scrollbar | on screens for work the system's, in the right theme. Coloured only where it disturbs: `scrollbar-color`, handle 3:1 on its track. Not thinner where people drag it, never hidden while more is there, not rebuilt in script |
| Underline of links | clear of the letters: `text-underline-offset` in `em`, about 0.15 to 0.3, tried with g, y and marks below (U+1EA1, U+1ED9). Nearer to its own line than to the next; as thick as a thin stroke |
| Focus | an `outline` with `outline-offset`, following the corner. A ring made only of shadow disappears where the system sets its own colours |

Numbers in columns: `type-in-use.md` of `xnm-typography-system`. **Look once** with one word selected, one field focused, one list scrolled, in each theme, and with forced colours on. Not seen is "not checked".

Sources: MDN on `color-scheme`, `scrollbar-color`, `::selection`; WCAG 2.2, 1.4.3 and 1.4.11; W3C Internationalization, Styling underlines. The offsets are our own rule.

## What can be measured
`xnm-browser-check` measures a part of the first table on a running page: near edges, breaking labels, headings adrift, middles, corners, single words, columns of numbers, a first view where nothing leads. These are places to look at. A page without any can still be dull.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
