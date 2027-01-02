# The jobs by number

Generated from the commands of the plugin. Read this in an app without commands (ChatGPT, Codex), or when somebody asks for the jobs, sends a number after the list, or begins with the name of a job.

**Contents:** the list · a number or a name · table of the jobs · one part for each job.

**The list:** number, job and what it gives, in the user's language, in the order below, a line each; leave out the column Needs. Close with: "Send a number. Add your link or file if you have it." No list when the message already says what is wanted.

**A number or a name:** read its part below and do it. What it needs and is not there is asked once, as "Help with a form" in `references/discovery.md` says: numbered, with suggestions as A, B, C, so that `1A 2C` is a full answer. Then begin. The next step at the end of a result is offered as 1, 2 or 3 too.

| Number | Job | Gives | Needs |
|---|---|---|---|
| 1 | research | Research a topic in full: how others do it, what users say, rules, what we know, and what to do. | topic* · product · market · what it is to decide |
| 2 | benchmark | Collect pictures and documents on how others do one thing, or compare them side by side. | subject* · makers or products · markets · collect or compare |
| 3 | build from concept | Build the design system and all screens from an agreed concept. | concept* · flows or screens wanted · present library |
| 4 | compare designs | Compare designs, or make three ways and plan how to test them. | designs or task* · what matters most |
| 5 | continue topic | Go on with a topic: comments, feedback, or the next version. | topic card or design link* · feedback or next step |
| 6 | prepare presentation | Prepare a presentation to align with other teams and decide. | topic or design link* · who will be there · what they decide |
| 7 | review | Review a design: work a member handed in, or the whole product with ideas to improve. | design link* · a member's work or the whole product · task it was made for |
| 8 | feedback | Answer feedback from customers or other teams: solve it, or push back with reasons. | feedback to answer* · product or design link |
| 9 | read technical documents | Read technical documents: what the design has to do, and what to ask the engineers. | technical document* · feature it is for |
| 10 | write design documents | Make the official UX and UI documents of an agreed design, ready to release. | design link* · UX, UI or both · who it is for |
| 11 | fix issues | Correct issues, one or a long list, in designs and released documents, and show what changed. | issues* · design link · released document |
| 12 | change request | Answer a change request, see what it touches, and carry it out. | request* · design link · products it holds for |
| 13 | prepare baseline | Check what is ready for a baseline, decide what goes in, freeze it and write what changed. | design link* · date · what was promised |
| 14 | uat | Test software against the design, and turn videos, photos or notes into a report. | build or test recordings · design link* |
| 15 | plan team work | Plan the work of the design team for a month or a quarter, or tell its state. | period · list of work* · who is there |
| 16 | manage design system | Look after the design system: wrong use, doubles, gaps, what a change touches. | library link · what is wrong or to change* |

## 1 Research
Use the skill `xnm`: a full research, no design. Work that belongs whole to one field: the entry skill of that field first.

1. Cover what the decision needs: how others solve it (`xnm-design-benchmark-research`), what users praise and complain about, our own notes and data (`xnm-research-synthesis`), rules and limits that touch it, what is changing.
2. Return the answer first, then evidence with sources and dates, what nobody knows, and a recommendation.
3. Something only people can tell: say which study, with `xnm-discovery-plan`.

Never from memory.

Close with one next step, as a sentence the user can send back, for example "Make the strategy from it."

## 2 Benchmark
Use the skill `xnm-design-benchmark-research`. Work that belongs whole to one field: the entry skill of that field first.

1. Look first for a benchmark the team already has.
2. Collect everything there is: `references/collection.md`. Compare and say what to learn: `references/visual-board.md`.
3. Every picture with maker, product, year, market, source and day. Not found is said, never taken as "does not have it".

Close with one next step, as a sentence the user can send back, for example "Compare these, and tell me what we can learn."

## 3 Build from concept
Use the skill `xnm-design-workflows`, page `references/concept-to-product.md`. Work that belongs whole to one field: the entry skill of that field first.

1. No agreed concept: say so, ask for it or for examples to follow, and stop.
2. Begin with steps 1 and 2: what has to stay, what the concept does not show, and the choice of the base. Stop for the decision.
3. Prove it on two or three hard screens before the others follow.

Close with one next step, as a sentence the user can send back, for example "The three screens are right, go on with the others."

## 4 Compare designs
Use the skill `xnm-review-summary`, page `references/compare-options.md`. Work that belongs whole to one field: the entry skill of that field first.

1. Designs are there: compare them by what the user wants to reach; say which one, what it gives up, and when another would be better.
2. None yet: `xnm-ideation`, then three that differ in their idea and not in colour, on the same task and content.
3. To be tried: with people `xnm-usability-test-plan`; on a live product with enough traffic `xnm-ab-test-plan`. Say which one fits and why.

Close with one next step, as a sentence the user can send back, for example "Plan the test of A against C."

## 5 Continue topic
Use the skill `xnm-design-workflows`, page `references/topic-life.md`. Work that belongs whole to one field: the entry skill of that field first.

1. Read the card, the file with its open comments, and the notes that came along. One of them is enough.
2. Say in three lines where the topic stands, what came in, what is next.
3. Every comment and every piece of feedback gets an answer: taken in, in part, not, or open, with the reason. The user decides before a next version is made.
4. Make only what the decisions reach, list what changed, bring the card up to date.

Close with one next step, as a sentence the user can send back.

## 6 Prepare presentation
Use the skill `xnm-design-workflows`, page `references/topic-life.md`, "To align", with `xnm-findings-presentation`. Work that belongs whole to one field: the entry skill of that field first.

