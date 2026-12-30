---
name: xnm-component-spec
description: "Specify one reusable UI component so that design and code match: purpose, anatomy, variants, properties, states, behaviour, content rules, accessibility and tokens. Use when adding or documenting a component in a design system. Not for choosing which components a system needs (use xnm-concept-to-system), specifying a product feature (use xnm-spec-writer) or a multi-component solution (use xnm-pattern-library)."
user-invocable: false
---

# Component Spec

Use when a component enters a design system. The specification is the contract between the design library, the code library and everyone who uses either; a component without one is a drawing.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-component-spec.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending a person lands somewhere and sees there how it stands, as far as that is confirmed: on its way, done, refused, not known. The earlier place is as it was, and there is a way on. That a request was accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. Nobody has to ask for this, nor for the unusual cases. If what is entered or recorded tells something about a person that others must not learn, the design itself answers it (who can see or hear it, what stays on the device, who gets it), not only a note at the end. Before the result goes out, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the few that matter here, usually three to seven, into the result: as a variant, a working state or a short note, not as another screen for each. Say what a service would have to offer for it, and invent nothing it does not. A first idea gets the most important two or three in one line. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- The component and the cases in the products that led to it (from an inventory or a contribution request).
- Platform conventions and the accessibility pattern that applies to this kind of control.
- The tokens available.
- The existing design and code versions, if any.

## Process
1. **Justify the component.** Name the user need and at least three places it is used. If an existing component with one more variant would do, extend that instead.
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
   Avoid properties that combine into meaningless states; avoid a property per use case. What becomes a variant, a property, a mode or another component, which combinations are left out, which states a kind needs, doubles: `references/variants.md`, with `scripts/component_tool.py`.
5. **Define the states it needs, not every state there is:** default, hover, focus, pressed, selected, disabled, loading, read-only, error, plus empty and overflow for containers. A component that shows data also has: loading, loading more, partly there, failed with a way on, no permission, no picture, longest content; one that acts: busy, done, refused. Cross out what cannot happen. Give each a visual and say how it is announced.
6. **Describe behaviour:** what each interaction does with pointer, touch and keyboard; focus movement; timing; how it responds to its container's width; how content wraps, truncates or scrolls; right-to-left layout.
7. **Specify accessibility:** role and name, states exposed, the keyboard pattern, focus visibility, target size, contrast, and what authors must supply (a label, alternative text).
8. **Write the content rules:** length, case, tone, what the label should say, examples of good and poor labels.
9. **Bind to tokens:** which semantic or component tokens set each part's colour, spacing, radius, type and motion. No raw values.
10. **Show usage:** do and do not, with reasons, and the neighbouring components it is confused with.
11. **Define acceptance:** the checks that design and code must both pass before release (visual match in every state, keyboard, screen reader, zoom and text scaling, right-to-left, themes).

A part of the documentation that would be empty is left out. Owner, code link and version that nobody gave are open questions.

## Rules
| Code | Rule |
|---|---|
| CMP-01 | The component is justified by a need and at least three real uses |
| CMP-02 | Property names and values are identical in the design library and in code |
| CMP-03 | Every interactive state is designed and specified, including focus and disabled |
| CMP-04 | Behaviour is specified for pointer, touch and keyboard |
| CMP-05 | Role, accessible name, exposed states and keyboard pattern are stated |
| CMP-06 | Every visual value comes from a token |
| CMP-07 | Content limits and overflow behaviour are stated and shown with the longest realistic content |
| CMP-08 | "When not to use" names the alternative |
| CMP-09 | The component works in every theme, at 200 % text size, and mirrored for right-to-left |
| CMP-10 | Variants are few and each has a distinct purpose; a new variant needs the same justification as a new component |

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
