# xnm-prototype-plan

> Decide what to prototype, at which fidelity and with which tool, in order to answer a specific question at the lowest cost; then specify the prototype. Use before building a prototype for testing or for stakeholders. Not for building it from Figma (use xnm-figma-to-prototype), the test itself (use xnm-usability-test-plan) or the build spec (use xnm-spec-writer).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Prototype Plan

Use when the team is about to build a prototype. A prototype exists to answer a question. Its form follows the question: the cheapest thing that can answer it is the right one.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-prototype-plan.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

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
