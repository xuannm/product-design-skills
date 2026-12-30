---
name: xnm-design-workflows
description: "Carry a design job from its first input to results people can review, or lead somebody step by step from a feature idea to a prototype in the browser or on a phone: brief, research direction, prototype from requirements, design from engineering documents, design review, prototype iteration, specification, developer handoff, build QA, change impact, visual quality in rounds, requirements from research, final screens with all states, measuring and learning after a release. Use when one request needs several skills in order, or to resume, hand over or continue such work. Not for one question or one result (use xnm, which picks the skill) or planning a whole project (use xnm-design-thinking-plan)."
user-invocable: false
---

# Design Workflows

Use when the result asked for needs several skills whose results build on each other. A workflow says which skill comes when, what each step hands to the next, where a person decides and when the work is done. The method stays in the skills: this skill never repeats or replaces it.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-workflows.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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

**Led from an idea to a prototype:** somebody names a feature and wants to be taken through it, with decisions on the way, to something that runs in the browser or on a phone. Read `references/journey.md`. It joins the workflows below, with a benchmark and slides for the direction and technical notes in every stage.

The usual way of a feature: WF-01 → WF-02 or WF-12 → WF-03 or WF-04 → WF-06 → WF-13 → WF-05 → WF-07 → WF-08 → WF-09 → WF-14, and from there back to the start. Nobody has to walk all of it: begin where the material stands, and leave out what the feature does not need. When one ends and the next begins, its results go over by name: `references/session.md`, "From one workflow to the next".

Another entry skill that can be loaded here may bring workflows of its own. Where its description covers the product, they come first for the parts they cover, and these remain for the rest. One of the two leads; the other gives its result back.

## Run a workflow
0. **The brief holds, and the user is led.** Everything larger goes step by step with the user, not in one go, unless they want it so; each time say where we are ("step 2 of 5"), what is decided and what comes next. Known from the request, the material or this conversation: who uses it, in what situation and kind of product; what they can do afterwards; which part, where it runs, what is fixed; what the result is. A thin brief gets the desk research of stage 1 first, then the findings and a proposal with reasons; no questions about the feature before that. What is left then and what only the user knows: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter, the recommended choice first, then stop and wait. With the answer advise the way, a line for each step and what it gives, and have it confirmed. Begin without questions only when the user wants none, and then name the assumptions first.
1. **Pick it** by the result the user wants and by what exists. One question or one result needs a single skill, not a workflow. Two fit: take the one whose first input is there. Say in half a sentence what you start and what will come out, without the ID unless the user uses it.
2. **Look for work that exists.** A session card (`references/session.md`), a prototype, a brief or a specification that was handed over counts as a finished step when it passes the gate of that step. Start at the first step whose result is missing or out of date. Never make a finished result again because the workflow lists it.
3. **Follow the steps.** For each step load the named skill and follow it. Hand it exactly the results listed under "Takes". Steps that do not take each other's results may be combined or done in another order. Leave out a step when its condition does not hold, and say so in the card.
4. **Check the gate** of a step before the next one uses its result. A gate that fails gets one repair with the same skill. If it fails again, mark the step blocked, say why, and go on with the parts that do not depend on it.
5. **Stop where the user decides:** the next step rests on a choice, or would be costly to undo. Show the result, the options and your recommendation, and wait. A step that decides nothing goes on. **Stop where people act**: fieldwork, answers from engineering, approval. Hand over what they need and say what to bring back.
6. **End with the result and the next action,** as under "What the user reads".

## Depth
| Mode | Asked for by | What changes |
|---|---|---|
| Quick | `--quick`, "a first idea", "just try something" | Only the steps marked Quick in the workflow. Short notes, the main assumption, an early prototype or recommendation, the critical risks |
| Standard | `--standard`, "the normal extent" | All steps whose condition holds |
| **Comprehensive** | **nothing said**, `--deep`, "for sign-off" | All steps whose condition holds, and every relevant state, IDs and coverage, dependencies, a formal checklist |

No mode leaves out the evidence of a finding, a risk to safety, privacy or money, a contradiction, a gate, or what could not be judged.

