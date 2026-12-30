# xnm-ideation

> Generate, structure and narrow design ideas for a defined problem, alone with the assistant or as a session plan. Use once a problem statement exists. Not for defining the problem (use xnm-discovery-plan), ranking a finished backlog (use xnm-prioritization), three looks for one screen (use xnm-art-direction) or planning a group session with agenda and materials (use xnm-workshop-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Ideation

Use when the problem is understood and the team needs many possible answers before choosing one. Ideation has two separate stages: diverge, where ideas are produced without judging them, and converge, where they are discussed and narrowed. Mixing the two kills ideas early.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-ideation.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Project research
If the project keeps research (this conversation, its instructions, its files), look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. No research: go on, without a question and without a word about it. How to look it up and word it: `evidence-for-design.md` in the references of `xnm-research-repository`.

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
