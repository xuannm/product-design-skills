# Skill index

This file is generated from the descriptions of the skills by `tools/sync_skills.py`. It lists what the library holds, not what is installed. Read it when the descriptions are not visible or cut short. "Not" names the neighbours that a request may belong to instead.

## Research

- `xnm-ab-test-plan`: Plan an A/B or multivariate experiment on a live product and read its result. Not: `xnm-usability-test-plan`, `xnm-ux-statistics`, `xnm-ux-metrics-heart`
- `xnm-behavior-analytics-review`: Read behavioural data about a live product and turn it into findings and research questions. Not: `xnm-ux-metrics-heart`, `xnm-ux-statistics`, `xnm-ab-test-plan`
- `xnm-card-sorting`: Plan and analyse a card sort, where users group items into categories. Not: `xnm-tree-testing`, `xnm-information-architecture`
- `xnm-cognitive-walkthrough-goms`: Expert inspection of one task, step by step, with no users. Not: `xnm-heuristic-evaluation`, `xnm-usability-test-plan`
- `xnm-design-benchmark-research`: Benchmark how other products solve a feature, screen or flow: real screenshots side by side with notes on them, strengths, weaknesses and trade-offs, where …. Not: `xnm-review-orchestrator`, `xnm-competitor-benchmark`, `xnm-user-interviews`, `xnm-usability-test-plan`
- `xnm-diary-study`: Plan and analyse a diary study. Not: `xnm-user-interviews`, `xnm-usability-test-plan`
- `xnm-findings-presentation`: Turn research or review results into a presentation or report that leads to a decision. Not: `xnm-qualitative-analysis`, `xnm-ux-statistics`, `xnm-presentation-website`, `xnm-review-publisher`
- `xnm-journey-map-service-blueprint`: Build a customer journey map and a service blueprint on top of it. Not: `xnm-persona-jtbd`, `xnm-business-process-model`
- `xnm-persona-jtbd`: Build personas and Jobs-to-be-Done from user data, including switch interviews and the opportunity score, and review a design from one user's point of view. Not: `xnm-journey-map-service-blueprint`, `xnm-user-interviews`
- `xnm-qualitative-analysis`: Turn raw qualitative data into themes and findings that lead back to the evidence. Not: `xnm-user-interviews`, `xnm-diary-study`, `xnm-ux-statistics`, `xnm-research-synthesis`, `xnm-research-review`, `xnm-findings-presentation`
- `xnm-research-repository`: Keep what a project has learned in its own files and use it again: evidence, insights, studies, code book, decisions, predictions and the requirements …. Not: `xnm-qualitative-analysis`, `xnm-research-synthesis`, `xnm-research-review`, `xnm-requirements-analysis`
- `xnm-research-review`: Check whether research conclusions hold and are enough to decide on: insights, findings, a report or your own reading, against the evidence. Not: `xnm-qualitative-analysis`, `xnm-research-synthesis`, `xnm-discovery-plan`, `xnm-ux-statistics`, `xnm-review-orchestrator`
- `xnm-research-synthesis`: Bring together what several studies or kinds of data say about one question: interviews with survey results, usability tests with analytics, feedback with tickets …. Not: `xnm-qualitative-analysis`, `xnm-behavior-analytics-review`, `xnm-ux-statistics`, `xnm-research-review`, `xnm-research-repository`, `xnm-findings-presentation`
- `xnm-survey-design`: Design or review a survey for product research. Not: `xnm-user-interviews`, `xnm-usability-test-plan`
- `xnm-tree-testing`: Plan and analyse a tree test, where users look for items in a text-only category structure. Not: `xnm-card-sorting`, `xnm-information-architecture`, `xnm-usability-test-plan`
- `xnm-usability-test-plan`: Plan and analyse a usability test with real participants, qualitative, quantitative or both in separate phases, or a first-click test. Not: `xnm-user-interviews`, `xnm-ab-test-plan`, `xnm-tree-testing`, `xnm-cognitive-walkthrough-goms`, `xnm-heuristic-evaluation`, `xnm-prototype-test-readiness`
- `xnm-user-interviews`: Plan and guide one-to-one user interviews, and visits where people are watched and asked while they work. Not: `xnm-qualitative-analysis`, `xnm-usability-test-plan`, `xnm-survey-design`
- `xnm-ux-metrics-heart`: Decide what to measure and build the scorecard. Not: `xnm-ux-statistics`, `xnm-behavior-analytics-review`, `xnm-ab-test-plan`
- `xnm-ux-statistics`: Do the calculations for UX data: confidence intervals, comparisons, sample sizes, reliability of a scale. Not: `xnm-ux-metrics-heart`, `xnm-ab-test-plan`, `xnm-behavior-analytics-review`, `xnm-qualitative-analysis`

