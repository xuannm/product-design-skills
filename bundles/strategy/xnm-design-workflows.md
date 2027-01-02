# xnm-design-workflows

> Run a design job of several steps, from its first input to results people can review, or lead a topic from a rough idea over prototype, feedback and versions to released documents and their corrections, or an agreed concept to a design system and all screens. Covers brief, research direction, requirements from research, prototype from requirements or engineering documents, design review, iteration, specification, developer handoff, build QA, change impact, visual quality in rounds, final screens with all states, learning after a release. Use when one request needs several skills in order, or to resume, hand over or continue such work. Not for one question or one result (xnm, or the skill that owns it) or planning a whole project (xnm-design-thinking-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/change-request.md`

# A change request, from its arrival to the released change

Read this when somebody outside the design team asks for a change to something that is agreed or released, with or without a ticket, and wants an answer. What the change touches is found by WF-10; this page says what comes before and after it.

**Contents:** Understand it · The answer · Carrying it out · Several products or versions · Several requests at once

## Understand it
One line each, from the request; what is not there is asked of the person who sent it: what is wanted · what is wrong today, for whom · why now (law, fault, customer, cost) · where it holds: products, versions, markets · by when, and what hangs on the date · the requirement behind it, with its version.

A request often names a solution. Write the need beside it. A request without a requirement is not refused for that: the answer may be yes, the work begins when somebody has written what has to happen.

## The answer
Given soon, before the design: half a page that can be sent.

| Answer | When | Holds |
|---|---|---|
| **Yes** | the need is clear, the cost is known | what changes, what it touches, by when, who does what |
| **Yes, another way** | the need is right, the solution harms something | the other way, and what it does for the same need |
| **Not now** | it is right, and something else comes first | what it waits for |
| **No** | the harm is greater than the use, or the product does it already | the reason with its evidence, and what helps the person now |
| **Cannot be said yet** | something is missing that changes the answer | the questions, the person for each, the date of the answer |

Before a yes look at the impact: S1 to S5 of WF-10, quick for a small change. Name what people would lose who are used to the present way. Law and safety are decided by the people responsible, not by this answer. **The user reads it and sends it.**

## Carrying it out
1. Baseline of today, if there is none (`xnm-design-baseline`).
2. New behaviour: flow and states first, then the screens (WF-13). A change inside one screen goes straight to the screen.
3. Screens, documents and texts together, places marked, before beside after: "After the release" in `topic-life.md`.
4. Back to the sender: done, in which version, what to test. The ID of the request stands in the change log, so that both find each other.

## Several products or versions
A table, one row for each product: has the function or not · same answer, another one, or not touched · difference in the design · version in which it comes. "Holds for all" is a statement to be checked row by row. Not known whether a product has it: a question, never an empty cell.

## Several requests at once
Put together what touches the same screen or rule; two that contradict each other go to the one who decides, side by side. Then order them: law, harm and faults first, then fixed dates, then use against effort. One answer for each request all the same: every sender looks for their own.

---

## File: `references/concept-to-product.md`

# From an agreed concept to a system and all its screens

Read this when a concept is agreed on and the whole interface with its design system is to be made from it. No concept yet: ask for one, or for examples to follow; do not invent a look and call it agreed. A system that is there and only looked after: `xnm-design-system-governance`.

**Contents:** The steps · Why in this order · Rules

| Step | Does | Runs | The user |
|---|---|---|---|
| 1 Read | What is the concept's own and has to stay, what it does not show (states, sizes, themes, hard cases) | `xnm-concept-to-system`, steps 1 and 2 | says what must not be lost |
| 2 Choose the base | Use the system that is there, extend it, or make one; what each costs | `xnm-concept-to-system`, its modes | **decides** |
| 3 Ground | Colour, type, space, shape, motion, with the themes that are wanted | `xnm-design-tokens`, `xnm-color-system`, `xnm-typography-system`, `xnm-layout-grid-design` | comments, agrees |
| 4 First parts | Only the components the screens of step 5 need | `xnm-component-spec`, `xnm-figma-production` | looks at them in use, not in a list |
| 5 Proof | Two or three of the hardest screens, real content, made only of steps 3 and 4 | `xnm-figma-production`; the loop with comments of `topic-life.md` | **comments until it is right** |
| 6 All screens | Flow by flow, every state; missing parts are added to the system, not to the screen | WF-13 for each flow | agrees, flow by flow |
| 7 Check | Parts and values are the system's, states are complete, one family | `xnm-design-system-lint`, `xnm-abnormal-case-finder`, WF-05 | decides what is mended |
| 8 Documents | | `official-documents.md` of `xnm-spec-writer` | releases |

**Why in this order.** A concept shows the best day. Step 5 meets the long name, the empty list, the error and the second theme while three screens have to be changed and not a hundred.

## Rules
- A list of all flows and screens stands before step 6, with its number: the user sees how large it is and may cut it.
- A screen that needs an exception shows that a part or a value is missing, or that the screen is wrong. Decide which; change it in one place.
- What the concept promises and the technology may not carry is asked in step 1, not found in step 8.
- The concept changed on the way: say what and why, beside the picture that was agreed on.
- Large: one flow is brought to step 7 first, then the others follow.

---

## File: `references/journey.md`

# From an idea to a prototype in the hand

Read this when somebody brings a feature and wants to be led: "I want to design a feature called …", "take me through it from start to finish". It joins the workflows and skills; the method stays in them. The end is an HTML prototype, or an app on a phone, that behaves like the real thing with simulated data.

**Contents:** Begin · The stages · The end of a stage · Technical notes in every stage · Stage 1: benchmark, strategy, slides · Stage 6: which way into the hand · At the end

## Begin
Answer in one screen, before any stage:
1. **What I understood:** the feature, for whom, the problem behind it. A name alone ("abc") says nothing about the problem.
2. **The desk research:** its plan in five to eight lines, then the research itself (the benchmark of stage 1, without slides), at once and in full. Before it ask only what aims it, never how the feature should work. After it: the findings with sources and the brief you propose, with reasons.
3. **What is left to ask after the research,** where good solutions differ and what only the user knows: in short rounds of one to four, what turns the work most first, in plain words, as choices to click where the session has a tool for that, otherwise by number and letter; two to four choices, the recommended one first, "you choose for me" last. What the material or the conversation says is not asked, and what only a later stage needs is asked there. Usual ones: which kind of product or business; who uses it, where, and in what situation; what they can do afterwards that they cannot do now; what is in and what is out; what the prototype has to prove, and to whom; where it runs (browser, Android, iPhone); which research, design system or screens exist; who decides.
4. **What exists already** and therefore falls away: a brief, research, a design system, screens, a prototype, a technical workbook. It is checked against the gate in the table, not made again.
5. **The way you advise:** the stages with one line each: what the user gets, which you would leave out and why. The user may drop, add or reorder.

**Then stop and wait for the answer.** No stage runs meanwhile, nothing is drawn, and an assumption does not take the place of a question. With the answer: say the brief back in three to five lines, with what is still open and who can answer it; ask about what the answers opened; adjust the way, and when the user has agreed to it begin with the first stage. Go on without questions only when the brief is complete or the user wants none; then the assumptions stand first in the answer.

**No screen before the ground is there:** the brief, a look at how others solve it, and the journey of the person, each from what exists, made small in stages 1 and 2, or declined by the user.

## The stages
| Stage | Skip it when | Runs | Ends with | Gate |
|---|---|---|---|---|
| 1 Direction | The direction is decided and written down, or the feature is a small change to something known | `xnm-discovery-plan` (what is known and what would sink it), `xnm-design-benchmark-research`, `xnm-ux-strategy`; the slides below | Problem, benchmark, direction, principles, what is not done; a deck | Every statement about users, market or rivals has a source or is called an assumption |
| 2 Journey and requirements | A journey, and requirements with scope, exist | `xnm-journey-map-service-blueprint`, without research as a hypothesis; WF-01; WF-12 when research exists | Journey with the moments that matter, brief, requirements with IDs, what success is | Each requirement says who needs it and why; the scope says what is out |
| 3 Flow and technology | An agreed flow with its states exists | WF-04 with documents of engineering; without them `xnm-interaction-flow-design`, `xnm-states-and-feedback-design` and the feasibility check of `xnm-technical-input-to-design`; before the choice `solution-critique.md` of `xnm-review-summary`: does each way serve the goal, which steps can go | Two or three ways to solve it, the chosen flow, state list, question register | No way rests on something known to be impossible; each unknown has an assumption and a way out |
| 4 First prototype | A clickable one answers the question already | WF-03 | A plain HTML prototype of the main task with one or two failures | It was opened, and the main task can be completed |
| 5 Look and final screens | The question is only whether the order works | WF-11 when the look is open; WF-13 | Screens with all states, texts and sizes, in the team's design | Barriers removed; every state of stage 3 has a screen |
| 6 In the hand | A link is enough | The choice below | The prototype on the device, or the exact steps that are left to the user | NTP-06: what was built, started and installed is said apart |
| 7 Try and learn | Nobody is to try it now | WF-06, `xnm-prototype-test-readiness` | Test plan; with notes from sessions: findings and the next version | No finding without a session |
| 8 On to building | It was only to be tried | WF-07, WF-08 | Specification and package for the developers | No blocking question is open |

Stage 5 may come before 4 when the look is what has to be proven. After 7 the way goes back to the stage whose decision was wrong, not to the beginning. Feedback of the people concerned, next versions, official documents, languages and corrections after the release: `topic-life.md`.

## The end of a stage
Every stage ends with the same four parts, on one screen, in this order:
1. **The result,** or where it is.
2. **Technical notes,** next part.
3. **The decision:** one question; two to four options that really differ; for each what the user gains, what it costs, what it asks of the technology; one recommended, with the reason. Going back a stage is an option whenever the result speaks for it.
4. **What comes next,** in one line.

- **"You decide"**, "ok" or "go on" takes the recommendation. Write down that it was the recommendation and who said so.
- **"Do it without asking"**: take the recommendation each time, go on, and give all decisions in one list at the end. Still stop for writing into a file or tool of the team, for anything sent to other people, for money, accounts and signatures, and for a choice that would put people at risk.
- **"Skip"**: name what the next stage then rests on without evidence, once, and go on.
- **"Stop"**: the session card of `session.md`, with the decisions as `DEC-`, the questions as `TQ-` and the stage as the next action. With the card the way goes on in another chat.
- A later change of a decision: WF-10, and only what rests on it is made again.

## Technical notes in every stage
The design has to be possible, and nobody finds that out at the end. A short table with each stage, only rows that matter for this feature:

| What the design wants | Rests on | Known? | If it is not so | Who answers | In the prototype |
|---|---|---|---|---|---|
| "Reserved" appears at once | The server confirms in under a second | Question TQ-003, assumed yes | Show "asked", confirm by a message | Backend | Answer after 0.6 s; slow, refused and lost can be chosen |

- **Known?** is one of: *given*, with the document and place; *assumed*, with what the design does if it is wrong; *question*, with its `TQ-` number. The platform's own rules are looked up with their date. General knowledge about software is an assumption until somebody of this product confirms it.
- **No documents, no developer to ask?** Work goes on. The rows stay assumptions, and the questions are collected as one message that can be sent to the developers. Never invent an interface, a field, a limit or a time.
- **Rank them:** *could sink it* (without this there is no feature), *changes the design*, *detail*. The first kind stands at the top of every stage until it is answered, and the chosen way has a second one beside it.
- The rows go from stage to stage and keep their number. The last stage gives the whole list.

What to look at in which stage:

| Stage | Look for |
|---|---|
| 1 Direction | What rivals can do because of data, hardware or partners we may not have; what the promise needs (live data, location, payment, a model that answers); rules of the platform and the law that forbid it |
| 2 Journey and requirements | Data that must exist, who owns it, how old it may be; accounts and rights; number, speed and availability; personal data; other systems |
| 3 Flow and technology | Each step: which call or event, how long, how it fails, whether it can be undone or sent twice; no connection; two devices at once |
| 4 First prototype | What is simulated and where the simulation is kinder than the truth |
| 5 Look and final screens | Fonts and their licence, effects the platform does not have or older devices cannot carry, sizes of pictures, real lengths of texts and lists, components that exist in code |
| 6 In the hand | Permissions, sensors, background, notifications, system versions; how it gets onto the device |
| 7 Try and learn | What a session cannot show, because it was simulated |
| 8 On to building | Every question answered, or named with the screens it holds up |

## Stage 1: benchmark, strategy, slides
1. **Benchmark first,** as wide as the decision needs: three to six products, also from another field that solves the same problem, with real screens and their sources. A small feature: the quick form. Nothing can be looked up here: say so, and leave the page out; never from memory as if it had been seen.
2. **Strategy from it:** what everybody does and we have to, what nobody does and people need, what we leave out on purpose, and what our technology allows. For one feature that is a page, not a company strategy.
3. **The deck** that carries the decision. Ten to fifteen pages for a product, six to eight for one feature:

   | Page | Says | Picture |
   |---|---|---|
   | 1 | What we ask you to decide | statement |
   | 2 | The problem, for whom, how we know | journey, quote or numbers with source |
   | 3 | How others solve it | real screens side by side |
   | 4 | Where there is room, and where there is none | map or canvas |
   | 5 | Our direction and what we do not do | choice |
   | 6 | Principles and what each costs | trade-offs |
   | 7 | What has to be true technically, and who answers | cards |
   | 8 | Options, recommendation, next step | statement |

   Rules, kinds of page and the script: `document-pages.md` in the references of `xnm-figma-production`. The team's template decides the look; without one, one typeface, one accent colour, much space. With Figma and a yes: editable pages there. Without: a slide file, if one can be made here, or an HTML deck with one page per slide that prints to PDF. Otherwise title, statement and picture of every page as text, and say that the deck is not made yet.
4. **Look at every page** before it is handed over: nothing cut off, no letter under the size of the rules, every title a sentence, every number with its source. Ready means that somebody can present it tomorrow without explaining the page.

## Stage 6: which way into the hand
| Way | Choose it when | You need | Skill |
|---|---|---|---|
| Link | The order and words are the question; people are elsewhere | A place to host, or the file on the device | `xnm-prototype-device-packaging`, level 1 |
| Installed web app | It should feel like an app, work without network; days, not weeks | An address with HTTPS | the same, level 2 |
| Wrapped app | One device function, or it has to come as an app | Android Studio; for iPhone a Mac with Xcode and an Apple account | the same, level 3 |
| Native code | The platform's own controls, gestures, screen reader or sensors are part of the question | The same, and the screens once more for each platform | `xnm-native-prototype` |

Recommend the lightest that answers the question. The user asked for Android or iPhone code: that is their choice; say in one sentence what a lighter way would leave out, and make it.

**Every way behaves alike:** simulated data in one place, the answers ok, slow, failed, refused and none, a way back to the beginning, a build label, a log. Nothing real is sent.

**What you cannot do for the user:** sign in, sign the app, connect the phone, press Install. Give these steps in order, with what they will see. "Installed" is said by the person who saw it.

## At the end
The prototype or its files · how to open it and each state · the decisions with who took them · what is simulated · the technical questions as a message for the developers, the ones that could sink it first · what was left out · the one next step.

---

## File: `references/missing.md`

# When something is missing

Read this when a step needs a skill, a document, a value or a tool that is not there, or when nobody can tell whether it is there. The goal is work people can use, and nobody misled about it.

**Contents:** 1. Does the job need it at all · 2. What is known about it · 3. Choose the way on · 4. The capabilities · 5. How far each part got · 6. Tell the user · 7. When it arrives

## 1. Does the job need it at all
Look at the result that was asked for, then at the table of capabilities below.

| Word | Means | Do |
|---|---|---|
| `required` | Without it the result, or the part it stands for, cannot be relied on | Hold back that part, do the rest, and tell the user |
| `conditional` | Required only when the condition holds | Check the condition first. It does not hold: not needed, say nothing. Nobody knows whether it holds: that is the open question |
| `optional` | Makes the work deeper or quicker, not truer | Go on. Say nothing, unless the user would otherwise rely on something that was not done |

What the user ruled out ("no tokens, only the hierarchy") is not needed. It is not missing, and gets no warning.

## 2. What is known about it
| State | When to write it |
|---|---|
| `available` | You loaded the skill, opened the file or ran the tool in this conversation |
| `missing` | The user said so, or you looked where it would have to be and it is not there |
| `inaccessible` | It exists, but it cannot be opened, loaded or run here |
| `incompatible` | It is there, but belongs to another version or format than the rest of the work |
| `unknown` | Nobody said and you cannot look. Write "I cannot see whether", never "is not installed" |
| `not applicable` | The job does not need it |

- A name in a list, an index or this file does not show that a skill is installed. Being able to read a repository does not load its skills.
- A document that is there has not been checked by being there. A tool that exists has not been run.

## 3. Choose the way on
The first line that fits decides.

| Situation | Do |
|---|---|
| Something else gives the same with the same evidence: another installed skill, a result that passes the gate of the step | Use it. Name the exchange only if it changes how far the result can be trusted |
| Something else gives a part of it | Do that part by the column "Without it". The step is `partial`. Reading by eye is not the check by the skill or script |
| A source is missing | Work with "if … then …" where that helps, and mark what was assumed. Never fill the gap |
| Two sources disagree | Keep both with their origin, name what depends on them, and ask the owner. Go on with what does not |
| Nothing reliable | Block this part alone. Name exactly what is missing and what would open it |

Do not take a skill only because it is installed: a visual review does not answer a question about research, and an app checklist does not answer one about law.

Ask before starting only if no part can start. Otherwise begin, and ask with the first result in hand.

## 4. The capabilities
"Go on with" names the steps to take up when it arrives, or to make again.

| Capability | Kind | Needed | Provided by | Without it | Never claimed then | Go on with |
|---|---|---|---|---|---|---|
| `requirements-check` | skill | conditional: requirements stand in running text, contradict each other or lack a measure | `xnm-requirements-analysis` | Number the statements, keep the wording, list contradictions seen in reading | checked for conflicts and gaps | WF-01 S2, WF-03 S1, WF-10 S2, WF-12 S6 |
| `system-behaviour` | skill | conditional: the design starts from an API, a sequence or state logic | `xnm-technical-input-to-design`, `xnm-sequence-model`, `xnm-state-machine-model` | A table of capabilities, limits and errors as the documents name them; questions for engineering | the model is complete or free of contradictions | WF-04 S1, S2, S6; WF-10 S2 |
| `research-analysis` | skill | conditional: raw notes, sessions or numbers have to become findings | `xnm-qualitative-analysis`, `xnm-ux-statistics`, `xnm-persona-jtbd`, `xnm-journey-map-service-blueprint`, `xnm-research-synthesis` | Group the notes by task with their source and count the sources | a method of analysis, a significance, a persona | WF-02 S1, S2, S3; WF-06 S4; WF-12 S1; WF-14 S4, S5 |
| `research-check` | skill | conditional: something is decided or required because of research | `xnm-research-review`, `xnm-research-repository` | Read each conclusion against its source once more; compare with existing requirements by hand | an independent review, or that nothing exists twice | WF-12 S2, S3; WF-14 S7 |
| `test-planning` | skill | conditional: people will try the prototype, or experts inspect it task by task | `xnm-usability-test-plan`, `xnm-cognitive-walkthrough-goms`, `xnm-prototype-test-readiness` | Tasks, what to watch and a rehearsal list on one page | the prototype is ready for a test, or was tested | WF-06 S1, S2, S3, S4, S7; WF-12 S7 |
| `ideas-and-presentation` | skill | optional | `xnm-ideation`, `xnm-findings-presentation` | Two or three directions in the answer itself | none | WF-02 S5, S6; WF-12 S5 |
| `interaction-flow` | skill | conditional: the way through several screens, or the states of one, is part of the result | `xnm-interaction-flow-design`, `xnm-states-and-feedback-design` | Main path and states as a numbered table; branches only where the material names them | every state was covered | WF-03 S2, S5; WF-04 S3, S4; WF-07 S3; WF-13 S1 |
| `prototype-making` | skill | conditional: something that can be tried is asked for | `xnm-prototype-plan`, `xnm-figma-to-prototype` | A simple page in code, or numbered screens with their links | it matches the design file, or was planned for a test | WF-03 S3, S4; WF-04 S7; WF-06 S6; WF-11 S3; WF-13 S4, S7 |
| `unusual-cases` | skill | conditional: the result goes to development or into a specification | `xnm-abnormal-case-finder` | Walk through empty, wrong, late, twice and interrupted by hand | the list of cases is complete | WF-03 S5; WF-04 S5; WF-07 S4; WF-08 S3; WF-10 S4 |
| `design-review` | skill | conditional: findings about a design are asked for, or a gate asks for a review | `xnm-review-summary`, `xnm-heuristic-evaluation`, `xnm-accessibility-review` | What can be seen, with the place on the screen and why it matters | an audit against a list of criteria, or a level of accessibility | WF-03 S6; WF-05 S2; WF-06 S2; WF-08 S3; WF-09 S4; WF-13 S5, S6 |
| `browser-measurement` | skill | conditional: something that opens in a browser has to be run or measured | `xnm-browser-check` | Open it in the preview and walk the main task by hand, or read the code | a scenario passed, a size, contrast or keyboard path was measured | WF-03 S6; WF-05 S3; WF-06 S3, S7; WF-08 S3; WF-09 S3, S4; WF-11 S4, S6; WF-13 S5 |
| `visual-direction` | skill | conditional: the look is open, or the thing has to be recognised | `xnm-art-direction`, `xnm-visual-hierarchy-design`, `xnm-typography-system`, `xnm-color-system` | One idea from the subject, five decisions with values, what comes first, in which form, in both windows | a direction that was worked out, or an agreed brand | WF-11 S1, S2, S6; WF-13 S3 |
| `visual-critique` | skill | conditional: the look is to be judged or improved | `xnm-visual-design-review` | What is seen first, second, third in the picture, and the three weakest places | points, an independent review, or an improvement nobody saw | WF-11 S5, S6, S7 |
| `publishing-findings` | skill | optional | `xnm-review-publisher` | A list ready to be pasted | something was sent or posted | WF-05 S5; WF-09 S6 |
| `design-system-inspection` | skill | conditional: the use of components or tokens is part of the question | `xnm-design-system-lint` | Judge consistency within the screens | the design keeps to the design system | WF-08 S2 |
| `build-comparison` | skill | conditional: a build is compared with its design | `xnm-design-build-parity` | Differences by eye, picture beside picture | measured differences, or an acceptance | WF-09 S1, S2 |
| `versions-and-changes` | skill | conditional: several versions exist, or something agreed has changed | `xnm-design-baseline`, `xnm-design-change-log`, `xnm-design-decision-record` | Write down version, date and scope as given; list the differences seen | a frozen baseline, or a complete list of changes | WF-06 S7; WF-07 S1; WF-08 S1; WF-10 S1, S2, S6; WF-14 S2, S5 |
| `specification-writing` | skill | conditional: a specification is asked for | `xnm-spec-writer`, `xnm-use-case-writer` | A table of screens, behaviour and criteria | a complete specification | WF-07 S2, S5 |
| `traceability` | skill | conditional: coverage or impact has to be shown | `xnm-spec-traceability` | A table of requirement and screen, with the empty links | full coverage, or "nothing else is affected" | WF-07 S6; WF-08 S4; WF-09 S3; WF-10 S3 |
| `text-review` | skill | optional | `xnm-writing-review` | Obvious mistakes in the texts on the screens | the texts were reviewed | WF-08 S5; WF-09 S5; WF-13 S2 |
| `text-writing` | skill | conditional: the screens need texts that do not exist | `xnm-ux-writing` | Short plain texts, marked as a draft, with the questions they leave open | the texts are final, or follow the voice of the brand | WF-13 S2 |
| `windows` | skill | conditional: the screens have to work in more than one window | `xnm-responsive-adaptive-design` | The smallest and the largest window by hand | every window works | WF-13 S3 |
| `figma-making` | skill | conditional: the screens are wanted in Figma, or a file of flows exists | `xnm-figma-production` | A plan of the layers, or the screens in code; rules and tests of the flows read by hand | something was made or changed in Figma, or a script checked the flows | WF-13 S4, S7; WF-07 S6; WF-08 S3; WF-10 S2 |
| `measuring-use` | skill | conditional: somebody asks whether a release helped | `xnm-ux-metrics-heart`, `xnm-behavior-analytics-review` | One measure with its value now and one that must not get worse; the numbers as given, with what else happened | the counting was checked, or the release is the cause | WF-14 S1, S3 |
| `translations` | evidence | conditional: more than one language is released | whoever translates; the way there: `localization.md` in the references of the entry skill | The texts prepared for translation, and longer texts tried in the layout | a translation is right, or fits | WF-08 S5; WF-13 S2, S7 |
| `usage-data` | evidence | conditional: something is said about what a release changed | analyst, support: numbers with period and definition, messages with date | Measures and prediction only, or themes without a share of users | the release worked, or changed anything | WF-14 S1, S3, S4 |
| `requirements-document` | evidence | conditional: the result has to meet something agreed | product owner | Three to seven requirements as assumptions, to be confirmed with the first result | a requirement is met or agreed | WF-03 S1; WF-07 S6; WF-05 S1 |
| `user-research` | evidence | conditional: the result says what users do, need or think | researcher, session notes, feedback | Hypotheses, each with what would confirm it | insights, quotations, participants or how common something is | WF-01 S3; WF-02 S1; WF-06 S4 |
| `design-material` | evidence | required | designer: file, export, picture or prototype | Nothing to look at: questions and a list of what to send, no findings. Pictures only: what they show | a review of what was not seen; hidden states, components and behaviour from a picture | WF-05 S1; WF-07 S1; WF-08 S1 |
| `design-system-source` | evidence | conditional: tokens or components are part of the question | design system owner: library, token file, guide | Consistency within the material; plain components in a prototype | the right token or component was used | WF-08 S2; WF-03 S4 |
| `approved-baseline` | evidence | conditional: the question is what changed or went wrong against an agreed version | design lead: version and place of the approval | An independent review of the present version | a comparison with what was approved, or "no regression" | WF-08 S1; WF-09 S1; WF-10 S1 |
| `build-evidence` | evidence | conditional: the question is about the built product | development: link, build or captures with device and state | A checklist for whoever has the build | the build was seen, tested or accepted | WF-09 S1, S2 |
| `acceptance-criteria` | evidence | conditional: somebody has to accept or reject | product owner, specification | Criteria as a proposal, drawn from the visible behaviour | passed or accepted | WF-07 S5; WF-08 S4; WF-09 S3 |
| `test-results` | evidence | conditional: the result rests on what happened in a test | test lead: notes, recordings, counts | The plan and the sheet for notes | what users did, or that the design works | WF-06 S4, S5 |
| `open-design-file` | tool | optional | a connection to the design tool, or exported files | Work from pictures and texts given here | the file was opened; sizes, names, components or links from it | WF-05 S1; WF-07 S1; WF-08 S2 |
| `run-code` | tool | conditional: a script or a count belongs to the result | a runtime for Python or JavaScript | Go through the same questions by hand and say so; give the code unrun | a script ran, a test passed | WF-03 S4; WF-04 S2; WF-06 S3 |
| `see-it-running` | tool | conditional: a prototype or page is delivered | a browser or preview | Give the code or the numbered screens, and what to look at first | it was opened, looks right or works | WF-03 S4, S6; WF-04 S7; WF-06 S3, S6 |

A general answer without a skill is allowed for low risk, such as a first list of ideas. It is never called a check, an audit or a test.

## 5. How far each part got
| Word | Means |
|---|---|
| `complete` | Everything asked for is there, and rests on what it needs |
| `complete with limits` | It can be used for its purpose; one named thing was not covered |
| `partial` | A named part is not there |
| `blocked` | It cannot go on before something named arrives |
| `awaiting input` | One answer or file from a named person opens it |
| `not checked` | It exists, but nobody checked it with the evidence it needs |
| `not applicable` | This job has no such part |

- Different parts may stand differently: the flow complete, the states partial, the build not checked. Show such a list only when parts differ and the reader has to act on it, in the user's words. A simple answer needs none.
- `complete` says how far the work got. It is no approval, no confirmation by engineering, no safety or legal judgement and no release; those come from people.
- On the session card `complete` and `complete with limits` are `done`, `awaiting input` is `blocked`, and `not checked` is `partial`, each with its reason.

## 6. Tell the user
Once, near the top or at the part it concerns, in one to three sentences without words such as dependency or provider:

1. what is done and can be used,
2. what was missing, by its everyday name, and which part is therefore made by hand, open or left out,
3. why that matters, if it is not plain,
4. what would close it.

**English:** "The flow and its main states are ready to review. The design system file was not in the folder, so I could judge the colours only against each other, not against your tokens. Send the token file and I will check those four places."
**Vietnamese:** "Luồng chính và các trạng thái đã xong để bạn xem. Mình chưa mở được file thiết kế nên chỉ nhận xét theo ảnh; phần ẩn và thành phần chưa kiểm tra được. Bạn gửi thêm link có quyền xem thì mình làm tiếp phần đó."

- "I checked this by hand" is not enough. It hides that something was missing.
- Say it again only when it has changed.
- Say nothing about things that were there, were not needed or change nothing. A warning on every answer is read by nobody.

## 7. When it arrives
1. Take the new file, answer or skill as the solution of a gap, not as a new job.
2. Look at it first: version, scope, and whether it really closes the gap.
3. Take up the steps under "Go on with" and everything that rests on them (`references/session.md`, "After a change"). The rest stays as it is, with its decisions and reviews.
4. Compare with what was assumed meanwhile. Name each conclusion that changes, and each that was confirmed.
5. Take the limit back only for what was checked again, and say what is now settled and what is still open.

---

## File: `references/reviews.md`

# Reviews and approval

Who looks at what, and what counts as an answer. Read this when a result leaves the hands of the person who made it.

| Checkpoint | When | Who | They get | They decide |
|---|---|---|---|---|
| Self-review | before anybody else sees the result | the designer, with the gates of the workflow | the checklist below | ready for review or not |
| Peer review | a result others will build on | another designer | the result, its goal, two or three questions | comments; no approval needed |
| Design lead review | a new pattern, a change of direction, before handoff | the design lead | the decision to take, the options, the risks, what is open | approved, or changes requested |
| Engineering clarification | a design rests on behaviour nobody confirmed | the engineer who owns it | numbered questions, each with the consequence for the design | an answer per question, with a source |
| Stakeholder approval | scope, budget, legal or brand is touched | the person with the authority | one page: what changes, for whom, what it costs, what is not known | yes, no, or a condition |

Routine work that can be undone goes from self-review straight on. Do not invent a checkpoint the team does not have.

## Self-review
- Does the result answer what was asked, in the form that was asked for?
- Is every statement given, observed, assumed or open, and can the source be found?
- Do IDs, names and numbers agree with the inputs?
- Are the states covered that a user meets when something goes wrong?
- What is missing, and does the reader see it without searching?

## Asking for a review
Write it so that it can be answered in five minutes: what to look at, what is already decided, the questions, by when, and what happens if there is no answer. Without an answer the status stays `ready for review`.

## Recording an answer
| Said | Record |
|---|---|
| "Looks good, go ahead" from the person who may decide | `approved`, name, date, where it was said, version |
| "Looks good" from somebody else | a comment; the status does not change |
| "Fine if the text gets shorter" | `changes requested`, with the condition |
| Nothing | `ready for review` |
| "Kim said it is okay", without a source | `ready for review`; ask for the message, or have Kim confirm |

An approval belongs to one version. A later change that touches what was approved needs a new one.

---

## File: `references/session.md`

# Session card

One card for one job. It holds where the work stands, so that it can go on in another chat, on another day or with another person. Copy the template, fill what is known and leave the rest out. Everyday jobs need ten lines.

## Template
```
# Session – <project or feature> – <date and time>
Workflow: WF-03 Requirement to prototype · Mode: standard · Status: draft
Next: <one action, who does it>

## Inputs
| ID | What | Version or date | Where |
| IN-1 | PRD "Guest checkout" | v0.4, 12 March | prd.md |

## Steps
| Step | State | Result | Rests on |
| S1 | done | R1 | IN-1 |
| S2 | done | R2 | R1 |
| S3 | done | R3 | R1, R2 |
| S4 | partial: no token file | R4 | R2, R3 |
| S5 | pending | | |

## Results
| ID | What | Version | Status | Where |
| R1 | Requirement list | 2 | ready for review | requirements.md |

## Decisions
| ID | Decision | By | When | Where it was said |
| DEC-1 | Guests may pay without an account | Dana, product owner | 14 March | meeting notes, line 12 |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
| A-1 | assumed | Guests give an email address | product owner |
| Q-1 | open | How long is a cart kept? | engineering |

## Missing
| ID | What | State | Touches | Done instead | Go on when |
| M-1 | Token file of the design system | inaccessible | S4 | plain components | design system owner gives access |

## Reviews
| Result | Version | Kind | By | Outcome | When | Where it was said |
| R1 | 1 | design lead | Kim | changes requested | 15 March | comment in the file |
```

**For a topic that lives through several versions** (`topic-life.md`) two more tables, and "Part 4 of 7, next version" in the first line:
```
## Versions
| Version | Date | Shown to | Where | What changed, and who asked |
| V2 | 21 March | engineering, product owner | page "V2" in the design file | swap needs a yes of the other (F-3) |

## Feedback
| ID | Said, in their words | By, where | Kind | Answer and reason | In version |
| F-3 | "They must agree first" | Dana, meeting 18 March | limit | taken in | V2 |
```
- **States of a step:** `pending`, `in work`, `done`, `partial: <what is missing>`, `left out: <reason>`, `blocked: <what it waits for>`.
- **Missing** lists what a step needs and does not have. States: `missing`, `inaccessible`, `incompatible`, `unknown`, and `available` once it has arrived. **Touches** names the steps and results that wait for it; such a step is `partial` or `blocked`, never `done`. When it arrives, take up exactly these. Leave the table out when nothing is missing.
- **Rests on** names inputs and results. It is what tells you, after a change, which results are out of date.
- A result that changes gets the next version number. The old one stays named in the reviews that saw it.
- Leave personal data, secrets and passwords out of the card.

## Resume
1. Read the card, then open the results it names. The files count, not the card: if they disagree, say so and correct the card.
2. Compare the versions of the inputs with the present ones. Everything that rests on a changed input is out of date.
3. Say in two or three lines where the work stands and what comes next, and go on. Do not ask again for what the card holds.

## Continue from something that exists
No card, but a prototype, a specification or a brief: enter it as a result, note what is not known about it (who approved it, which requirements it rests on), check it against the gate of the step that would have made it, and start at the next step.

## Hand over to another person
Give the card, the results it names, and three sentences: what is decided, what is open, what to do first. The receiver needs nothing from this chat.

## From one workflow to the next
"Leads to" names the next workflow and the results it takes. "Needs" and "Also uses" there say the same from the other side.
1. Enter each result as an input of the new card, with its version and where it came from: `IN-2 | State inventory, R5 of WF-03 | v2 | states.md`.
2. Its open questions, assumptions and decisions go over with it and keep their IDs. A screen, a text and a requirement keep theirs too.
3. It passes the gate of the step that would make it, or that step is done again. A result is not made a second time because its name is another one here.
4. What the next workflow expects and the last one did not make stands under Missing, on the first day and not at the end.

## After a change
Mark the changed input, follow "Rests on" downwards, and list the results to check again. Make only those again. For a larger change use WF-10.

---

## File: `references/topic-life.md`

# The life of a topic

Read this when a topic is to be led to its released documents and looked after from there, when somebody comes back to it with comments or feedback, or when issues in designs or released documents have to be corrected. The user calls one entry and answers; the skills are loaded from here. The method stays in them.

**Contents:** The way · One topic, one card · The loop with comments · To align · Feedback and the next version · After the release · Coming back

## The way
| Part | What happens | Runs | The user |
|---|---|---|---|
| 1 Ground | A rough wish and its surroundings become a brief, research and a strategy | `journey.md`, stages 1 to 3 | answers the forms, comments on the strategy, decides |
| 2 Demo | The main path as screens in the design file, then as a prototype | `journey.md`, stages 4 and 5 for the main path; `xnm-figma-production`; the loop below | comments until it is right |
| 3 Align | The people concerned see it and decide | "To align" | presents, brings back what was said |
| 4 Next version | Feedback is sorted, answered and worked in; again from part 2 or 3 | "Feedback and the next version" | decides what is taken in |
| 5 Documents | All screens and states, then the official documents | WF-13, WF-05, `official-documents.md` of `xnm-spec-writer` | releases them |
| 6 Languages | The texts go out and come back, the screens are tried with them | `localization.md` of `xnm` | has them confirmed by people who speak the language |
| 7 Corrections | A fault is mended in the released documents, and everybody sees where | "After the release" | releases the correction |

Parts that exist are taken over, and a part nobody needs is left out and named. Work that belongs whole to one field: its own entry skill leads, with its own stages, and this page gives the parts it does not have.

**Strategy before screens.** The strategy is a page that can be commented on: the problem and for whom, how others solve it, two or three ways with what each gives up, the one advised, what is left out, what has to be true technically. It changes when the demo shows that it was wrong; say so then, do not bend the screens around it.

## One topic, one card
The card of `session.md`, with its tables for versions and feedback. Begin it when the brief holds, and bring it up to date at the end of each part without being asked: this work always goes on another day. It lives where the user keeps the topic: a file, or a page in the design file when they named one. Say in one line where it is.

## The loop with comments
1. Show the version and say what it is meant to answer. One question at most.
2. Comments come in the talk, in the design file, or on a picture. In the file: read the open ones without being asked, tell the new ones from the old and find what stands at each pin (`review-deck.md` of `xnm-figma-production`), and name how many there are; a comment nobody can place is asked about.
3. Give each comment a line: **done** · **done another way**, with the reason · **advised against**, with what it would cost; the user decides · **question**. Never leave one out in silence.
4. Change only what the comment reaches (`changing.md` of `xnm-figma-production`). The same fault elsewhere in this topic: mend it too and say so.
5. Show it again with the lines. Resolve a comment in the file, or answer there, only when the user wants it.
6. The third round on the same place: the disagreement is about the strategy or the need, not about the screen. Say that, and go back one part.

An earlier version is kept before a larger change, under its number.

## To align
What the people concerned need in order to decide, not everything that was made: the decision asked for · the problem and how we know · the strategy and what it gives up · the demo, main path first · what it asks of engineering, with the questions · risks and what is not known · what happens after a yes. Six to eight pages and the prototype: `journey.md`, "the deck", and `xnm-findings-presentation`. Engineers, management and customers look for different things: one page of each kind, not three decks. Prepare the five questions most likely to come, with honest answers.

## Feedback and the next version
1. **Write down what was said,** by whom, in their words, in the table of the card. Notes of a meeting and chat count; what nobody wrote down is asked for.
2. **Sort it:** a fact that was not known · a limit (technology, law, time) · a wish · a taste · a question. Two people who want opposite things stand side by side with the one who decides.
3. **Answer each:** taken in, in part, not, or to be found out, with the reason in a sentence that can be sent. A limit that kills the way goes back to the strategy.
4. **The user decides,** then the next version is made, only where the decisions reach.
5. **Hand over with a list of what changed** and why, and who asked for it: the next meeting begins there.

The version number goes up when something is shown outside the team: V1, V2. Rounds between are V1.1, V1.2.

## After the release
A released document is not changed in silence. Issues in a design that is not released yet go the same way, without the new number and the marks of step 3, unless they are wanted.
1. **Look at the issue:** is it there, is it the design, the document or the software, what else has the same fault? Not the design: back with the reason. What is affected: WF-10.
2. **Mend** the screens and the documents together; IDs stay.
3. **Show the place:** the change log by `xnm-design-change-log`, marks on the frames and before beside after by `xnm-design-release-notes`, small corrections too. A reader sees without searching what changed, why, and what they have to do.
4. **A new number, a new date, a line in the history.** Who has the old version is told. Released is said by the person who may.
5. **Languages:** a changed text is open again in every language.

**A list of issues,** from a review, a test or a tracker: first one table with an ID, place, what is seen, whose it is (design, document, software, requirement), what lies behind it, and state. Doubles become one with all their sources. Correct by cause and not row by row: one wrong part may be ten rows. Worst first; agree on the order before the first change. Each row ends as corrected, not an issue (why), not ours (whose), or open (what it waits for), and the numbers add up to the number that came in.

Several small issues go into one correction; one that misleads people or stops the building goes out alone, today.

## Coming back
With the card: "Resume" in `session.md`. Without it: read what there is (the file and its comments, documents, notes), make the card from it, and say in three lines what stands, what was guessed and what comes next. Ask only for what none of it says. Then go on; no part begins anew because the talk is new.

---

## File: `references/wf-01-intake-and-brief.md`

# WF-01 Intake and brief

| Field | Value |
|---|---|
| ID | WF-01 |
| Purpose | Turn a request into a brief the team can start from: the problem, the scope, what is not known, and which work comes next |
| Use when | A request, a product brief, meeting notes or a list of wishes arrives and nobody has said clearly what problem it solves |
| Not when | The requirements are clear and the user wants to see something (WF-03); the input is research (WF-02) or an engineering document (WF-04); the whole project needs a plan (`xnm-design-thinking-plan`) |
| Needs | IN-1 the request, in any form |
| Also uses | IN-2 earlier research, data or attempts; IN-3 known limits: time, budget, technology, law |
| Before the start | Nothing. One sentence is enough to begin |
| Skills | `xnm-discovery-plan`, `xnm-requirements-analysis` |
| Leads to | WF-02, WF-03, WF-04, WF-10 or WF-12, as named in the brief; before a release WF-14 takes its goal from here |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Turns the request into a problem and sorts what is known, assumed and unknown | `xnm-discovery-plan` | IN-1, IN-2 | R1 problem statement with the three lists | it says who has the problem, when, and what it costs them, or which of these nobody knows | yes, five lines |
| S2 | Lists the people concerned and sorts the wishes into needs, limits, ideas and conflicts, inside and outside the scope | `xnm-requirements-analysis` | IN-1, IN-3, R1 | R2 stakeholders, scope and sorted statements | every statement has a source, and every conflict names who decides | only scope and conflicts |
| S3 | Plans how to settle the unknowns. Only if an unknown could change the problem or the scope | `xnm-discovery-plan` | R1, R2 | R3 short plan: activity, owner, end date | each activity settles a named unknown and serves a decision | no |
| S4 | Puts the brief together and names the next workflow | no skill: written from R1 to R3, nothing new added | R1, R2, R3 | R4 design brief with the next step | someone who was not there can say the problem, the user, what is out and what is open | yes, half a page |

## Branches
| If | Then |
|---|---|
| The requirements can be used and no unknown could overturn them | Next is WF-03. The open points are settled with the prototype |
| Notes, feedback or findings came with the request | Next is WF-02 with them, before anything new is collected |
| An unknown could overturn the work and there is no material on it | Hand over R3 and stop. Next is WF-02 when the notes are back |
| The input turns out to be an interface or a system description | Write only problem and scope here. Next is WF-04 |
| The request changes something already designed or specified | Next is WF-10. Write no new brief |
| Two stakeholders want different things | Put both into the brief with what each would mean, and name who decides. Do not write a middle way |
| The request names a solution | Keep it as an idea, and state the problem it is meant to solve as an assumption |

## When something is missing
No user, situation, goal or kind of product named: ask in short rounds of one to four, what turns the work most first, with choices, and wait before S1. The answer is "I do not know", or the user wants no questions: take the likeliest and mark it. No measure: propose one as an assumption. Nobody named who decides: list it first under the open questions. No limits: say that time, budget and technology were not given.

## Results
| Result | For whom | Made of |
|---|---|---|
| Design brief: problem, users, wanted outcome, limits | everybody | R4 |
| Scope and what is not in it | product owner | R2, R4 |
| Open questions, each with who can answer | the people named | R1, R2 |
| List of assumptions with the risk if wrong | team | R1 |
| What to find out first | researcher | R3 |
| Next step and why | designer | R4 |

## People
The person who gave the request confirms the problem and the scope. A stakeholder approval is needed only when money, law or a promise to customers is touched. Work that can be undone, such as a first prototype, may begin before the answer.

## Done when
Problem, user, scope and what is left out stand on one page, every assumption is marked, every open question has a role, and one next step is named with its reason.

## If it goes wrong
The sponsor insists on the solution: record it as a limit with its source, and state what it must achieve and how the team would notice that it does not. New material contradicts the brief: repeat S1 for that part and give the brief a new version. The open questions outnumber the facts: say that this is not ready for design, and hand over R3.

## Example
**English:** "Sales wants a dashboard for our customers. These are the notes from Monday. What should we do with this?"
**Vietnamese:** "Sếp nhắn muốn thêm phần tích điểm vào ứng dụng, giúp mình làm rõ yêu cầu trước khi bắt tay vào thiết kế."

**Answer, shortened:** The notes ask for a dashboard, but the problem in them is another one: customers call to ask where their order is (notes, lines 4 and 11). The brief starts from that. In scope: order status for existing customers. Out: sales reports, which only one person asked for. Assumed: customers would look it up themselves if they could. Open: how many calls are about this (support lead). Next: a small prototype of the order status, because the need is stated twice and a wrong guess is cheap. *Then the brief and the assumptions.*

---

## File: `references/wf-02-research-to-direction.md`

# WF-02 Research to direction

| Field | Value |
|---|---|
| ID | WF-02 |
| Purpose | Get from what people said and did to a direction for the design that others can check back to the evidence |
| Use when | Interview notes, feedback, tickets or research findings exist and the team asks what to design |
| Not when | There is no material yet (WF-01, or `xnm-user-interviews` for a guide); the notes come from testing a prototype (WF-06); only the themes are wanted (`xnm-qualitative-analysis`); requirements are wanted and not a direction (WF-12) |
| Needs | IN-1 notes, transcripts, feedback or findings |
| Also uses | IN-2 research questions or the brief; IN-3 numbers: survey, analytics; IN-4 what is known about the present product |
| Before the start | Each piece of material can be told apart: who or which channel, when. If not, number the pieces and say what is unknown |
| Skills | `xnm-qualitative-analysis`, `xnm-research-synthesis`, `xnm-ux-statistics`, `xnm-persona-jtbd`, `xnm-journey-map-service-blueprint`, `xnm-prioritization`, `xnm-ideation`, `xnm-findings-presentation` |
| Leads to | WF-03 to try the direction, with R3 and R5 as its research; WF-12 if requirements are to come first, with R1; WF-01 if the problem turns out to be another one |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Orders the material and finds the patterns, with what was seen apart from what it may mean | `xnm-qualitative-analysis`; `xnm-research-synthesis` if several studies or notes and numbers speak to the same question | IN-1, IN-2 | R1 themes with evidence and gaps | every theme names its participants as "n of N", and what speaks against it stands beside it | yes, the strongest themes |
| S2 | Checks what the numbers can carry. Only if a statement rests on numbers | `xnm-ux-statistics` | IN-2, IN-3 | R2 note on the numbers | every number used later has its sample and its uncertainty, or is marked as not usable | only for the main claim |
| S3 | Says who the users are and what they try to get done | `xnm-persona-jtbd`; `xnm-journey-map-service-blueprint` if the experience crosses channels or teams | R1, R2, IN-4 | R3 user needs | every need points to a theme or is marked assumed | one to three needs, no persona |
| S4 | Turns needs into opportunities and ranks them | `xnm-prioritization` | R1, R2, R3 | R4 ranked opportunities | each one is a need or an obstacle, not a feature, and its rank has a reason | yes, the first three |
| S5 | Finds two or three directions and recommends one | `xnm-ideation` | R3, R4, IN-4 | R5 direction with its alternatives | the recommendation names the opportunity it serves, what speaks against it and what would show it wrong | yes, one direction |
| S6 | Shapes it for the people who decide. Only if others have to agree | `xnm-findings-presentation` | R1, R4, R5 | R6 short report or slides | the decision wanted stands on the first page | no |

## Branches
| If | Then |
|---|---|
| The material is already analysed | Take it over as R1. Check that each finding has a source, and mark those that have none |
| Sources contradict each other | Look whether they come from different groups or situations. If not, keep both and make it a research gap |
| There are few voices, or only complaints | Say for whom the material cannot speak, call the direction a bet, and offer a guide for more interviews |
| Notes and numbers disagree | `xnm-research-synthesis`: same group, time, version and definition? Never settle it by an average |
| Somebody doubts the insights, or much hangs on them | Have them checked with `xnm-research-review` before S4 |
| The evidence points away from what was ordered | Say it in the first line with the evidence, and offer to change the brief (WF-01) |
| No direction is wanted yet | Stop after S4 |

## When something is missing
No research questions: work with "what stands in people's way" and say so. No information about the participants: leave the groups open and invent no persona. No numbers: say how many participants, never how common something is. Notes that hold only summaries: use them, without quotations.

## Results
| Result | For whom | Made of |
|---|---|---|
| Synthesis and insights with evidence | team | R1, R2 |
| User needs | designer | R3 |
| Opportunities in order | product owner | R4 |
| Recommended direction and alternatives | those who decide | R5, R6 |
| What research has not answered | researcher | R1, R2 |

## People
Someone who was in the sessions checks the themes, because grouping by similar words can miss the meaning. The product owner chooses the direction. It stays a recommendation until then. The choice, what spoke against it and what would reopen it are kept with `xnm-design-decision-record`.

## Done when
Every insight leads back to its sources, observation and interpretation are apart, the opportunities have an order with reasons, a direction is recommended or left out on purpose, and the gaps are named.

## If it goes wrong
No pattern holds: say that the material does not carry a direction, and list what to ask next. A theme rests on one source: call it a single observation and let nothing depend on it alone. New notes arrive: add them to S1 and repeat only the needs and opportunities whose themes changed.

## Example
**English:** "We talked to seven customers about reordering. Notes are attached. Where should the design go?"
**Vietnamese:** "Đây là ghi chép phỏng vấn và góp ý của khách, giúp mình xem nên thiết kế theo hướng nào."

**Answer, shortened:** Start with the last order, not with search. Five of seven people (P1, P2, P4, P5, P7) reorder nearly the same basket and rebuild it by hand. P3 never does: she buys for events. Direction: open the last basket and let people change it. Against it: nobody was asked about prices that changed since. It is wrong if people empty the basket and begin again. Not answered: customers who stopped ordering, as none were interviewed. *Then the themes with quotations and the opportunities.*

---

## File: `references/wf-03-requirement-to-prototype.md`

# WF-03 Requirement to prototype

| Field | Value |
|---|---|
| ID | WF-03 |
| Purpose | Get from requirements to something people can try, early, so that the core interaction is tested before much is written |
| Use when | A PRD, a feature request or business requirements exist and the user wants to see and try the idea |
| Not when | Nobody has checked the problem (WF-01); the input is an API or state logic (WF-04); one screen or a finished design only needs to become clickable (`xnm-figma-to-prototype`) |
| Needs | IN-1 requirements or a feature request |
| Also uses | IN-2 technical limits; IN-3 design system or existing screens; IN-4 research and direction: R3 and R5 of WF-02, R6 of WF-12 |
| Before the start | It is known who the user is and what they want to get done. If not, assume it, mark it, go on |
| Skills | `xnm-requirements-analysis`, `xnm-interaction-flow-design`, `xnm-prototype-plan`, `xnm-figma-to-prototype`, `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder`, `xnm-browser-check`, `xnm-review-summary` |
| Leads to | WF-06 to test it, with R7; WF-13 for the final screens, with R2, R5 and R7; WF-07 only if the screens are final already |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists what the feature must do, for whom, and what contradicts or is missing | `xnm-requirements-analysis` | IN-1, IN-2, IN-4 | R1 requirement list | every requirement has a source or is marked assumed, and the user goal is one sentence | yes, only the requirements of the main task |
| S2 | Draws the main path and the points where it can turn | `xnm-interaction-flow-design` | R1, IN-3 | R2 main flow | the main task can be walked from start to end | yes |
| S3 | Decides what the prototype must answer and how rough it may be | `xnm-prototype-plan` | R1, R2 | R3 prototype question and scope | one question is named that the prototype will answer | yes, two sentences |
| S4 | Builds the first prototype of the main path | `xnm-figma-to-prototype` | R2, R3, IN-3 | R4 prototype | the main task can be done in it, simulated parts are marked, and it was opened and went through the gate of its skill, or it says that nobody has seen it | yes |
| S5 | Adds the states that decide whether the idea holds: failure, empty, slow, no permission | `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder` | R1, R2, R4 | R5 screen and state inventory | every critical requirement has its failure state | only the critical ones |
| S6 | Runs the main task and its failures, checks the prototype against the requirements and reviews it | `xnm-browser-check` where a browser can be driven, `xnm-review-summary` | R1, R4, R5 | R6 review with gaps | every requirement is shown, left out on purpose, or open, and what shuts out people who use a keyboard, enlarged text or no colour is named | a short list |
| S7 | Improves the prototype and notes the reasons | the skill of the step that has to change | R4, R6 | R7 prototype, next version, with the reasons for the design | the critical findings are solved or named as open | no |

## Branches
| If | Then |
|---|---|
| The requirements contradict each other on the main task | Show both readings, take the one that serves the user goal as an assumption, build that one |
| The request names a solution but no problem | Say it in one sentence and build the smallest prototype that shows whether it helps; offer WF-01 |
| The design depends on what a system can do | Do S1 of WF-04 for that part and mark unconfirmed behaviour in the prototype |
| No code or file can be made here | R4 is a numbered set of screens in text or simple drawings, with what happens on each action |
| Only a look at an idea was asked for | S1, S2 and S4 in one go, open it once, hand it over |
| Feedback arrives later | Start again at S6 with the feedback as an input |

## When something is missing
No target user or purpose, and the requirements do not show it: ask before S1 and wait; mark it as assumed only when the user cannot say or wants no questions. No design system: plain components, and say that the look is not a proposal. No technical limits: list the behaviour that engineering has to confirm. No requirement list at all, only an idea: settle the brief with the user first, then write three to seven requirements from it, marked as assumptions, and have them confirmed with the prototype.

## Results
| Result | For whom | Made of |
|---|---|---|
| Requirement summary | product owner | R1 |
| User flow | team | R2 |
| Prototype | everybody | R7, or R4 |
| Screen and state inventory | designer, developer | R5 |
| Reasons for the design, open questions, review checklist | reviewer | R6, R7 |

## People
Self-review before the prototype is shown. No approval is needed to build or change a prototype. A design lead sees it when it brings a new pattern. The product owner confirms assumptions about scope.

## Done when
The main task can be tried, every requirement is shown, left out on purpose or open, the critical failure states exist, and the question from R3 has an answer or a plan for getting one.

## If it goes wrong
The prototype shows that a requirement cannot work: stop refining, state it with the screen where it fails, and offer the change of the requirement. The scope grows during the work: finish the main path first and list the rest.

## Example
**English:** "Here is the PRD for guest checkout. Make something we can click through on Thursday."
**Vietnamese:** "Từ tài liệu yêu cầu này, làm giúp tôi bản dùng thử được để họp thứ Năm."

**Answer, shortened:** Prototype for guest checkout: four screens, from basket to confirmation, in `checkout.html`. Payment is simulated. Two things to settle on Thursday: whether a phone number is required (REQ-CHK-004 says yes, the form in section 3 leaves it out), and what a guest sees when the card is refused. Not in it: discount codes, as the PRD puts them in phase 2. *Then the state inventory and the requirement table.*

---

## File: `references/wf-04-technical-input-to-design.md`

# WF-04 Technical input to design

| Field | Value |
|---|---|
| ID | WF-04 |
| Purpose | Get from what engineering has written to a design the system can really deliver, with the unconfirmed parts in plain sight |
| Use when | The start is an API, a specification, a sequence or state diagram, a list of events or known limits |
| Not when | The input is what people want (WF-03); a design exists and the API changed (WF-10); only the questions to engineering are wanted (`xnm-technical-input-to-design`) |
| Needs | IN-1 engineering documents |
| Also uses | IN-2 purpose, users, requirements; IN-3 design system or existing screens |
| Before the start | The version and date of each document are known, or marked unknown |
| Skills | `xnm-technical-input-to-design`, `xnm-sequence-model`, `xnm-state-machine-model`, `xnm-interaction-flow-design`, `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder`, `xnm-figma-to-prototype` |
| Leads to | WF-06 to test it, with R7; WF-13 for the final screens, with R3, R4 and R7, once no blocking question is open |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists what the system can do, how fast, how it fails and where it stops | `xnm-technical-input-to-design` | IN-1, IN-2 | R1 capability table | every row names document and place, and is marked stated, inferred or unknown | yes, for the main task |
| S2 | Draws the exchange or the life cycle to find the holes. Only if several systems answer each other, or an object has statuses | `xnm-sequence-model`, `xnm-state-machine-model` | IN-1, R1 | R2 model with its gaps | every request has an answer, a failure and a time limit, or a question; every state has a way out or is an end | no |
| S3 | Designs the path of the user on top of it | `xnm-interaction-flow-design` | IN-2, IN-3, R1, R2 | R3 interaction flow | each step rests on a row of R1 or on a question, and success is shown only after it is confirmed | yes |
| S4 | Says what the user sees while the system waits, refuses, fails or recovers | `xnm-states-and-feedback-design` | R1, R2, R3 | R4 state matrix | late, refused, failed, out of date and no connection each have a screen answer, or a reason why they cannot happen | waiting and failure |
| S5 | Looks for situations the documents do not mention | `xnm-abnormal-case-finder` | R3, R4 | R5 missing cases | each case that can cost money, data or safety has a proposal or a question | only those cases |
| S6 | Writes the questions and wishes to engineering | `xnm-technical-input-to-design` | R1, R2, R3, R4, R5 | R6 numbered questions and requests | each has its effect on the user, the options, what is assumed for now, and who answers | yes, the blocking ones |
| S7 | Makes screens or a prototype, with the assumed parts marked | `xnm-figma-to-prototype`; numbered screens in text where nothing can be built | IN-3, R3, R4, R5, R6 | R7 screen proposal or prototype | every part that rests on a question carries its number, simulated behaviour is marked, and waiting, refused and no answer can be tried | yes, rough |

## Branches
| If | Then |
|---|---|
| Two documents disagree | Quote both places, take neither as the truth, design for the safer one and ask |
| The documents say nothing about time or errors | Leave the value open. Design for a wait of unknown length |
| The system cannot do what the task needs | Write a request with what the user gains, and design the version without it |
| The user learns the result only later | Show "sent" and "confirmed" as two states, and what happens if the confirmation never comes |
| Answers come back | Update R6 with name, date and source, then only the screens that carry these numbers |
| There is only a diagram as a picture | Write down what was read from it and have engineering confirm that first |

## When something is missing
No purpose or user: name the tasks that the capabilities allow, ask which one is meant and for whom, and wait. Nobody can say: take the likeliest, mark it, and list the question for the product owner. No owner on the engineering side: address the questions to a role. No design system: plain components. Nothing can be run here: say that the model was read, not checked by a script.

## Results
| Result | For whom | Made of |
|---|---|---|
| What the system can and cannot do | designer | R1, R2 |
| Interaction flow | team | R3 |
| State matrix with missing cases | designer, developer | R4, R5 |
| Questions and requests | engineering | R6 |
| Prototype or screens | everybody | R7 |
| Trace from document to screen | reviewer | R1, R7 |

## People
The engineer who owns the system answers R6 in writing or in one session. Until then the design is a proposal. Nothing goes to specification while a blocking question is open.

## Done when
Every step of the flow rests on a source or a numbered question, every way the system can fail has an answer on the screen, and engineering has a list it can answer without reading the design.

## If it goes wrong
An answer overturns the flow: go back to S3 for that part and keep the rest. No answer comes: keep the assumption visible, say which screens would change, and mark only these blocked. The document changes while the work goes on: compare the versions first, with WF-10 if much rests on it.

## Example
**English:** "Backend sent the API for refunds. Can you work out the screens from it?"
**Vietnamese:** "Bên kỹ thuật vừa gửi tài liệu API đặt lịch, từ đó giúp mình dựng luồng màn hình và các trạng thái nhé."

**Answer, shortened:** A refund takes two steps in this API: accepted at once, confirmed later (`refunds.md`, section 2). So there are four screens, and the third says "requested", not "refunded". Blocking: TQ-001, what comes back when the card has expired? The document lists no such error. Assumed for now: the refund fails and support is offered (screen 4, marked). Wish: a date by which the money arrives. *Then the capability table, the state matrix and the questions.*

---

## File: `references/wf-05-design-review.md`

# WF-05 Design review

| Field | Value |
|---|---|
| ID | WF-05 |
| Purpose | Find what is wrong in an existing design, prove it, and say what to fix first |
| Use when | Screens, frames or a prototype exist and someone wants to know whether they are good enough for the next step |
| Not when | One aspect is asked for, such as contrast or wording (that skill alone); the question is how real people cope (WF-06); a build is compared with its design (WF-09) |
| Needs | IN-1 the design: frames, screenshots or a prototype, such as R7 of WF-13 or R7 of WF-11 |
| Also uses | IN-2 context: product, users, goal, stage; IN-3 requirements or specification; IN-4 design system; IN-5 an earlier review and decisions on record |
| Before the start | The screens can be opened or seen. If only some can, review those and name the rest |
| Skills | `xnm`, `xnm-review-summary`, `xnm-browser-check`, `xnm-prioritization`, `xnm-review-publisher` |
| Leads to | WF-06 for doubts only users can settle; WF-13 when states, texts or windows are missing, with R3; WF-07 or WF-08 when the blocking findings are closed |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Settles what is reviewed, for which goal and stage, and what this material cannot show | `xnm`, `review-intake.md` in its references | IN-1, IN-2 | R1 frame of the review | every screen has a name or number, and the limits of the material are listed | yes, two lines |
| S2 | Runs the reviews that fit and merges them | the skills of `review-chains.md` of `xnm`, then `xnm-review-summary` | IN-1, IN-2, IN-3, IN-4, IN-5, R1 | R2 findings in one table | all levels are on one scale, no problem is listed twice, and skipped reviews are named | yes, its quick mode |
| S3 | Opens each critical and major finding again at the place it names | no skill: compare the finding with the screen; `xnm-browser-check` measures it when the page can be opened | IN-1, R2 | R3 checked findings | each has a place, evidence another person can see, and its effect on the user; what did not stand is dropped; the others are marked "to verify" | critical ones |
| S4 | Decides what to fix first. Only if there is more than can be fixed now | `xnm-prioritization` | IN-2, R3 | R4 list of actions in order | every action names its finding, a concrete change and who can make it, and no critical finding is lost in the order | the first three |
| S5 | Puts the accepted findings where the team works. Only if asked for | `xnm-review-publisher` | R3, R4 | R5 comments, tracker or tickets | the user has approved the findings and the place before anything was written | no |

## Branches
| If | Then |
|---|---|
| There are only screenshots | Judge what can be seen. Focus order, behaviour and missing states go under "to verify" |
| A yes or no is wanted, such as "can this go to the developers?" | S2 includes accessibility, as the review before handover does. Answer in the first line with the findings that must be closed first. A person gives the approval |
| A finding goes against a decision on record | Quote the decision. Reopen it only with new evidence |
| The project keeps research | Say after the findings what the main choices rest on: evidence, a conflict or an assumption. An assumption is no finding |
| An earlier review exists | Say what is fixed, what remains and what is new. Old findings keep their numbers; new ones go on from the last. What was rejected with a reason is not raised again without something new |
| Reviews disagree about the same point | Keep the higher level and give both reasons. If only users can settle it, it goes to WF-06 |
| People work in it with records, roles, tables or approvals | S1 also names roles, records and how often each task is done, or that nobody knows; S2 begins with the part of `xnm-web-audit` for applications people work in |
| Many findings, or one that came back after a repair | S2 also names what lies behind them, with rival causes and how sure, and S4 puts changes at the cause first |
| The question is whether this is the right solution at all | S2 as a critique of the solution (`solution-critique.md` in the references of `xnm-review-summary`): does it serve the goal, which steps can go, what would be simpler, alternatives with what they cost. S3 and S4 only if faults were found too |
| The fixes come back | Repeat S2 and S3 for the changed screens and those they lead to |

## When something is missing
No context: take product and user from the screens, say so, and lower no level because of it. No requirements: review without coverage and say that it was not checked. No design system: judge consistency within the screens only. States that are not in the material: ask whether they exist elsewhere before calling them missing.

## Results
| Result | For whom | Made of |
|---|---|---|
| Findings with level, place, evidence, effect and proposal | designer | R3 |
| What to fix first | designer, design lead | R4, or the order of R3 |
| What could not be judged | reviewer | R1, R3 |
| Findings in the team's tool | team | R5 |

## People
The designer accepts or rejects each finding, with a reason for a rejection. A design lead is needed only when a fix changes a pattern or the direction. This is an expert review. It never stands for a test with users.

## Done when
Every critical and major finding has been seen a second time at its place, the first actions are clear, what could not be judged is named, and the reader knows whether the next step can begin.

## If it goes wrong
A finding cannot be found again: take it out, or mark it "to verify" with what is missing. There are too many findings to act on: group them by cause and show the causes first. The review shows that the flow itself is wrong: stop polishing screens, say so, and offer WF-03 for that part.

## Example
**English:** "Here are the six booking screens. We hand over on Friday. What has to change before that?"
**Vietnamese:** "Xem giúp mình bộ màn hình này trước khi chuyển cho dev, chỗ nào phải sửa trước?"

**Answer, shortened:** Not yet: two things have to change before Friday. First, screen 4 shows "Booked" before the payment is confirmed. Someone whose card is refused believes they have an appointment (critical). Second, the date can only be chosen by swiping, with no other control on the screen (major). Seven smaller points can wait. Not judged: the error states, as the six pictures show none. Do they exist? *Then the table of findings and the order of work.*

---

## File: `references/wf-06-prototype-validation.md`

# WF-06 Prototype validation and iteration

| Field | Value |
|---|---|
| ID | WF-06 |
| Purpose | Find out whether a prototype does what it is meant to do, and improve it for reasons that can be shown |
| Use when | A prototype exists, and either a test has to be prepared or feedback and notes have to be turned into changes |
| Not when | There is nothing to try yet (WF-03); only a review of screens is wanted (WF-05); only a test plan is wanted (`xnm-usability-test-plan`) |
| Needs | IN-1 the prototype and its goal |
| Also uses | IN-2 scenarios or requirements; IN-3 session notes, recordings or feedback; IN-4 earlier findings |
| Before the start | Choose the entry. Nothing has been tried yet: start at S1. Notes or feedback exist: start at S4 and take goal and tasks from the material as R1, marked assumed |
| Skills | `xnm-usability-test-plan`, `xnm-cognitive-walkthrough-goms`, `xnm-heuristic-evaluation`, `xnm-prototype-test-readiness`, `xnm-browser-check`, `xnm-qualitative-analysis`, `xnm-ux-statistics`, `xnm-prioritization`, `xnm-figma-to-prototype`, `xnm-design-change-log` |
| Leads to | WF-13 for the final screens when the main task holds, with R6; WF-07 if they are final already; WF-02 or WF-01 when the idea does not |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Says what has to be learned, which tasks are critical and how they are tried | `xnm-usability-test-plan` | IN-1, IN-2, IN-4 | R1 test plan with tasks | each question can turn out badly for the design, and each task belongs to a question | yes, one question, up to three tasks |
| S2 | Walks the critical tasks as an expert | `xnm-cognitive-walkthrough-goms`; `xnm-heuristic-evaluation` for the whole prototype | IN-1, R1 | R2 expert findings | each finding names step and reason, and is labelled "expert review" | yes, the main task |
| S3 | Checks that the prototype will survive the sessions, then stops for them. Only if sessions are planned | `xnm-prototype-test-readiness`; `xnm-browser-check` runs its tasks where a browser can be driven | IN-1, R1 | R3 go or no go | every task can be finished, and blockers are fixed or their task is dropped | yes |
| S4 | Reads what people did and said. Only if IN-3 exists | `xnm-usability-test-plan` for sessions with tasks, `xnm-qualitative-analysis` for other feedback, `xnm-ux-statistics` for measured values | IN-3, R1 | R4 findings from users | each finding names its participants as "n of N", and nothing from R2 is in it | yes, the main task |
| S5 | Decides what changes, and why | `xnm-prioritization` | IN-4, R2, R4 | R5 changes in order | each change names its finding and whether an expert or users stand behind it | yes |
| S6 | Makes the changes | `xnm-figma-to-prototype`, in the file of the prototype | IN-1, R5 | R6 next version | each accepted change can be seen in it, and it has a new version number | critical ones |
| S7 | Walks the changed tasks again and records what changed | `xnm-cognitive-walkthrough-goms`; `xnm-browser-check` for the scenarios that exist; `xnm-design-change-log` with two Figma versions, otherwise a table: before, after, reason | R1, R5, R6 | R7 change log with recheck and remaining risks | each change is rechecked or named as not rechecked, and the tasks beside it still work | no |

## Branches
| If | Then |
|---|---|
| No users can be reached | Do S1, S2 and S5 to S7. Call it an expert review, and leave the questions for users open |
| The feedback is an opinion, such as "I do not like the blue" | Keep it with its author, ask what they tried to do, and do not count it as a user finding |
| Percentages are wanted from a few sessions | Give counts. Offer a measured test for the number |
| Experts and users disagree | Show both. For the task and the people studied, the sessions count |
| The idea fails, not a detail | Stop refining. State it with the sessions that show it, and go to WF-02 or WF-01 |
| The notes name no version | Use them as hints, and check each point in the present version first |

## When something is missing
No goal: take it from the main path and mark it. No scenarios: write them from the main task. Only a summary of the sessions: list it as reported, without counts or quotations. The prototype cannot be opened: plan from the description and leave out S2 and S3.

## Results
| Result | For whom | Made of |
|---|---|---|
| Test plan and readiness | whoever runs the sessions | R1, R3 |
| Expert findings | designer | R2 |
| Findings from users | team | R4 |
| Recommended changes | designer, product owner | R5 |
| Revised prototype | everybody | R6 |
| Change log and remaining risks | team | R7 |

## People
People run the sessions, with the consent of the participants. The designer accepts the changes. The product owner decides when a finding touches the scope.

## Done when
**Before a test:** plan and tasks exist and the prototype is ready, or its blockers are named. **With feedback:** each finding has led to a change, a decision not to change, or an open point, and the changed tasks were walked again.

## If it goes wrong
The prototype breaks in a session: record the task as not tested, not as failed. A change makes another task worse: take it back. The same problem returns after two rounds: the cause lies earlier, so go back to the flow (WF-03, S2).

## Example
**English:** "We tried the sign-up with five people yesterday. My notes are in here. What do we change?"
**Vietnamese:** "Tuần sau mình cho khách dùng thử bản này, giúp mình chuẩn bị nội dung thử và xem còn vướng gì."

**Answer, shortened:** (to the first request) Change the code step first: four of five people (P1, P2, P3, P5) left the app to find the code and came back to an empty form. Version 3 keeps what they typed. Second, "workspace" was read as an office by P2 and P4. It is now "team". Both tasks were walked again by an expert review, not with users. Still open: whether people understand the free trial, as no task covered it. *Then the findings and the change log.*

---

## File: `references/wf-07-design-to-specification.md`

# WF-07 Design to specification

| Field | Value |
|---|---|
| ID | WF-07 |
| Purpose | Turn a finished design into a document that developers build from and testers test against |
| Use when | The screens are settled and the behaviour behind them has to be written down with requirements, states and acceptance criteria |
| Not when | The flow still changes (WF-06); a specification exists and only has to be packed for developers (WF-08); one design system component is meant (`xnm-component-spec`) |
| Needs | IN-1 the design: Figma frames or exported screens, such as R7 of WF-13 |
| Also uses | IN-2 requirements; IN-3 prototype or interaction notes; IN-4 an existing specification and its rules for IDs; IN-5 states known so far: R1 of WF-13, R5 of WF-03 or R4 of WF-04; IN-6 texts with IDs and notes on accessibility: R2 and R6 of WF-13; IN-7 the file of the flows, if the feature was drawn as flows with rules and criteria |
| Before the start | It is known which version of the design counts. If not, take the newest and mark it |
| Skills | `xnm-design-baseline`, `xnm-use-case-writer`, `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder`, `xnm-spec-writer`, `xnm-spec-traceability`, `xnm-figma-production` |
| Leads to | WF-08 to hand it over, with R5 and R6; WF-10 when something changes later |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists the screens and components and fixes the version | `xnm-design-baseline` with Figma; otherwise a numbered list of the pictures | IN-1 | R1 screen inventory | every screen has an ID, and it is said what is in and what is out | yes, the list |
| S2 | Writes the paths across the screens. Only if several roles or paths meet | `xnm-use-case-writer` | IN-2, IN-3, R1 | R2 use cases | every screen lies on a path or is named as left over | no |
| S3 | Sets the states of each screen and how one leads to the next | `xnm-states-and-feedback-design` | IN-1, IN-3, IN-5, R1, R2 | R3 state matrix | loading, empty, error and recovery are each drawn, not needed with a reason, or missing | main screens |
| S4 | Looks for cases nobody drew | `xnm-abnormal-case-finder` | IN-1, R1, R2, R3 | R4 missing cases | every critical case has a proposal, marked for confirmation | critical ones |
| S5 | Writes requirements, interaction rules and acceptance criteria | `xnm-spec-writer` | IN-1, IN-2, IN-3, IN-4, IN-6, R1, R2, R3, R4 | R5 specification with open issues | each requirement holds one behaviour and can be passed or failed, each control says how it is named and used without a pointer, and no value stands there that the material does not give | yes, for the main path |
| S6 | Checks the coverage in both directions | `xnm-spec-traceability`; with IN-7 `flow_specs.py` of `xnm-figma-production`: `trace` for the links, `handover` for what is missing | IN-2, IN-7, R1, R5 | R6 traceability matrix | each requirement has its target, each screen its requirement, and gaps are listed by ID | gaps only |

## Branches
| If | Then |
|---|---|
| There are no requirements | Read them from the design, mark each as inferred, and have the product owner confirm them |
| The requirements are raw notes | Order them first with `xnm-requirements-analysis` and use the result as IN-2 |
| The design contradicts a requirement | Write neither as the truth. Make it an open issue with both places and who decides |
| A requirement has no screen | Ask whether it needs one. An email, a log or a rule is a target too |
| A critical state is missing in the design | Send it back to the designer. The specification may propose it, not decide it |
| Nobody has looked at accessibility yet | `xnm-accessibility-review` on the main screens before S5. What it finds in the design goes back to the designer, what concerns the build into the requirements |
| The project keeps research | Requirements name what they rest on, by ID. "Assumption" is a valid entry; the riskiest go to the open questions |
| A specification exists | Keep its IDs and its form, and write only what is new or different |
| The project has formal requirement levels | Use the V-model mode of `xnm-spec-writer`, and give every requirement its parent |

## When something is missing
Exported screens instead of Figma: work from the pictures and say that components, sizes and hidden states were not read. No interaction notes: describe only what the screens show, and turn the rest into questions. No time limits, amounts or rules: write "to confirm" with the role that knows. No texts file: list the texts as they stand on the screens.

## Results
| Result | For whom | Made of |
|---|---|---|
| Screen specifications with requirement IDs | developer | R1, R5 |
| State matrix and interaction rules | developer, tester | R3, R5 |
| Acceptance criteria | tester | R5 |
| Traceability matrix | product owner, tester | R6 |
| Open issues, each with who answers | the people named | R4, R5, R6 |

## People
The product owner confirms requirements that were inferred from the design. The engineer answers the points marked "to confirm". The specification is ready for review after S6, and approved only when a person says so.

## Done when
Each screen has its requirements, states and criteria, a tester can decide pass or fail without asking the designer, the matrix shows no unexplained gap, and every unknown value is an open issue.

## If it goes wrong
The design changes while the specification is being written: finish the settled screens and compare the versions (WF-10). Most points end as "to confirm": the design is not ready, so hand over the questions first. The matrix shows requirements nobody asked for: ask the product owner before they stay.

## Example
**English:** "The design for gift cards is done. The developers need it in writing by next week."
**Vietnamese:** "Thiết kế xong rồi, giúp mình viết tài liệu mô tả màn hình và tiêu chí nghiệm thu cho dev và tester."

**Answer, shortened:** The specification covers five screens with 18 requirements. Three points block the build: what happens when a code is entered twice, how long a card is valid, and who sees the balance. None of them is in the design. One contradiction: the requirements allow several cards per order, screen GFT-030 has room for one. Example: "REQ-GFT-007 When a code was already used, the system shall refuse it and leave the total unchanged." It is inferred and waits for the product owner. *Then the specification and the matrix.*

---

## File: `references/wf-08-developer-handoff.md`

# WF-08 Developer handoff

| Field | Value |
|---|---|
| ID | WF-08 |
| Purpose | Check that an approved design can be built, and give developers one place from which to build it |
| Use when | The design is agreed and development is about to start |
| Not when | The behaviour is not written down and the feature is more than a small change (WF-07 first); the question is whether the design is good (WF-05); something is already built (WF-09) |
| Needs | IN-1 the design that was agreed on |
| Also uses | IN-2 specification or requirements; IN-3 prototype; IN-4 design system; IN-5 final texts and translations: R2 of WF-13; IN-6 what is known about accessibility: R5 and R6 of WF-13; IN-7 the file of the flows, if there is one |
| Before the start | There is a record of who approved the design. If not, prepare the package and leave its status open |
| Skills | `xnm-design-baseline`, `xnm-browser-check`, `xnm-design-system-lint`, `xnm-abnormal-case-finder`, `xnm-accessibility-review`, `xnm-spec-traceability`, `xnm-writing-review`, `xnm-figma-production` |
| Leads to | WF-09 when a build exists, with the QA checklist in R6; WF-14 before the release; WF-10 when the design changes after this |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Fixes the version that is handed over | `xnm-design-baseline` | IN-1 | R1 baseline record | version, screens and open comments are listed, and the approval has a name or is marked missing | yes, version and screens |
| S2 | Checks components and tokens. Only if the design file can be read | `xnm-design-system-lint` | IN-1, IN-4, R1 | R2 departures from the design system | each departure is to be fixed, meant as new, or accepted for now | no |
| S3 | Checks that states, interactions and accessibility are defined | `xnm-abnormal-case-finder`; `xnm-accessibility-review` unless IN-6 covers this version; `xnm-browser-check` when a prototype goes with the package; with IN-7 dead ends, rules without a test and open questions by `flow_specs.py handover` of `xnm-figma-production` | IN-1, IN-2, IN-3, IN-6, IN-7, R1 | R3 missing states, behaviour and barriers | each critical case and each barrier that stops a task is drawn, written in IN-2, or a question with an owner | critical ones |
| S4 | Checks that specification and design say the same. Only if IN-2 exists | `xnm-spec-traceability` | IN-2, R1 | R4 coverage and contradictions | every contradiction names both places and who decides | no |
| S5 | Lists what has to be delivered as a file: icons, pictures, sounds, fonts, texts | no skill: read from the inventory in R1; `xnm-writing-review` compares translations that came back with the texts that were sent | IN-1, IN-5, R1 | R5 asset list | each asset is there with its format and place, or missing with who delivers it; no text is missing in a language that is released | missing ones |
| S6 | Puts the package together: links, notes for the build, dependencies, checklist for QA | no skill: gathered from R1 to R5, with links to IN-2 and no second specification; with IN-7 the test cases come from `flow_specs.py tests` | IN-2, IN-3, IN-7, R1, R2, R3, R4, R5 | R6 handoff package with its readiness | a developer who was not there finds the version, the behaviour, the assets and the open points, and readiness is one of three: ready, ready with named gaps, not ready | yes, one page |

## Branches
| If | Then |
|---|---|
| There is no specification | For a small change, the prototype and notes on behaviour in R6 are enough. For more, do WF-07 first |
| A critical state is missing, or a requirement has no screen | Back to the designer, by name if there is one. Do not leave it to the developer to invent |
| A hard-coded value or an unknown component is found | Name both values and ask the owner of the design which one is meant. The approval may have been given to either, so neither is right until a person says so. Work on everything else can start. Change the file only after a yes |
| Design and specification disagree | Say which one counts only if a person has decided it. Until then that screen is not ready |
| A translation is missing or was never checked | Name language and texts as a gap. Hand them over as `localization.md` in the references of `xnm` says. "All texts are there" is no statement that they are right |
| Development has already begun | Hand over screen by screen, the ones without open points first |
| The design changed after the approval | Name the difference and ask whether the approval still holds, with WF-10 if it is more than one screen |

## When something is missing
No approval on record: name who has to give it. Only exported screens: leave out S2 and say that tokens and components were not checked. No final texts: mark the texts on the screens as not final. No contact in engineering: list the dependencies by role. No acceptance criteria: write the QA checklist from the visible behaviour and mark it as a proposal.

## Results
| Result | For whom | Made of |
|---|---|---|
| Handoff package with readiness | developer | R6 |
| Notes for the build: components, tokens, behaviour | developer | R2, R3, R6 |
| Asset list | developer | R5 |
| References to states and behaviour | developer, tester | R3, R4 |
| QA checklist | tester | R6 |
| Open dependencies, each with who settles it | engineering, product owner | R3, R4, R5, R6 |

## People
The design lead or the product owner approves the version before the handoff. An engineer looks at R6 and says what is unclear. That conversation is part of the handoff, not a formality after it.

## Done when
One version is named, each state is drawn, written or asked for, each asset is there or has an owner, and the first screen can be built without a question to the designer.

## If it goes wrong
The package comes out as not ready: hand over the ready screens, with a list of what the others wait for. Developers ask the same thing twice: the answer belongs into the specification, not into a chat. An asset cannot be delivered in time: agree on a placeholder and note its replacement.

## Example
**English:** "The profile redesign got the go from Kim. Get it ready for the developers, please."
**Vietnamese:** "Kim đồng ý bản hồ sơ cá nhân mới rồi. Gom hết những gì dev cần để thứ Hai họ bắt đầu làm."

**Answer, shortened:** Ready with two gaps: eight of nine screens can be built now. Gap 1: PRF-040 has no state for a picture that is too large (designer). Gap 2: the icon for "verified" exists only as a bitmap (brand team). You say that Kim approved it. I found no note of it in the file, so please add the link. For the build: the list on PRF-020 uses the existing component, and only the header is new. *Then the package with links, the asset list and the QA checklist.*

---

## File: `references/wf-09-build-qa.md`

# WF-09 Build QA

| Field | Value |
|---|---|
| ID | WF-09 |
| Purpose | Find out where a build departs from what was agreed, who has to fix it, and how to see that it is fixed |
| Use when | Something is built, even in part, and has to be checked against design and criteria |
| Not when | There is only a design (WF-05); two versions of the design are compared (WF-10); only the look of a few screens, or only a UAT, is asked for (`xnm-design-build-parity`) |
| Needs | IN-1 the build: a link, an app or captures; IN-2 the design that counts |
| Also uses | IN-3 specification with acceptance criteria, and the QA checklist or test workbook in R6 of WF-08; IN-4 final texts and translations; IN-5 the last QA report |
| Before the start | Version of the build and of the design are known, or marked unknown in the report |
| Skills | `xnm-design-build-parity`, `xnm-browser-check`, `xnm-spec-traceability`, `xnm-accessibility-review`, `xnm-writing-review`, `xnm-review-publisher` |
| Leads to | WF-09 again for the retest; WF-10 when the design has to change; WF-14 around the release, with the faults in R6 that ship |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Pairs build and design, and says what the evidence allows: picture, running build, or real device | `xnm-design-build-parity` | IN-1, IN-2 | R1 pairs with the level of evidence | each pair has the same state, size and language, or the difference is noted; screens without a partner are listed | yes |
| S2 | Compares the look | `xnm-design-build-parity` | IN-1, IN-2, R1 | R2 visual differences | each one gives the expected and the actual value and its place | main screens |
| S3 | Tries behaviour and states against the criteria. Only with a running build | `xnm-spec-traceability` for which criterion belongs where; `xnm-browser-check` for a page on this computer or a test address; otherwise a person tries it | IN-1, IN-3, R1 | R3 result per criterion | each is passed, failed or not checked, with what was done and what was seen | main task and its failures |
| S4 | Checks accessibility | `xnm-accessibility-review`, with the measurements of `xnm-browser-check` where the page can be opened | IN-1, R1 | R4 barriers | what needs the code or a screen reader is named as not checked, unless it was | main task |
| S5 | Checks the texts, against IN-4 first | `xnm-writing-review` | IN-1, IN-4, R1 | R5 text findings | a wrong text and a text that could be better are kept apart | wrong texts |
| S6 | Joins the findings, sets level and owner, and says how to test again | `xnm-review-publisher`, its format of a finding | IN-5, R1, R2, R3, R4, R5 | R6 QA report | each finding has expected, actual, evidence, level, who fixes it (build, design or specification) and a condition for the retest | yes, critical and major |

## Branches
| If | Then |
|---|---|
| There are only pictures of the build | Judge look and text. Behaviour, focus and timing are "not checked", never "passed" |
| The picture is a photo of a screen | Compare layout and content only. Say that colour and size cannot be judged |
| The build follows a newer or older design | Settle first which version counts. Until then list the differences without blame |
| The design does not work in the build, such as a real name that is too long | Make it a design fault with an owner in design, and use WF-10 if other screens share it |
| A criterion has several parts and one could not be seen | The criterion is not checked as a whole. Name the part that was seen to hold and what would settle the rest |
| The difference was agreed during development | Ask for the source, record it with `xnm-design-decision-record`, and have the design follow |
| Somebody asks whether it can be released | A recommendation, with what has to be fixed first. The decision is a person's: name who takes it |
| People of the business try the build (UAT) | Prepare and report it with `uat.md` of `xnm-design-build-parity`; its defects join R6 under their IDs, ideas for the design do not |
| Fixes come back | Test their conditions and the neighbours that use the same part, not everything |

## When something is missing
No design for a state: check it against the specification, or report that nothing says how it should be. No acceptance criteria: compare with design and prototype, and call the result a comparison, not an acceptance. No access to the build: ask for captures, with a list of screen, state, size and language. No device: say what was seen in a simulator or a browser.

## Results
| Result | For whom | Made of |
|---|---|---|
| Findings: expected and actual, level, evidence, fix | developer, designer | R6 |
| State of each criterion | tester, product owner | R3 |
| What was not checked and why | everybody | R1, R3, R4 |
| Checklist for the retest | tester | R6 |

## People
Developer and designer go through the critical and major findings together. The product owner decides what may ship with a known fault. The report recommends. It does not release.

## Done when
Each pair and each criterion is passed, failed or not checked, each failure has an owner and a condition for the retest, and nobody can read "not checked" as "fine".

## If it goes wrong
The build changes during the check: note the version of each finding and check the critical ones again. A finding cannot be repeated: keep it with the circumstances, marked "to verify". There are more differences than anyone can fix: look for the shared cause, such as one component or one token.

## Example
**English:** "The new search is on staging. Does it match what we designed?"
**Vietnamese:** "Dev vừa gửi ảnh chụp bản build, so với thiết kế giúp mình xem lệch chỗ nào."

**Answer, shortened:** (to the first request) Nearly, but one thing should stop the release: with no results the page stays blank. The design shows a message and "Clear filters" (SRC-030). Expected and actual are in row 1. Retest: search for a word that finds nothing, with and without a filter. Two more need a fix: the old label "Go" and a filter that closes on every choice. Checked in a desktop browser. Not checked: phones, and any use with a screen reader. *Then the report and the criteria.*

---

## File: `references/wf-10-change-and-impact.md`

# WF-10 Change and impact

| Field | Value |
|---|---|
| ID | WF-10 |
| Purpose | Find out what a change touches, update only that, and know what to test again |
| Use when | A requirement, an API, a text or a design has changed, or is about to, and other work already rests on it |
| Not when | Nothing exists yet that could be affected (WF-01 or WF-03); only the list of differences is wanted (`xnm-design-change-log`) |
| Needs | IN-1 the change: request, new version, message, or R6 of WF-14; IN-2 what exists: requirements, designs or specification |
| Also uses | IN-3 the version before the change; IN-4 traceability matrix or test cases; IN-5 texts and translations; IN-6 the file of the flows, old and new, if there is one |
| Before the start | It is clear whether the change is decided or only considered. If not, treat it as considered and update nothing |
| Skills | `xnm-design-baseline`, `xnm-technical-input-to-design`, `xnm-requirements-analysis`, `xnm-design-change-log`, `xnm-spec-traceability`, `xnm-abnormal-case-finder`, `xnm-prioritization`, `xnm-design-decision-record`, `xnm-figma-production` |
| Leads to | WF-03 or WF-04 for a new way through the task, WF-13 for changed or added screens, WF-07 for the specification, WF-09 for the retest, each with R5 |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Fixes the state before the change | `xnm-design-baseline` with Figma; otherwise a list of files and versions | IN-2, IN-3 | R1 baseline | every document has a version, or is marked unknown | yes, a list |
| S2 | Says exactly what is different | by kind: `xnm-technical-input-to-design` (API), `xnm-requirements-analysis` (requirement), `xnm-design-change-log` (design and its texts; other texts are compared by their IDs), flows with `flow_specs.py compare` of `xnm-figma-production` | IN-1, IN-3, IN-5, IN-6, R1 | R2 change list | each change has an ID, the old and the new value and a source, and new wording is apart from new behaviour | yes |
| S3 | Follows each change to requirements, screens, states, components, texts and tests | `xnm-spec-traceability`; with IN-6 `flow_specs.py trace` and the ID of the rule, screen or branch | IN-2, IN-4, IN-6, R1, R2 | R3 impact matrix | each change has its affected items, or "none found" with where it was looked for | screens and requirements |
| S4 | Looks for situations the change makes possible. Only if behaviour changes | `xnm-abnormal-case-finder` | IN-2, R2, R3 | R4 new cases | each critical new case has a proposal or a question | critical ones |
| S5 | Orders the updates and says what to test again | `xnm-prioritization` | R2, R3, R4 | R5 update plan and regression checklist | each affected item has an action, an owner, a place in the order and a check, for a prototype its scenarios; what stays untouched is named | yes, the first steps |
| S6 | Records the choice. Only if there was more than one reasonable answer, or an earlier decision is overturned | `xnm-design-decision-record` | R2, R3, R5 | R6 decision record | a named person has decided, or it says "not decided" | no |

## Branches
| If | Then |
|---|---|
| The change is only considered | Do S1 to S5, give the size of the impact, and stop before any update. End with the question for the person who decides, and the first step after a yes |
| There is no version from before | Rebuild it from the design and the documents, mark it so, and take a baseline now |
| There are no links between requirements and screens | Build them for the affected part only, from names and content, marked as inferred |
| Only words changed, not behaviour | Leave out S4. The changed texts, their fit, and a list of the translations that have to be checked again are enough. New wording comes from `xnm-ux-writing`; the file for the translation from `xnm-writing-review`. Say that the translations themselves were not looked at |
| A rule, right, price, duty or role changes | In S3 also `change-impact.md` of `xnm-requirements-analysis`: cases already running, old records, who loses what, from which date it counts |
| The change contradicts another requirement | Stop at that point, show both, and name who decides. The rest goes on |
| Part of it is already built | List it apart, with what the developers have to undo or migrate |

## When something is missing
No reason for the change: write "reason not recorded" and ask, never guess. No test cases: write the regression checklist from the affected screens. A file that cannot be opened: list it as not checked, not as unaffected. No owners: name roles.

## Results
| Result | For whom | Made of |
|---|---|---|
| Summary of the change | everybody | R1, R2 |
| Impact matrix with affected files | team | R3, R4 |
| Updates in order | designer, writer, developer | R5 |
| Regression checklist | tester | R5 |
| Decision with its reason | whoever asks later | R6 |

## People
The owner of the change confirms R2 before others start to update. The product owner decides if scope or date moves. An approval given before the change does not cover the parts it touches.

## Done when
Each change is followed to its end or to a named gap, each affected item has an update and a check, the untouched parts are named, and nobody has to start over.

## If it goes wrong
The impact is larger than the change is worth: say so with the matrix, and offer the smaller version. New effects show up during the update: add them to R3 and check S5 again. A second change arrives: give it its own ID, and follow both where they meet.

## Example
**English:** "Engineering changed the delivery API: slots can now expire. Which of our screens are affected?"
**Vietnamese:** "Yêu cầu vừa đổi, khách được hủy đơn trong 24 giờ. Những màn hình và tài liệu nào phải sửa?"

**Answer, shortened:** (to the first request) Three of eleven screens, one requirement and two texts are affected. New behaviour: a slot can run out while the customer is paying. No screen shows that today, so DLV-030 needs a new state. That comes first. REQ-DLV-006, "the slot is kept until payment", is no longer true. Open: how long is a slot held? The new document does not say (engineering). Not affected: address, basket, account. *Then the matrix, the order of updates and the regression checklist.*

---

## File: `references/wf-11-visual-quality.md`

# WF-11 Visual quality

| Field | Value |
|---|---|
| ID | WF-11 |
| Purpose | Get from a brief to an interface with a look of its own, seen rendered, criticised by somebody who did not make it, corrected, and compared |
| Use when | An independent critique with corrections, or before and after, is asked for: "let somebody else judge it", "polish it until it holds" |
| Not when | Something is simply to be made and to look good (`xnm-figma-to-prototype`); a direction is to be found (`xnm-art-direction`); only an opinion is wanted (`xnm-visual-design-review`); one small change in an agreed look; a review of flow and usability (WF-05) |
| Needs | IN-1 a brief, a request or an existing design; IN-2 real content, or permission to assume it |
| Also uses | IN-3 brand, design system, references; IN-4 criteria that decide when it is good enough |
| Before the start | It is known who uses it for what. If not, assume it, mark it, go on |
| Skills | `xnm-art-direction`, `xnm-visual-hierarchy-design`, `xnm-typography-system`, `xnm-color-system`, `xnm-figma-to-prototype`, `xnm-browser-check`, `xnm-visual-design-review` |
| Leads to | WF-13 for the other screens, states and windows, with R1 and R2; WF-06 to test it with people; WF-08 only if all screens are there |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Decides the direction, or takes the approved one as it is, with pictures and motion where the screen needs them; three concepts only if a choice is wanted | `xnm-art-direction` | IN-1, IN-2, IN-3 | R1 direction with its signature and limits | every decision has a value, and what must stay is listed | yes, idea and five decisions |
| S2 | Arranges the hardest screen, large and small | `xnm-visual-hierarchy-design`; letters and colours by `xnm-typography-system` and `xnm-color-system` where they are still open | R1, IN-2 | R2 composition: what comes first, form, both windows | one sentence says why this arrangement and not the other sketches (part 2 of `visual-gate.md`); what the builder already decided by `visual-gate.md` is taken, not made again; where it is unusual, what the user gains by it | yes, what comes first |
| S3 | Builds it with real content and the main states | `xnm-figma-to-prototype`; in a project its own components | R1, R2, IN-2, IN-3 | R3 version 1 | it opens, and the main task can be done; the maker's own gate is left out here, S4 to S6 take its place | yes |
| S4 | Opens it, measures it and takes the pictures: windows, states, themes | `xnm-browser-check` | R3 | R4 pictures and measurements of this version | every picture names version, window, theme and state, or it says that nothing could be rendered | yes, two windows |
| S5 | Criticises the pictures without the maker's reasons: first seconds, gates, points, findings | `xnm-visual-design-review`, in a session of its own where one can be started | IN-1, IN-4, R1, R4 | R5 critique | each point names what was seen; the reviewer is called separate, a person, or self | yes, first seconds and five findings |
| S6 | Corrects: failed gates first, then what hides the main thing, then the rest; renders and judges again | one of `xnm-art-direction`, `xnm-visual-hierarchy-design`, `xnm-typography-system`, `xnm-color-system`, then `xnm-browser-check` and `xnm-visual-design-review` | R3, R5 | R6 next version with pictures and critique | the finding is gone in the picture and no gate broke; what was only clever is taken out; at most three rounds | one round |
| S7 | Compares the versions, keeps the best one that was checked, and says what is open | `xnm-visual-design-review` | R4, R5, R6 | R7 final version with before and after | the kept version is the best judged one, not simply the last | yes, before and after |

## Branches
| If | Then |
|---|---|
| Nothing can be rendered here | Do S1 to S3, then a static review: say what the code states and list what nobody has seen. No points, no "improved" |
| It is a Figma file | S3 builds or changes frames there, S4 takes pictures with the tools of the connection. Without write access, hand over the changes as a list |
| No separate session can be started | Do S5 yourself after looking at the pictures as if for the first time, and call it a self-review |
| Two rounds bring no clear gain | Stop. Keep the better one, or go back to S1 with another idea; no fourth coat of paint |
| A correction breaks something | Back to the version before, and another correction |
| A finding is against brand, system or a wish of the user | Do not correct it. Show both and ask |
| The design system lacks something | Name it as a request to the system; build it apart and marked |
| The user likes it as it is | Stop. Failed gates are still named |

## When something is missing
No brand: the direction is a proposal, say so. No content: write plausible, marked examples; no invented results, customers or numbers of users. No criteria: gates passed and no major finding; with points, 80 of 100 as an estimate. No font: look at the replacement and name it. No pictures from the project: `making-pictures.md` of `xnm-art-direction`.

## Results
| Result | For whom | Made of |
|---|---|---|
| The interface, final version | everybody | R7 |
| Before and after, with what was changed and why | designer, client | R4, R6 |
| Direction | designers, developers | R1, R2 |
| What was checked, by whom, and what is open | product owner | R5, R7 |

## People
The direction is a proposal until those responsible for the brand have seen it; for work inside an approved look nobody has to approve anything first. The critique comes from a separate session or a person where one can be had. Taste decides at the end, and it is the taste of the people responsible.

## Done when
- The final version was opened, and its pictures were looked at after the last change.
- No gate failed, or the failed one stands in the first lines of the answer.
- Every finding is closed, declined with a reason, or open with an owner.
- The kept version is the best judged one, and nothing that worked before is broken.
- It says who criticised, how many rounds were made, and what a person still has to decide.

## If it goes wrong
Points rise and the thing gets duller: the corrections polish what the direction should have decided. Go back to S1. The critic and the maker disagree: show both pictures and the sentence of the brief that is at stake, and let a person choose. The page only works in one window: S2 was skipped for the other.

## Example
**English:** "This is our booking page. It could be anybody's. Make it ours and check it properly."
**Vietnamese:** "Trang đặt lịch này nhìn như của ai cũng được, làm cho ra chất của bên mình rồi soát kỹ giúp."

**Answer, shortened:** The page now opens with the free times as one line of the day, the way your paper diary shows it; the three tiles are gone. Before and after stand side by side in `beside.png`. A separate session criticised the pictures of two rounds; the second is kept. Open: the green of the button is 4.1:1 on your grey, and only you may change either. *Then the direction, the list of changes and what was checked.*

---

## File: `references/wf-12-research-to-requirements.md`

# WF-12 Research to requirements

| Field | Value |
|---|---|
| ID | WF-12 |
| Purpose | Turn findings into needs, opportunities and proposed requirements that lead back to the evidence, and compare them with the requirements that exist |
| Use when | Findings or insights exist and somebody asks for requirements, for the decisions they support, or for what the design team should do next |
| Not when | Only notes exist and a direction for the design is wanted (WF-02); requirements are ready and a prototype is wanted (WF-03); only an entry in a research file is to be changed (`xnm-research-repository`) |
| Needs | IN-1 findings or insights, or the notes they come from, such as R1 of WF-02 or R7 of WF-14 |
| Also uses | IN-2 requirements, decisions and tests that exist; IN-3 the research files of the project; IN-4 the goals of the business; IN-5 the present design |
| Before the start | It is known for which product version and which users the findings hold. If not, say it is unknown and go on |
| Skills | `xnm-qualitative-analysis`, `xnm-research-synthesis`, `xnm-research-review`, `xnm-research-repository`, `xnm-prioritization`, `xnm-ideation`, `xnm-requirements-analysis`, `xnm-usability-test-plan` |
| Leads to | WF-03 to try a solution, with R6; WF-14 before the release, with R7; WF-07 when the design is settled, WF-10 when an agreed requirement has to change |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Brings the findings into one list with their evidence. Raw notes are analysed first, several studies are joined | `xnm-research-synthesis`; `xnm-qualitative-analysis` for one set of notes | IN-1, IN-3 | R1 findings with evidence IDs | every finding names its sources and what speaks against it | yes, the findings the request is about |
| S2 | Checks whether the findings carry a requirement | `xnm-research-review` | R1 | R2 verdict for each finding, with limits | findings that do not hold are set aside with the reason | only for those that lead to a "must" |
| S3 | Compares with what exists: supported, weak, contradicted, to be reconsidered, not there yet | `xnm-research-repository` | R1, R2, IN-2 | R3 state of requirements and decisions | no need that is covered already is listed as new | yes, if requirements exist |
| S4 | Names needs and opportunities and puts them in order | `xnm-prioritization` | R1, R2, IN-4 | R4 needs and opportunities in order | research and business reasons stand in different columns; no effort is invented | the first three |
| S5 | Finds at least two solutions for the first opportunities. Only if a way to solve it is wanted | `xnm-ideation` | R4, IN-5 | R5 alternatives with hypotheses | each says what would show it wrong | no |
| S6 | Writes requirements as proposals, with criteria | `xnm-requirements-analysis` | R3, R4, R5, IN-2 | R6 proposed requirements | each names its evidence or its other reason, describes a need and not a screen, and can be tested | yes |
| S7 | Says how one will see whether it helps people | `xnm-usability-test-plan` | R4, R6 | R7 plan for validation | each risky assumption has a check that can fail | only the riskiest |

## Branches
| If | Then |
|---|---|
| A finding contradicts an agreed requirement | Put both sides before the owner. Change nothing; the way to a change is WF-10 |
| A requirement has no research | Ask for its reason first. Law, contract or strategy may be enough |
| A finding holds only for some users | The requirement names them, and says what the others get |
| Evidence is weak and the harm would be great | Propose the check before the requirement |
| The findings name a solution ("users want a filter") | Go back to the difficulty behind it |
| The result is to be entered in project files | Show the changes and write after a yes |

## When something is missing
No requirements that exist: say that doubles could not be looked for. No version: call the requirement provisional. No owner: leave approval open. No evidence for a finding: keep it as an assumption, and write no requirement on it alone.

## Results
| Result | For whom | Made of |
|---|---|---|
| Proposed requirements with evidence and criteria | product owner, analyst | R6 |
| What research says about existing requirements and decisions | product owner | R3 |
| Needs, opportunities and alternatives | designer | R4, R5 |
| What to validate, and how | researcher, QA | R7 |
| Findings that were set aside, with the reason | team | R2 |

## People
The product owner approves, changes or rejects. Until then everything is proposed (`Draft`); afterwards `Agreed in v<n>` with name and date. Engineering gives effort, the business gives value. The researcher confirms that a finding is not stretched.

## Done when
Each proposed requirement leads back to evidence and forward to a criterion and a check, nothing exists twice, contradictions with agreed requirements are on the table, and the reader knows what to decide.

## If it goes wrong
Nothing can be derived: say which findings are missing and end with the questions. More than about ten requirements come out: go back to S4 and keep those that serve the first opportunities. New research arrives: repeat S1 to S3 for the findings it touches.

## Example
**English:** "Here are our nine findings on returns and the current requirement list. What should change in the list?"
**Vietnamese:** "Từ chín phát hiện về việc trả hàng này, danh sách yêu cầu hiện tại cần sửa gì?"

**Answer, shortened:** Three proposals, one conflict, two requirements without a reason. New: people must be able to see before paying who pays for the return (F2, F5; 6 of 8, moderate). Conflict: REQ-014 asks for a printed label, but five of six people under F3 had no printer; owner of returns decides. REQ-009 and REQ-017 rest on nothing we were given: is there another reason? Not taken over: F7, one person, old version. *Then the table with evidence, criterion and check.*

---

## File: `references/wf-13-final-screens.md`

# WF-13 Final screens

| Field | Value |
|---|---|
| ID | WF-13 |
| Purpose | Turn an agreed flow or prototype into the finished screens: every state, real texts, every window, usable by everybody, in a file others can go on with |
| Use when | The way through the task is settled and the screens that will be specified and built do not exist yet, or exist only for the best case |
| Not when | The flow is still open (WF-03, WF-06); the look is open or has to be criticised in rounds (WF-11); finished screens are only judged (WF-05); one screen or one state is wanted (`xnm-figma-production`, `xnm-states-and-feedback-design`) |
| Needs | IN-1 the agreed flow or prototype, such as R7 of WF-03, R7 of WF-04 or R6 of WF-06 |
| Also uses | IN-2 states known so far: R5 of WF-03 or R4 of WF-04; IN-3 design system, or a direction: R1 of WF-11; IN-4 requirements, texts that exist, voice of the brand; IN-5 windows, devices, languages |
| Before the start | It is known what is settled about the flow. What is not stays out, or is drawn as a proposal |
| Skills | `xnm-states-and-feedback-design`, `xnm-ux-writing`, `xnm-writing-review`, `xnm-visual-hierarchy-design`, `xnm-responsive-adaptive-design`, `xnm-figma-production`, `xnm-figma-to-prototype`, `xnm-accessibility-review`, `xnm-browser-check` |
| Leads to | WF-05 for a review by somebody else, with R7; then WF-07 with R1, R2, R6 and R7; WF-11 if the screens work and look like any other |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists the screens to make, with their states and windows | `xnm-states-and-feedback-design` | IN-1, IN-2, IN-5 | R1 screen and state list | every screen has an ID, and every state is to be drawn, covered by a shared pattern, or not needed with the reason | yes, main path and its failures |
| S2 | Writes the texts of these screens; texts that exist are reviewed instead | `xnm-ux-writing`; `xnm-writing-review` for texts that exist | IN-1, IN-4, R1 | R2 texts with IDs | no screen holds filler text, and a sentence that waits for a decision is marked | yes, headings, actions, errors |
| S3 | Arranges the hardest screen first, then the others, for each window | `xnm-visual-hierarchy-design`; `xnm-responsive-adaptive-design` if there is more than one window | IN-3, IN-5, R1, R2 | R3 composition with what changes between windows | the first thing seen is the one the task needs, and the longest real text fits | yes, the hardest screen |
| S4 | Builds the screens from the parts of the design system | `xnm-figma-production` with Figma; `xnm-figma-to-prototype` in code | IN-3, R1, R2, R3 | R4 screens, first version | every line of R1 has its screen, and it was read back or opened; the gate comes in S7 | yes |
| S5 | Looks for barriers while they are still cheap to remove | `xnm-accessibility-review`; `xnm-browser-check` measures what opens in a browser | IN-1, R1, R4 | R5 barriers | contrast, target size, text size, labels, order and use without a pointer were each looked at, and what only a build can show is listed | main path |
| S6 | Writes down what a picture does not show | `xnm-accessibility-review`, its list of missing annotations | R1, R4, R5 | R6 notes for the build: name, role, order of focus, what is announced | each control and each change on the screen that nobody triggered has its line | no |
| S7 | Corrects, then tries the screens with long texts, little content and the other windows | `xnm-figma-production` or `xnm-figma-to-prototype`, as in S4 | R2, R4, R5 | R7 final screens with what is open | no barrier that stops a task is left without a named owner, and all screens went through `visual-gate.md` of `xnm-visual-design-review` | yes, critical ones |

## Branches
| If | Then |
|---|---|
| The screens show that the flow does not work | Stop at that point. Back to WF-03 or WF-06 with the screen that shows it |
| There are several languages | Before S7, make the request file from R2 with `xnm-writing-review` and hand it over as `localization.md` in the references of `xnm` says. When translations are back, repeat S7 with them. Without the library for translations, try longer texts and say that no translation was seen |
| A part is missing in the design system | A variant first, then an extension. Something new is a proposal to the owner of the system |
| No file can be written here | R4 is a plan of the layers and numbered screens in text or code. Nothing is called made in Figma |
| Screens exist for the best case only | S1 compares them with the states; the steps after it do what is missing and leave the rest alone |
| A requirement turns out to be missing | Draw the proposal, mark it, ask the product owner |

## When something is missing
No design system: only as much of one as these screens need, called a proposal. No voice of the brand: plain texts, and say so. No windows named: the smallest and the largest that the product meets, as an assumption. No states: S1 finds them from the flow. No device or screen reader: name what was not tried.

## Results
| Result | For whom | Made of |
|---|---|---|
| Final screens in all states and windows | everybody | R7 |
| Screen and state list | who writes the specification, tester | R1 |
| Texts with IDs | writer, translation, developer | R2 |
| Arrangement and what changes between windows | developer | R3 |
| Barriers found and notes for the build | developer, tester | R5, R6 |

## People
The designer looks at the hardest screen after S3, before the others follow. The product owner confirms texts about money, law or data. "Final" means finished for review; approved is what a person says after it.

## Done when
Every state in the list has its screen or its reason, no filler text is left, the main path can be used without a pointer and with enlarged text as far as the design shows it, and somebody else can go on with the file.

## If it goes wrong
The number of screens explodes: draw what a state changes, not the whole screen again. The longest text never fits: change the arrangement, not the size of the letters. The same barrier stands on every screen: correct the part in the design system, once.

## Example
**English:** "The team agreed on the flow for swapping shifts. Now draw all of it properly, with the errors and for tablets too."
**Vietnamese:** "Luồng đổi ca làm đã chốt, giờ dựng đủ màn hình thật, cả lỗi lẫn bản cho máy tính bảng."

**Answer, shortened:** Eleven screens for swapping a shift are in the file: six on the main path, five for what can go wrong, each for phone and tablet. Two things need you: SWP-040 tells the colleague why somebody swaps, and nobody has decided whether they may know. And "Ask for swap" is cut off in the narrow window at double text size, so I moved the date above it. Contrast and sizes were measured in the file; a screen reader was not tried. *Then the screens, the texts and the notes for developers.*

---

## File: `references/wf-14-release-and-learn.md`

# WF-14 Release and learn

| Field | Value |
|---|---|
| ID | WF-14 |
| Purpose | Say before a release what it should change, look afterwards whether it did, and carry what was learned into the next work |
| Use when | Something is about to be released or is live, and somebody wants to know whether it helps people and what to do next |
| Not when | The build is compared with its design (WF-09); only the measures are wanted (`xnm-ux-metrics-heart`); only one funnel is to be read (`xnm-behavior-analytics-review`); an experiment is only planned (`xnm-ab-test-plan`) |
| Needs | IN-1 what is released, for whom, and what it should change: brief, requirement or R7 of WF-12 |
| Also uses | IN-2 numbers from before; IN-3 numbers since the release; IN-4 what people said since: support, reviews, sessions; IN-5 decisions and insights it rests on; IN-6 faults it was released with: R6 of WF-09 |
| Before the start | It is known whether the release has happened. After it, nothing is written as if it had been predicted |
| Skills | `xnm-ux-metrics-heart`, `xnm-design-decision-record`, `xnm-behavior-analytics-review`, `xnm-qualitative-analysis`, `xnm-ux-statistics`, `xnm-research-repository`, `xnm-prioritization` |
| Leads to | WF-10 to change what is live, with R6; WF-12 when an insight or a requirement has to change; WF-01 when the problem is another one |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Chooses few measures: what should move, what must not get worse, how each is counted | `xnm-ux-metrics-heart` | IN-1, IN-2, IN-6 | R1 measures with value now, period and events | each measure can turn out badly, one guards against harm, and a value nobody knows is "unknown", not zero | yes, one measure and one guard |
| S2 | Writes what is expected and what would show it wrong, then stops until the day to look. After a release it is an explanation, not a prediction | `xnm-design-decision-record` | IN-1, IN-5, R1 | R2 prediction with the day to look | it names group, direction, value now and the result that would refute it | yes, two sentences |
| S3 | Reads the numbers. Only if IN-3 exists | `xnm-behavior-analytics-review` | IN-2, IN-3, R1 | R3 what happened, and whether the count can be trusted | what else changed in the period stands beside it, and no number is given a reason yet | yes, the main measure |
| S4 | Reads what people said and where they got stuck. Only if IN-4 exists | `xnm-qualitative-analysis` | IN-4, IN-6 | R4 themes from use | each theme counts its sources, and people who could not use it at all are looked for, not only those who wrote | the strongest theme |
| S5 | Compares with what was expected and says how sure it is | `xnm-ux-statistics` for the difference; `xnm-design-decision-record` for the prediction | R1, R2, R3, R4 | R5 outcome: came true, did not, or cannot be told | cause is claimed only from an experiment or a comparison that rules out the rest | yes, in words |
| S6 | Decides with the team what follows: keep, correct, take back, look closer | `xnm-prioritization` | IN-6, R4, R5 | R6 next steps in order | each names the evidence behind it and who decides | yes |
| S7 | Puts the lesson where the next project finds it. Only if the project keeps research or decisions | `xnm-research-repository` | IN-5, R2, R5 | R7 proposed entry: insight goes up, down or stays | the prediction stands as it was written, and nothing was entered without a yes | no |

## Branches
| If | Then |
|---|---|
| The release is still to come | S1 and S2, the events for the developers, and the day to look. Then stop |
| Nobody measured before | Say that a change cannot be shown. Take a settled stretch after the first weeks as the value for later changes; it says nothing about this one. Or compare groups that got it at different times (`without-a-split.md` of `xnm-ab-test-plan`) |
| Two versions run side by side | S5 follows the plan of `xnm-ab-test-plan`, and nobody decides before its planned end |
| The numbers rise and the complaints too | Show both. Look at who gained and who lost before anything is called a success |
| Something harms people, money or data | Do not wait for the day to look. Report it first, with what can be switched off |
| There are few users | No percentages. Watch five people with the live product: a plan from `xnm-usability-test-plan` |
| It is too early | Say from when on a statement is possible, and give what can be seen without a verdict |

## When something is missing
No goal: take it from the brief or the requirement, mark it, have it confirmed. No analytics: support cases, reviews and sessions, without a share of users. No prediction: call the comparison an explanation. No record of other changes in the period: ask who released what, and lower how sure it is. A segment is not recorded: say for whom nothing can be told.

## Results
| Result | For whom | Made of |
|---|---|---|
| What to measure, with the events to log | developer, analyst | R1 |
| Prediction and day to look | team | R2 |
| What happened, how sure, and what cannot be told | product owner, team | R3, R4, R5 |
| Next steps in order | product owner | R6 |
| Entry for research and decisions | researcher, next project | R7 |

## People
Analyst or developer confirms that the events count what they say. The product owner decides whether to keep, correct or take back. Privacy is settled with who is responsible for it before anything new is recorded.

## Done when
The expectation and the result stand side by side, "it worked" is said only as far as the evidence reaches, each next step has somebody who decides, and what was learned can be found without this chat.

## If it goes wrong
The numbers cannot be trusted: correct the counting first, and decide nothing on them. Everybody reads the result as they wished: go back to the sentence written in S2. No difference shows: say whether there is none or whether too few people were seen.

## Example
**English:** "The new cancellation page has been live for a month. Did it do what we hoped, and what now?"
**Vietnamese:** "Trang hủy lịch mới chạy được một tháng rồi, có hiệu quả như mình nghĩ không, giờ làm gì tiếp?"

**Answer, shortened:** Partly, and it cannot be told how much is due to the page. Fewer people call to cancel: 310 calls before, 240 since. But reminders were switched on in the same week. What did not come true: people were expected to move the appointment instead of cancelling it, and that share stayed the same. Eight of 21 messages say why: the free times appear only after cancelling. First step: show them before. *Then the measures, the comparison and what to watch next.*

---

## File: `scripts/session_check.py`

```python
#!/usr/bin/env python3
"""Check a session card: does what it claims hold together, and what is out of date after a change?

Usage:  python session_check.py session.md                (exit code 1 when an error is found)
        python session_check.py session.md --after IN-1   (list everything that rests on IN-1, or on a result such as R2)

The file holds a card in the format of references/session.md, inside or outside a code block; other text around it does no harm.
If it holds several cards, the last one is read. The headings, columns, states and status words have to be those of that format;
the text in the cells may be in any language.
A version can stand behind an ID: "IN-1 v0.4" under "Rests on" says which one was used, and is compared with the present one.
An input counts as changed or missing when its cell for the version or the place says "changed", "out of date", "replaced" or "missing".

Errors: the card claims something that it does not support
  unknown word                  a state, status, mode, kind or outcome that the format does not have
  no next action                the line "Next:" is missing or empty
  duplicate ID, unknown ID      an ID stands twice, or something points to an ID that is not in the card
  done without a result         a step is done and names no result
  rests on unfinished work      a step is done or in work and takes a result of a step that is not done
  rests on itself               following "Rests on" from a result leads back to it
  rests on a change             a step is done and rests, directly or through others, on an input or result that is missing or was changed since
  approval without evidence     an approval or a request for changes without a person, a date or the place where it was said,
                                or a status "approved" or "changes requested" that no review supports
  approval of an old version    a result counts as approved, and the approval is for an earlier version
  done although something is missing   a step is done, or its result approved or ready, and the table "Missing" says that something it needs is not there
To review: probably a gap; a person decides
  no reason, no place, open question without a role, date not clear, version not named, partial result used, new version not approved,
  rests on nothing, can go on (something that was missing has arrived), and an approval by "Claude", which can be a person or the assistant
A part of the card that is missing is listed under "Not checked". A short card for everyday work is no fault.
The script reads the card only. It does not open the results, and it cannot tell whether an approval was really given.
Only the Python standard library is used.
"""
import argparse
import re
import sys

STATES = ("pending", "in work", "done", "partial", "left out", "blocked")
STATUS = ("draft", "ready for review", "changes requested", "approved", "blocked")
MODES = ("quick", "standard", "comprehensive")
KINDS = ("assumed", "open")
# the tables of the format: heading, name of the ID column, other columns
TABLES = {"inputs": ("id", ("what", "version or date", "where")), "steps": ("step", ("state", "result", "rests on")),
          "results": ("id", ("what", "version", "status", "where")), "decisions": ("id", ("decision", "by", "when", "where it was said")),
          "assumptions and open questions": ("id", ("kind", "text", "settled by")),
          "reviews": ("result", ("version", "kind", "by", "outcome", "when", "where it was said"))}
OPTIONAL = {"missing": ("id", ("what", "state", "touches", "done instead", "go on when"))}     # a card without it is complete: then nothing is missing
COLUMNS = {**TABLES, **OPTIONAL}
AVAILABLE = ("available", "missing", "inaccessible", "incompatible", "unknown")
REF = re.compile(r"(?<![\w-])((?:IN|DEC|A|Q|M)-\d+|[RS]\d+)(?![\w-])(?:[ ,(]*(?:v|version) ?(\d[\w.]*\w|\d))?", re.I)
EMPTY = re.compile(r"^(?:[-–—?.\s]*|n/?a|none|nobody|unknown|not known|tbd|to be decided|open)$", re.I)
CHANGED = re.compile(r"(?<!not )\b(?:changed|out of date|outdated|replaced)\b", re.I)
MISSING = re.compile(r"(?<!not )(?:\bmissing\b|\bnot (?:available|received|there|found)\b)", re.I)
MACHINE = re.compile(r"^(?:an? |the )?(?:ai|ai assistant|assistant|ai review|chatbot|language model|chatgpt|codex)$", re.I)


def is_empty(text):
    return bool(EMPTY.match(text.strip()))


def read_card(text):
    """(lines of the last card, number of cards). A card in a code block ends with the block, another one with the next heading of level 1."""
    cards, card, fence = [], None, ""
    for line in text.split("\n"):
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if mark and not fence:
            fence = mark.group(1)
        elif mark and mark.group(1).startswith(fence):
            fence, card = "", None if card is not None and card[0] else card
        elif re.match(r"#\s+Session\s*[–—:-]", line.strip(), re.I):
            card = (bool(fence), [line.strip()])
            cards.append(card)
        elif card is not None and re.match(r"#\s", line.strip()):
            card = None
        elif card is not None:
            card[1].append(line.strip())
    return (cards[-1][1] if cards else []), len(cards)


def parse(lines):
    """The card as {"head": text before the first table heading, table name: [{column: cell}]}, and the columns that are missing."""
    card, lacking, name, head = {}, [], "", []
    for line in lines:
        m = re.match(r"##+\s+(.+?)\s*:?$", line)
        if m:
            name = re.sub(r"[*`]", "", m.group(1)).strip().lower()
            if name in COLUMNS:
                card.setdefault(name, None)
        elif not name:
            head.append(re.sub(r"[*`]", "", line))
        elif name in COLUMNS and line.startswith("|"):
            row = [c.strip().strip("*`").strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", re.sub(r"(?<!\\)\|$", "", line[1:].rstrip()))]
            if all(re.fullmatch(r":?-+:?", c) for c in row):
                continue
            if card[name] is None:
                columns = [c.lower() for c in row]
                card[name] = []
                key, rest = COLUMNS[name]
                lacking += [(name, c) for c in (key,) + rest if c not in columns]
            else:
                card[name].append(dict.fromkeys((COLUMNS[name][0],) + COLUMNS[name][1], "") | dict(zip(columns, row)))
    card["head"] = "\n".join(head)
    return card, lacking


def refs(text):
    """[(ID, version or '')] named in a cell."""
    return [(m.group(1).upper(), (m.group(2) or "").lower()) for m in REF.finditer(text)]


def number(version):
    """A version for comparison: 'v1.2, 4 March' → [1, 2]; [] when it does not start with a number."""
    m = re.match(r"(?:v|version)?\s*(\d+(?:\.\d+)*)(?![\w-])", version.strip(), re.I)
    return [int(x) for x in m.group(1).split(".")] if m and not re.match(r"\d+\s+[^\W\d]", version.strip()) else []


def word(text, known):
    """The known word at the beginning of a cell, and what follows it: 'blocked: waits for Q-1' → ('blocked', 'waits for Q-1')."""
    for w in sorted(known, key=len, reverse=True):
        m = re.match(r"%s\b\s*[:,(–-]?\s*(.*)$" % w, text.strip(), re.I)
        if m:
            return w, m.group(1).rstrip(") ")
    return "", ""


class Card:
    def __init__(self, card):
        self.inputs = {r["id"].upper(): r for r in card.get("inputs") or []}
        self.results = {r["id"].upper(): r for r in card.get("results") or []}
        self.steps = {r["step"].upper(): r for r in card.get("steps") or []}
        self.maker, self.rests = {}, {}               # result → step, step → [(ID, version)]
        for s, r in self.steps.items():
            self.rests[s] = refs(r["rests on"])
            for i, _ in refs(r["result"]):
                self.maker.setdefault(i, s)
        self.known = set(self.inputs) | set(self.results) | set(self.steps) | set(self.maker)
        self.known |= {r["id"].upper() for t in ("decisions", "assumptions and open questions", "missing") for r in card.get(t) or []}

    def state(self, step):
        return word(self.steps[step]["state"], STATES)[0]

    def version(self, i):
        return self.inputs[i]["version or date"] if i in self.inputs else self.results.get(i, {}).get("version", "")

    def after(self, start):
        """[(step, its results, what it names under 'Rests on' that leads to start)], in the order of the work."""
        hit, out, more = {start}, [], True
        while more:
            more = False
            for s, names in self.rests.items():
                through = [i for i, _ in names if i in hit or i in self.steps and i in {x[0] for x in out}]
                if through and s not in {x[0] for x in out} and s != start:
                    made = [i for i, r in self.maker.items() if r == s and i != start]
                    out.append((s, made, through))
                    hit |= set(made)
                    more = True
        return out


def approvals(card, i):
    """The reviews of a result with an outcome that only a person can give, oldest first: [(word, version, row)]."""
    out = []
    for r in card.get("reviews") or []:
        w = word(r["outcome"], STATUS)[0]
        for ref, v in refs(r["result"]):
            if ref == i and w in ("approved", "changes requested"):
                out.append((w, v or r["version"], r))
    return out


def check(card, lacking, cards):
    errors, look, unchecked = [], [], []
    error = lambda *x: errors.append(x)
    review = lambda *x: look.append(x)
    c, head = Card(card), card["head"]
    if cards > 1:
        review("several cards", "file", "It holds %d cards; only the last one was read." % cards)
    for name in TABLES:
        if card.get(name) is None:
            unchecked.append("%s: the card has no such %s" % (name, "table" if name in card else "section"))
    unchecked += ["%s: the table has no column '%s'" % x for x in lacking]
    absent = {(t, col) for t, col in lacking}

    # the lines at the top
    field = lambda key: (re.search(r"(?im)(?:^|[·|])\s*%s:[ \t]*([^·|\n]*)" % key, head) or [None, None])[1]
    status = ""
    if field("Workflow") is None:
        unchecked.append("workflow: the card does not name one")
    for key, known in (("Mode", MODES), ("Status", STATUS)):
        value = field(key)
        if value is None:
            unchecked.append("%s: the card does not name it" % key.lower())
        elif not word(value, known)[0]:
            error("unknown word", key, "'%s' is not one of: %s." % (value.strip(), ", ".join(known)))
        elif key == "Status":
            status = word(value, known)[0]
    m = re.search(r"(?im)^\s*Next(?: action| step)?:[ \t]*(.*)$", head)
    if not m or is_empty(m.group(1)):
        error("no next action", "Next", "The card does not say what comes next and who does it.")

    # IDs
    for name in COLUMNS:
        seen = set()
        for r in card.get(name) or [] if name != "reviews" else []:
            i = r[COLUMNS[name][0]].upper()
            if not i:
                error("unknown ID", name, "A row has no ID: '%s'." % " | ".join(x for x in r.values() if x)[:80])
            elif i in seen:
                error("duplicate ID", i, "Used more than once in %s." % name)
            seen.add(i)
    made = {}
    for s, r in c.steps.items():
        for i, _ in refs(r["result"]):
            if i in made:
                error("duplicate ID", i, "Made by %s and by %s; a result has one step, and a new version gets a new number." % (made[i], s))
            made.setdefault(i, s)
        for i, _ in c.rests[s]:
            if i not in c.known and not (i.startswith("IN") and card.get("inputs") is None):
                error("unknown ID", s, "It rests on %s, which is not in the card." % i)
    for r in card.get("reviews") or []:
        ids = refs(r["result"])
        for i, _ in ids:
            if i not in c.known:
                error("unknown ID", "Reviews", "A review names %s, which is not in the card." % i)
        if not ids:
            error("unknown ID", "Reviews", "A review names no result: '%s'." % " | ".join(x for x in r.values() if x)[:80])

    # steps
    for s, r in c.steps.items():
        if ("steps", "state") in absent:
            break
        state, rest = word(r["state"], STATES)
        if not state:
            error("unknown word", s, "The state '%s' is not one of: %s." % (r["state"], ", ".join(STATES)))
            continue
        if state in ("partial", "left out", "blocked") and is_empty(rest):
            review("no reason", s, "It is '%s' and does not say %s." % (state, {"partial": "what is missing", "left out": "why", "blocked": "what it waits for"}[state]))
        results = [i for i, _ in refs(r["result"])]
        if state == "done" and not results and ("steps", "result") not in absent:
            error("done without a result", s, "The step is done but names no result." if is_empty(r["result"]) else "Its result '%s' has no ID (R1, R2)." % r["result"])
        for i in results:
            if state in ("done", "partial") and card.get("results") is not None and i not in c.results:
                review("no place", s, "%s is made, but the table of results does not say where it is." % i)
        if state == "done" and not c.rests[s] and ("steps", "rests on") not in absent:
            review("rests on nothing", s, "It names no input and no result, so a change cannot be followed to it.")
        if state not in ("done", "in work", "partial"):
            continue
        for i, _ in c.rests[s]:
            before = c.maker.get(i) or (i if i in c.steps else None)
            if not before or before == s:
                continue
            other = c.state(before)
            if other == "partial":
                review("partial result used", s, "It rests on %s, and %s is only partly done." % (i, before))
            elif other and other != "done":
                error("rests on unfinished work", s, "It is %s but rests on %s, and %s is %s." % (state, i, before, other))

    # what is out of date
    stale = {}                                        # ID → reason
    for i, r in c.inputs.items():
        place = r["version or date"] + " " + r["where"]
        if MISSING.search(place):
            stale[i] = "is missing"
        elif CHANGED.search(place):
            stale[i] = "was changed"
    old = {}                                          # step → reason
    more = True
    while more:
        more = False
        for s, names in c.rests.items():
            if s in old:
                continue
            for i, v in names:
                now = c.version(i)
                if v and number(v) and number(now):
                    reason = "" if number(v) == number(now) else "%s has version %s now, not %s" % (i, ".".join(map(str, number(now))), v)
                    reason = reason or ("%s is missing" % i if stale.get(i) == "is missing" else "")
                else:
                    reason = "%s %s" % (i, stale[i]) if i in stale else ""
                source = c.maker.get(i, i)
                if not reason and source != s and source in old:
                    reason = "%s is out of date: %s" % (i, old[source])
                if reason:
                    old[s] = reason
                    more = True
                    break
    for s, reason in old.items():
        if c.state(s) == "done":
            error("rests on a change", s, "%s Check the result again, or make it again." % (reason[0].upper() + reason[1:] + "."))
    for s in c.steps:
        own = {i for i, r in c.maker.items() if r == s} | {s}
        if own & {i for i, _ in c.rests[s]} or any(x[0] == s for i in own for x in c.after(i)):
            error("rests on itself", s, "Following 'Rests on' leads back to this step.")

    # results and approvals
    for i, r in c.results.items():
        w = word(r["status"], STATUS)[0]
        if not w and ("results", "status") not in absent:
            if word(r["status"], STATES)[0]:
                error("unknown word", i, "'%s' is a state of a step, not a status of a result (%s)." % (r["status"], ", ".join(STATUS)))
            else:
                error("unknown word", i, "The status '%s' is not one of: %s." % (r["status"], ", ".join(STATUS)))
        given, now = approvals(card, i), r["version"]
        last = given[-1] if given else None
        if w in ("approved", "changes requested") and (not last or last[0] != w):
            error("approval without evidence", i, "Its status is '%s', but %s." % (w, "the last review says '%s'" % last[0] if last else "no review says so"))
        yes = [x for x in given if x[0] == "approved"]
        if not yes:
            continue
        v = yes[-1][1]
        if not number(v) or not number(now):
            review("version not named", i, "The approval does not say for which version it was given." if not number(v) else "The table of results gives no version number.")
        elif number(v) < number(now) and w == "approved":
            error("approval of an old version", i, "Version %s was approved; the present one is %s." % (v, now))
        elif number(v) < number(now):
            review("new version not approved", i, "Version %s was approved; version %s needs a new approval if one is asked for." % (v, now))
        elif number(v) > number(now):
            error("approval of an old version", i, "The approval names version %s, but the table of results has only %s." % (v, now))
    if status in ("approved", "changes requested") and not any(word(r["outcome"], STATUS)[0] == status for r in card.get("reviews") or []):
        error("approval without evidence", "Status", "The card says '%s', but no review says so." % status)
    for r in card.get("reviews") or []:
        w = word(r["outcome"], STATUS)[0]
        where = "Review of %s" % r["result"]
        if ("reviews", "outcome") in absent:
            break
        if not w and not is_empty(r["outcome"]) and not re.match(r"comments?\b", r["outcome"], re.I):
            error("unknown word", where, "The outcome '%s' is not one of: approved, changes requested, comment." % r["outcome"])
        if w not in ("approved", "changes requested"):
            continue
        lack = [what for col, what in (("by", "a person"), ("when", "a date"), ("where it was said", "the place where it was said")) if is_empty(r[col])]
        if lack:
            error("approval without evidence", where, "'%s' without %s." % (w, " and without ".join(lack)))
        if MACHINE.match(r["by"]):
            error("approval without evidence", where, "'%s' comes from '%s'; only a person can say so." % (w, r["by"]))
        elif re.fullmatch("claude", r["by"], re.I):
            review("person not clear", where, "'%s' by '%s': if this is the assistant, it is no approval." % (w, r["by"]))
        if not is_empty(r["when"]) and not re.search(r"\d", r["when"]):
            review("date not clear", where, "'%s' is no date." % r["when"])

    # decisions, assumptions and questions
    for r in card.get("decisions") or []:
        lack = [col for col in ("by", "when", "where it was said") if is_empty(r[col]) and ("decisions", col) not in absent]
        if lack:
            review("decision without a source", r["id"], "It does not say: %s." % ", ".join(lack))
    for r in card.get("assumptions and open questions") or []:
        kind = word(r["kind"], KINDS)[0]
        if not kind and ("assumptions and open questions", "kind") not in absent:
            error("unknown word", r["id"], "The kind '%s' is not one of: %s." % (r["kind"], ", ".join(KINDS)))
        if is_empty(r["settled by"]) and ("assumptions and open questions", "settled by") not in absent:
            review("open question without a role" if kind != "assumed" else "assumption without a role", r["id"], "It does not say who can settle it.")
    # what is missing
    for r in card.get("missing") or []:
        if any(t == "missing" and col in ("state", "touches") for t, col in absent):
            break
        state, touched = word(r["state"], AVAILABLE)[0], [i for i, _ in refs(r["touches"])]
        if not state:
            error("unknown word", r["id"], "The state '%s' is not one of: %s." % (r["state"], ", ".join(AVAILABLE)))
            continue
        if not touched:
            review("no reason", r["id"], "It does not say which step or result waits for it.")
        for i in touched:
            if i not in c.known:
                error("unknown ID", r["id"], "It touches %s, which is not in the card." % i)
                continue
            step = i if i in c.steps else c.maker.get(i)
            now = c.state(step) if step else ""
            ready = word(c.results.get(i, {}).get("status", ""), STATUS)[0] in ("ready for review", "approved") and not step
            if state != "available" and (now == "done" or ready):
                error("done although something is missing", i, "%s (%s) is %s, so this cannot be done; use 'partial' or 'blocked'." % (r["id"], r["what"], state))
            if state == "available" and now in ("partial", "blocked"):
                review("can go on", step, "%s has arrived; take the step up again." % r["id"])
        if state != "available" and is_empty(r["go on when"]):
            review("no reason", r["id"], "It does not say what would close it.")
    print("# Session check\n")
    print("%d inputs, %d steps (%d done), %d results: %d errors, %d to review.\n"
          % (len(c.inputs), len(c.steps), sum(c.state(s) == "done" for s in c.steps), len(c.results), len(errors), len(look)))
    for title, rows in (("Errors", errors), ("To review", look)):
        if rows:
            print("## %s\n\n| # | Kind | Where | Finding |\n|---|---|---|---|" % title)
            for n, row in enumerate(rows, 1):
                print("| %d | %s |" % (n, " | ".join(x.replace("|", "\\|") for x in row)))
            print()
    if unchecked:
        print("## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    return 1 if errors else 0


def show_after(card, start):
    c = Card(card)
    if start not in c.known:
        print("%s is not in the card. It has: %s." % (start, ", ".join(sorted(set(c.inputs) | set(c.results) | set(c.maker))) or "no input and no result"))
        return 1
    rows = c.after(start)
    print("# What rests on %s\n" % start)
    if not rows:
        print("Nothing in this card names it under 'Rests on'." if card.get("steps") else "Not checked: the card has no table of steps.")
    else:
        print("| Step | State | Makes | Through | Approved |\n|---|---|---|---|---|")
        for s, results, through in rows:
            yes = ["%s by %s, %s" % (i, r["by"] or "nobody named", r["when"] or "no date") for i in results for w, _, r in approvals(card, i)[-1:] if w == "approved"]
            print("| %s | %s | %s | %s | %s |" % (s, c.steps[s]["state"].replace("|", "\\|"), ", ".join(results) or "–", ", ".join(through), "; ".join(yes) or "–"))
        print("\nCheck these in this order and make again only what the change touches. A new version of an approved result needs a new approval.")
    free = [i for i in c.results if i not in c.maker and i != start]
    if free:
        print("\n## Not checked\n\n- not checked: %s: no step makes %s, so the card does not say what %s on" % (", ".join(free), *(("it", "it rests") if len(free) == 1 else ("them", "they rest"))))
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("card", help="Markdown file with the session card")
    p.add_argument("--after", metavar="ID", help="list what rests on this input or result")
    a = p.parse_args()
    try:
        with open(a.card, encoding="utf-8-sig") as fh:
            lines, cards = read_card(fh.read())
    except (OSError, UnicodeDecodeError) as e:
        sys.exit("Cannot read %s: %s" % (a.card, e))
    if not cards:
        sys.exit("%s holds no session card: no line starts with '# Session –' (see references/session.md)." % a.card)
    card, lacking = parse(lines)
    return show_after(card, a.after.strip().upper()) if a.after else check(card, lacking, cards)


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
