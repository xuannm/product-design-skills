# Is this file ready for others?

"Check the structure", "ready for developers", "clean it up before we publish". Judge what others have to do with it: change a text, use a part again, build it.

## What can be known from what
| At hand | Can be judged | Cannot |
|---|---|---|
| Reading made in the file | layout, names, variables, components, links, texts | whether it is right for the task, use in other files |
| Reading and a copy to try on | also: long text, narrow frame, other theme | |
| Pictures only | what is seen: `xnm-visual-design-review` | layout, components, variables, names. No points for them |
| Nothing | a plan, a list of what to look at | anything about the file |

## Layout
Right: direction, padding and gaps on the frame; what grows with its content hugs, what takes the room fills, few things are fixed: icons, pictures, a least width. A text whose width is fixed and whose height does not grow will be cut one day.
**Fixed or free on purpose:** a badge in a corner, points of a chart, pins on a map, a signature field, a printed poster, a sketch. Note them as meant (`--meant`), so that they do not come up again.
Try: text twice as long, empty, very large number, narrower and wider frame, larger letters, other direction. On a copy that is taken away. It tests the structure, not the translation.

## Components
| Found | Do |
|---|---|
| Three buttons with near names | see which is used and by whom; one stays, the others are led over step by step: `xnm-design-system-governance` |
| Many variants | on and off, texts, exchanged parts instead of more pictures: `variants.md` of `xnm-component-spec` |
| Texts changed on instances | normal, if they are properties. Changed colour, corner, padding by hand is drift: a value or a variant is missing |
| Detached | first look for the reason in name or note. None: put the instance back, keep the content |
| Something that stands once | stays as it is. Repeats, or has to change together: a component |

## Variables and system
A value written by hand that equals a variable gets it, **if the meaning fits**: the same green may be a park on a map. A value without a variable that comes up often is a request to the system, no private variable. "Uses our system" can be said only with the system at hand; "consistent in itself" always. A part the library lacks is no fault of the file.

## Files and names
Keep what the team has; numbers that developers search by are not touched. Where there is nothing: the library apart; a file for a feature or area; trials apart from what is agreed; one place that says which frames are current, who owns them and since when. Name frames by screen and state. History belongs to versions, not to names with "final2". Old pages are moved after a yes, not deleted.

## Links between frames
Each frame can be reached, each overlay can be closed, back leads back, one start is marked, error has a way on. A prototype shows a way through; it does not show how the product behaves.

## Handing over
| Holds | |
|---|---|
| what is current | frames, version, date, owner |
| parts and tokens by name | no values copied out |
| layout rules | what grows, what stays, least and largest, windows |
| states with what triggers them | also refused, no answer, empty, no right |
| content | longest text, limits, who writes |
| access | order, names, keyboard, focus |
| criteria | requirement → frame → component → state → criterion; only IDs that exist |
| open | questions with who answers, and what is assumed meanwhile |

Ready is what can be built without asking. Missing states, one window only and notes such as "API??" are named first; what is good in one line.

## Changing it
Look only · say what to change · change a copy · change what was agreed · read again. The first two need no yes. For the others `changing.md`. A file that others use, a library, pages that look old: list, ask, then do. Nobody but its owner publishes. "Clean it up" is a wish, not a leave to delete.

## With numbers
`python scripts/figma_score.py reading.json [--also hand.json] [--meant meant.json]` counts what the reading shows, for nine areas, and keeps three things apart: points of what was looked at, the share that was looked at, what failed. What a reading cannot show (does it follow the system, is it ready to hand over, does it hold long text) counts only with `--also`, by somebody who looked. The weights can be changed with `--weights`. Points are no release.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
