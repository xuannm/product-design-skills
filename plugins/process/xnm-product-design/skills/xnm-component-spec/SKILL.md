---
name: xnm-component-spec
description: "Specify one reusable UI component so that design and code match: purpose, anatomy, variants, properties, states, behaviour, content rules, accessibility and tokens. Use when adding or documenting a component in a design system, judging whether a proposed one is needed, or when one has grown too complex. Not for choosing which components a system needs (xnm-concept-to-system), specifying a product feature (xnm-spec-writer) or a multi-component solution (xnm-pattern-library)."
user-invocable: false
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
