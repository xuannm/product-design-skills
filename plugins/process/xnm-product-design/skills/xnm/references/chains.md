# Chains for a larger goal

Read this when a goal needs the result of one skill before the next, or fieldwork in between. A single task does not need it, and a goal in the table "Goals with a workflow" is run by `xnm-design-workflows`.

**Contents:** What the material makes possible · What can run now · Goals with a workflow · Common chains · A larger goal · Before you start the chain · While it runs · At the end of a chain

## What the material makes possible
| What was handed over | It tells you | Skills it makes possible |
|---|---|---|
| Nothing but a goal or an idea | The work starts at framing | `xnm-discovery-plan`, `xnm-design-benchmark-research`, `xnm-user-interviews` |
| A request for a specific feature | A solution was chosen before the problem | `xnm-discovery-plan` first; `xnm-design-workflows` for a brief (WF-01) or to try the idea early (WF-03) |
| Several studies, or notes together with a survey or analytics | They have to be read against each other | `xnm-research-synthesis` |
| Finished insights, a research report | Do they hold, are they enough to decide | `xnm-research-review` |
| Files in which the project keeps its research | Look up, add, compare, find what is old | `xnm-research-repository` |
| Interview notes, transcripts, tickets, open survey answers | Data exists and needs analysis | `xnm-qualitative-analysis`, then `xnm-persona-jtbd` or `xnm-journey-map-service-blueprint` |
| Numbers: survey results, test measures, an experiment readout | A claim needs checking | `xnm-ux-statistics`, `xnm-ab-test-plan` |
| Analytics, retention, cohorts, churn, funnels, heatmaps, recordings | A live product with behaviour data | `xnm-behavior-analytics-review` |
| Meeting notes, a brief full of wishes, an old requirements document | Needs must be analysed before design | `xnm-requirements-analysis`, then the model the gaps call for |
| A description of how work is done today, a procedure, a policy | The business itself must be understood | `xnm-business-process-model`, `xnm-business-rules-decision-model`, `xnm-domain-model` |
| A list of findings, ideas or requests | A choice is needed | `xnm-prioritization`, `xnm-ux-roadmap` |
| A content list or a sitemap | Structure is the question | `xnm-content-strategy`, `xnm-card-sorting`, `xnm-information-architecture`, `xnm-tree-testing` |
| A Figma link or screenshots | A design exists | review: `xnm-review-orchestrator`; test: `xnm-usability-test-plan`; hand over: `xnm-spec-writer` |
| A spec or requirements document | Handover or coverage is the question | `xnm-spec-traceability`, `xnm-abnormal-case-finder`, `xnm-use-case-writer` |
| A translation spreadsheet or strings | Localisation | `xnm-glob`, `xnm-translation-check`; not installed: `localization.md` |
| A technical workbook of the project, a stack, API or platform documents | Work inside what is possible | `xnm-technical-input-to-design`; every design skill reads it |
| Numbers or messages since a release, or a date for one | The question is whether it helps | `xnm-design-workflows` (WF-14) |
| A build, a staging link or a live URL | The product exists | `xnm-design-build-parity`, `xnm-web-audit`, `xnm-accessibility-review`, `xnm-search-ux-review` |
| An HTML file or a prototype in code | It can be run | `xnm-browser-check`; to change it: `xnm-figma-to-prototype` |

## What can run now
A step belongs to this run only if its input exists now. Each skill produces one of two things:

| The skill produces | Examples | In this run |
|---|---|---|
| A result from material that exists | `xnm-qualitative-analysis`, `xnm-persona-jtbd`, `xnm-prioritization`, `xnm-ideation`, `xnm-spec-writer`, every review skill | Run it |
| A plan or a guide that people then carry out over days | `xnm-discovery-plan`, `xnm-user-interviews`, `xnm-usability-test-plan`, `xnm-diary-study`, `xnm-survey-design`, `xnm-card-sorting`, `xnm-tree-testing`, `xnm-ab-test-plan`, `xnm-workshop-plan` | Produce the plan or guide, then stop. The steps after it wait for the real notes, recordings or numbers |

## Goals with a workflow
For these, load `xnm-design-workflows` and run the workflow. Its file holds the order of the skills; do not put a chain together beside it. If only one of its results is wanted, use the skill for that result.

