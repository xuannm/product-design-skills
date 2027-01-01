# xnm-component-spec

> Specify one reusable UI component so that design and code match: purpose, anatomy, variants, properties, states, behaviour, content rules, accessibility and tokens. Use when adding or documenting a component in a design system, judging whether a proposed one is needed, or when one has grown too complex. Not for choosing which components a system needs (xnm-concept-to-system), specifying a product feature (xnm-spec-writer) or a multi-component solution (xnm-pattern-library).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Component Spec

Use when a component enters a design system. The specification is the contract between the design library, the code library and everyone who uses either; a component without one is a drawing.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-component-spec.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- The component and the cases in the products that led to it (from an inventory or a contribution request).
- Platform conventions and the accessibility pattern that applies to this kind of control.
- The tokens available.
- The existing design and code versions, if any.

## Process
1. **Justify the component.** Name the user need and the places it is used: three, or one with a reason why it cannot wait. If an existing component with one more variant would do, extend that instead. Reuse, compose, extend, replace, fork or new; judging a proposal; special or for all: `references/new-or-not.md`.
2. **Define purpose and boundaries:** what it is for, when to use it, when to use something else (and what).
3. **Draw the anatomy:** each part, named; which parts are required, optional or slots for other components.
4. **Define the properties** as the public interface, the same in design and code:
   | Kind | Examples | Rule |
   |---|---|---|
   | Variant | `variant: primary, secondary, ghost, danger` | Few, each with a distinct purpose |
   | Size | `size: sm, md, lg` | Same scale as other components |
   | Boolean | `disabled`, `loading`, `fullWidth` | Positive names; default false |
   | Content | `label`, `icon`, `helpText` | State limits and what happens when exceeded |
   | Slot | `leading`, `trailing`, `children` | Say what may go in |
   Avoid properties that combine into meaningless states; avoid a property per use case. What becomes a variant, a property, a mode or another component, which combinations are left out, which states a kind needs, doubles: `references/variants.md`, with `scripts/component_tool.py`. Properties or composition, what a slot may hold, who keeps the state, what users of the part may rely on, a part grown too complex: `references/component-contract.md`.
5. **Define the states it needs, not every state there is:** default, hover, focus, pressed, selected, disabled, loading, read-only, error, plus empty and overflow for containers. A component that shows data also has: loading, loading more, partly there, failed with a way on, no permission, no picture, longest content; one that acts: busy, done, refused. Cross out what cannot happen. Give each a visual and say how it is announced.
6. **Describe behaviour:** what each interaction does with pointer, touch and keyboard; focus movement; timing; how it responds to its container's width, with thresholds measured on the container and not on the window, if it stands in places of different width (`component-width.md` in the references of `xnm-responsive-adaptive-design`); how content wraps, truncates or scrolls; right-to-left layout.
7. **Specify accessibility:** role and name, states exposed, the keyboard pattern (which one, and where the focus goes: `notes-for-developers.md` in the references of `xnm-accessibility-review`), focus visibility, target size, contrast, and what authors must supply (a label, alternative text).
8. **Write the content rules:** length, case, tone, what the label should say, examples of good and poor labels.
9. **Bind to tokens:** which semantic or component tokens set each part's colour, spacing, radius, type and motion. No raw values.
10. **Show usage:** do and do not, with reasons, and the neighbouring components it is confused with.
11. **Define acceptance:** the checks that design and code must both pass before release (visual match in every state, keyboard, screen reader, zoom and text scaling, right-to-left, themes).

A part of the documentation that would be empty is left out. Owner, code link and version that nobody gave are open questions.

## Rules
| Code | Rule |
|---|---|
| CMP-01 | The component is justified by a need and three real uses, or by one and a stated reason not to wait (hard to get right and harmful when wrong, required everywhere, others build on it) |
| CMP-02 | What exists in both the design library and code has the same name and values; what exists on one side only is listed with the reason |
| CMP-03 | Every state this component can really have is designed and specified; focus always, for anything that can be operated |
| CMP-04 | Behaviour is specified for pointer, touch and keyboard |
| CMP-05 | Role, accessible name, exposed states and keyboard pattern are stated |
| CMP-06 | Every visual value comes from a token |
| CMP-07 | Content limits and overflow behaviour are stated and shown with the longest realistic content |
| CMP-08 | "When not to use" names the alternative |
| CMP-09 | The component works in every theme, at 200 % text size, and mirrored for right-to-left |
| CMP-11 | The contract says what is public, what a slot accepts, and which part of accessibility the user of the component has to supply |
| CMP-10 | Variants are few and each has a distinct purpose; a new variant needs two places or a stated reason (`new-or-not.md`) |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Reason | "We might need a fancy card" | "Used on order list, invoice list and search results; today three different builds" |
| Properties | Design: `Type=Blue`; code: `kind="cta"` | Both: `variant="primary"` |
| States | Default and hover only | Default, hover, focus, pressed, disabled, loading, each with tokens and announcement |
| Keyboard | Not mentioned | "Enter or Space activates; in a menu button, Down opens and moves focus to the first item; Escape closes and returns focus" |
| Content | "Label" | "One to three words, verb first, sentence case; wraps to two lines, then truncates with the full text available" |
| Usage | Pictures of the component | "Use for the single main action of a view. Not for navigation: use a link" |
| Values | `padding: 11px 18px`, `#2563EB` | `space.3` and `space.4`; `color.action.primary` |

