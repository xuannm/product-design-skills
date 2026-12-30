# Choosing between skills

Read this when two or more skills still fit after you have read their descriptions, or when the stage of the work is the question. The descriptions come first: this file does not repeat them.

## Rules for a pair
- One skill owns the request: the one whose result the user asked for. Another skill supports it only when the result would be wrong or incomplete without it.
- Two skills run together only when the user asked for two results, or when one needs the output of the other.
- Follow a "use Y instead" in a description once. If Y points back, stay with the skill you had and go on.

## The same words, other material
"Check this", "is this okay?", "what did we miss?" and "improve this" take their meaning from what comes with them. A named aspect ("the wording", "the contrast") goes before this table. Open the material first; what cannot be opened here is missing, whatever its name promises.

| With | "Check this" means | "What is missing?" means |
|---|---|---|
| A screenshot, a frame, a prototype | `xnm-review-orchestrator` | `xnm-abnormal-case-finder` |
| A PRD, a brief, a requirement list | `xnm-requirements-analysis` | the same |
| A specification of a design | `xnm-spec-traceability`, with the design; alone, `xnm-abnormal-case-finder` | `xnm-abnormal-case-finder` |
| An API, state logic, limits from engineering | `xnm-technical-input-to-design` | the same, as questions for engineering |
| A build or pictures of it, with the design | `xnm-design-build-parity` | the same, states that the build lacks |
| A live page or an app without a design | `xnm-web-audit`, `xnm-mobile-app-audit` | `xnm-abnormal-case-finder` |
| Notes, transcripts, answers | `xnm-qualitative-analysis` | what the study does not cover, in the same skill |
| Finished insights, findings, a research report | `xnm-research-review` | the same |
| A research plan, an interview guide, a questionnaire | `xnm-discovery-plan` for a plan; one guide `xnm-user-interviews`, one questionnaire `xnm-survey-design`, one test `xnm-usability-test-plan` | the same |
| Numbers of a test or a survey | `xnm-ux-statistics` | the same |
| Texts, a string list | `xnm-writing-review` | the same |
| A translation with its source | `xnm-translation-qa`, or without it `localization.md` | the same |
| An earlier report of findings | the open points against the new version, with the skill that made it | its list of what was not checked |
| A change request | `xnm-design-workflows` (WF-10) | the same |

"Can this be built here?", about the technology (an effect, a component, a service, a platform), is `xnm-technical-input-to-design`. "Is it ready to hand over?", "do the developers have all they need?" ask for a verdict on readiness: `xnm-design-workflows` (WF-08) when a package is wanted, else `xnm-review-orchestrator` before handover.

