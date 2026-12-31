# What each layer answers for

Read when layers have blurred: a component knows about one product, a token about one screen, every change reaches everything. How many libraries, and who runs them: `architecture.md`.

## 1. One question for each layer
| Layer | Decides | Must not know | Changes because |
|---|---|---|---|
| Raw values | which values exist at all | what they are for | the look is redrawn |
| Roles | what a value is for, in every theme | which component or product uses it | a purpose appears, splits or ends |
| Base parts: text, box, stack, icon, focus handling, overlay (not the raw values, which token files call "primitive") | one technical ability, once and correctly | what is being done with it | platform or accessibility practice changes |
| Components | one job for the user, with states and behaviour | the business object, the page, where its data comes from | the job is understood better |
| Compositions of one product (recipes) | how components serve one business object: invoice card, member picker | other products | that business changes |
| Patterns | how a task runs across components and time | how a component is built | evidence about the task |
| Templates | regions and order of a kind of page | the content | the kind of page changes |

A layer is worth having when things on both sides change for **different reasons** and at **different speed**. If two layers always change together, they are one. Small systems need raw values, roles and components; the others are named when the first case hurts.

## 2. Dependency
1. **Downwards only.** A component uses roles and base parts; a role never names a component; the core never imports a recipe. An arrow that points up means that something stands in the wrong layer: move it, do not add a property.
2. **Towards what changes less.** Many depend on it: it has to be stable. Changes weekly: nothing shared may hang on it.
3. **Skipping is allowed only where the layer between has nothing to say.** A screen may take a role for its own layout. It may not take a raw value, because then the theme no longer reaches it.
4. **Sideways with care.** A component made of others (a date field from field, button, calendar) follows their public properties, never their inside. Otherwise a repair in the button breaks the date field.
5. **Count what hangs on it** before a layer or part is called stable: the more depend on it, the more its change needs the way of `living-system.md` in the references of `xnm-design-system-governance`.

## 3. Is this abstraction right?
| Sign | Means | Do |
|---|---|---|
| one more property for each new user | too much joined | take apart into smaller parts, let each case compose |
| every user overrides the same thing | a decision taken in the wrong place | give it up as an extension point, or change the default |
| nobody can say its purpose without "and" | two things | split by purpose |
| a wrapper that only passes on | too little | remove it, unless it holds the defaults of one product, or protects from a foreign library that may be exchanged |
| a name from one product in the core | leak upwards | rename by purpose, or move it out |
| the same repair in three parts | a missing base part | take the ability out: focus trap, overlay, live message |

Wait with an abstraction until the cases are there; two copies cost less than one wrong part. **Do not wait** for what is hard to get right and harmful when wrong: focus, overlays, dates, names for screen readers, right to left. Those are built once from the first use.

## 4. Room to extend, on purpose
Every part says where others may go on, in this order; each step costs more to keep than the one before.

1. **Theme:** other values for the same roles.
2. **Properties:** a choice the system has thought through.
3. **Slots and composition:** own content in a place with rules.
4. **Base parts beneath:** own arrangement, same behaviour and accessibility.
5. **From roles alone:** own part. It is recorded, and its team answers for keyboard, names and later changes.

What is not on the list (reaching into the inside, copying the source) is not forbidden by wish but unsupported by name: it may break with any release. A step that many need and that is missing is work for the system.

## 5. When it grows
Split a package when a team has to take changes it cannot use, or when one part has to move faster than the rest; not because it is large. Tokens and icons are often parted first, since platforms use them without the components. Every split adds combinations that nobody has tested: name the sets that are tried together.

## Good when
Each part has one layer and one owner · no arrow points up · for a new need the team can say in a minute where it belongs · a new theme touches values only · a new product touches no core part.

**Example (invented).** The core has `OrderCard` with `isSubscription`, `showRefund`, `partnerLogo`. Two products use it, each half of it. Wrong: a fourth property. Right: `Card` in the core with places for heading, content and actions; `OrderCard` and `SubscriptionCard` as recipes of their products; the list of amounts, used by both in the same way, becomes a part of its own. Cost: one release in which both exist.

Sources, read on 31 December 2026: configuration, slots and own composition as a scale: [Spotify](https://engineering.atspotify.com/2023/5/multiple-layers-of-abstraction-in-design-systems). Tokens and icons with versions of their own: [Brad Frost](https://bradfrost.com/blog/post/design-system-versioning-single-library-or-individual-components/). The direction of dependencies is common software practice; the tables are our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
