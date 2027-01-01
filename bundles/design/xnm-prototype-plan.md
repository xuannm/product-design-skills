# xnm-prototype-plan

> Decide what to prototype, at which fidelity and with which tool, in order to answer a specific question at the lowest cost; then specify the prototype. Use before building a prototype for testing or for stakeholders. Not for building it from Figma (xnm-figma-to-prototype), the test itself (xnm-usability-test-plan) or the build spec (xnm-spec-writer).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Prototype Plan

Use when the team is about to build a prototype. A prototype exists to answer a question. Its form follows the question: the cheapest thing that can answer it is the right one.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-prototype-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The question the prototype must answer, and who will look at it (users in a test, stakeholders, engineers).
- The ideas or flows to represent; whether alternatives are compared.
- Time and tools available.

## Process
1. **State the question.** "Do people understand the concept?", "Can they find it?", "Can they complete the flow?", "Does the motion feel right?", "Is it feasible?"
2. **Choose the fidelity** along four separate dimensions, each only as high as the question needs:
   | Dimension | Low | High |
   |---|---|---|
   | Visual | Sketch, grey boxes | Final styling |
   | Content | Placeholder | Real text and data |
   | Interaction | Static screens, a person plays the system | Working logic |
   | Breadth and depth | One path | Many paths, edge cases |

   A guide by question:

   | Question | Usually enough |
   |---|---|
   | Is the concept understood and wanted? | Sketches or a storyboard |
   | Does the structure and navigation work? | Clickable wireframes with real labels |
   | Can the flow be completed? | Mid-fidelity, real content, the main path plus the likely wrong turns |
   | Are details and visual design right? | High-fidelity on the screens in question |
   | Does it work with real data or performance? | A coded prototype |
3. **Keep fidelity even** within one prototype: a few polished screens among rough ones draw all the attention.
4. **Plan alternatives.** Early on, prototype two or three different directions in parallel at low fidelity; then iterate on the best, testing between versions.
5. **Specify:** the scenario and tasks it must support, screens and states, realistic data (never real personal data), what is faked and how, what happens off the supported path, known limits to tell participants.
6. **Decide the end:** which answer leads to which decision, and that the prototype is thrown away or kept.

## Rules
| Code | Rule |
|---|---|
| PRO-01 | The prototype has a written question and a decision that depends on the answer |
| PRO-02 | Fidelity is the lowest that answers the question |
| PRO-03 | Real content wherever comprehension is being tested; placeholder text hides problems |
| PRO-04 | Off-path behaviour is defined, so a wrong click does not end the test |
| PRO-05 | A prototype generated by an AI tool is checked screen by screen against the intent before anyone tests it |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Purpose | "Build a prototype of the new flow." | "Find out whether people understand that the deposit is refundable before they commit." |
| Fidelity | Pixel-perfect screens to test a concept | Sketches or grey boxes with the real wording, because the question is about understanding |
| Content | Lorem ipsum, "Product name" | Real text and realistic data wherever comprehension is tested |
| Off the path | A wrong tap ends the session | The likely wrong turns are built, or the moderator has a line for them |
| Alternatives | One polished direction | Two or three rough directions in parallel, then iterate on the best |
| AI-built prototype | Tested as generated | Checked screen by screen against the intent before anyone sees it |

## Output
```
# Prototype plan – <concept> – <date>
## Question and the decision it informs
## Audience and how it will be used
## Fidelity per dimension, with the reason
## Scope: scenario, tasks, screens, states, data
## What is faked, and off-path behaviour
## Alternatives to build in parallel
## Tool, effort, owner · What happens to the prototype afterwards
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