## Telling pairs apart
| If the request sounds like | Use | Not |
|---|---|---|
| "Why do people say one thing and do another", "what do all our studies say" | `xnm-research-synthesis` | `xnm-qualitative-analysis`, for one set of notes; `xnm-behavior-analytics-review`, for numbers alone |
| "Is this insight solid", "argue against it", "can we decide now" | `xnm-research-review` | `xnm-ux-statistics`, for a figure alone; `xnm-review-orchestrator`, for a design |
| "Which research do we need", "how do I find this out" | `xnm-discovery-plan` | `xnm-user-interviews`, once interviews are settled |
| "What should we research next", "opportunity tree", "which idea do we test first" | `xnm-discovery-plan` | `xnm-prioritization`, when the list only has to be put in order; `xnm-ideation`, when ideas are missing |
| "Which parts of this design are proven, which are guesses" | `xnm-research-repository` | `xnm-research-review`, whether one conclusion holds; `xnm-review-orchestrator`, what is wrong with the design |
| "We released it, were we right", "write down what we expect" | `xnm-design-decision-record` | `xnm-ux-metrics-heart`, what to measure; `xnm-ab-test-plan`, when users can be split by chance |
| "What do we know already", "add this to our file", "is this outdated" | `xnm-research-repository` | `xnm-research-synthesis`, which answers from the sources and keeps nothing |
| "The flow is agreed, now make all the screens" | `xnm-design-workflows` (WF-13) | `xnm-figma-production`, for one screen or for a file that has to be put in order |
| "It is live, did it help, what now?" | `xnm-design-workflows` (WF-14) | `xnm-ux-metrics-heart` for the measures alone; `xnm-behavior-analytics-review` for one funnel |
| "Requirements out of these findings" | `xnm-design-workflows` (WF-12) | `xnm-requirements-analysis`, when wishes and documents are the source and not research |
| "Set up our tech stack", "does our app support this", "what works on this platform instead", "we move to a new version, which screens does it touch" | `xnm-technical-input-to-design` | `xnm-nonfunctional-requirements`, for how good the product must be; `xnm-design-workflows` (WF-10), when documents are changed as well |
| "Who are our users" | `xnm-persona-jtbd` | `xnm-journey-map-service-blueprint`, which maps one scenario over time |
| "How do users group these items" | `xnm-card-sorting` | `xnm-tree-testing`, which checks a structure that already exists |
| "Design the menu structure" | `xnm-information-architecture` | `xnm-navigation-review`, which reviews menus on screens |
| "Rank this list" | `xnm-prioritization` | `xnm-ux-roadmap`, which adds themes, horizons and owners |
| "How do competitors do this feature", "where are they better than us", "mark it on the screenshots", "how can we be different" | `xnm-design-benchmark-research` | `xnm-competitor-benchmark`, which compares wording only |
| "Review this design" (no aspect named) | `xnm-review-orchestrator` | a single review skill; `xnm-design-workflows`, which also checks the findings and settles what to fix first |
| "Take this from here to something we can try, or build from"; "go on with this job" and a session card | `xnm-design-workflows` | a chain put together by hand; `xnm-design-thinking-plan`, which plans a whole project and does not make the results |
| "Open it and see whether it works", "show it at phone size", "are the faults gone", with an HTML file or an address | `xnm-browser-check` | `xnm-review-orchestrator`, which judges the design; `xnm-prototype-test-readiness`, which prepares sessions |
| "Make it clickable", one screen or one flow | `xnm-figma-to-prototype`, also without Figma | `xnm-design-workflows`, when nobody asked for states, review and open questions as well |
| "Show our UX strategy with the prototype", "a demo page for management", "every use case with its ID, analysed, and working" | `xnm-presentation-website` | `xnm-findings-presentation`, which makes slides or a report of results; `xnm-figma-to-prototype`, which makes only the prototype |
| "Check our admin panel", "is our back office any good", "can the wrong person approve this" | `xnm-web-audit` | `xnm-interaction-flow-design`, when one behaviour is to be designed; `xnm-business-rules-decision-model`, when the rule itself is open |
| "Is this accessible" | `xnm-accessibility-review` | the short accessibility screen inside the audits |
| "What should we measure" | `xnm-ux-metrics-heart` | `xnm-ux-statistics`, which calculates |
| "Where is the gap in the market", "what sets us apart", "whom do we serve first", "is our value proposition good" | `xnm-ux-strategy` | `xnm-design-benchmark-research`, which looks at products and pictures of others; `xnm-discovery-plan`, when nobody knows and it has to be found out |
| "Is this concept any good", "how do we test the idea", "whom do we ask", "is the sample representative" | `xnm-discovery-plan` | `xnm-usability-test-plan`, whether people get through it; `xnm-ux-statistics`, for the calculation |
| "Why does nobody use this", "should we make a tour", "how do more people start using it" | `xnm-onboarding-design` | `xnm-conversion-review`, when visitors do not sign up or buy; `xnm-behavior-analytics-review`, when an export has to be read first |
| "Should this be personalised", "can it do this by itself" | `xnm-interaction-flow-design` | `xnm-ai-experience-review`, when it writes, talks or acts through a model |
| "Which design principles fit our product" | `xnm-ux-strategy` | `xnm-heuristic-evaluation`, which judges a design by general principles |
| "Draw the use cases" | `xnm-use-case-model` | `xnm-use-case-writer`, which writes the steps of each one |
| "Map the process" | `xnm-business-process-model` | `xnm-journey-map-service-blueprint`, which follows one customer's experience |
| "What do we need to build" with no design yet | `xnm-requirements-analysis` | `xnm-spec-writer`, which specifies a finished design |
| "Why don't people sign up or buy" | `xnm-conversion-review` | `xnm-persuasive-design-review`, which judges whether an influence technique is honest |
| "Talk to users" with a design to test | `xnm-usability-test-plan` | `xnm-user-interviews`, for needs and reasons |
| "Is this easy to use" (principles, no users) | `xnm-heuristic-evaluation` | `xnm-usability-test-plan`, which needs people; `xnm-accessibility-review`, which needs its own criteria |
| "One task, step by step, as a first-time user" | `xnm-cognitive-walkthrough-goms` | `xnm-heuristic-evaluation`, which looks at the whole |
| "Which direction suits this product", "table or cards", "dense or airy", "guided or free", before anything is drawn | `xnm-art-direction` | `xnm-review-orchestrator`, which judges a design that exists; `xnm-ux-strategy`, which chooses whom to serve and what to offer; `xnm-ideation`, when solutions are still missing |
| "It looks generic", "find us a look", "three directions" | `xnm-art-direction`; judging only whether it is generic `xnm-visual-design-review` | `xnm-ideation`, which finds ideas for functions; `xnm-design-system-foundations`, which orders what exists |
| "Make a page, screen or prototype", also "beautiful", "not generic" | `xnm-figma-to-prototype`: build, open, look, improve | `xnm-art-direction`, when a direction is to be chosen; a chain of skills, which costs time and did not make the look better in our tests |
| "Have somebody else criticise it and correct it", "before and after" | `xnm-design-workflows` (WF-11) | `xnm-visual-design-review`, which gives an opinion and changes nothing |
| "It looks messy or flat" | `xnm-visual-design-review`; to compose it anew `xnm-visual-hierarchy-design` | `xnm-ui-pixel-qa`, which measures defects |
| "Make a design system out of this", "is there something for this in our system" | `xnm-concept-to-system` | `xnm-design-system-foundations`, for a programme of several teams; `xnm-design-tokens`, for the tokens only |
| "Find our design debt", "health report", "which parts are doubles", "which variants are missing", "is this token used for the right thing", "what does each of these changes touch", "plan the move to the new one", "may we delete this" | `xnm-design-system-governance` | `xnm-design-system-lint`, one file against its system; `xnm-component-spec`, one component |
| "One library or several", "our architecture is too complicated" | `xnm-design-system-foundations` | `xnm-design-library-structure`, the order inside the design tool |
| "Too many variants", "a component or a variant", "document this component" | `xnm-component-spec` | `xnm-design-library-structure`, for the whole library |
| "Is our token file sound", "do design and code have the same values", "what happens when we change this colour" | `xnm-design-tokens` | `xnm-design-build-parity`, which compares pictures of a build |
| "Things are out of line, text is cut" | `xnm-ui-pixel-qa` | `xnm-design-system-lint`, which checks tokens and components |
| "Does the build match the design" | `xnm-design-build-parity` | `xnm-design-change-log`, which compares two designs |
| "Put this into Figma", "change this in our file", "can others work with this file" | `xnm-figma-production` | `xnm-figma-to-prototype`, which makes a page to click; `xnm-design-system-lint`, which checks against a system |
| "What changed" in a Figma design | `xnm-design-change-log` | `xnm-change-detection`, which finds text to translate again, where `xnm-globalization` is installed |
| "Which cases are missing", "which screens do I still need", "check the Figma file for missing states", "an Excel file for the states" | `xnm-abnormal-case-finder` | `xnm-states-and-feedback-design`, which designs the states once they are known; `xnm-review-orchestrator`, when the whole design is to be judged |
| "Design the 404 page", "loading, empty and error", "what does one see when it fails" | `xnm-states-and-feedback-design` | `xnm-ux-writing`, for the words alone; `xnm-technical-input-to-design`, when a list of codes has to be read |
| "A big table", "pages or lazy loading for this list", "select many rows", "export" | `xnm-data-visualization-design` | `xnm-responsive-adaptive-design`, for layouts in general; a chart, when a list is meant |
| "Test cases" or "coverage" | `xnm-spec-traceability`, with `xnm-abnormal-case-finder` for the cases | `xnm-usability-test-plan`, a test with people |
| "Fix these words" that exist | `xnm-writing-review`; inside the Figma frame `xnm-figma-english-editor` | `xnm-ux-writing`, for words that do not exist yet |
| "Same word everywhere" | `xnm-writing-review`; in several languages `xnm-consistency-checker`, for the list of terms `xnm-terminology-manager` | a review of the interface |
| "Is the translation right" (`localization.md`) | `xnm-translation-qa` for the meaning; `xnm-translation-check` for a sheet against Figma; `xnm-visual-qa` for text that must fit | `xnm-translation`, which produces it |
| "Is this a dark pattern" | `xnm-persuasive-design-review` | `xnm-conversion-review`, which looks for lost customers |
| "Where should one land after saving", "popup or new page", "how do people not lose their work", "how should this scheduled job look" | `xnm-interaction-flow-design` | `xnm-states-and-feedback-design`, how a state looks; `xnm-data-visualization-design`, when the question is the table itself: select all, columns, renewing |
| "Radio buttons or a list", "which control" | `xnm-form-design` | `xnm-component-spec`, which specifies one component |
| "How should suggestions behave", "search without accents" | `xnm-search-ux-review` | `xnm-information-architecture`, for the structure |
| "Which practical details are missing here" | `xnm-abnormal-case-finder` | `xnm-review-orchestrator`, for the whole design |
| "How should the steps go" | `xnm-interaction-flow-design`; the fields of one step `xnm-form-design` | `xnm-information-architecture`, the structure of the whole product |
| "Colours", "spacing", "type" as a system | `xnm-color-system`, `xnm-layout-grid-design`, `xnm-typography-system` | `xnm-design-tokens`, which names and layers values that exist |

