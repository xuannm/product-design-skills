# xnm-ideation

> Generate, structure and narrow design ideas for a defined problem, alone with the assistant or as a session plan. Use once a problem statement exists. Not for defining the problem (use xnm-discovery-plan), ranking a finished backlog (use xnm-prioritization), three looks for one screen (use xnm-art-direction) or planning a group session with agenda and materials (use xnm-workshop-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Ideation

Use when the problem is understood and the team needs many possible answers before choosing one. Ideation has two separate stages: diverge, where ideas are produced without judging them, and converge, where they are discussed and narrowed. Mixing the two kills ideas early.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-ideation.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Project research
Look whether the project keeps research: in this conversation, its instructions, its files or their configuration. None: go on, without a question and without a word about it. Some: look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. How to look it up, word it and where it stands: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- The problem statement and the user needs behind it, with the research they rest on.
- Constraints that are truly fixed (legal, technical, brand) and those that are only habits.
- Who takes part, how long, in a room or remote.

If there is no problem statement resting on research, say so and point to `xnm-discovery-plan` before going on.

## Process
1. **Frame the prompt** as "How might we…" questions: narrow enough to answer, broad enough to allow several answers. Three to five prompts.
2. **Diverge.** People work alone first, then share. Techniques to choose from:
   | Technique | How |
   |---|---|
   | Silent sketching in rounds | Each person sketches several ideas per round against a short timer |
   | Brainwriting | Ideas are written and passed on for others to build on |
   | Analogies | How is a similar problem solved in another field? |
   | Reversal | How would we make this worse? Then invert |
   | Constraints | What if it had to work with no screen, in ten seconds, for a first-time user? |
   | Journey walk | One idea per step of the journey map |
   Rules for this stage: no evaluation, quantity first, every idea recorded, build on others' ideas.
3. **Record** every idea as a card: a title, one sentence, a sketch or example, the need it answers.
4. **Converge.** Group similar ideas, name the groups, discuss. Then narrow with stated criteria (the user need served, feasibility, fit with strategy) using dot voting or a scorecard (`xnm-prioritization`).
5. **Select** two or three different directions to prototype, not one, so that testing compares alternatives. They answer the same need; if several needs compete, choose one first with `opportunity-tree.md` in the references of `xnm-discovery-plan`. To choose between them from the facts of the product, its use, its amount of information and its situation: `choosing-direction.md` in the references of `xnm-art-direction`.

## When the assistant generates ideas
It can produce many ideas fast, which is useful for breadth. They tend to be conventional and are not grounded in this product's users unless the research is supplied. Label them as generated, mix them with the team's own, and never present them as research findings.

Among the ideas there is always one that takes something away or uses plain means. Ideas in which the product guesses or acts by itself: what happens when it is wrong (`adaptive.md` in the references of `xnm-interaction-flow-design`).

## Rules
| Code | Rule |
|---|---|
| IDE-01 | Every idea traces to a user need from research |
| IDE-02 | Diverge and converge are separate; no criticism during diverge |
| IDE-03 | Ideas are recorded as given, including the odd ones |
| IDE-04 | More than one direction goes forward to prototyping |
| IDE-05 | The selection criteria are stated before voting |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Prompt | "How might we improve onboarding?" | "How might we let a new team see a finished plan within five minutes of signing up?" |
| Idea card | "AI assistant" | Title, one sentence, a sketch or example, and the need it answers (with its source) |
| During diverge | "That won't work because…" | Every idea recorded as given; judging starts only in converge |
| Generated ideas | Presented as what users want | Labelled as generated, mixed with the team's, and tied to a researched need or dropped |
| Selection | The loudest idea wins | Criteria stated first; two or three different directions go on to prototyping |

## Output
```
# Ideation – <problem> – <date>
## Problem statement, needs and constraints
## Prompts (How might we…)
## Session plan (if run with a group): agenda, techniques, timing, materials
## Ideas (card per idea: title, description, need served, source: team or generated)
## Groups and discussion notes
## Selection: criteria, result, directions to prototype
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