## What a result must show
- **Facts and assumptions apart.** Every statement that later work rests on is one of: `given` (with its source), `observed` (seen in the material, with the place), `assumed` (with what would confirm it), `open` (with who can answer).
- **IDs** only where something has to be traced: `REQ-`, `A-` for assumptions, `Q-` for questions, `DEC-` for decisions. An ID that a skill gives, such as `TQ-` or `CHG-`, stays as it is.
- **Sources stay attached:** file, page, frame, row.
- **Nothing is claimed that did not happen.** No opened file, build, participant, measurement, answer or approval that is not in the material. An expert review is called an expert review, never a user test.

## When something is missing
First see whether the job needs it. The table covers the usual cases. Read `references/missing.md` when a skill, a source or a tool is missing, when nobody can tell whether it is there, or when something arrives that was missing before: it says what to do instead, what must not be claimed then, and which steps to take up again.

| Missing | Do |
|---|---|
| A required input | Name it and what it is needed for. Do the steps that do not need it. A part of the brief is asked for before the start (step 0 above), never assumed |
| An optional input | Go on, and list what is less certain because of it |
| A skill or its plugin | Say which plugin holds it; if you cannot see whether it is installed, say that. Do the step only as far as an installed skill honestly covers it, and mark its result `partial` |
| Access to a tool (Figma, a build, a file store) | Say so and work from what can be read here: pictures, exports, text |
| A value only another person knows | `open` with the role that can answer; use a marked placeholder when the work can go on |

## Status and approval
`draft` → `ready for review` → `changes requested` or `approved`; `blocked` at any time. You may set the first two and `blocked`. `changes requested` and `approved` come only from a person: write who, when and where it was said. Silence, a finished step or a good review is no approval. Read `references/reviews.md` when work goes to a peer, a lead, engineering or a stakeholder.

Everyday work that can be undone needs no approval. Ask for one only where the workflow file says so.

## What the user reads
The user reads the result, not the workflow. Give the result first and in the form that was asked for: a page, a table, a prototype, a message to engineering. Then what has to be decided or answered, and by whom. Leave out the workflow and step IDs, result numbers, status words and lists of steps. Merge the results of several steps into one text, and say each thing once. If a script checked something, show the lines it printed that matter, or say what you compared yourself; "checked by a script" alone gives the reader nothing to check. Quick means that it fits on one screen.

**What was missing belongs to the result, not to the method.** Before you answer, go once through what was not there: a skill or its library, a document, a value, access. If it changes what the reader may rely on, the answer says it once in plain words, near the top or at the part it concerns: what was missing, by its everyday name; what is therefore made by hand, open or left out; what would close it. "Checked by hand" is not enough, because the reader does not learn that something was missing. In quick work it is one clause. What was not needed, was ruled out by the user or changes nothing is not mentioned. No part is called finished, checked or ready while something it needs is missing.

## The session card
The card keeps work that goes on later or with another person: `references/session.md`. **It is not part of the answer.** Offer it in one sentence when the work stops with steps still open. Write it when the user accepts, asks to save, resume or hand over, brought a card, or chose Comprehensive. Put it into a file of its own where files can be made, otherwise at the very end, with only the parts that hold something. Quick work gets none unless it is asked for.

Assume no memory between chats: if the user wants to resume and there is no card, build one from the files they give and say what you had to guess. Where Python can be run, `scripts/session_check.py` finds steps marked done without a result, approvals without a person, and results that rest on something that changed since.

## Rules
| Code | Rule |
|---|---|
| WFL-01 | A single result goes to a single skill; a workflow starts only when results build on each other |
| WFL-02 | Every step is done by its skill, or as the file says where it names none; the workflow adds order, hand-over and gates, no method |
| WFL-03 | Existing work is taken over, not made again |
| WFL-04 | A step whose condition does not hold is left out and named |
| WFL-05 | A result passes its gate before another step uses it |
| WFL-06 | Given, observed, assumed and open statements stay apart in every mode |
| WFL-07 | Nothing is reported as done, seen, tested or approved that was not |
| WFL-08 | A missing input or skill is named together with what it leaves undone |
| WFL-09 | After a change only the results that depend on it are made again |
| WFL-10 | Nothing is written outside the conversation without approval |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
