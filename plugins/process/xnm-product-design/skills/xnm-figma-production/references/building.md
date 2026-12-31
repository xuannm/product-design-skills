# Building with layers

## Order
1. **Variables:** raw values, then roles that point to them, modes for themes. Scope each one: a text colour is offered for text only. Give the name used in code.
2. **Text and effect styles.** Load each font first; if one is missing, stop and say it. Do not put another in silently.
3. **Components,** the small ones first. Name as in code.
4. **Screens** from instances.
5. **Links** between screens for the main way through, if a prototype is wanted.

## Automatic layout
| Case | Set |
|---|---|
| Text that may grow | width fills the parent, height follows the text |
| Button, chip | both follow the content, with padding |
| List | vertical, rows fill the width |
| Screen | fixed width, height follows the content or scrolls |
| Badge on a corner | absolute, tied to that corner |
| Bar at the edge of the window | tied to both sides |

Distances are gap and padding, not empty layers. Test: text twice as long, frame 20 % wider.

## Components
First look in the library for what is there (name, synonyms, purpose) and take it. A new component in a shared library waits for its owner: build it beside, marked as a proposal.

- **Variant** when the picture changes: size, tone, state. **On and off** for a part that may be missing. **Exchange** for an icon. **Text** for words.
- Names of variants: `size=M, state=focus`. Every combination that exists can be used; combinations nobody needs are left out and named.
- States that are seen only while using (hover, focus, busy) are drawn once in the component, not on every screen.
- Description: what it is for, what not.

## Names and pages
Layers by what they are: `Delivery time`, not `Text 4`. Screens in the order of use: `Booking 1 Choose a time`, with the state in the name when it is not the normal one. Windows of one screen stand beside each other.

Pages only when there is something for them. A usual order when there is much: screens, components, foundations.

## From an HTML page
Take values from the page itself (sizes, colours, fonts as computed), not from a picture. An import gives a quick picture to compare with; the design is then built from components beside it and the import is removed or marked as reference.

## Pictures and icons
Icons as vector shapes, one component each. Photographs as image fills, with a name that says what is in them. Which picture, and where it comes from: `imagery-and-motion.md` in the references of `xnm-art-direction`. No picture yet: a calm stand-in in the right size and tone, its layer named as open, the finished prompt in the hand-over.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