1. Six to eight pages: decision, problem with evidence, strategy and what it gives up, demo, what it asks of others, risks, what happens after a yes.
2. Add the five questions most likely to come, with honest answers.

Say what is not known.

Close with one next step, as a sentence the user can send back, for example "Here are the notes of the meeting, make V2."

## 7 Review
Use the skill `xnm`: a review, begun with the forms of its `references/review-intake.md`. Work that belongs whole to one field: the entry skill of that field first.

- **Handed in by a member:** `references/member-review.md` of `xnm-review-summary`. A proposal to take it, mend it or talk first; must and could apart; what is good; remarks ready to send. Nothing goes into the file before the user's yes.
- **The whole product:** faults that come back, ideas to improve, in order of worth.
- **Menus and names:** `xnm-information-architecture`.

Each remark has its place and its effect on somebody.

Close with one next step, as a sentence the user can send back.

## 8 Feedback
Use the skill `xnm-requirements-analysis`, page `references/customer-requests.md`. Work that belongs whole to one field: the entry skill of that field first.

1. Faults first, apart from wishes. Then the need behind each wish, in their words.
2. For each need: solve, with two or three ways · a way exists, show it · find out first · push back, with evidence and another way to the same end.
3. Write the answers so that they can be sent. No date and no promise nobody gave.

Nothing is sent without the user's yes.

Close with one next step, as a sentence the user can send back, for example "Put the first two into the plan."

## 9 Read technical documents
Use the skill `xnm-technical-input-to-design`. Work that belongs whole to one field: the entry skill of that field first.

1. First a page: what this means for the design, what has to be made or changed, what it rules out, each with its place in the document.
2. Then the questions to engineering, ranked. Each says what we assume meanwhile, and what another answer would change.
3. What contradicts itself or cannot be right for people is said, with the reason and a proposal.

Never invent a value, a limit or a signal.

Close with one next step, as a sentence the user can send back, for example "Write the questions as a message."

## 10 Write design documents
Use the skill `xnm-spec-writer`, page `references/official-documents.md`. Work that belongs whole to one field: the entry skill of that field first.

1. Where it lives and which version: in the same form.
2. Screens or states missing: say so first; they are made by the workflow for final screens of `xnm-design-workflows`, not described as if they were there.
3. Write, then run the checks before the release, and show what failed.

Released is what a person says.

Close with one next step, as a sentence the user can send back, for example "Hand the texts to translation."

## 11 Fix issues
Use the skill `xnm-design-workflows`, page `references/topic-life.md`, "After the release". Work that belongs whole to one field: the entry skill of that field first.

1. One table of the issues: is it there, whose is it, what lies behind several of them?
2. Say the order, what will change and what it touches; begin after the user's yes.
3. Mend by cause, screens and documents together. Released: mark the places, before beside after, log, new version.
4. Every issue ends as corrected, not an issue, not ours, or open. List the texts to translate again.

Close with one next step, as a sentence the user can send back, for example "Send the notes to the developers."

## 12 Change request
Use the skill `xnm-design-workflows`, page `references/change-request.md`. Work that belongs whole to one field: the entry skill of that field first.

1. Say what is wanted, for whom and why, and what the request leaves open.
2. Show what it touches: products, screens, rules, texts, tests.
3. Propose the answer, ready to send: yes, yes another way, not now, no, or what is missing. Stop for the user's decision.
4. After a yes: flow and states, then screens and documents, with the changed places marked.

Close with one next step, as a sentence the user can send back, for example "Yes, begin with the flow."

## 13 Prepare baseline
Use the skill `xnm-design-baseline`, page `references/before-the-date.md` first. Work that belongs whole to one field: the entry skill of that field first.

1. List what was promised, then look into the file: ready, ready with a gap, not ready, not looked at.
2. Put first what is missing and whom it stops; propose in, out or later for each. Stop for the decision.
3. After the yes: freeze it, compare with the last one (`xnm-design-change-log`), write the notes (`xnm-design-release-notes`).

Close with one next step, as a sentence the user can send back, for example "Freeze it without the two open ones."

## 14 Uat
Use the skill `xnm-design-build-parity`, page `references/uat.md`. Work that belongs whole to one field: the entry skill of that field first.

1. Before the test: five to ten scenarios, each expected result with its source; what to film and how.
2. Videos, photos or notes handed over: one row for each observation, with time or picture, expected and seen.
3. Sort: fault of the software · the design has to become better · nobody specified it · to verify. A photo of a display proves no colour.
4. A new build: the open points first.

The report recommends; the person responsible accepts.

Close with one next step, as a sentence the user can send back, for example "Repeat the two failed scenarios."

## 15 Plan team work
Use the skill `xnm-ux-roadmap`, page `references/team-plan.md`. Work that belongs whole to one field: the entry skill of that field first.

1. With the people: the days each really has.
2. Findings have to be there before a plan: none yet, offer the review first.
3. Return the plan as a sheet people can change, with what was left out and why.
4. A state is wanted: done, in work, stuck, decisions needed, next.

No judgement of people.

Close with one next step, as a sentence the user can send back, for example "Write the tasks for the first week."

## 16 Manage design system
Use the skill `xnm-design-system-governance`; one file against its system: `xnm-design-system-lint`. Work that belongs whole to one field: the entry skill of that field first.

1. Say which of these is wanted: files that leave the system, parts that are double or missing, what a change would touch, rules for who may change what.
2. Return it in order of what it costs the team, each with its place and number of uses.
3. Propose the smallest change; the owner of the system decides.

Nothing in a library is changed without a yes.

Close with one next step, as a sentence the user can send back, for example "Merge the two switches."

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
