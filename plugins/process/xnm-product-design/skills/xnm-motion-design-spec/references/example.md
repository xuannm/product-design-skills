# One movement, written out

A card in a list of recipes opens into the recipe, and closes again. App for Android and iOS, and a website. Invented; the values marked P are proposals until they ran on a device.

**Character:** calm, direct, close to the hand. No movement: typing, filters, saving a recipe (the heart only fills).
**Purpose:** continuity. The picture one pressed is the picture one sees on top, so nobody asks where they are.

## Tokens
| Name | Android | iOS | Web |
|---|---|---|---|
| `move` | spring 300, 0.9 (slow spatial) | `.spring(duration: 0.36, bounce: 0.1)` | 340 ms, points of `springs.md` |
| `show` | spring 1600, 1 (default effects) | `.smooth(duration: 0.16)` | 150 ms `linear` |
| `press` | spring 1400, 0.9 (fast spatial) | `.spring(duration: 0.17, bounce: 0.1)` | 100 ms, standard curve |

## Opening, trigger: the finger leaves the card
| # | Element | Property | From → to | With | Starts | Less motion |
|---|---|---|---|---|---|---|
| 1 | Card | scale | 1 → 0.98 while pressed (P) | `press` | at touch | colour only |
| 2 | Container | place, size | card → whole screen | `move` | on release | at once |
| 3 | Container | corner | 16 → 0 | `move` | with 2 | at once |
| 4 | Picture | place, size, same crop point | in the card → top, full width | `move` | with 2 | cross-fade 150 ms |
| 5 | Words of the card | opacity | 1 → 0 | `show` | with 2 | with 4 |
| 6 | Recipe text | opacity | 0 → 1 | `show` | 90 ms after 2 (P) | with 4 |
| 7 | List behind | opacity | 1 → 0 | `show` | with 2 | with 4 |

Everything has settled after about 0.3 s. Title and text do not grow: they fade, since scaled letters look blurred. The focus goes to the heading of the recipe when 2 begins; screen readers hear the new page once.

## Closing, trigger: back, the cross, or pulling the picture down
The same way back to the same card, 6 first, then 2 to 4; 5 comes last. The card is no longer there or out of view: fade to the list, no travel to a wrong place. The focus returns to the card.

**Pulling:** the container follows the finger one to one downwards and shrinks to 0.9 at most. Let go past a third of the height, or faster than 1,000 dp/s downwards (P): it closes, and `move` starts with the speed of the finger, at most 4,000 dp/s (P). Otherwise it returns with `move`. Upwards it scrolls the text. Without the gesture: cross, back, Escape.

## Broken off
| Meanwhile | Then |
|---|---|
| Back at half-way | turns round where it is, with the speed it has |
| Second press on another card | ignored until 2 has passed half; the list does not take it up later |
| The recipe is not loaded | the movement does not wait: picture and title are known from the card; lines of text as placeholders fade into text |
| It cannot be loaded | the page is there with what is known, the reason and "Try again" |
| Turned device, resized window | jump to the final place, no travel |

## Less motion
No travel, no growth, no pulling effect: page and list cross-fade in 150 ms; order of reading, focus and the way back are the same.

## Building and checking
Only transform and opacity move; size is a scaled transform with the picture counter-scaled, or the platform's shared element. Weakest device: **ask**; 60 frames a second there, otherwise 3 and 7 go first.
Done when: back at 100 ms turns it round without a jump · a throw and a slow pull both end as the table says · with less motion nothing travels · keyboard alone opens and closes, and the focus is where it was · filmed at a tenth of the speed, the picture never changes its crop.

**Open:** weakest device · does the website use a motion library (without one, pulling is left out there) · the three P values.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
