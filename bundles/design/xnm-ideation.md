# xnm-ideation

> Generate, structure and narrow design ideas for a defined problem, alone with the assistant or as a session plan. Use once a problem statement exists. Not for defining the problem (xnm-discovery-plan), ranking a finished backlog (xnm-prioritization), three looks for one screen (xnm-art-direction) or planning a group session with agenda and materials (xnm-workshop-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Ideation

Use when the problem is understood and the team needs many possible answers before choosing one. Ideation has two separate stages: diverge, where ideas are produced without judging them, and converge, where they are discussed and narrowed. Mixing the two kills ideas early.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ideation.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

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
5. **Select** two or three different directions to prototype, not one, so that testing compares alternatives. They answer the same need; if several needs compete, choose one first with `opportunity-tree.md` in the references of `xnm-discovery-plan`. To choose between them from the facts of the product, its use, its amount of information and its situation: `choosing-direction.md` in the references of `xnm-art-direction`; once they are drawn: `compare-options.md` in the references of `xnm-review-summary`.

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
