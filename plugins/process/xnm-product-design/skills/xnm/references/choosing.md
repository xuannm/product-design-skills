# Choosing between skills

Read this when two or more skills still fit after you have read their descriptions. The descriptions come first: this file does not repeat them. When only the stage of the work is known: `references/stages.md`.

**Contents:** Rules for a pair · The same words, other material · Telling pairs apart

## Rules for a pair
- One skill owns the request: the one whose result the user asked for. Another skill supports it only when the result would be wrong or incomplete without it.
- Two skills run together only when the user asked for two results, or when one needs the output of the other.
- Follow the skill that a description names after "Not for" once. If Y points back, stay with the skill you had and go on.

## The same words, other material
"Check this", "is this okay?", "what did we miss?" and "improve this" take their meaning from what comes with them. A named aspect ("the wording", "the contrast") goes before this table. Open the material first; what cannot be opened here is missing, whatever its name promises.

| With | "Check this" means | "What is missing?" means |
|---|---|---|
| A screenshot, a frame, a prototype | a review: `references/review-chains.md` | `xnm-abnormal-case-finder` |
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

"Can this be built here?", about the technology (an effect, a component, a service, a platform), is `xnm-technical-input-to-design`. "Is it ready to hand over?", "do the developers have all they need?" ask for a verdict on readiness: `xnm-design-workflows` (WF-08) when a package is wanted, else `xnm-review-summary` before handover.

