# The contract of a component

Read when the inside is the question: properties or composition, what a slot may hold, who keeps the state, what users of the part may rely on. Which difference becomes a variant: `variants.md`. Whether the part should exist: `new-or-not.md`.

## 1. Properties or composition
**The common case by properties, the uncommon by composition.**

| Give a property when | Give a place for content when |
|---|---|
| most uses need it and the choices are few | what stands there differs in kind, not in degree |
| the system must guarantee the result (contrast, order, name) | the system can guarantee it for the frame alone |
| changing it changes meaning (`variant="danger"`) | the user knows the content better than the system |

| Sign of too many properties | Sign of too much freedom |
|---|---|
| properties that only make sense together, or exclude each other | every team builds the same content again, slightly differently |
| names with position (`secondIconLeftSmall`) | headings, order and focus go wrong inside |
| each release adds one for one team | nobody can say what the part looks like |

**Way out of a part with too many:** group uses by what they really show; keep properties for the largest groups; open one or two places; offer the common fillings as ready examples or as recipes of the product. Not all at once: the old properties stay and are built on the new places.

A property that excludes another is modelled as **one** property with values (`status: idle, loading, error`), so that the senseless combination cannot be written.

## 2. A slot is a contract too
| Settle | Example |
|---|---|
| Name by role, not by place | `actions`, not `bottom-right` |
| What may stand in it, how many | one to three buttons; no links styled as buttons |
| What happens when empty | the place closes, with its distance |
| Who owns the distance | **the outer part**: gaps between children, padding round them. A child brings no outer margin |
| What it passes on | size, density, theme, disabled, heading level; and what it does not |
| Reading and focus order | order of the slots, whatever the picture |
| Too much | wrap, scroll or cut, and how the rest is reached |
| Who answers for accessibility | frame: role, group, name. Filling: its own name. **Write down which half is not guaranteed** |

Nothing that can be pressed goes into something that can be pressed: a card that is a link as a whole has no slot for buttons, or it is not a link as a whole.

## 3. States: several short lists, not one long one
Different questions have different answers at the same time; one property `state` cannot hold "focused, wrong and read-only".

| Axis | Values |
|---|---|
| Can it be used | yes, only read, not available |
| What is being done to it | nothing, pointed at, focused, pressed, dragged |
| Is what it holds right | unknown, being checked, right, warning, wrong |
| Is it chosen or open | no, partly, yes |
| Where are its data | none yet, loading, there, out of date, failed |

- **Combine only what can happen,** and say what wins where two axes want the same mark. A usual order: not available covers pointed at and pressed; wrong keeps its sign while focused; **focus is shown over everything**, so it needs a means of its own (a ring), not the border colour that "wrong" uses.
- **Not available:** say why, and what would make it available. Can people find it with the keyboard? A field that will be needed: keep it reachable and explain it. A thing they can never do: leave it out.
- **Who holds the state:** the part, when nobody else needs it (open, pointed at); the user of the part, when it is data or other parts follow it (chosen, value). Never both. Say which, what the start is, and which event tells of a change.
- **What survives** a new value from outside, a change of shape, a reload: text being typed, place in a list, focus.

## 4. Content and space shape it
Text is an input nobody controls. For each text: shortest, usual, longest seen, longest language, none. For each list: none, one, usual, very many. Then one decision for each: grow, wrap, cut with a way to the whole, scroll, change shape. A part that depends on its width says so for *its* width (`component-width.md` of `xnm-responsive-adaptive-design`). Direction by start and end, never left and right. Texts inside the part (close, loading, 3 of 10) are given from outside, or they stay in one language for ever.

## 5. What users of the part may rely on
Whatever can be seen will be relied on by somebody (Hyrum's law). Say it, before they find out.

| Public: changes by the rules of versions | Not public: may change any time |
|---|---|
| names, values, defaults; events and when they come; slots; tokens offered for theming; role, name, keys, focus; outer size and how it grows | inner layers and their names, class names, order of inner elements, inner tokens |

**Ways out, in order:** `layers.md` in the references of `xnm-design-system-foundations`, part 4. Free styles or class names passed to the inside look generous and make every inside public; offer them only if you are ready to keep it. Pass through what the platform needs (an ID, a label, a description, test marks), or people will wrap the part and break its accessibility.

**Constraints that help are loud and early:** a missing name is an error while building, not a note in a document.

## 6. Same in design and in code, and where not
The same **thing** has the same **word**. That does not mean the same list:

| Only in design | Only in code | In both |
|---|---|---|
| pictures of pointed at, focused, pressed | events, value, loading of data, IDs | purpose, variant, size, status, slots, defaults |
| example content | name for screen readers when not visible: design writes it beside the part | what is required |

Each intended difference is a line in the table of names (`design-and-code.md` of `xnm-design-system-governance`). A difference that is not on it is a fault.

## Too complex?
Not the number of properties decides, but: can somebody new build the three commonest uses without help; does one change need tests in places it has nothing to do with; are there combinations nobody has seen. Two yes to the last two: take apart by **behaviour**. A field that chooses one, chooses many and creates new ones is three behaviours over one list.

## Good when
Common use is one line; the uncommon needs no copy · no senseless combination can be written · every empty, long, wrong, loading and refused case has an answer · the public list is written · accessibility of the frame is tried with a real filling.

**Example (invented).** `Banner` has `icon`, `showIcon`, `link`, `linkText`, `button`, `secondButton`, `dismissible`, `compact`. 90 % use tone, text, one action. New: `tone`, `dismissible`, text as content, a slot `actions` (0 to 2). `showIcon` goes: the tone brings the icon, since colour alone may not carry the meaning. `compact` goes: density does it. Kept until the next major: `link`, drawn inside `actions`.

Sources, read on 31 December 2026: common by properties, uncommon by composition; what a slot can declare: Nathan Curtis, [Configuration collapse](https://nathanacurtis.substack.com/p/configuration-collapse), [Slots](https://nathanacurtis.substack.com/p/slots-in-design-systems). Three ways of adapting one part: [Spotify](https://engineering.atspotify.com/2023/5/multiple-layers-of-abstraction-in-design-systems). What good parts still leave to their users: [GitHub](https://github.blog/engineering/user-experience/design-system-annotations-part-1-how-accessibility-gets-left-out-of-components/). [Hyrum's law](https://www.hyrumslaw.com/). Axes, order of marks and tests: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