## Output
```
# Component spec – <component> – v<version> – <date>
## Purpose · when to use · when not to use (and what instead)
## Evidence: where it is used
## Anatomy: part · required / optional / slot
## Properties: name · type · values · default · notes
## States: state · appearance (tokens) · announced as
## Behaviour: pointer · touch · keyboard · focus · responsive · overflow · right-to-left
## Accessibility: role · name · states · keyboard pattern · target size · contrast · what authors must supply
## Content rules, with examples
## Tokens used
## Do and do not
## Acceptance checks
## Change log
```

---

## File: `references/component-contract.md`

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

## File: `references/new-or-not.md`

# Reuse, compose, extend, replace, fork, or new

Read when a team says "the system does not have this", for a proposal, or when two parts compete. The steps of the smallest addition stand in `existing-system.md` of `xnm-concept-to-system`; this page says how to judge each.

## 1. Hear the need, not the part
"We need a compact select" is an answer. Ask: who does what with which content, how often, what goes wrong with the existing part, seen where? Many requests end here: the part can do it, or the content was the problem. A picture from another product is no need.

## 2. Which way
| Way | Right when | Wrong when | Later cost |
|---|---|---|---|
| **Reuse** | purpose and behaviour fit; looks differ only by habit | people must learn that it means something else here | none |
| **Compose** existing parts | the need is an arrangement for one business object | the pieces have to share state or one keyboard order: then it is a part | the product keeps it |
| **Extend** | same purpose; the default stays; others can use it; it can be said in one line without a product's name | the new behaviour contradicts the old, or a property would only be true for one user | every user reads one more choice |
| **New** | another purpose, behaviour or role for screen readers | it differs in look only | design, code, accessibility, documentation, for ever |
| **Replace** | the old one cannot be repaired within its contract | it is only unfashionable | both exist until the last use is gone |
| **Fork** | law, contract, a sale or a deadline parts the ways, and somebody answers for the copy | "the core team is slow": then that is the problem | repairs and themes no longer arrive, those for accessibility neither |

**Three tests between extend and new:** would a change to one always be right for the other? · can the name stay? · does the existing text "when to use" still hold? Three yes: extend. One no: new, perhaps sharing base parts beneath.

**A fork has an end or an owner.** Write: from which version, why, what is changed, who brings repairs over, on what day it is looked at again. Without that it is not a fork but a loss.

## 3. Special, or for all?
| Points to shared | Points to special |
|---|---|
| the need can be said without the product's words | it names an object only this product has |
| other teams have built it, or have it on their plans | "others will surely want it" |
| it would change for the same reasons everywhere | it changes with this product's business |
| wrong use costs people money or privacy, or shuts them out | |

**How many uses?** Variant or new value of a property: two places, or a reason. New shared component: three, or a reason. **Both are signs, not laws.** They protect from guessing at a shared form too early. Do not wait when it is hard to get right and harmful when wrong (date entry, consent, payment, an overlay), when law or platform requires it everywhere, or when others would be built on it. Even three are **not enough** when they are alike by chance or belong to one team and one plan.

Undecided: build it in the product, from tokens and with the names a shared part would have; register it; look again when a second one turns up. That is a decision, not a refusal.

## 4. A proposal: yes, not yet, no
| Has to be there | |
|---|---|
| Useful | the need with real cases, more than the asking team or a reason from part 3 |
| Unique | what was tried from the system and where it fails; better than what it would replace, and by what |
| Usable | accessible as agreed, and tried with people, some with disabilities; or said openly that it was not, and it starts as `experimental` |
| Consistent | made of existing tokens and parts; same words for the same thing |
| Versatile | holds with other content, languages, widths, themes than the first case |
| Carried | who keeps it in design and in code, after the first team has moved on |

