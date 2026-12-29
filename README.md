# Product Design Skills

A library of AI agent skills for the whole product design process: research, strategy, design, UX writing, specification and review. Written in plain Markdown, usable with any AI assistant, in any industry.

**107 skills in 1 plugin** · [Asking in plain words](docs/asking.md) · [Workflows](docs/workflows/README.md) · [Skill catalogue](SKILLS.md) · [Single-file bundles](bundles) · [Industry packs](docs/industry-packs.md) · [Conventions](docs/conventions.md) · [Architecture](docs/architecture.md) · [Latest release](https://github.com/xuannm/product-design-skills/releases/latest)

## Start here

One name to remember: `$xnm`. Or none at all: say what you need.

| Where | Type |
| --- | --- |
| Any assistant with the plugin | your request in plain words, in any language |
| Claude app, Claude Code | `/xnm` and pick it, or in full `/xnm-product-design:xnm` |
| ChatGPT | `@`, then pick the plugin or the skill `xnm` |
| Codex | `$`, then pick `xnm` |

- `$xnm Review this interface.`
- `$xnm Create a user flow for signing up.`
- `$xnm Build a design system from this concept.`

The name alone shows a short menu. With a task behind it the work starts at once. Which names an app offers while you type is decided by the app; this repository cannot steer it and has not tested it. The earlier command with "ask" in its name is gone; type `xnm` instead.

### Discover skills with XNM Design

Search for **XNM Design** or **XNM** in your host's plugin picker, where available. The existing plugin ID and skill IDs are unchanged.

| Request | Result |
| --- | --- |
| `xnm help` | Short menu and exact skill IDs |
| `xnm list` | Catalogue grouped by purpose |
| `xnm find <query>` | Up to five matching skills, with example prompts |
| `xnm examples` | Practical examples |
| `xnm setup` | Available setup and template resources |
| `xnm status` | Verified availability and version, if visible |

**Vietnamese:** `xnm find kỹ năng phù hợp với công việc của tôi`.

On Cursor or another Markdown-capable assistant, load the relevant SKILL.md and its references using the host's supported mechanism, then ask in plain language. These conversational commands do not require native slash commands. Native autocomplete and installation support vary by host; the catalogue is not proof of installation.

The XNM family also includes other separately installed libraries. Use the library that owns the task.

## Overview

Ask an AI assistant to review a design and the answer is often general advice. Product Design Skills gives it a method to follow instead, so the result is specific, backed by evidence and easy to check.

A skill is a written method for one kind of design task, such as auditing an app design, planning a tree test or finding the edge cases a flow is missing. You give your assistant the skill and your material: a Figma link, a spec, interview notes, a brief. The assistant follows a fixed procedure and returns a structured result with evidence.

Each skill is a folder containing a `SKILL.md` and, where needed, reference files and scripts. There is nothing to deploy or configure.

## Say what you need

Write as you would to a colleague, in any language your assistant speaks, and add your material. You never have to know the name of a skill.

- **English:** "Here is a one-page request from sales. Give me a rough version I can show at two o'clock."
- **English:** "The screens are settled. Write down how they behave, so that testers can use it."
- **English:** "This message scares people. Say the same thing calmly, in one sentence."
- **Vietnamese:** "Luồng đăng nhập này mình còn quên trường hợp nào?" (which cases did I forget in this sign-in flow?)
- **Vietnamese:** "Pháp chế muốn thêm một bước đồng ý, luồng đăng ký của mình hỏng chỗ nào?" (legal wants one more consent, what does that break?)
- **Vietnamese, without accents:** "Trang thanh toan nay roi qua, sua cho nao truoc?" (this payment page is messy, what do I fix first?)

One result takes one skill. Work whose steps build on each other, such as a prototype from requirements, runs as a workflow.

| Read | For |
| --- | --- |
| [Asking in plain words](docs/asking.md) | More examples, follow-ups, limits, depth, what happens when something is missing |
| [Workflows](docs/workflows/README.md) | What you have, what you get, what to say; going on another day |
| [Guide for designers](docs/workflows/designer-guide.md), [guide for design leads](docs/workflows/lead-guide.md) | Your first week; reviewing a result |
| [When something is missing](docs/missing.md) | What you still get without a file, a plugin or a rule, and how the work goes on later |
| [Designing within what the technology can do](docs/technical-context.md) | Your platform, devices and services as a frame for the design. [Empty workbook](templates/technical/Technical-Project-Config.xlsx), [example](templates/technical/Technical-Project-Config.example.xlsx) |
| [Design systems](docs/design-system.md) | Make one, use yours, look after it. [Empty workbook](templates/design-system/Design-System-Config.xlsx), [example](templates/design-system/Design-System-Config.example.xlsx) |
| [A look of its own](docs/visual-quality.md) | Direction, critique with marks on the picture, before and after. [Empty workbook](templates/visual-review/Visual-Review-Config.xlsx), [example](templates/visual-review/Visual-Review-Config.example.xlsx) |
| [Built as designed?](docs/build-check.md) | Design against build, defects over several builds, acceptance. [Empty workbook](templates/build-check/Design-Implementation-QA.xlsx), [example](templates/build-check/Design-Implementation-QA.example.xlsx) |
| [Strategy](docs/strategy.md) | Why this product, for whom first, what sets it apart, whom to ask, what to measure |
| [The small things of daily software](docs/practice.md) | After saving, popup or page, search, controls, work that runs by itself |
| [When things do not go as drawn](docs/states.md) | Empty, loading, errors, large tables; what a design still lacks. [Empty workbook](templates/design-qa/Design-State-Coverage.xlsx), [example](templates/design-qa/Design-State-Coverage.example.xlsx) |
| [Worked examples](docs/examples/workflows/README.md) | Three whole jobs with their input and results |

## How it works

You say what you need and hand over your material. The assistant picks the skill and follows it.

```mermaid
flowchart TB
  request["Your request in plain words"] --> choose["The right skill is chosen"]
  choose --> run["The assistant follows its SKILL.md"]
  material["Your material<br/>Figma link, spec, notes"] --> run
  pack["Industry or topic pack"] -.-> run
  run --> result["Result with evidence"]
  result --> decide["You decide what is kept, sent or changed"]
```

In words: request and material go in, one skill, a short chain of skills or a workflow is followed step by step, and a result with evidence comes out. Dashed means optional: a pack is added only when your product belongs to its field. More diagrams: [architecture](docs/architecture.md).

## Getting started

You can write as above, without any name. To be sure that the library is used, put `xnm` in front ([start here](#start-here)).

Everything is in one plugin, `xnm-product-design`. You install it once; there is nothing to choose.

### Private repository

This repository is private. Every way below works only for a GitHub account that can read it. An archive of a release works without a GitHub connection in the app, but has to be downloaded with such an account.

### Claude app: web and desktop

1. Open **Plugins** in the left sidebar.
2. Select **Add**.
3. Select **Add marketplace**.
4. Select **Add from a repository**.
5. Enter `https://github.com/xuannm/product-design-skills`. The search box does not find repositories. For a private repository, connect GitHub when asked.
6. Install `xnm-product-design`.
7. Start a chat and attach a screenshot.
8. Type: `Review this screen and tell me what to fix first.`

**Example output** ([input and full report](docs/examples/first-review/README.md))

- **First:** one pre-ticked box covers both marketing offers and sharing data with partners; split it into two, both unticked.
- **Major:** the password field has a red border and no message, so people cannot tell what is wrong.
- **Major:** "Reset" looks the same as "Submit" and sits 12 px away; one wrong tap could wipe the form.

**Update:** open **Plugins**, open the menu of the marketplace and select **Check for updates**, or turn on **Sync automatically** there. Then start a new chat; a chat that is already open keeps the old version.

**From an archive instead:** download `xnm-product-design-claude.zip` from the [latest release](https://github.com/xuannm/product-design-skills/releases/latest), then **Plugins** → **Add** → **Upload plugin**. A plugin installed this way does not update by itself: upload the new archive.

### Claude Code

```
/plugin install xnm-product-design --marketplace xuannm/product-design-skills
```

This one line needs Claude Code 2.1.275 or later. In an older version: `/plugin marketplace add xuannm/product-design-skills`, then `/plugin install xnm-product-design@product-design-skills`. Claude Code uses the GitHub sign-in of your machine (for example after `gh auth login`). **Update:** `/plugin marketplace update product-design-skills`, then `/reload-plugins` or a new session.

### ChatGPT

Two ways, both on the web. Which one you see depends on your plan, workspace and role.

- **From this repository, for a workspace.** An admin opens **Admin console** → **Plugins** → **Add** → **Import marketplace** and enters `https://github.com/xuannm/product-design-skills`, without a branch or folder. The GitHub account that imports it must be able to read the repository. ChatGPT checks for changes every day; **Sync now** does it at once.
- **From an archive.** Download `xnm-product-design-chatgpt.zip` from the [latest release](https://github.com/xuannm/product-design-skills/releases/latest). In a workspace, an owner, an admin or a person with the right to upload opens **Admin console** → **Plugins** → **Add** → **Upload plugin**. On other accounts it works where the **Plugins** page shows an upload option. The one archive holds everything; do not unpack it or upload single skills. **Update:** open the plugin and select **Upload new version**.

Then start a new chat, type `@`, choose the plugin and say what you need. Commands that start with `/xnm-` do not exist in ChatGPT; the sentences in the table below do the same.

### Codex, the command-line tool of OpenAI

```
codex plugin marketplace add xuannm/product-design-skills
codex plugin add xnm-product-design@product-design-skills
```

**Update:** `codex plugin marketplace upgrade product-design-skills`.

The name of every skill and command starts with `xnm-`.

### Coming from the sixteen plugins

Before release 1.0.0 the same skills stood in sixteen plugins. Names of skills and commands are the same; only the part before the colon has changed, for example `/xnm-review:xnm-review-screen` is now `/xnm-product-design:xnm-review-screen`.

- **Claude Code:** update the marketplace, then install `xnm-product-design`. The old plugins of this library disappear from the list.
- **Claude app, ChatGPT, Codex:** remove the old plugins of this library by hand, so that no skill is there twice, then install `xnm-product-design`.

### What it costs

An assistant reads the names and descriptions of all skills at the start of each conversation, about 10,000 tokens as Claude Code estimates it. The text of a skill is read only when it is used.

### Choose by goal

| I want to… | Type |
| --- | --- |
| Get help without knowing which skill | `/xnm-product-design:xnm` and what you need, in your own words |
| Plan the work for a goal | "Plan the design work for…" or `/xnm-product-design:xnm-start-design` |
| Know what to fix on a screen | "Review this screen" or `/xnm-product-design:xnm-review-screen` |
| Get something to click through | "Make a prototype from this": [examples](docs/prototypes.md) |
| Open a prototype and see what is broken | "Open this and check it at phone size". Needs an assistant that can run a browser: [setup](docs/browser-check.md) |
| Give an interface a look of its own | "Find us a look" or "This could be anybody's page, make it ours": [examples](docs/visual-quality.md) |
| Build or change something in Figma | "Put these three screens into Figma, so that the team can go on": [what it needs](docs/figma.md) |
| Make a design system, add to yours, or see what is wrong with it | "Make a design system from this screen", "Does our system have something for this" or "What do we mend first": [examples](docs/design-system.md) |
| Know whether the build matches the design, and whether it can be accepted | "Design and build, what is different?" or "What is mended in the new build?": [build check](docs/build-check.md) |
| Hand a design to developers | `/xnm-product-design:xnm-before-handover`, then `/xnm-product-design:xnm-find-edge-cases` |
| Write or review the words in any language, with the voice your team keeps in Excel | "Read our voice file and rewrite the onboarding": [brand voice](docs/brand-voice.md), [localization](docs/localization.md) |
| Carry a job from its first input to a finished result | What you have and what you want to get |
| Learn from interviews | "What did we learn?" or `/xnm-product-design:xnm-learn-from-interviews` |
| Know which research to do, join several sources, or see whether a conclusion holds | "How do we find out why people stop here?" or "Would you bet on this?": [research](docs/research.md) |
| Keep what you have learned in your own Excel files | "Have we learned anything about returns before?": [your files](docs/research.md#your-files) |
| Decide the direction, the first customers, or whether an idea is any good | "Three others do the same. What would make people come to us?": [strategy](docs/strategy.md) |
| Settle how something behaves in daily use | "They have just added a tenant. What do they see now?": [daily software](docs/practice.md) |
| See what competitors do and where you can be better | "Here is our page and three others. Where are we behind, and where ahead?": [benchmark](docs/benchmark.md) |

Commands start with `/` in Claude Code. In other assistants, use the sentence. All commands are listed in the [catalogue](SKILLS.md#commands).

### Industry and topic knowledge

When the request makes the field clear, the knowledge for it is added without a flag. To be explicit, add a flag (`--health`) or a line in your brief (`Industry: health`). The skills apply it on top of their general method. Fintech, e-commerce, health, SaaS, privacy and legal are included. For any other field they run as written and list what a specialist should still check.

### Other assistants

| Assistant | Setup |
| --- | --- |
| Coding or workspace agent with repository access | Point it at this repository. [AGENTS.md](AGENTS.md) explains how to choose and follow a skill. |
| Any chat assistant without plugins | Upload or paste a file from [`bundles/`](bundles). Each file is one complete skill. Skills that ship scripts also have a smaller `.lite.md` version. |

### Alone or with another library

This library works alone; no skill here needs another repository. For screens, sounds and controls inside a vehicle there is a companion library, [HMI Design Skills](https://github.com/xuannm/HMI-design-skills): it adds in-vehicle skills, workflows of its own and an automotive pack for the general skills. It is added the same way, as a second marketplace, and `/xnm-product-design:xnm` then chooses from everything installed. The order does not matter, and either can be removed without harm to the other. Diagram: [how the two libraries work together](docs/architecture.md#how-the-libraries-work-together).

For texts in several languages there is [globalization-skills](docs/localization.md), which can be added as well. Before release 1.0.0 those skills were part of this library.

### What has been tested

| Level | Claude | ChatGPT |
| --- | --- | --- |
| Manifest | `claude plugin validate` | Fields and limits of the Agent Plugins specification 1.0.0 and of OpenAI's submission page |
| Package | Every build: one manifest, all skills identical to the source, no broken link | The same |
| Installation | Claude Code 2.1.358: the plugin, from the repository and from the archive; all 107 skills found | Codex 0.180.0, which reads the same plugin format: the same with an earlier state, not run again since |
| Not tested | Upload on claude.ai and in Claude Desktop | Upload and import on the ChatGPT website |

### How skills are chosen

What `/xnm-product-design:xnm` does with a request:

```mermaid
flowchart TB
  ask["/xnm-product-design:xnm"] --> said{"Is there a request?"}
  said -->|"no"| tasks["Greets and shows a short menu"]
  said -->|"yes"| clear{"Is it clear, with the material it needs?"}
  clear -->|"unclear"| question["Asks one question<br/>with two or three choices"]
  question --> clear
  clear -->|"material missing"| part["Names what is missing<br/>and does the possible part"]
  clear -->|"yes"| installed{"Is a fitting skill installed?"}
  installed -->|"no"| missing["Names what is missing and does<br/>what an installed skill covers"]
  installed -->|"yes"| run["Follows the fewest skills<br/>that give the result"]
  installed -->|"yes, for a job of several steps"| flow["Runs a workflow<br/>xnm-design-workflows"]
  pack["Industry or topic pack"] -.-> run
  run --> answer["One answer, result first"]
  flow --> answer
```

In words: without a request you see a greeting and a menu of six lines. A clear request starts at once. An unclear one gets one question, and only when the choices lead to different work. Missing material or a missing skill is named, and the possible part is done. When no skill of the library fits, the answer says so. Dashed means optional: a pack is added when the field is clear from the product or from a flag; a workflow hands it to each of its skills.

The choice is made by the assistant from the descriptions of the skills, so it can be wrong. Say what you wanted instead, or add `--explain` to see the reasons. How it is tested: [asking in plain words](docs/asking.md#how-it-is-tested).

- `xnm` chooses the skill for a request in plain words, and plans and runs a chain of skills for a larger goal.
- `xnm-review-orchestrator` does the same for a design review, and `xnm-glob` for a translation project, in a [library that can be added](docs/localization.md).
- `xnm-design-workflows` carries a job of several steps to its result, or takes it up again. `xnm` hands over to it.
- Skills that are easy to confuse name each other in their descriptions ("not for X, use Y"), so an assistant can tell them apart.

## Architecture

The library is one plugin with two layers: general skills hold the method, and packs hold the knowledge of a field that is added to it.

```mermaid
flowchart TB
  subgraph general["General skills: the method"]
    understand["Understand and decide<br/>research, strategy, analysis"] --> shape["Shape the solution<br/>design, interaction,<br/>interface, design systems"]
    shape --> write["Write and specify<br/>texts, specification"]
    write --> check["Check<br/>review"]
  end
  industry["Industry packs<br/>SaaS, fintech<br/>e-commerce, health"] -.-> general
  topic["Topic packs<br/>privacy, legal"] -.-> general
```

In words: the general skills follow the design process, from understanding users to the final check. Four industry packs and two topic packs can be added to any of them. Dashed means optional: a pack is read only when the request belongs to its field.

| Layer | Holds | Depends on |
| --- | --- | --- |
| General skills | The method. No industry knowledge | Nothing |
| Industry packs | What one field adds: users, rules, vocabulary, typical failures, law | The general skills, by name |
| Topic packs | Knowledge that cuts across fields: data privacy, legal risk | The general skills, by name |

The dependency runs one way, so an industry can be added or removed without touching a general skill. Three rules keep packs safe to combine:

1. **Every general skill responds to every pack.** A pack has detailed files for the skills it changes most and a domain brief that every other skill falls back on.
2. **Finding codes never collide.** A pack's own checks carry its tag (`FIN-PAY-01`, `PRV-CNS-01`).
3. **Each problem is reported once**, with every applicable code and the strictest level.

The pack architecture is documented in [docs/industry-packs.md](docs/industry-packs.md). [docs/architecture.md](docs/architecture.md) shows the use across the design process, the inside of a skill, the checks and the way the plugin is built.

## Skills

The general skills in ten steps, from first question to final check, then the packs with the knowledge of an industry or a topic.

### General skills

#### 1 · Research

Understand users, their behaviour and the market. 19 skills.

| Group | Skills |
| --- | --- |
| Discover | `xnm-design-benchmark-research` · `xnm-user-interviews` · `xnm-diary-study` · `xnm-survey-design` |
| Make sense | `xnm-qualitative-analysis` · `xnm-research-synthesis` · `xnm-persona-jtbd` · `xnm-journey-map-service-blueprint` |
| Check and keep | `xnm-research-review` · `xnm-research-repository` |
| Study structure | `xnm-card-sorting` · `xnm-tree-testing` |
| Evaluate | `xnm-usability-test-plan` · `xnm-cognitive-walkthrough-goms` |
| Measure | `xnm-ux-metrics-heart` · `xnm-ux-statistics` · `xnm-ab-test-plan` · `xnm-behavior-analytics-review` |
| Share | `xnm-findings-presentation` |

#### 2 · Strategy

Decide which problems to solve, and in what order, and run a design job from start to finish. 6 skills.

| Group | Skills |
| --- | --- |
| Find your way | `xnm` |
| Run a whole job | `xnm-design-workflows` |
| Frame | `xnm-discovery-plan` |
| Decide | `xnm-ux-strategy` · `xnm-ux-roadmap` · `xnm-prioritization` |

#### 3 · Analysis

Understand the business and what must be built, with models a team can check. 8 skills. Diagrams follow one [style](docs/diagram-style.md); swimlane, use-case and state diagrams are drawn as SVG by the skills' own scripts.

| Group | Skills |
| --- | --- |
| Requirements | `xnm-requirements-analysis` · `xnm-nonfunctional-requirements` |
| How the business works | `xnm-business-process-model` · `xnm-business-rules-decision-model` |
| What the system is | `xnm-use-case-model` · `xnm-domain-model` |
| How it behaves | `xnm-state-machine-model` · `xnm-sequence-model` |

#### 4 · Design

Shape the solution before it is built, and put a working prototype in front of users. 11 skills.

| Group | Skills |
| --- | --- |
| Plan | `xnm-design-thinking-plan` · `xnm-workshop-plan` |
| Start from engineering | `xnm-technical-input-to-design` |
| Explore | `xnm-ideation` · `xnm-prototype-plan` |
| Prototype for a test | `xnm-figma-to-prototype` · `xnm-prototype-device-packaging` · `xnm-prototype-test-readiness` |
| In Figma | `xnm-figma-production` |
| Structure | `xnm-information-architecture` · `xnm-content-strategy` |

#### 5 · Interaction design

Design how the product behaves. 8 skills.

| Group | Skills |
| --- | --- |
| Tasks | `xnm-interaction-flow-design` · `xnm-form-design` · `xnm-onboarding-design` |
| Response | `xnm-states-and-feedback-design` · `xnm-microinteraction-design` · `xnm-motion-design-spec` |
| Input and attention | `xnm-input-and-gesture-design` · `xnm-notification-design` |

#### 6 · UI design

Design how the product looks and reads. 8 skills.

| Group | Skills |
| --- | --- |
| Direction | `xnm-art-direction` |
| Foundations | `xnm-layout-grid-design` · `xnm-typography-system` · `xnm-color-system` · `xnm-iconography-design` |
| Screens | `xnm-visual-hierarchy-design` · `xnm-responsive-adaptive-design` |
| Data | `xnm-data-visualization-design` |

#### 7 · Design system

Make design decisions reusable across teams and brands. 8 skills.

| Group | Skills |
| --- | --- |
| Start | `xnm-design-system-foundations` · `xnm-concept-to-system` |
| Build | `xnm-design-tokens` · `xnm-component-spec` · `xnm-pattern-library` · `xnm-theming-multibrand` |
| Run | `xnm-design-library-structure` · `xnm-design-system-governance` |

#### 8 · UX writing

Write and review interface text, change it in the design, and hand it over for translation. 3 skills. Translating moved to a [library of its own](docs/localization.md).

| Group | Skills |
| --- | --- |
| Write | `xnm-ux-writing` |
| Review | `xnm-writing-review` |
| Change in the design | `xnm-figma-english-editor` |

#### 9 · Specification

Hand a design to developers and testers without gaps, and release each version with a record of what changed and why. 8 skills.

| Group | Skills |
| --- | --- |
| Write | `xnm-spec-writer` · `xnm-use-case-writer` |
| Verify | `xnm-abnormal-case-finder` · `xnm-spec-traceability` |
| Record and release | `xnm-design-decision-record` · `xnm-design-baseline` · `xnm-design-change-log` · `xnm-design-release-notes` |

#### 10 · Review

Check a design from every angle before handover or release. 22 skills.

| Group | Skills |
| --- | --- |
| Run a review | `xnm-review-orchestrator` · `xnm-design-critique-session` · `xnm-review-publisher` |
| Whole product | `xnm-mobile-app-audit` · `xnm-web-audit` · `xnm-heuristic-evaluation` |
| Quality | `xnm-accessibility-review` · `xnm-visual-design-review` · `xnm-persuasive-design-review` · `xnm-conversion-review` · `xnm-ai-experience-review` |
| Findability | `xnm-search-ux-review` · `xnm-navigation-review` |
| Channels and audiences | `xnm-email-review` · `xnm-intranet-review` · `xnm-social-content-review` · `xnm-young-users-review` |
| Design file and build | `xnm-design-system-lint` · `xnm-ui-pixel-qa` · `xnm-design-build-parity` |
| Right-to-left | `xnm-rtl-ltr-bidi-review` |

### Industry packs

The general skills apply a pack when you name the industry or the product makes it clear. Packs cover the US, EU, UK, China, India and the Gulf.

| Pack | Flag | It adds |
| --- | --- | --- |
| [`xnm-saas-pack`](plugins/process/xnm-product-design/skills/xnm-saas-pack/SKILL.md) | `--saas`, `--b2b` | Onboarding, tenancy, roles and permissions, administration, data tables and bulk actions, billing, integrations |
| [`xnm-fintech-pack`](plugins/process/xnm-product-design/skills/xnm-fintech-pack/SKILL.md) | `--fintech` | Payments and the state of money, identity checks, cards, lending, investing, fees and disclosures, fraud |
| [`xnm-ecommerce-pack`](plugins/process/xnm-product-design/skills/xnm-ecommerce-pack/SKILL.md) | `--ecommerce` | Product discovery, product page, cart, checkout, orders, returns, subscriptions, marketplaces |
| [`xnm-health-pack`](plugins/process/xnm-product-design/skills/xnm-health-pack/SKILL.md) | `--health` | Clinical safety, medication, results, booking, telehealth, health data, carers. Design checks only; no medical advice |

### Topic packs

Topic packs work like industry packs and combine with them: `--fintech --privacy --legal`.

| Pack | Flag | It adds |
| --- | --- | --- |
| [`xnm-privacy-pack`](plugins/process/xnm-product-design/skills/xnm-privacy-pack/SKILL.md) | `--privacy` | Data minimisation, notices, consent, permissions, tracking, rights requests and deletion, children, automated decisions |
| [`xnm-legal-pack`](plugins/process/xnm-product-design/skills/xnm-legal-pack/SKILL.md) | `--legal` | Terms and assent, price and subscription disclosure, cancellation, deceptive design, advertising and AI labels, accessibility law. Risks and questions for counsel; not legal advice |

What each skill does is described in the [catalogue](SKILLS.md).

## Principles

Every skill follows the same rules.

- **Evidence.** Each finding carries a code, a location and its evidence: a Figma node, a measured value, a spreadsheet row, a requirement ID or a quote from your material.
- **Nothing invented.** No research data, quotes, participants, sources or measurements beyond what you provided or the skill actually produced.
- **Your files stay yours.** Nothing is written to a design file, spreadsheet or tracker without your approval.
- **No verdicts on law.** Legal and compliance points are raised as risks for your legal team to confirm.
- **Reference values are starting points.** Confirm numbers from standards and laws against the current document for your market.

## Requirements

| Capability | Used by |
| --- | --- |
| Web search | Research and benchmark skills |
| Figma connection (Figma MCP server) | Skills that read designs or build reports and maps in Figma |
| Python execution | Skills with scripts, statistics, and reading Word and Excel files |

When a capability is missing, the skill states what it could not do.

## Quality

The repository checks itself. `python tools/check_repo.py` verifies names and descriptions, referenced files, pack and code rules, descriptions of confusable skills, manifests and versions, that a valid package of the plugin can be built for Claude and for ChatGPT, that every generated file is identical to a fresh build, the form of the workflows (`tools/check_workflows.py`), and the diagrams, numbers and links of this page and of the pages on architecture, asking and workflows (`tools/check_docs.py`). It also runs the tests of the UX writing QA scripts. GitHub runs the same check, and the script evals, on every push and pull request (`.github/workflows/check.yml`).

A second job installs the plugin in Claude Code and in Codex and counts the skills they find (`tools/install_test.py`). A release is published only after both, for the same commit. `python tools/run_checks.py` runs the first job on a computer. What runs when, and what each result means: [docs/ci.md](docs/ci.md).

Diagram: [how quality is checked](docs/architecture.md#how-quality-is-checked). Neither job runs a skill in an assistant; the test cases in [`evals/`](evals) do, for the skills that have them. The [stored results](evals/README.md#results) are mixed, and most skills are [not evaluated](evals/coverage.md) yet. How closely an assistant follows long instructions varies by product and model, so review the first results of each skill on your own material.

## Repository

```
plugins/process/xnm-product-design/          the plugin
   ├ skills/<skill>/SKILL.md                 a skill; packs are the folders that end in -pack
   └ commands/                               short ways to start
sources/xnm-ux-writing/                      source of the three generated skills for writing
bundles/                                     generated: one file per skill
SKILLS.md                                    generated: the catalogue
docs/                                        asking, workflows, architecture, conventions, diagram style, packs, examples
evals/                                       test cases that run a skill in an assistant
tools/                                       build, package, install-test and check scripts
```

### Maintenance

Run after any change:

```
python sources/xnm-ux-writing/build.py     # only if the UX writing sources changed
python tools/sync_skills.py                # text shared by all skills
python tools/build_universal.py            # SKILLS.md and bundles/
python tools/check_repo.py                 # must end with ALL PASSED
python tools/install_test.py               # optional: installs everything in Claude Code and Codex, in throw-away profiles
```

### Packages and releases

`plugins/` is the only source. `python tools/build_packages.py` writes one archive per plugin and platform to `dist/`, which is not committed; new and changed skills are picked up by themselves. Every push to `main` builds and checks the archives.

Versions have three numbers, such as `1.0.1`. `python tools/set_version.py 1.0.2 "What changed."` writes the number to `VERSION`, to every `plugin.json` and to `CHANGELOG.md`. Once that is on `main`, the workflow publishes release `v1.0.2` with the archives. Claude and Codex follow the commits of `main` and need no new number; people who installed an archive do.

Two conventions keep the library consistent. Industry knowledge belongs in that industry's plugin, never in a general skill. Text shared by all skills is generated from `tools/sync_skills.py` and is never edited by hand.

## Feedback

The library accepts **issues only**. Report a problem, a wrong reference or a gap through [issues](https://github.com/xuannm/product-design-skills/issues).

Pull requests and forks are not accepted: the library is maintained by its author alone, and its license does not allow modified versions to be distributed.

## License

[CC BY-ND 4.0](LICENSE). You may use the skills and share unmodified copies with credit to the author. You may not distribute modified versions, including translations, adapted skills or additional packs built on this library. You may write a pack for use inside your own organisation; see [industry packs](docs/industry-packs.md).

## Author

Created by xuannm with Claude and ChatGPT as AI assistants for drafting, review and editing.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
