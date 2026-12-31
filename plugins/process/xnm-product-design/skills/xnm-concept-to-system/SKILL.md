---
name: xnm-concept-to-system
description: "Turn an agreed look (a brief, concept, screenshot, moodboard or finished screen) into a working design system: decisions with reasons, tokens with themes, the few components needed, proof on real screens; or find what an existing system covers and extend it as little as possible. Use for make a design system from this, does our system cover this, we need a new component or dark mode. Not for finding the look (xnm-art-direction), a system programme (xnm-design-system-foundations), token naming alone (xnm-design-tokens), one component in depth (xnm-component-spec) or carrying a page into Figma (xnm-figma-production)."
user-invocable: false
---

# From Concept to System

Use when a look has to become something a team can build with. A system is ready when screens nobody planned for can be made from it and still belong together, not when a page of samples looks complete.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-concept-to-system.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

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