- **Yes:** what, from whom, in which release, with which status.
- **Not yet:** the one thing that is missing, and what the team does until then.
- **No,** with a reason that helps: exists already (show it filled in) · solves it at the wrong level (needs a token, content, a pattern) · would let users do something harmful · costs more than the need. A no names the way that is open.

Say no **to the form, not to the need.** The same need refused twice and built by hand twice was judged wrongly.

**Two teams want opposite things** of one part: first look for the hidden difference (rare or daily use, touch or mouse, few or thousands). If it is real, it is a property or two parts, with "when which". If it is taste, the evidence decides, else the owner. A property added only to keep both quiet makes everybody else choose.

**Same behaviours, only the default is in dispute:** the property exists once. The core keeps the default that fails more gently (loses nothing, hides nothing); the other product sets its own in **one** place, a thin recipe or its configuration, not on every use. No default is harmless: make the property required. Changing the default of the core is a breaking change, also when most would like it.

## 5. Out again
A part is a candidate for retiring when its purpose is gone, another does it better, or nobody can keep it. Little use alone is no reason: a part for a rare, serious case is used rarely. The way: `living-system.md` of `xnm-design-system-governance`.

## Good when
The need stands there without a component's name · the ways that were refused have a reason · the cost for those who did not ask is said · somebody can come back in a year and see why.

**Example (invented).** Support wants a select with search, 4,000 customers. The shared `Select` holds up to about 50 fixed choices. Extend with `searchable`? Keys change (typing filters instead of jumping), data load late, "nothing found" appears, and "when to use" no longer holds: **new part** `Combobox`, sharing the list and overlay beneath. Only support needs it now, but keyboard and announcements are hard to get right: not left to the product, built together as `experimental`. Refused: `Select searchable`, since twelve teams would inherit late loading.