## Skills by stage
| Stage | The question being asked | Start with | Then |
|---|---|---|---|
| Frame | What problem are we solving, is it worth solving, and which research answers it? | `xnm-discovery-plan` | `xnm-design-benchmark-research`, `xnm-user-interviews` |
| Understand people | Who are the users, what do they need, why do they behave so? | `xnm-user-interviews` | `xnm-qualitative-analysis`, `xnm-persona-jtbd` |
| | How does it unfold over days or weeks? | `xnm-diary-study` | `xnm-qualitative-analysis` |
| | How many, how often, how satisfied? | `xnm-survey-design` | `xnm-ux-statistics` |
| | What do people do in the live product? | `xnm-behavior-analytics-review` | `xnm-usability-test-plan` or `xnm-ab-test-plan` |
| | How does the whole experience fit together across channels and teams? | `xnm-journey-map-service-blueprint` | `xnm-prioritization` |
| | What do several sources say together, and why do they disagree? | `xnm-research-synthesis` | `xnm-research-review` |
| | Does this conclusion hold, can we decide on it? | `xnm-research-review` | |
| | What has the project learned so far, and what is out of date? | `xnm-research-repository` | |
| | How do others solve this, and where can we be better? | `xnm-design-benchmark-research` | `xnm-art-direction`, `xnm-ideation` |
| Decide | Why does it exist, for whom first, what sets it apart, where should it be in a few years? | `xnm-ux-strategy` | `xnm-ux-roadmap` |
| | What do we work on, in what order, over time? | `xnm-ux-roadmap` | |
| | Which of these items first? | `xnm-prioritization` | |
| | What does success look like, in numbers? | `xnm-ux-metrics-heart` | |
| Analyse | What exactly is needed, by whom, and why? | `xnm-requirements-analysis` | `xnm-nonfunctional-requirements` |
| | How does the work flow across people and systems? | `xnm-business-process-model` | `xnm-use-case-model` |
| | Who uses the system and for what? | `xnm-use-case-model` | `xnm-use-case-writer` |
| | What are the business things and how do they relate? | `xnm-domain-model` | `xnm-state-machine-model` |
| | What statuses does an object go through, and what may happen in each? | `xnm-state-machine-model` | `xnm-spec-writer` |
| | Which policies decide the behaviour? | `xnm-business-rules-decision-model` | |
| | What do the systems say to each other in this scenario? | `xnm-sequence-model` | `xnm-abnormal-case-finder` |
| Shape | What could the solution be? | `xnm-ideation` | `xnm-prototype-plan` |
| | How should content and functions be organised? | `xnm-card-sorting` (no structure yet) or `xnm-information-architecture` (propose one) | `xnm-tree-testing` |
| | What content should exist, and who owns it? | `xnm-content-strategy` | `xnm-information-architecture` |
| | Engineering sent an interface or signal document: what can we design, and what must we ask? | `xnm-technical-input-to-design` | `xnm-interaction-flow-design`, `xnm-spec-writer` |
| | What can our platform, devices and services do, and does this design fit? | `xnm-technical-input-to-design` | `xnm-interaction-flow-design`, `xnm-prototype-plan` |
| | What should we prototype, and how rough? | `xnm-prototype-plan` | `xnm-usability-test-plan` |
| | Build or change a design in Figma as editable layers, or prepare it when nothing can be written | `xnm-figma-production` | `xnm-concept-to-system`, `xnm-ui-pixel-qa` |
| | Make an idea, a requirement or a design something people can click | `xnm-figma-to-prototype` | `xnm-prototype-device-packaging` |
| | Does the prototype or page run, and what is broken? | `xnm-browser-check` | `xnm-review-orchestrator` |
| | Get the prototype onto phones and tablets | `xnm-prototype-device-packaging` | `xnm-prototype-test-readiness` |
| | The prototype has to be a real Android or iPhone app, with simulated data | `xnm-native-prototype` | `xnm-prototype-test-readiness` |
| | Is the prototype ready for participants? | `xnm-prototype-test-readiness` | `xnm-usability-test-plan` |
| | A group has to produce something together | `xnm-workshop-plan` | |
| Design the behaviour | What are the steps and screens of this task? | `xnm-interaction-flow-design` | `xnm-states-and-feedback-design` |
| | Which fields, in what order, with which validation? | `xnm-form-design` | |
| | A table, list or grid that people work in | `xnm-data-visualization-design` | `xnm-states-and-feedback-design` |
| | What does each screen show when empty, loading or failing? | `xnm-states-and-feedback-design` | `xnm-abnormal-case-finder` |
| | How should one small moment, or motion, behave? | `xnm-microinteraction-design` or `xnm-motion-design-spec` | |
| | Touch, mouse, keyboard: targets, gestures, shortcuts | `xnm-input-and-gesture-design` | `xnm-accessibility-review` |
| | What deserves a notification, and when do we ask permission? | `xnm-notification-design` | |
| | How do new users reach first value? | `xnm-onboarding-design` | `xnm-usability-test-plan` |
| Design the look | What should it look like at all; three concepts; a direction from a moodboard | `xnm-art-direction` | `xnm-design-workflows` (WF-11) |
| | Spacing, grid, type, colour, icons as a system | `xnm-layout-grid-design`, `xnm-typography-system`, `xnm-color-system`, `xnm-iconography-design` | `xnm-design-tokens` |
| | This screen is flat or cluttered | `xnm-visual-hierarchy-design` | `xnm-visual-design-review` |
| | A design exists for one size only | `xnm-responsive-adaptive-design` | |
| | Show numbers so that people can decide | `xnm-data-visualization-design` | |
| Make it reusable | Start or reset a design system for several teams | `xnm-design-system-foundations` | `xnm-design-tokens`, `xnm-component-spec` |
| | A system from a look, picture or finished screen; does our system cover this; add what is missing | `xnm-concept-to-system` | `xnm-design-tokens`, `xnm-component-spec` |
| | Tokens, a component, a pattern, several brands | `xnm-design-tokens`, `xnm-component-spec`, `xnm-pattern-library`, `xnm-theming-multibrand` | |
| | Organise the design-tool library; run the system | `xnm-design-library-structure`, `xnm-design-system-governance` | `xnm-design-system-lint` |
| Write | New interface copy, or a review of existing copy | `xnm-ux-writing` or `xnm-writing-review` | for a translation project: `localization.md` |
| Specify | Write down what developers build and testers test | `xnm-spec-writer` | `xnm-use-case-writer`, `xnm-abnormal-case-finder`, `xnm-spec-traceability` |
| | Freeze this version, list what changed and why, publish release notes | `xnm-design-baseline` → `xnm-design-change-log` → `xnm-design-release-notes` | `xnm-spec-traceability` |
| | Why is it designed this way? Record or look up a design decision | `xnm-design-decision-record` | `xnm-design-change-log` |
| Test | Can people use it? | `xnm-usability-test-plan` | `xnm-ux-statistics`, `xnm-findings-presentation` |
| | Can they find things in this structure? | `xnm-tree-testing` | |
| | Is variant B better, on live traffic? | `xnm-ab-test-plan` | `xnm-ux-statistics` |
| | Where will a first-time user fail on this task, with no users to test? | `xnm-cognitive-walkthrough-goms` | |
| Review | Check a design before handover or release | `xnm-review-orchestrator`, which chooses among the review skills | `xnm-review-publisher` |
| | One aspect only | the review skill named for it: `xnm-accessibility-review`, `xnm-visual-design-review`, `xnm-persuasive-design-review`, `xnm-ai-experience-review`, `xnm-search-ux-review`, `xnm-navigation-review`, `xnm-email-review`, `xnm-intranet-review`, `xnm-social-content-review`, `xnm-young-users-review` | |
| | The build against the design | `xnm-design-build-parity` | |
| Share | Results must lead to a decision | `xnm-findings-presentation` | |
| | Show a strategy and its use cases, with prototypes or video | `xnm-presentation-website` | `xnm-findings-presentation` |
| Whole project | Plan every phase from research to release | `xnm-design-thinking-plan` | |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