## Strategy

- `xnm`: Start here for product design: say what you need in plain words, in any language, or call xnm alone for a short menu
- `xnm-design-workflows`: Carry a design job from its first input to results people can review, or lead somebody step by step from a feature idea to …. Not: `xnm`, `xnm-design-thinking-plan`
- `xnm-discovery-plan`: Work out what has to be learned before deciding, and how: the problem, what is known and assumed, the research questions, the method that …. Not: `xnm-user-interviews`, `xnm-survey-design`, `xnm-usability-test-plan`, `xnm-research-review`, `xnm-ux-strategy`, `xnm-design-thinking-plan`, `xnm`
- `xnm-prioritization`: Rank a given list of items with an explicit method and criteria. Not: `xnm-ux-roadmap`, `xnm-ux-strategy`
- `xnm-ux-roadmap`: Build or review a UX roadmap. Not: `xnm-prioritization`, `xnm-ux-strategy`
- `xnm-ux-strategy`: Set the direction of a product and its experience, or review one: why it exists, which customers first, where the market leaves room, what …. Not: `xnm-ux-roadmap`, `xnm-prioritization`, `xnm-design-benchmark-research`, `xnm-discovery-plan`

## Analysis

- `xnm-business-process-model`: Model a business process as a UML activity diagram with swimlanes. Not: `xnm-journey-map-service-blueprint`, `xnm-sequence-model`, `xnm-interaction-flow-design`
- `xnm-business-rules-decision-model`: Find, write and test business rules, and model decisions as decision tables. Not: `xnm-requirements-analysis`, `xnm-abnormal-case-finder`
- `xnm-domain-model`: Build the domain model of a product: its business entities and how they relate, as a UML class diagram with a glossary. Not: `xnm-information-architecture`, `xnm-state-machine-model`
- `xnm-nonfunctional-requirements`: Turn quality words into measurable non-functional requirements with a scenario, a target and a way to verify. Not: `xnm-requirements-analysis`, `xnm-accessibility-review`
- `xnm-requirements-analysis`: Turn raw input into analysed requirements: classified, testable, traced, checked for conflicts and gaps. Not: `xnm-spec-writer`, `xnm-nonfunctional-requirements`, `xnm-technical-input-to-design`
- `xnm-sequence-model`: Model one scenario as a UML sequence diagram with an interface list and failure handling. Not: `xnm-business-process-model`, `xnm-state-machine-model`
- `xnm-state-machine-model`: Model the life cycle of one business object as a UML state machine with a state-by-event table. Not: `xnm-domain-model`, `xnm-business-process-model`, `xnm-spec-writer`
- `xnm-use-case-model`: Build the use-case model of a system. Not: `xnm-use-case-writer`, `xnm-business-process-model`

## Design

