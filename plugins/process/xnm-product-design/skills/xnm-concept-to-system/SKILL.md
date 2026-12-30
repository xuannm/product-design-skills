---
name: xnm-concept-to-system
description: "Turn an agreed look (a brief, concept, screenshot, moodboard or finished screen) into a working design system: decisions with reasons, tokens with themes, the few components that are needed, proof on real screens. Also find what an existing system already covers, and extend it as little as possible. Use for make a design system from this, does our system cover this, we need a new component or dark mode. Not for finding the look (use xnm-art-direction), organising a system programme (use xnm-design-system-foundations), token naming alone (use xnm-design-tokens), one component in depth (use xnm-component-spec) or carrying a page into Figma, with components too (use xnm-figma-production)."
user-invocable: false
---

# From Concept to System

Use when a look has to become something a team can build with. A system is ready when screens nobody planned for can be made from it and still belong together, not when a page of samples looks complete.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-concept-to-system.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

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
