# xnm-design-library-structure

> Structure a design-tool component library so that designers find, use and trust it: files and pages, component naming, variants and properties, layout behaviour, variables, and publishing. Use when setting up or reorganising a library in Figma or a similar tool. Not for building or changing screens and components in a file (xnm-figma-production) or auditing product files against the library (xnm-design-system-lint).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Library Structure

Use when the design-tool side of a design system needs an architecture. The library is what designers touch every day; if a component is hard to find, breaks when resized or differs from code, they detach it and the system stops there.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-library-structure.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The components and tokens to hold, and the code library they must match.
- The design tool and plan (which limits libraries, variables and branching).
- Who uses the library: how many designers, in how many teams, on which platforms.
- The current library or files.

## Process
1. **Split the library into files** by how they change and who uses them:
   | File | Holds |
   |---|---|
   | Foundations | Variables and styles: colour, type, spacing, radius, elevation; icons |
   | Components | Shared components, one page per component or family |
   | Patterns and templates | Assembled examples and page templates |
   | Platform or product kits | Only what is specific to one platform or product |
   Fewer files while the team is small; split when publishing one area disturbs another.
2. **Lay out each component page** the same way: the component, its variants in a grid, usage notes, a link to the specification and to the code, and status.
3. **Name components** as in code. Use slash names for grouping in the assets panel (`Button`, `Form / Text field`). Prefix what is not meant to be used directly (`.` or `_`) so that it stays out of the published assets.
4. **Model variants and properties** to mirror the code interface from `xnm-component-spec`:
   | Tool feature | Use for |
   |---|---|
   | Variant property | `variant`, `size`, `state` where the layout differs |
   | Boolean property | Showing or hiding an optional part |
   | Text property | Labels and other editable text |
   | Instance swap | Icons and slots |
   | Nested instances exposed | Parts that users should edit without detaching |
   Where the tool offers slots, take them for free content in place of dummy parts to exchange. Which difference becomes what: `variants.md` in the references of `xnm-component-spec`.
   Keep interactive states that code handles (hover, pressed) as a `state` property for documentation; do not multiply variants by every combination when a boolean will do.
5. **Build with layout rules** so that components behave like code: automatic layout for padding and gaps, resizing set per axis (hug, fill, fixed), minimum and maximum sizes, text that wraps or truncates as specified, constraints for anything positioned absolutely.
6. **Bind everything to variables and styles:** colour, spacing, radius and type from the foundations; no local values. Set up variable collections and modes to match the token tiers and themes in `xnm-design-tokens`.
7. **Make it findable:** descriptions with synonyms on each component ("dropdown, select, picker"), a cover and index page, consistent thumbnails.
8. **Test before publishing:** insert each component, change every property, resize it, fill it with long and short content, switch every mode; fix anything that breaks or needs detaching.
9. **Publish with discipline:** work on a branch or a draft page; publish in batches with notes on what changed and whether action is needed; two supported majors are two libraries (`living-system.md` in the references of `xnm-design-system-governance`); never rename or delete a published component or property without the deprecation steps in `xnm-design-system-governance`.
10. **Watch usage:** library analytics for inserts and detaches; a high detach rate on a component is a defect report.

## Rules
| Code | Rule |
|---|---|
| LIB-01 | Component and property names match the code library; what exists on one side only is listed with the reason |
| LIB-02 | Every component page follows one layout and links to the specification and the code |
| LIB-03 | Internal building blocks are hidden from the published assets |
| LIB-04 | Components resize and reflow by layout rules without being detached |
| LIB-05 | Every colour, spacing, radius and text value is bound to a variable or style |
| LIB-06 | Optional parts, text and icons are exposed as properties, so that common edits need no detaching |
| LIB-07 | Every component has a description with search synonyms |
| LIB-08 | Each published change carries notes; breaking changes follow deprecation |
| LIB-09 | Variable collections and modes mirror the token tiers and themes |
| LIB-10 | Detach and insert rates are reviewed, and high detach rates lead to fixes |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Naming | `btn_new_FINAL`, `Frame 4127` | `Button`, with `variant`, `size`, `state`, `icon` |
| Variants | 240 variants from every combination | 12 variants plus boolean and instance-swap properties |
| Resizing | Fixed-width button; longer label overflows | Hugs its label, fills when asked, wraps at a set maximum |
| Values | Local hex colours and typed spacing | Variables for every value; modes for light and dark |
| Finding | Search for "dropdown" returns nothing | `Select` described as "dropdown, picker, combobox" |
| Publishing | Silent publish that renames a property and breaks 300 instances | Release notes; old property kept and marked deprecated until the stated major |
| Feedback | Nobody knows what is detached | Monthly look at detach rates; the top three fixed |

## Output
```
# Design library structure – <system> – <date>
## Files and what each holds
## Component page template
## Naming rules: components, properties, internal parts
## Property model per component family (mirrors code)
## Layout rules: resizing, wrapping, constraints
## Variables and styles: collections, modes, bindings
## Findability: descriptions, index, thumbnails
## Pre-publish test list
## Publishing and release notes
## Usage review: measures and cadence
## Migration from the current library
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
