---
name: xnm-design-workflows
description: "Run a design job of several steps, from its first input to results people can review, or lead a topic from a rough idea over prototype, feedback and versions to released documents and their corrections, or an agreed concept to a design system and all screens. Covers brief, research direction, requirements from research, prototype from requirements or engineering documents, design review, iteration, specification, developer handoff, build QA, change impact, visual quality in rounds, final screens with all states, learning after a release. Use when one request needs several skills in order, or to resume, hand over or continue such work. Not for one question or one result (xnm, or the skill that owns it) or planning a whole project (xnm-design-thinking-plan)."
user-invocable: false
---

# Design Workflows

For a result that needs several skills whose results build on each other. A workflow says which skill comes when, what each step hands on, where a person decides and when the work is done. The method stays in the skills.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-workflows.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The workflows
Read only the file of the workflow you run.

| ID | Workflow | Starts from | Ends with |
|---|---|---|---|
| WF-01 | Intake and brief: `references/wf-01-intake-and-brief.md` | a request, notes, wishes | a brief, open questions, the next workflow |
| WF-02 | Research to direction: `references/wf-02-research-to-direction.md` | notes, feedback, findings | insights with evidence, opportunities, a direction |
| WF-03 | Requirement to prototype: `references/wf-03-requirement-to-prototype.md` | a PRD, a feature request | a working prototype, states, open questions |
| WF-04 | Technical input to design: `references/wf-04-technical-input-to-design.md` | an API, state logic, limits | flow, state matrix, questions for engineering |
| WF-05 | Design review: `references/wf-05-design-review.md` | screens or a prototype | findings by level, what to fix first |
| WF-06 | Prototype validation and iteration: `references/wf-06-prototype-validation.md` | a prototype and its goal | a test plan or findings, a revised prototype |
| WF-07 | Design to specification: `references/wf-07-design-to-specification.md` | a finished design | requirements with IDs, states, acceptance criteria, coverage |
| WF-08 | Developer handoff: `references/wf-08-developer-handoff.md` | an approved design | a package developers can build from |
| WF-09 | Build QA: `references/wf-09-build-qa.md` | a build and its design | differences, fixes, what to test again |
| WF-10 | Change and impact: `references/wf-10-change-and-impact.md` | a changed requirement, API or design | what is affected, what to update and test again |
| WF-11 | Visual quality: `references/wf-11-visual-quality.md` | a brief, or a screen that looks like any other | an interface with a look of its own, criticised rendered, corrected, before and after |
| WF-12 | Research to requirements: `references/wf-12-research-to-requirements.md` | findings, insights, perhaps a requirement list | proposed requirements with evidence, what research says about those that exist, what to validate |
| WF-13 | Final screens: `references/wf-13-final-screens.md` | an agreed flow or prototype | all screens with states, texts and windows, barriers removed, notes for the build |
| WF-14 | Release and learn: `references/wf-14-release-and-learn.md` | a release that is near, or live | what to measure, a prediction, what came of it, what to do next |

**Led from an idea to a prototype** in the browser or on a phone, with decisions on the way: read `references/journey.md` instead; it joins the workflows below with a benchmark, slides and technical notes.

**A topic to its end,** with comments, aligning, next versions, official documents, languages and later corrections, or a topic somebody comes back to: `references/topic-life.md`. **A change request to be answered and carried out:** `references/change-request.md`. **An agreed concept to a design system and all screens:** `references/concept-to-product.md`.

The usual way of a feature: WF-01 → WF-02 or WF-12 → WF-03 or WF-04 → WF-06 → WF-13 → WF-05 → WF-07 → WF-08 → WF-09 → WF-14, and back to the start. Begin where the material stands and leave out what the feature does not need. From one to the next: `references/session.md`, "From one workflow to the next". Workflows of another entry skill that can be loaded here come first for the parts its description covers; one of the two leads, the other gives its result back.

## Run a workflow
0. **The brief holds, and the user is led.** Larger work goes step by step, not in one go, unless the user wants it so; say each time where we are ("step 2 of 5"), what is decided and what comes next. Known, from the material or the talk: who uses it, in what situation and product; what they can do afterwards; which part, where it runs, what is fixed; what the result is. A thin brief gets the desk research first (`references/journey.md`, "Begin"), then findings and a proposal with reasons, then the few questions left, in rounds of one to four; stop and wait. With the answer advise the way, a line for each step and what it gives, and have it confirmed. The user wants no questions: name the assumptions first and begin.
1. **Pick it** by the result wanted and by what exists. One question or one result needs a single skill. Two workflows fit: the one whose first input is there. Say in half a sentence what you start and what will come out, without the ID unless the user uses it.
2. **Take over what exists.** A session card (`references/session.md`), a prototype, a brief or a specification counts as a finished step when it passes the gate of that step. Start at the first step whose result is missing or out of date; never make a finished result again.
3. **Follow the steps.** Load the skill of a step when the step begins, not before, and hand it exactly the results listed under "Takes", not the whole history. Steps that do not take each other's results may be combined or reordered. A step whose condition does not hold is left out and named.
4. **Check the gate** before the next step uses a result. A gate that fails gets one repair with the same skill; then mark the step blocked, say why, and go on with what does not depend on it.
5. **Stop where the user decides:** the next step rests on a choice, or is costly to undo. Show result, options and your recommendation, and wait; a step that decides nothing goes on. **Stop where people act** (fieldwork, answers of engineering, approval): hand over what they need and say what to bring back.
6. **End with the result and the next action,** as under "What the user reads".