Sources, read on 31 December 2026: useful, unique, usable, consistent, versatile: [GOV.UK Design System, contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria). Parts, recipes, one-offs and who carries them: [Brad Frost](https://bradfrost.com/blog/post/a-design-system-governance-process/). "Carried", the tests and the number of uses: our judgement.

---

## File: `references/variants.md`

# Which differences become a variant

For "too many variants", "one component or two", "what do we make properties of".

## Ask in this order, stop at the first yes
| Difference | Becomes | In Figma |
|---|---|---|
| light and dark, brand, density, size of the window | values of tokens | modes of variables, no variant |
| words, number, name | content | text property |
| this icon or that | exchange | instance swap |
| a part is there or not | on and off | boolean property |
| anything may stand in here | place for content | slot, where the version of the tool has it; else instance swap |
| wider or narrower with its place | layout | fill or hug, no variant |
| another picture for the same purpose (tone, size, state) | **variant** | variant property |
| another purpose, other behaviour, another role for screen readers | **another component** | may share tokens and inner parts |
| always the same parts together | made of several | nested instances |

A thing that goes somewhere is a link, whatever it looks like; a thing that does something is a button.

## Count
`python scripts/component_tool.py variants components.json` multiplies the properties, takes off what is not allowed and points at properties that are better solved above. A large number is a reason to look, not a fault: many variants are right when each has a picture of its own and somebody finds it. Properties that keep growing: `component-contract.md`.

- **Combinations that make no sense** are listed (`not_allowed`) and not drawn. A combination that is missing by accident is a gap.
- States are drawn once in the component. Do they look different in each tone? Then they are needed there; otherwise note the rule.
- Few in use is no proof against a variant; no purpose of its own is.

**A variant that is missing** shows in use: the same change by hand on many instances, detached copies, a hole beside filled neighbours. `system_map.py find` in `xnm-design-system-governance` lists them; the table above says what each becomes.

**Making it smaller without breaking:** keep names and values that remain; new properties with the former look as default; one test file with every use that exists today, before and after; take the old variants off only by the way of `change-and-migration.md` in the references of `xnm-design-system-governance`. Instances keep their settings only while names stay the same: try it on a copy.

## Which states
| It | Has |
|---|---|
| only shows | normal; what its data can be: nothing, not known, too long, out of date |
| can be pressed | normal, focus, pressed, not available; pointed at where there is a pointer; busy if it takes time |
| holds an entry | also filled, wrong, only to read |
| can be chosen | also chosen, partly chosen if it stands for several |
| opens | also open |

Each state: what starts it · how it looks · what one can still do · how one gets out · how it is said. States that cannot happen are not drawn for completeness.

## Two that look alike
`component_tool.py similar` offers candidates by name, parts, properties, purpose. One question decides: **would a change to one always be right for the other?** Yes: one component. No: two, perhaps with one inner part. Showing and entering the same thing (stars that show, stars to give) are two behaviours: say it in properties or make two.

## Documentation
Order as people ask: what for and what not · picture with parts named · properties with default · states · behaviour with keyboard · words · narrow, long, right to left · tokens · good and poor use · name in code · change log. **A part that holds nothing is left out**; owner, link and version that nobody gave stand as open questions. Showing it: page in Figma, HTML, Markdown, or beside the code, where the team already looks.

---

## File: `scripts/component_tool.py`

```python
#!/usr/bin/env python3
"""Count what the properties of components multiply to, find parts that may be doubles, and lay design beside code.

  python component_tool.py variants components.json [--limit 30]
  python component_tool.py similar components.json
  python component_tool.py compare design.json code.json [--json table.json]

components.json is the form of system_check.py in xnm-concept-to-system: {"components": [{"name", "purpose", "anatomy": [], "properties": {"size": ["s", "m"]},
"states": []}]}. Optional for each: "defaults": {"size": "m"}, "drawn": 24 (variants that exist in the file), "not_allowed": [{"tone": "link", "size": "l"}],
"status": "deprecated", "replaced_by": "...". A property with ["true", "false"] is on or off; an empty list is free text, a slot or an exchange.

similar offers candidates, never a verdict: whether two parts are one is decided by their purpose, by a person. Nothing is merged or deleted.
The limit is a reason to look, not a rule. Exit code: 0 nothing to look at, 1 something, 2 wrong call or file.
"""
import argparse, itertools, json, pathlib, re, sys

THEMES = {"theme", "mode", "colormode", "color-mode", "colour-mode", "brand", "density", "platform", "direction", "rtl", "dark"}
STATES = {"state", "status", "interaction"}
WORDS = {"label", "text", "content", "title", "icon", "language", "locale"}


def load(path):
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    parts = data["components"] if isinstance(data, dict) else data
    if not parts:
        raise ValueError("%s lists no components, so nothing was compared" % path)
    for c in parts:
        c["name"], c.setdefault("properties", {})
        if isinstance(c["properties"], list):
            raise ValueError("%s: properties is a list; write {\"name\": [values]}" % c["name"])
    return parts


def flat(x):
    return re.sub(r"[^a-z0-9]", "", str(x).lower())


def onoff(values):
    return {flat(v) for v in values} <= {"true", "false", "yes", "no", "on", "off"} and bool(values)


def variants(parts, limit):
    out = []
    for c in parts:
        many = {p: v for p, v in c["properties"].items() if len(v) > 1}
        all_ = 1
        for v in many.values():
            all_ *= len(v)
        ban, allowed = c.get("not_allowed", []), all_
        for b in ban:
            for p, v in b.items():
                if v not in c["properties"].get(p, []):
                    raise ValueError("%s: not_allowed names %s=%s, which is no value of it" % (c["name"], p, v))
        if ban:
            if all_ > 200000:
                raise ValueError("%s: %d combinations are too many to go through; split the component first" % (c["name"], all_))
            keys = list(many)
            allowed = sum(not any(all(dict(zip(keys, x)).get(p, v) == v for p, v in b.items()) for b in ban) for x in itertools.product(*many.values()))
        tips, core = [], 1
        for p, v in many.items():
            low = p.lower()
            if low in THEMES or flat(low) in {flat(t) for t in THEMES}:
                tips.append("%s: by modes of the variables, not by variants" % p)
            elif onoff(v):
                tips.append("%s: a property on or off, unless the picture is built otherwise" % p)
            elif low in WORDS:
                tips.append("%s: words or an exchange of the icon, not a variant for each" % p)
            else:
                core *= len(v)
                if low in STATES and len(v) > 4:
                    tips.append("%s: %d states; draw those that look different, say where they hold" % (p, len(v)))
        out.append({"component": c["name"], "multiplied": all_, "allowed": allowed, "left_after_the_hints": core, "drawn": c.get("drawn"), "hints": tips, "look": allowed > limit or bool(c.get("drawn") and c["drawn"] > allowed)})
    return out


def similar(parts):
    out = []
    words = lambda c: {w for w in re.findall(r"[a-z]{4,}", (c.get("purpose") or "").lower())}
    for a, b in itertools.combinations(parts, 2):
        why = []
        na, nb = [re.sub(r"(v?\d+|new|old|copy|legacy|default|base)$", "", flat(x["name"])) for x in (a, b)]
        if na == nb or len(min(na, nb, key=len)) > 4 and (na in nb or nb in na):
            why.append("names")
        pa, pb = set(map(flat, a.get("anatomy", []))), set(map(flat, b.get("anatomy", [])))
        if len(pa) > 1 and len(pa & pb) / len(pa | pb) >= 0.75:
            why.append("same parts: " + ", ".join(sorted(pa & pb)))
        qa, qb = ({(flat(p), flat(v)) for p, vs in x["properties"].items() for v in vs} for x in (a, b))
        if len(qa) > 2 and len(qa & qb) / len(qa | qb) >= 0.75:
            why.append("same properties")
        wa, wb = words(a), words(b)
        if len(wa) > 2 and len(wb) > 2 and len(wa & wb) / len(wa | wb) >= 0.5:
            why.append("purposes sound alike")
        if len(why) >= 2 or why == ["names"] and na == nb:
            out.append({"pair": [a["name"], b["name"]], "why": why})
    return out


def compare(design, code):
    d, k, rows = {flat(c["name"]): c for c in design}, {flat(c["name"]): c for c in code}, []
    say = lambda c, what, text: rows.append({"component": c, "what": what, "text": text})
    for n, a in d.items():
        b = k.get(n)
        if not b:
            say(a["name"], "only in design", "")
            continue
        if a["name"] != b["name"]:
            say(a["name"], "name", "%s in code" % b["name"])
        pa, pb = {flat(p): p for p in a["properties"]}, {flat(p): p for p in b["properties"]}
        for p in pa:
            if p not in pb:
                twin = [pb[q] for q in pb if q not in pa and {flat(v) for v in b["properties"][pb[q]]} == {flat(v) for v in a["properties"][pa[p]]} and a["properties"][pa[p]]]
                say(a["name"], "property only in design", pa[p] + (", perhaps %s in code" % twin[0] if twin else ""))
                continue
            va, vb = [{flat(v): v for v in x} for x in (a["properties"][pa[p]], b["properties"][pb[p]])]
            if set(va) != set(vb):
                say(a["name"], "values of " + pa[p], "; ".join(x for x in ("only in design: " + ", ".join(va[v] for v in va if v not in vb) if set(va) - set(vb) else "", "only in code: " + ", ".join(vb[v] for v in vb if v not in va) if set(vb) - set(va) else "") if x))
            da, db = a.get("defaults", {}).get(pa[p]), b.get("defaults", {}).get(pb[p])
            if da and db and flat(da) != flat(db):
                say(a["name"], "default of " + pa[p], "%s in design, %s in code" % (da, db))
        for q in pb:
            if q not in pa:
                say(a["name"], "property only in code", pb[q])
        if a.get("states") and b.get("states"):
            sa, sb = set(map(flat, a["states"])), set(map(flat, b["states"]))
            if sa != sb:
                say(a["name"], "states", "; ".join(x for x in ("only in design: " + ", ".join(sorted(sa - sb)) if sa - sb else "", "only in code: " + ", ".join(sorted(sb - sa)) if sb - sa else "") if x))
        elif a.get("states") or b.get("states"):
            say(a["name"], "states not compared", "one side does not list them")
        if (a.get("status") or "") != (b.get("status") or ""):
            say(a["name"], "status", "%s in design, %s in code" % (a.get("status") or "none", b.get("status") or "none"))
    rows += [{"component": k[n]["name"], "what": "only in code", "text": ""} for n in k if n not in d]
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("variants"); a.add_argument("file"); a.add_argument("--limit", type=int, default=30)
    a = sub.add_parser("similar"); a.add_argument("file")
    a = sub.add_parser("compare"); a.add_argument("design"); a.add_argument("code"); a.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "variants":
            rows = variants(load(o.file), o.limit)
            for r in rows:
                print("%-6s %s: %d if multiplied, %d allowed%s, %d after the hints%s" % ("LOOK" if r["look"] else "ok", r["component"], r["multiplied"], r["allowed"], "" if r["drawn"] is None else ", %d drawn" % r["drawn"], r["left_after_the_hints"], "".join("\n         " + h for h in r["hints"]) if r["look"] else ""))
            print("%d components, %d to look at" % (len(rows), sum(r["look"] for r in rows)))
            return 1 if any(r["look"] for r in rows) else 0
        if o.job == "similar":
            rows = similar(load(o.file))
            for r in rows:
                print("PERHAPS ONE  %s and %s: %s" % (r["pair"][0], r["pair"][1], "; ".join(r["why"])))
            print("%d pairs to look at. A person decides by purpose" % len(rows))
            return 1 if rows else 0
        rows = compare(load(o.design), load(o.code))
        for r in rows:
            print("%-24s %s%s" % (r["component"], r["what"], ": " + r["text"] if r["text"] else ""))
        print("%d differences. Names, properties, values, defaults, states and status were compared; behaviour, look and access were not" % len(rows))
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 1 if rows else 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print("cannot do this: %r" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