- `xnm-content-strategy`: Plan the content of a product or site as a system. Not: `xnm-ux-writing`, `xnm-terminology-manager`, `xnm-information-architecture`
- `xnm-design-thinking-plan`: Plan a whole project or sprint as a design-thinking cycle. Not: `xnm-discovery-plan`, `xnm`, `xnm-design-workflows`
- `xnm-figma-production`: Build, change or check a design in Figma as real layers: automatic layout, named layers, editable text, components with properties, variables, styles, prototype links …. Not: `xnm-art-direction`, `xnm-design-library-structure`, `xnm-design-system-lint`, `xnm-figma-to-prototype`, `xnm-figma-english-editor`
- `xnm-figma-to-prototype`: Build a working HTML prototype people can click through, from a brief, requirements, a screenshot, a technical description or a design in Figma, or …. Not: `xnm-prototype-plan`, `xnm-figma-production`, `xnm-prototype-device-packaging`, `xnm-browser-check`, `xnm-presentation-website`
- `xnm-ideation`: Generate, structure and narrow design ideas for a defined problem, alone with the assistant or as a session plan. Not: `xnm-discovery-plan`, `xnm-prioritization`, `xnm-art-direction`, `xnm-workshop-plan`
- `xnm-information-architecture`: Design the structure of a product or site: categories, labels, hierarchy, navigation model. Not: `xnm-navigation-review`, `xnm-search-ux-review`, `xnm-content-strategy`, `xnm-domain-model`, `xnm-interaction-flow-design`
- `xnm-native-prototype`: Write a prototype as a real Android app or iPhone app with simulated data, from an agreed flow, screens or an HTML prototype, and …. Not: `xnm-figma-to-prototype`, `xnm-prototype-device-packaging`
- `xnm-presentation-website`: Present a UX strategy as a website to show in a meeting: the direction, the list of use cases with IDs, a deep analysis …. Not: `xnm-findings-presentation`, `xnm-ux-strategy`, `xnm-use-case-writer`, `xnm-figma-to-prototype`
- `xnm-prototype-device-packaging`: Put an HTML prototype on the phones and tablets of a user test: choose between a link, an installed web app and a wrapped …. Not: `xnm-figma-to-prototype`, `xnm-native-prototype`
- `xnm-prototype-plan`: Decide what to prototype, at which fidelity and with which tool, in order to answer a specific question at the lowest cost; then specify …. Not: `xnm-figma-to-prototype`, `xnm-usability-test-plan`, `xnm-spec-writer`
- `xnm-prototype-test-readiness`: Check a prototype before a user test: every task completable, wrong turns recoverable, content realistic, reset and logging working, nothing private exposed, with a …. Not: `xnm-browser-check`, `xnm-usability-test-plan`, `xnm-heuristic-evaluation`
- `xnm-technical-input-to-design`: Design within what the product can really do. Not: `xnm-requirements-analysis`, `xnm-spec-writer`, `xnm-design-decision-record`
- `xnm-workshop-plan`: Plan a design workshop. Not: `xnm-ideation`, `xnm-design-critique-session`

## Interaction design

- `xnm-form-design`: Design a form: which fields to ask, their order, grouping, labels, input types, defaults, validation and error messages. Not: `xnm-web-audit`, `xnm-ux-writing`
- `xnm-input-and-gesture-design`: Design how people operate an interface with touch, mouse, keyboard and assistive input: target sizes, gestures and their visible alternatives, hover, focus order, shortcuts. Not: `xnm-accessibility-review`
- `xnm-interaction-flow-design`: Design the flow of one user task across screens: entry points, steps, decisions, exits and the unhappy paths, drawn as a screen flow; and …. Not: `xnm-information-architecture`, `xnm-business-process-model`
- `xnm-microinteraction-design`: Design one small interaction in detail: its trigger, rules, feedback, and what changes on repeat use. Not: `xnm-interaction-flow-design`, `xnm-motion-design-spec`
- `xnm-motion-design-spec`: Specify motion in an interface: what moves, why, duration, easing, order, and the reduced-motion version, as tokens and a table developers can build from. Not: `xnm-microinteraction-design`
- `xnm-notification-design`: Design a product's notifications and permission requests: what deserves a notification, which channel, when, how often, the wording, and the settings. Not: `xnm-email-review`
- `xnm-onboarding-design`: Design how people get to value and stay: the first run, the shortest path to first value, what to ask and when, guidance in …. Not: `xnm-form-design`, `xnm-conversion-review`, `xnm-notification-design`
- `xnm-states-and-feedback-design`: Design every state of a screen or component and the feedback for each action: empty, loading, partial, error pages such as 404 and 500 …. Not: `xnm-abnormal-case-finder`, `xnm-motion-design-spec`