| Goal | Workflow |
|---|---|
| Be led from the name of a feature to a prototype in the browser or on a phone, with decisions on the way | the journey of `xnm-design-workflows` (`references/journey.md`) |
| Turn a request or notes into a brief with scope and open questions | WF-01 |
| Get from research already done to a direction for the design | WF-02 |
| Get from requirements to a prototype | WF-03 |
| Design from engineering documents | WF-04 |
| Check a design, prove the findings and decide what to fix first | WF-05; the review alone: `xnm-review-orchestrator` |
| Find out why a design does not work, and improve it at the cause | WF-05; the causes alone, or whether the direction is right: `xnm-review-orchestrator`, deep |
| Judge whether a solution serves the goal, what can go, what else one could do | WF-05, or `xnm-review-orchestrator` alone with its critique of the solution; to work out the chosen way: `xnm-ideation` or `xnm-interaction-flow-design` |
| Prepare the test of a prototype, or improve it from feedback | WF-06; a test on phones and tablets: the chain below |
| Write the specification of a finished design | WF-07 |
| Hand a design to developers | WF-08, after WF-07 when nothing is specified yet |
| Check a build against the design | WF-09 |
| Find out what a change affects | WF-10 |
| Get to an interface with a look of its own, criticised rendered and corrected | WF-11; the direction alone: `xnm-art-direction` |
| Get from findings to proposed requirements, and compare them with those that exist | WF-12 |
| Turn an agreed flow or prototype into finished screens with all states, texts and windows | WF-13; one task from the idea to its screens: the chain below |
| Say what a release should change, see whether it did, and decide what comes next | WF-14; proof by an experiment: the chain below |

## Common chains
A `‖` marks where the run stops until people have done the fieldwork.

| Goal | Chain |
|---|---|
| A new product or feature, nothing decided | Phase 1: `xnm-discovery-plan` → `xnm-user-interviews` (guide) ‖ Phase 2, with the notes: `xnm-qualitative-analysis` → `xnm-persona-jtbd` → `xnm-ideation` → `xnm-prototype-plan` → `xnm-usability-test-plan` (plan) ‖ |
| Find out why something happens, with data and talks | `xnm-discovery-plan` → `xnm-behavior-analytics-review` (if data) → `xnm-user-interviews` (guide) ‖ with the notes: `xnm-research-synthesis` → `xnm-research-review` (if much hangs on it) |
| Design something new that this platform can carry | `xnm-technical-input-to-design` (what holds, what is open) → `xnm-ideation` or `xnm-interaction-flow-design` → `xnm-figma-to-prototype` |
| Learn from competitors and go our own way | `xnm-design-benchmark-research` (board, opportunities) → `xnm-art-direction` or `xnm-ideation` (concepts, if asked for) → `xnm-figma-to-prototype` |
| Make an existing flow better | `xnm-behavior-analytics-review` (if data) + `xnm-review-orchestrator` → `xnm-prioritization` → `xnm-ideation` or direct fixes → `xnm-usability-test-plan` (plan) ‖ |
| Analyse what must be built, before design | This run: `xnm-requirements-analysis` → `xnm-business-process-model` → `xnm-use-case-model` → `xnm-domain-model`, plus at most two of the next group, chosen by the gaps found ‖ validation by the stakeholders. Later phase, each only where needed: `xnm-state-machine-model` (an object with statuses), `xnm-business-rules-decision-model` (policy decides), `xnm-sequence-model` (systems exchange messages), `xnm-nonfunctional-requirements` (before sign-off) |
| From a business goal to something designed and measured | `xnm-ux-strategy` (one line from goal to measure) → `xnm-discovery-plan` (what would sink it) ‖ `xnm-ideation` → `xnm-interaction-flow-design` → `xnm-ux-metrics-heart` |
| Decide whether and how a process or policy changes | `xnm-business-process-model` (today, tomorrow, gaps) → `xnm-business-rules-decision-model` (if policy decides) → `xnm-requirements-analysis` (business case; what it touches; whether the models agree) ‖ the owner decides, finance confirms the figures |
| Find a place in the market | `xnm-design-benchmark-research` → `xnm-ux-strategy` → `xnm-discovery-plan` (study or concept test) ‖ |
| Choose between directions, or find out whether a strategy holds | `xnm-ux-strategy` (what would have to be true, first test) → `xnm-discovery-plan` (the test) ‖ with the result: `xnm-ux-strategy` → `xnm-design-decision-record` |
| Decide what to do next quarter | `xnm-ux-strategy` (if no direction) → `xnm-ux-roadmap` → `xnm-prioritization` |
| Organise content or navigation | `xnm-content-strategy` → `xnm-card-sorting` (study plan) ‖ with the results: `xnm-information-architecture` → `xnm-tree-testing` (study plan) ‖ `xnm-navigation-review` on the screens |
| Design a task from idea to screens | `xnm-interaction-flow-design` → `xnm-form-design` (if it has forms) → `xnm-states-and-feedback-design` → `xnm-visual-hierarchy-design` → `xnm-responsive-adaptive-design` → `xnm-review-orchestrator` |
| Choose which way a product goes before drawing | `xnm-art-direction` (direction from the facts) → `xnm-interaction-flow-design` or `xnm-figma-to-prototype`; the choice kept: `xnm-design-decision-record` |
| Set up the visual foundations | `xnm-art-direction` (if the look is open) → `xnm-layout-grid-design` → `xnm-typography-system` → `xnm-color-system` → `xnm-design-tokens` |
| Turn a look into a system one product builds with | `xnm-art-direction` (only if the look is open) → `xnm-concept-to-system` → `xnm-browser-check` |
| Bring a built page or an agreed look into Figma | `xnm-concept-to-system` (only what the screens need) → `xnm-figma-production` → `xnm-ui-pixel-qa` |
| Start a design system | `xnm-design-system-foundations` → `xnm-design-tokens` → `xnm-component-spec` (first components) → `xnm-design-library-structure` ‖ adoption by a first team, then `xnm-design-system-governance` |
| Make a prototype, run it, correct it | `xnm-figma-to-prototype` → `xnm-browser-check` → the correction, and the same check again |
| Present a strategy that people can try | `xnm-ux-strategy` → `xnm-use-case-writer` → `xnm-figma-to-prototype` → `xnm-presentation-website` → `xnm-browser-check` |
| Test a Figma design with users on a device | `xnm-prototype-plan` → `xnm-usability-test-plan` (plan) → `xnm-figma-to-prototype` → `xnm-prototype-device-packaging` → `xnm-prototype-test-readiness` ‖ the sessions |
| Release a new version of a design | `xnm-design-baseline` → `xnm-design-change-log` ‖ the designer confirms reasons → `xnm-design-release-notes` |
| Get more visitors to sign up or buy | `xnm-behavior-analytics-review` (if data) → `xnm-conversion-review` → `xnm-ab-test-plan` ‖ with the numbers: `xnm-ux-statistics` |
| Many needs and ideas, what to find out first | `xnm-discovery-plan` (opportunity tree) → `xnm-ideation` (only one solution so far) or the study it names ‖ |
| From product figures to an improvement | `xnm-behavior-analytics-review` (cause, size) → `xnm-discovery-plan` (if the reason is a guess) ‖ or `xnm-ideation` → `xnm-design-decision-record` (what is expected) ‖ after the release WF-14 |
| Prove that a change worked | `xnm-ux-metrics-heart` → `xnm-ab-test-plan` or `xnm-usability-test-plan` (quantitative) ‖ with the numbers: `xnm-ux-statistics` → `xnm-findings-presentation` |
| Write or translate interface text | `xnm-ux-writing` or `xnm-writing-review`; a translation: `localization.md` |
| Run a session with a group | `xnm-workshop-plan` |

