---
name: xnm-component-spec
description: "Specify one reusable UI component so that design and code match: purpose, anatomy, variants, properties, states, behaviour, content rules, accessibility and tokens. Use when adding or documenting a component in a design system. Not for choosing which components a system needs (use xnm-concept-to-system), specifying a product feature (use xnm-spec-writer) or a multi-component solution (use xnm-pattern-library)."
user-invocable: false
---

# Component Spec

Use when a component enters a design system. The specification is the contract between the design library, the code library and everyone who uses either; a component without one is a drawing.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-component-spec.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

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