## UI design

- `xnm-art-direction`: Give a product or screen a visual direction of its own and turn it into decisions that can be built: idea, composition, type, colour …. Not: `xnm-visual-hierarchy-design`, `xnm-visual-design-review`, `xnm-ideation`, `xnm-concept-to-system`
- `xnm-color-system`: Build a product's colour system: palette, tonal scales, semantic roles, state colours, light and dark themes, with contrast checked. Not: `xnm-visual-design-review`, `xnm-design-tokens`
- `xnm-data-visualization-design`: Design charts, dashboards, data tables and grids. Not: `xnm-ux-metrics-heart`, `xnm-ux-statistics`
- `xnm-iconography-design`: Define and extend a product's icon set: when to use an icon, grid and stroke rules, sizes, naming, labels, states, and how to test …
- `xnm-layout-grid-design`: Define the layout system of a product: spacing scale, grid, columns, margins, breakpoints, density and page templates. Not: `xnm-ui-pixel-qa`, `xnm-responsive-adaptive-design`
- `xnm-responsive-adaptive-design`: Design how a screen adapts across window sizes and devices: breakpoints set by content, what reflows, stacks, collapses or changes pattern, and what each …. Not: `xnm-layout-grid-design`
- `xnm-typography-system`: Define a product's type system: typeface choice, type scale, line height, weights, roles and tokens, and rules for long text, numbers and other scripts. Not: `xnm-visual-design-review`, `xnm-ux-writing`
- `xnm-visual-hierarchy-design`: Compose a screen so that the eye goes where it should: rank the content, then use size, weight, contrast, space, position and grouping to …. Not: `xnm-visual-design-review`, `xnm-art-direction`

## Design system

- `xnm-component-spec`: Specify one reusable UI component so that design and code match: purpose, anatomy, variants, properties, states, behaviour, content rules, accessibility and tokens. Not: `xnm-concept-to-system`, `xnm-spec-writer`, `xnm-pattern-library`
- `xnm-concept-to-system`: Turn an agreed look into a working design system: decisions with reasons, tokens with themes, the few components that are needed, proof on real …. Not: `xnm-art-direction`, `xnm-design-system-foundations`, `xnm-design-tokens`, `xnm-component-spec`, `xnm-figma-production`
- `xnm-design-library-structure`: Structure a design-tool component library so that designers find, use and trust it: files and pages, component naming, variants and properties, layout behaviour, variables …. Not: `xnm-figma-production`, `xnm-design-system-lint`
- `xnm-design-system-foundations`: Start, reset or cut a design system for a team: inventory what exists in the interface, decide scope, architecture, principles and the first release …. Not: `xnm-concept-to-system`, `xnm-design-system-governance`, `xnm-design-system-lint`
- `xnm-design-system-governance`: Run a design system that has users: who decides, contributions, versions, deprecation and migration, what a change touches, audit of the whole system, design …. Not: `xnm-design-system-foundations`, `xnm-design-system-lint`, `xnm-design-release-notes`
- `xnm-design-tokens`: Design a token architecture: tiers, naming, types, values, themes and modes, and how tokens flow from design to code. Not: `xnm-concept-to-system`, `xnm-design-system-lint`, `xnm-color-system`
- `xnm-pattern-library`: Document a recurring design solution as a pattern: the problem, when it applies, the solution built from components, variations, and what not to do. Not: `xnm-component-spec`, `xnm-content-strategy`
- `xnm-theming-multibrand`: Design how one design system serves several brands, products or modes: what is shared, what a theme may change, the theme contract, and how …. Not: `xnm-design-tokens`, `xnm-concept-to-system`