## Telling pairs apart
| If the request sounds like | Use | Not |
|---|---|---|
| "Why do people say one thing and do another", "what do all our studies say" | `xnm-research-synthesis` | `xnm-qualitative-analysis`, for one set of notes; `xnm-behavior-analytics-review`, for numbers alone |
| "Is this insight solid", "argue against it", "can we decide now" | `xnm-research-review` | `xnm-ux-statistics`, for a figure alone; `xnm-review-summary`, for a design |
| "Which research do we need", "how do I find this out" | `xnm-discovery-plan` | `xnm-user-interviews`, once interviews are settled |
| "What should we research next", "opportunity tree", "which idea do we test first" | `xnm-discovery-plan` | `xnm-prioritization`, when the list only has to be put in order; `xnm-ideation`, when ideas are missing |
| "How much evidence is enough", "can we stop researching", "which team's research first", "may designers do their own research" | `xnm-discovery-plan` | `xnm-research-review`, whether evidence that is there carries this conclusion |
| "Which parts of this design are proven, which are guesses" | `xnm-research-repository` | `xnm-research-review`, whether one conclusion holds; `xnm-review-summary`, what is wrong with the design |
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
| "Review this design" (no aspect named) | `references/review-intake.md`, then the skills of `references/review-chains.md` | a single review skill; `xnm-design-workflows`, which also checks the findings and settles what to fix first |
| "Take this from here to something we can try, or build from"; "go on with this job" and a session card | `xnm-design-workflows` | a chain put together by hand; `xnm-design-thinking-plan`, which plans a whole project and does not make the results |
| "Open it and see whether it works", "show it at phone size", "are the faults gone", with an HTML file or an address | `xnm-browser-check` | `xnm-review-summary`, which judges the design; `xnm-prototype-test-readiness`, which prepares sessions |
| "Make it clickable", one screen or one flow | `xnm-figma-to-prototype`, also without Figma | `xnm-design-workflows`, when nobody asked for states, review and open questions as well |
| "Show our UX strategy with the prototype", "a demo page for management", "every use case with its ID, analysed, and working" | `xnm-presentation-website` | `xnm-findings-presentation`, which makes slides or a report of results; `xnm-figma-to-prototype`, which makes only the prototype |
| "Check our admin panel", "is our back office any good", "can the wrong person approve this" | `xnm-web-audit` | `xnm-interaction-flow-design`, when one behaviour is to be designed; `xnm-business-rules-decision-model`, when the rule itself is open |
| "Is this accessible" | `xnm-accessibility-review` | the short accessibility screen inside the audits |
| "What should we measure", "our north star", "a metric tree", "write our OKRs" | `xnm-ux-metrics-heart` | `xnm-ux-statistics`, which calculates; `xnm-behavior-analytics-review`, when the figures are there and are to be read |
| "Do people stay", "why did this number drop", "what do our numbers say we should improve", "how much would it bring", "which channel brings the orders" | `xnm-behavior-analytics-review` | `xnm-prioritization`, when the list exists and only the order is wanted; `xnm-discovery-plan`, when there are no figures; `xnm-ab-test-plan`, whether a change caused it |
| "Where is the gap in the market", "what sets us apart", "whom do we serve first", "is our value proposition good", "can rivals copy this", "is this market worth it", "which of these business directions" | `xnm-ux-strategy` | `xnm-design-benchmark-research`, which looks at products and pictures of others; `xnm-discovery-plan`, when nobody knows and it has to be found out |
| "What should we charge", "which plans", "does it pay per customer", "do we have product-market fit" | `xnm-ux-strategy` | `xnm-conversion-review`, how the page with plans is laid out; `xnm-requirements-analysis`, one investment or change; `xnm-behavior-analytics-review`, counting who stays; `xnm-survey-design`, the questions themselves |
| "Whom do we win first", "how do we go to market" | `xnm-ux-strategy` | `xnm-content-strategy`, what to publish; `xnm-conversion-review`, visitors who do not sign up |
| "What could make this fail", "a pre-mortem" | `xnm-discovery-plan` | `xnm-abnormal-case-finder`, what goes wrong inside a flow; `xnm-ux-strategy`, when directions are weighed |
| "Customers keep asking for this", "sort these feature requests" | `xnm-requirements-analysis` | `xnm-prioritization`, when the needs are clear and only the order is wanted; `xnm-qualitative-analysis`, for interviews |
| "What should I ask our stakeholders", "two departments want opposite things", "which diagrams do we need at all", "is this old system still worth it" | `xnm-requirements-analysis` | `xnm-user-interviews`, when customers or users are asked; `xnm-workshop-plan`, for the agenda of a meeting; `xnm-design-workflows` (WF-14), for one release |
| "Can we trust this data", "why do two reports differ", "plan moving the records" | `xnm-domain-model` | `xnm-behavior-analytics-review`, when usage figures are to be read |
| "Does the build really stick to our rules", "can a normal user still get in there" | `xnm-design-build-parity` | `xnm-spec-traceability`, which links documents and screens; `xnm-business-rules-decision-model`, when the rule itself is open |
| "User stories out of this", "put it in our backlog" | `xnm-use-case-writer` | `xnm-requirements-analysis`, when needs are not clear yet |
| "Is this concept any good", "how do we test the idea", "whom do we ask", "is the sample representative" | `xnm-discovery-plan` | `xnm-usability-test-plan`, whether people get through it; `xnm-ux-statistics`, for the calculation |
| "Why does nobody use this", "should we make a tour", "how do more people start using it" | `xnm-onboarding-design` | `xnm-conversion-review`, when visitors do not sign up or buy; `xnm-behavior-analytics-review`, when an export has to be read first |
| "Should this be personalised", "can it do this by itself" | `xnm-interaction-flow-design` | `xnm-ai-experience-review`, when it writes, talks or acts through a model |
| "Design our AI agent", "add an assistant", "when should it ask first", "who approves what the AI does", "hand over to a person" | `xnm-ai-experience-review`, which designs as well as judges | `xnm-interaction-flow-design`, for steps without AI; `xnm-business-process-model`, for who does what in the firm |
| "Which design principles fit our product" | `xnm-ux-strategy` | `xnm-heuristic-evaluation`, which judges a design by general principles |
| "Draw the use cases" | `xnm-use-case-model` | `xnm-use-case-writer`, which writes the steps of each one |
| "Map the process" | `xnm-business-process-model` | `xnm-journey-map-service-blueprint`, which follows one customer's experience |
| "Shall we close our shops and move everybody to the app", "partners and volunteers run this with us, how shall it work" | `xnm-journey-map-service-blueprint` | `xnm-requirements-analysis`, when only the investment is judged; `xnm-ux-strategy`, for price and what one customer brings |
| "Compare today's process with the new one", "where is the gap", "draw it in BPMN" | `xnm-business-process-model` | `xnm-requirements-analysis`, when the whole change is judged: worth it, feasible, whom it touches |
| "Business case", "is it feasible", "who is affected if we change this policy", "do our process, rules and data agree" | `xnm-requirements-analysis` | `xnm-ux-strategy`, for the direction of a product; `xnm-technical-input-to-design`, whether the technology carries it; `xnm-design-workflows` (WF-10), when documents and screens are to be followed up |
| "What do we need to build" with no design yet | `xnm-requirements-analysis` | `xnm-spec-writer`, which specifies a finished design |
| "Why don't people sign up or buy" | `xnm-conversion-review` | `xnm-persuasive-design-review`, which judges whether an influence technique is honest |
| "Run a focus group", "ask a group what they think" | `xnm-user-interviews` | `xnm-usability-test-plan`, when it is whether a design works; `xnm-survey-design`, how many; `xnm-workshop-plan`, when the team decides or makes something |
| "Talk to users" with a design to test | `xnm-usability-test-plan` | `xnm-user-interviews`, for needs and reasons |
| "Is this easy to use" (principles, no users) | `xnm-heuristic-evaluation` | `xnm-usability-test-plan`, which needs people; `xnm-accessibility-review`, which needs its own criteria |
| "One task, step by step, as a first-time user" | `xnm-cognitive-walkthrough-goms` | `xnm-heuristic-evaluation`, which looks at the whole |
| "Settle between these drafts for us", "is the longer variant worth its price", with designs that exist | `xnm-review-summary` | `xnm-visual-design-review`, when only the look differs; `xnm-prioritization`, for different things in one list; `xnm-ab-test-plan`, when visitors are to decide; `xnm-design-decision-record`, when the choice is made |
| "Which direction suits this product", "table or cards", "dense or airy", "guided or free", before anything is drawn | `xnm-art-direction` | `xnm-review-summary`, which judges a design that exists; `xnm-ux-strategy`, which chooses whom to serve and what to offer; `xnm-ideation`, when solutions are still missing |
| "It looks generic", "find us a look", "three directions" | `xnm-art-direction`; judging only whether it is generic `xnm-visual-design-review` | `xnm-ideation`, which finds ideas for functions; `xnm-design-system-foundations`, which orders what exists |
| "Make a page, screen or prototype", also "beautiful", "not generic" | `xnm-figma-to-prototype`: build, open, look, improve | `xnm-art-direction`, when a direction is to be chosen; a chain of skills, which costs time and did not make the look better in our tests |
| "Have somebody else criticise it and correct it", "before and after" | `xnm-design-workflows` (WF-11) | `xnm-visual-design-review`, which gives an opinion and changes nothing |
| "It looks messy or flat" | `xnm-visual-design-review`; to compose it anew `xnm-visual-hierarchy-design` | `xnm-ui-pixel-qa`, which measures defects |
| "Make a design system out of this", "is there something for this in our system" | `xnm-concept-to-system` | `xnm-design-system-foundations`, for a programme of several teams; `xnm-design-tokens`, for the tokens only |
| "Find our design debt", "health report", "which parts are doubles", "which variants are missing", "is this token used for the right thing", "what does each of these changes touch", "plan the move to the new one", "may we delete this", "teams do not use it", "who decides", "may we make an exception", "consistent or usable", "design and code have drifted apart" | `xnm-design-system-governance` | `xnm-design-system-lint`, one file against its system; `xnm-component-spec`, one component |
| "One library or several", "our architecture is too complicated", "what may depend on what" | `xnm-design-system-foundations` | `xnm-design-library-structure`, the order inside the design tool |
| "Too many variants", "a component or a variant", "document this component", "do we need a new component", "properties or slots" | `xnm-component-spec` | `xnm-design-library-structure`, for the whole library |
| "Is our token file sound", "do design and code have the same values", "what happens when we change this colour", "one role or two", "brand and dark mode clash" | `xnm-design-tokens` | `xnm-design-build-parity`, which compares pictures of a build |
| "Three patterns for the same task, which one is the standard" | `xnm-pattern-library` | `xnm-component-spec`, one part |
| "Same on web, iOS and Android?", "several brands" | `xnm-theming-multibrand` | `xnm-responsive-adaptive-design`, one screen in several windows |
| "Things are out of line, text is cut" | `xnm-ui-pixel-qa` | `xnm-design-system-lint`, which checks tokens and components |
| "UAT", "people try the build, may it go out" | `xnm-design-build-parity`, its page for UAT | `xnm-usability-test-plan`, which asks whether a design is understood; a test drive that customers book is a feature of a shop |
| "Does the build match the design" | `xnm-design-build-parity` | `xnm-design-change-log`, which compares two designs |
| "Put this into Figma", "change this in our file", "can others work with this file" | `xnm-figma-production` | `xnm-figma-to-prototype`, which makes a page to click; `xnm-design-system-lint`, which checks against a system |
| "What changed" in a Figma design | `xnm-design-change-log` | `xnm-change-detection`, which finds text to translate again, where `xnm-globalization` is installed |
| "Which cases are missing", "which screens do I still need", "check the Figma file for missing states", "an Excel file for the states" | `xnm-abnormal-case-finder` | `xnm-states-and-feedback-design`, which designs the states once they are known; `xnm-review-summary`, when the whole design is to be judged |
| "Design the 404 page", "loading, empty and error", "what does one see when it fails" | `xnm-states-and-feedback-design` | `xnm-ux-writing`, for the words alone; `xnm-technical-input-to-design`, when a list of codes has to be read |
| "A big table", "pages or lazy loading for this list", "select many rows", "export" | `xnm-data-visualization-design` | `xnm-responsive-adaptive-design`, for layouts in general; a chart, when a list is meant |
| "A dashboard", "too many KPIs on one page", "which figure comes first" | `xnm-data-visualization-design` | `xnm-ux-metrics-heart`, which chooses what to measure; `xnm-behavior-analytics-review`, which reads the numbers |
| "Test cases" or "coverage" | `xnm-spec-traceability`, with `xnm-abnormal-case-finder` for the cases | `xnm-usability-test-plan`, a test with people |
| "Fix these words" that exist | `xnm-writing-review`; inside the Figma frame `xnm-figma-english-editor` | `xnm-ux-writing`, for words that do not exist yet |
| "Same word everywhere" | `xnm-writing-review`; in several languages `xnm-consistency-checker`, for the list of terms `xnm-terminology-manager` | a review of the interface |
| "Is the translation right" (`localization.md`) | `xnm-translation-qa` for the meaning; `xnm-translation-check` for a sheet against Figma; `xnm-visual-qa` for text that must fit | `xnm-translation`, which produces it |
| "Is this a dark pattern" | `xnm-persuasive-design-review` | `xnm-conversion-review`, which looks for lost customers |
| "Where should one land after saving", "popup or new page", "how do people not lose their work", "how should this scheduled job look" | `xnm-interaction-flow-design` | `xnm-states-and-feedback-design`, how a state looks; `xnm-data-visualization-design`, when the question is the table itself: select all, columns, renewing |
| "Radio buttons or a list", "which control" | `xnm-form-design` | `xnm-component-spec`, which specifies one component |
| "How should suggestions behave", "search without accents" | `xnm-search-ux-review` | `xnm-information-architecture`, for the structure |
| "Which practical details are missing here" | `xnm-abnormal-case-finder` | `xnm-review-summary`, for the whole design |
| "How should the steps go" | `xnm-interaction-flow-design`; the fields of one step `xnm-form-design` | `xnm-information-architecture`, the structure of the whole product |
| "Colours", "spacing", "type" as a system | `xnm-color-system`, `xnm-layout-grid-design`, `xnm-typography-system` | `xnm-design-tokens`, which names and layers values that exist |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