## A larger goal
Keep two things apart: the **project plan**, which may take weeks and is grouped into phases, and **this run**, the steps whose input exists now, usually one to three skills and never more than six. `references/chains.md` holds chains, goals with a workflow, and what each kind of material makes possible.

Say in a few lines what comes out of this run, what people have to do after it and what to bring back, and have that way confirmed as in part 2 of the skill. If the user wants to go on without the data, the later steps run on stated assumptions and every result is marked provisional.

## Before you start the chain
- The brief holds; otherwise research first, propose, ask what is left and wait. Then name the steps of the chain, a line each with what the user gets, and have the way confirmed.
- Take the shortest chain that reaches the goal. Start from the stage the material shows, not from the beginning of the process.
- If a step depends on one that was skipped (ideas with no researched problem, a roadmap with no evidence, a test with no tasks), put the missing step in, or name it as a risk.
- Add the industry and topic packs the request implies to every skill in the chain.
- If a skill in the chain is not installed, say which plugin holds it, and whether its single-file version from `bundles/` can be used instead.

## While it runs
0. Between two steps show the result. The next step rests on a choice of the user, or would be costly to undo: stop with the options and your recommendation.
1. Load each skill and follow it in full, as if the user had called it by name. Do not shorten its method beyond the depth that was asked for, and do not replace it with your own.
2. Pass results forward: findings to `xnm-prioritization`, themes to `xnm-persona-jtbd`, a structure to `xnm-tree-testing`. Keep IDs, levels and the findings table as defined in the library's conventions, so that the next skill can read them.
3. Stop at every `‖`: hand over the plan or guide and say what to bring back (notes, recordings, an export, a results file).
4. If a result shows that the plan is wrong (the research contradicts the brief, the review finds a blocker), say so and propose the changed plan.
5. A whole review goes to `xnm-review-orchestrator`, a translation project to `xnm-glob`, where it is installed, and a goal with a workflow to `xnm-design-workflows`. They run their own steps; do not add these again.

## At the end of a chain
Say in a few lines: what is done and where it is, the decisions the user made, what is open or not run and why, and what the work waits for, with who collects it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