## UX writing

- `xnm-figma-english-editor`: Fix or rewrite text directly inside a Figma frame, in English or the language it is written in, with a fit check. Not: `xnm-writing-review`, `xnm-ux-writing`, `xnm-translation`
- `xnm-ux-writing`: Write product copy in any language, in the voice of the brand: app screens, device displays, web flows, notifications, voice dialogue. Not: `xnm-writing-review`, `xnm-figma-english-editor`
- `xnm-writing-review`: Review or polish existing UX copy, in any language, for usability, brand voice, tone, safety meaning and readiness for translation. Not: `xnm-ux-writing`, `xnm-figma-english-editor`, `xnm-translation-qa`

## Specification

- `xnm-abnormal-case-finder`: Find what a design forgot: states, screens, edge, error and abnormal cases, and the small practical details of daily use, from a brief, use …. Not: `xnm-use-case-writer`, `xnm-spec-writer`, `xnm-interaction-flow-design`, `xnm-states-and-feedback-design`
- `xnm-design-baseline`: Freeze a design in Figma as a named baseline: version name, a saved Figma version, an inventory of every frame, and a baseline record. Not: `xnm-design-change-log`, `xnm-design-release-notes`
- `xnm-design-change-log`: List what changed in a Figma design between two baselines and record, for each change, what, where, why, who asked and what it affects. Not: `xnm-design-baseline`, `xnm-design-decision-record`, `xnm-change-detection`, `xnm-design-build-parity`
- `xnm-design-decision-record`: Record a design decision so that it can be found, understood and reopened later: the question, the options considered, the evidence, what was chosen …. Not: `xnm-design-change-log`, `xnm-technical-input-to-design`, `xnm-ux-metrics-heart`, `xnm-ab-test-plan`
- `xnm-design-release-notes`: Turn a baseline and its change log into release notes built in Figma and exportable as PDF, and mark every change on the design …. Not: `xnm-design-baseline`, `xnm-review-publisher`
- `xnm-spec-traceability`: Build a traceability matrix between specs, Figma UX and Figma UI. Not: `xnm-spec-writer`, `xnm-design-build-parity`
- `xnm-spec-writer`: Write or complete the spec for an app, web or embedded UI from Figma: screens, requirements with IDs, states, acceptance criteria. Not: `xnm-requirements-analysis`, `xnm-use-case-writer`, `xnm-abnormal-case-finder`, `xnm-spec-traceability`, `xnm-component-spec`, `xnm-technical-input-to-design`
- `xnm-use-case-writer`: Write, normalise and present use cases. Not: `xnm-use-case-model`, `xnm-spec-writer`, `xnm-abnormal-case-finder`

## Review

