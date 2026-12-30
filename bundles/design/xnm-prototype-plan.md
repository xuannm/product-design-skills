# xnm-prototype-plan

> Decide what to prototype, at which fidelity and with which tool, in order to answer a specific question at the lowest cost; then specify the prototype. Use before building a prototype for testing or for stakeholders. Not for building it from Figma (use xnm-figma-to-prototype), the test itself (use xnm-usability-test-plan) or the build spec (use xnm-spec-writer).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Prototype Plan

Use when the team is about to build a prototype. A prototype exists to answer a question. Its form follows the question: the cheapest thing that can answer it is the right one.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-prototype-plan.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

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
