---
name: xnm-concept-to-system
description: "Turn an agreed look (a brief, concept, screenshot, moodboard or finished screen) into a working design system: decisions with reasons, tokens with themes, the few components that are needed, proof on real screens. Also find what an existing system already covers, and extend it as little as possible. Use for make a design system from this, does our system cover this, we need a new component or dark mode. Not for finding the look (use xnm-art-direction), organising a system programme (use xnm-design-system-foundations), token naming alone (use xnm-design-tokens), one component in depth (use xnm-component-spec) or carrying a page into Figma, with components too (use xnm-figma-production)."
user-invocable: false
---

# From Concept to System

Use when a look has to become something a team can build with. A system is ready when screens nobody planned for can be made from it and still belong together, not when a page of samples looks complete.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-concept-to-system.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## First: which mode
Look for a system before making one: token files, variables, a library, a brand book, repeated classes in the code. Say in the first lines which mode you took and what shows it.

| Found | Mode | What you may change |
|---|---|---|
| A system in use that covers the need | **A. Use it** | Nothing. Build with it, and say which parts you used |
| A system in use with a gap | **B. Extend it** | Only add. What exists stays as it is |
| No system, or only a concept | **C. Create it** | Everything, from the concept |
| Traces of one: repeated values, no names | **C**, from `inventory` | What is used most is kept, unless the concept says otherwise |
| A sound system and a wish to "modernise" | **A** | Nothing until the need is known. Say that it is sound, and what shows it |

An approved system is not replaced because another would look better. Whoever asks for a new look on top of it gets B, and the reason and the cost of a change as a separate proposal for its owner. The user's word goes before this table. If two systems are found, ask which one counts.

For A and B read `references/existing-system.md`. For C read `references/decisions.md`.

## Process
1. **Read the source for what it says.** From a brief: facts and limits. From a picture: what can be seen, with sizes measured and colours read; what cannot be known from it (states, other sizes, fonts, dark) is written down as open. From a moodboard: qualities, not its values. Without an agreed look, get one first with `xnm-art-direction`.
2. **Decide,** in the order of `references/decisions.md`: principles, colour, type, space and grid, shape, depth, icons and pictures, motion, density, narrow windows, languages. Each decision has a value, a reason from the concept, and what it rules out. No reason: leave the default of the platform and say so.
3. **Write the tokens** in three tiers with the themes that are needed, by `xnm-design-tokens`. Only the themes somebody asked for. Then `python <xnm-design-tokens>/scripts/token_tool.py check tokens.json`.
4. **Choose the components from the screens,** not from a list of what systems have. Draw the main tasks, mark what comes back, and take that. A thing that stands once is part of a screen. For each: purpose, what it is not for, anatomy, properties, states, keyboard and name, content, narrow windows (`xnm-component-spec`; write `components.json` in the form of `scripts/system_check.py`).
5. **Prove it on screens with real content:** the main one, a second task, one with much data, one empty or with an error, and one in another theme or a narrow window. Built from tokens and components only, `data-component` on each part.
6. **Measure and look.** `token_tool.py check --pages`, `python scripts/system_check.py components.json <screens>`, `xnm-browser-check` for the open pages, and your eyes: do the five screens belong to one family, and to the concept?
7. **Repair the system, not the screen.** If a screen needs an exception, a token or a variant is missing, or the screen is wrong. Decide which, change it in one place, run step 6 again. At most three rounds; what is left is listed.
8. **Write it for design and code** from the one file: `references/handing-over.md`.

## Rules
| Code | Rule |
|---|---|
| CTS-01 | The mode is named with its evidence. An existing system is changed only by additions, unless its owner agreed |
| CTS-02 | Every decision has a value, a reason and something it rules out |
| CTS-03 | What a source cannot show is open, not invented |
| CTS-04 | Each component stands on at least one of the shown screens and is described as used |
| CTS-05 | The system is shown on five screens with real content, one of them with much data and one empty or wrong |
| CTS-06 | Screens hold no raw colours and sizes; the check was run, and its numbers are given |
| CTS-07 | An inconsistency is repaired in the token or component, not on the screen |
| CTS-08 | Synchronised, imported, published is said only of what was done and read back here |

## Weak and strong
| Weak | Strong |
|---|---|
| "Primary: blue. Trustworthy." | "Moss green only on what can still be booked. Rules out: green headings, green icons" |
| 48 components from a list | 9 components, each on two or more of the five screens |
| A page of samples as proof | An order list with 60 rows, a long name and one late order |
| Screenshot shows a button, hover and focus are "extracted" | "Hover, focus and disabled are not in the picture. Proposed: ..." |
| `padding: 13px` on one screen | The row was too tight for two lines: `space.row` changed, all lists checked |

## Answer
Mode and evidence · the idea in one sentence · decisions with reasons (table) · files: tokens, components, screens, exports · what was measured, with numbers · what was repaired · open points and who decides. For mode B first of all: what is there already, the gap, the smallest addition, what it touches.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