- `xnm-accessibility-review`: Accessibility review of an app or web design, or of a live page, against WCAG 2.2 level A and AA. Not: `xnm-mobile-app-audit`, `xnm-web-audit`, `xnm-browser-check`
- `xnm-ai-experience-review`: Review the experience of an AI feature in an app or web product. Not: `xnm-writing-review`
- `xnm-browser-check`: Open a prototype or web page in a real browser: take pictures at several sizes, click through its flows, and measure cut text, overlaps …. Not: `xnm-visual-design-review`, `xnm-accessibility-review`, `xnm-ui-pixel-qa`, `xnm-prototype-test-readiness`, `xnm-figma-to-prototype`, `xnm-design-build-parity`
- `xnm-conversion-review`: Review a landing page, sign-up, pricing page or checkout for what keeps visitors from completing its action; every fix is a hypothesis to test. Not: `xnm-persuasive-design-review`, `xnm-ab-test-plan`
- `xnm-design-build-parity`: Compare the real build with the approved design: differences marked on the picture, defect list or workbook, retest of a new build, states nobody …. Not: `xnm-ui-pixel-qa`, `xnm-design-system-lint`, `xnm-design-change-log`
- `xnm-design-critique-session`: Facilitate a design critique, as a meeting or in writing without one. Not: `xnm-heuristic-evaluation`, `xnm-visual-design-review`, `xnm-workshop-plan`
- `xnm-design-system-lint`: Check a Figma file against its design system. Not: `xnm-figma-production`, `xnm-ui-pixel-qa`, `xnm-visual-design-review`, `xnm-design-build-parity`, `xnm-design-tokens`
- `xnm-email-review`: Review product and marketing emails as part of the experience. Not: `xnm-writing-review`
- `xnm-heuristic-evaluation`: Expert review of a design against general usability principles. Not: `xnm-mobile-app-audit`, `xnm-web-audit`, `xnm-cognitive-walkthrough-goms`, `xnm-visual-design-review`
- `xnm-intranet-review`: Review an intranet or employee portal. Not: `xnm-web-audit`
- `xnm-mobile-app-audit`: Checklist audit of an iOS or Android app design. Not: `xnm-web-audit`, `xnm-heuristic-evaluation`, `xnm-accessibility-review`
- `xnm-navigation-review`: Review the navigation of an app or site. Not: `xnm-information-architecture`, `xnm-tree-testing`, `xnm-search-ux-review`
- `xnm-persuasive-design-review`: Review how a design uses psychology to influence decisions, and flag deceptive patterns with a fair alternative. Not: `xnm-conversion-review`
- `xnm-review-orchestrator`: Route and run a design review: choose the review skills that fit, run them, merge the findings into one report, find what causes them …. Not: `xnm`, `xnm-research-review`, `xnm-review-publisher`
- `xnm-review-publisher`: Send approved review findings to where the team works: Figma annotations, an Excel tracker, tickets, a summary. Not: `xnm-findings-presentation`, `xnm-design-release-notes`
- `xnm-rtl-ltr-bidi-review`: Check right-to-left and bidirectional behaviour in designs. Not: `xnm-visual-qa`, `xnm-translation-check`
- `xnm-search-ux-review`: Design or review the search of an app or site: field, suggestions, Enter and Escape, scope, filters, names without accents, codes, results, nothing found …. Not: `xnm-information-architecture`, `xnm-data-visualization-design`, `xnm-navigation-review`
- `xnm-social-content-review`: Review an organisation's social media presence and posts as part of the customer experience. Not: `xnm-ux-writing`
- `xnm-ui-pixel-qa`: Geometry inspection of screens in Figma. Not: `xnm-design-system-lint`, `xnm-visual-design-review`, `xnm-design-build-parity`
- `xnm-visual-design-review`: Judge how a screen looks and reads: hierarchy, contrast, balance, scale, grouping, whether it could be anybody's; with marks on the picture, points, and …. Not: `xnm-design-system-lint`, `xnm-ui-pixel-qa`, `xnm-accessibility-review`, `xnm-heuristic-evaluation`, `xnm-visual-hierarchy-design`, `xnm-art-direction`
- `xnm-web-audit`: Checklist audit of a website or web app from Figma or a live URL. Not: `xnm-mobile-app-audit`, `xnm-heuristic-evaluation`, `xnm-accessibility-review`, `xnm-form-design`
- `xnm-young-users-review`: Review a design used by children or teenagers. Not: `xnm-usability-test-plan`

## Industry and topic packs

- `xnm-saas-pack`: SaaS / B2B industry pack: what business software adds to each general skill
- `xnm-fintech-pack`: Fintech industry pack: what banking, payments, cards, lending, investing and insurance add to each general skill
- `xnm-ecommerce-pack`: E-commerce industry pack: what online shops, marketplaces and subscriptions add to each general skill
- `xnm-health-pack`: Health industry pack: what patient apps, telehealth, records, medication and wellness products add to each general skill
- `xnm-privacy-pack`: Data privacy topic pack: what personal data adds to each general skill
- `xnm-legal-pack`: Legal topic pack: legal risks in consumer-facing digital products for each general skill to flag

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
