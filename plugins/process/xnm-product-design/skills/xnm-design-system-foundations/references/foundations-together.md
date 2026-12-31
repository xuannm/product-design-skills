# Foundations that fit together

Read when every foundation is sound alone and screens still look as if from several systems, or when somebody argues "it is off the grid" against "it looks wrong". One foundation in depth: `xnm-typography-system`, `xnm-color-system`, `xnm-layout-grid-design`, `xnm-iconography-design`, `xnm-motion-design-spec`, `xnm-art-direction`.

## 1. What hangs on what
Decide in this order; a later line is worked out from the earlier ones, not chosen beside them.

| Decide | It sets | Check |
|---|---|---|
| Reading size and its line height, with the hardest script | the smallest vertical step that comes back everywhere | distances and line heights share a step |
| Height of the standard control = line height + padding above and below | rows, fields, bars, icon boxes | field and button side by side are equal; target size is kept |
| Distances: inside a part < between parts < between groups | layout, density | squint: groups without lines |
| Weight of text | stroke of icons, thickness of lines | an icon beside its word is neither louder nor paler |
| Corner of the standard control | larger parts and inner parts, by their distance | two parts side by side look related |
| Backgrounds | text and line roles, levels of height | each pair measured, in each theme |
| Levels: what lies above what | shadow, line or lighter background; order of layers; dimming behind | same level, same means |
| Size and distance of what moves | duration | large and far takes longer |
| Pictures and drawings | corner, line and colour share with the parts around them | one picture beside a card: one family |

**A change goes the same way.** A typeface with taller letters moves control height, rows, icon size and optical centring. A denser mode moves distances and heights, not reading size or targets. Whoever changes a line lists the lines below it and looks at them; most "random" inconsistencies are a change that stopped half way.

## 2. Equal in number or equal to the eye
Users compare what they see. The number is there so that many people reach the same result without looking.

| The number leads | The eye leads |
|---|---|
| what repeats, aligns or is built by many: distances, columns, heights, sizes of text | what differs in shape or weight: icons in a row, letters in a button, a circle beside a square |
| what has a limit: contrast, target size, smallest text, zoom | what stands alone and large: title, number, mark |
| what code works out: density, scaling, other languages | colours of equal rank: equal steps in a colour space are a start, not proof |

**A limit is never corrected by eye.** "It looks readable" does not change a ratio; "the ratio passes" does not prove that it reads well. Both have to hold.

**Where a correction lives** decides whether the system survives it:
1. In the **drawing** (empty room in the icon, side bearings of the font). Nobody downstream knows of it.
2. In the **component** (a button with an icon has less padding on that side), as a named token with its reason.
3. As a **rule with a condition** ("circles are drawn 2 larger than squares in the same box").
4. On the **screen**: only for a unique composition, noted there.

The same correction by hand on three screens is a missing rule of kind 1 to 3. **Not a correction:** a value moved by 1 because it "felt better", without saying what the eye compares it with. The test: two people, both versions unlabelled and at real size, name the same one. If they do not, the number stays.

## 3. Consistent, or only the same
| | Look | Do |
|---|---|---|
| Same value, looks different | equal grey on white and on tint; 16 above a heading and above a picture; one weight light on dark | judge the effect, set the value for each context as a role |
| Different value, looks the same | 14 and 15; two near greys | join them; the difference carries nothing |
| Different value, meant to differ | a title page beside a table | keep, and make the difference clear enough to be seen as meant |
| Same look, other behaviour | a card that opens and one that does not | the worst kind: change the look |

Order of importance: same meaning and behaviour, then same role in the hierarchy, then same proportions, then same values. Measured sameness without the first two is a tidy screen that misleads.

## 4. Two foundations disagree
| Conflict | First | Then |
|---|---|---|
| line height of a script against the step of 4 or 8 | marks above and below are not cut | round the height of the **block** to the step, not the line |
| corner of the brand against dense tables | the content is not clipped | full corner on the outside, small or none inside |
| brand colour against contrast | the limit | brand on the logo, decoration and large areas; a darker relative for text, controls and icons that carry meaning |
| density against targets | the target | the visible part shrinks, the area that answers does not; areas may not overlap |
| level by shadow against a dark theme | the level is seen | another means in that theme, same role |
| motion with character against reduced motion | the person's setting | same change of state, no travel |

If the same conflict returns, the foundation is wrong for this product, not the screens.

## Good when
Five different screens lie side by side in grey and in colour, and strangers sort them into one family · each off-scale value has a place in part 2 · a changed foundation comes with the list of what followed · nobody needs a ruler to defend a decision, or an "I feel" to break one.

Sources: drawing sizes, letters, surfaces: the pages of the skills named above with their sources. Difference between identical and consistent in what people recognise: [WCAG 2.2, Understanding 3.2.4](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html), read on 31 December 2026. Order of decisions, places of a correction and the test with two people: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