## Depth
The user's word decides, or what was picked already. Neither: the depth picker before the first step (`depth.md` of `xnm`), with these three modes as its choices; the deepest row that holds is the one to advise.

| Mode | It holds for | What runs |
|---|---|---|
| Quick (`--quick`, "a first idea") | an idea to look at, one main path, nobody builds on it | Only the steps marked Quick: short notes, the main assumption, an early prototype or recommendation, the critical risks |
| Standard (`--standard`, "the normal extent") | a feature or change of ordinary size and risk | All steps whose condition holds |
| Comprehensive (`--deep`, "for sign-off") | a handover, specification, release or sign-off; health, safety, money, rights, personal data, children, a law; several systems, roles or markets | The same, with every relevant state, IDs and coverage, dependencies and a formal checklist |

A single risky step can be done comprehensively inside a standard run. No mode leaves out the evidence of a finding, a risk to safety, privacy or money, a contradiction, a gate, or what could not be judged.

## What a result must show
- **Facts and assumptions apart:** every statement that later work rests on is `given` (with its source), `observed` (with the place), `assumed` (with what would confirm it) or `open` (with who can answer).
- **IDs** only where something has to be traced: `REQ-`, `A-` assumptions, `Q-` questions, `DEC-` decisions. An ID that a skill gives, such as `TQ-` or `CHG-`, stays.
- **Sources stay attached:** file, page, frame, row.
- **Nothing is claimed that did not happen:** no opened file, build, participant, measurement, answer or approval that is not in the material. An expert review is never called a user test.

## When something is missing
First see whether the job needs it. A required input: name it and what it is for, do the steps that do not need it; a part of the brief is asked for before the start, never assumed. An optional one: go on and list what is less certain. A value only another person knows: `open` with the role that can answer, a marked placeholder where work can go on. A tool that cannot be reached (Figma, a build, a file store): say so and work from pictures, exports, text. **A skill, a source or a tool is missing, nobody can tell whether it is there, or something arrives late:** `references/missing.md` says what to do instead, what must not be claimed then and which steps to take up again; a result made with less is `partial`.

## Status and approval
`draft` → `ready for review` → `changes requested` or `approved`; `blocked` at any time. You may set the first two and `blocked`. The others come only from a person: write who, when and where it was said. Silence, a finished step or a good review is no approval. Work goes to a peer, a lead, engineering or a stakeholder: `references/reviews.md`. Everyday work that can be undone needs no approval; ask only where the workflow file says so.

## What the user reads
The result, not the workflow, in the form that was asked for; then what has to be decided or answered, and by whom. Leave out workflow and step IDs, result numbers, status words and lists of steps. Merge the results of several steps into one text and say each thing once. A script checked something: show the lines that matter, or say what you compared yourself. Quick means that it fits on one screen.

**What was missing belongs to the result.** Before you answer, go once through what was not there: a skill or its library, a document, a value, access. If it changes what the reader may rely on, say once in plain words, near the top or at the part it concerns, what was missing by its everyday name, what is therefore made by hand, open or left out, and what would close it; "checked by hand" alone is not enough. In quick work it is one clause. What was not needed, was ruled out or changes nothing is not mentioned. No part is called finished, checked or ready while something it needs is missing.

## The session card
It keeps work that goes on later or with another person: `references/session.md`. **It is not part of the answer.** Offer it in one sentence when the work stops with steps open; write it when the user accepts, asks to save, resume or hand over, brought a card, or the mode is Comprehensive: in a file of its own where files can be made, otherwise at the very end, only the parts that hold something. Quick work gets none unless asked for.

Assume no memory between chats: to resume without a card, build one from the files given and say what you had to guess. With Python, `scripts/session_check.py` finds steps marked done without a result, approvals without a person, and results that rest on something that changed since.

## Rules
| Code | Rule |
|---|---|
| WFL-01 | A single result goes to a single skill; a workflow starts only when results build on each other |
| WFL-02 | Every step is done by its skill, or as the file says where it names none; the workflow adds no method |
| WFL-03, WFL-04 | Existing work is taken over, not made again; a step whose condition does not hold is left out and named |
| WFL-05 | A result passes its gate before another step uses it |
| WFL-06, WFL-07 | Given, observed, assumed and open stay apart in every mode; nothing is reported as done, seen, tested or approved that was not |
| WFL-08 | A missing input or skill is named together with what it leaves undone |
| WFL-09 | After a change only the results that depend on it are made again |
| WFL-10 | Nothing is written outside the conversation without approval |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
