# Product Design Skills

AI agent skills for the whole product design process: research, strategy, design, UX writing, specification and review. For any AI assistant and any industry.

**109 skills in 1 plugin** · [Quick guide](docs/quick-guide.md) · [Skill catalogue](SKILLS.md) · [Asking in plain words](docs/asking.md) · [Workflows](docs/workflows/README.md) · [Latest release](https://github.com/xuannm/product-design-skills/releases/latest)

## Getting started

Install one plugin, `xnm-product-design`. It holds everything.

### Claude app: web and desktop

1. Open **Customize** → **Plugins**.
2. Select **Add** → **Add marketplace** → **Add from a repository**.
3. Enter `https://github.com/xuannm/product-design-skills`.
4. Install `xnm-product-design` and start a new chat.

**Update:** in **Plugins**, open the menu of the marketplace and select **Check for updates**, or turn on **Sync automatically**. Then start a new chat.

**From an archive:** download `xnm-product-design-claude.zip` from the [latest release](https://github.com/xuannm/product-design-skills/releases/latest), then **Plugins** → **Add** → **Upload plugin**. To update, upload the new archive.

### Claude Code

```
/plugin marketplace add xuannm/product-design-skills
/plugin install xnm-product-design@product-design-skills
```

**Update:** `/plugin marketplace update product-design-skills`, then `/reload-plugins`.

### ChatGPT

- **Workspace admin:** **Admin console** → **Plugins** → **Add** → **Import marketplace**, then enter `https://github.com/xuannm/product-design-skills`. **Sync now** fetches updates at once.
- **From an archive:** download `xnm-product-design-chatgpt.zip` from the [latest release](https://github.com/xuannm/product-design-skills/releases/latest) and upload it, without unpacking, under **Plugins** → **Add** → **Upload plugin**. To update, open the plugin and select **Upload new version**.

What you see depends on your plan and role.

### Codex

```
codex plugin marketplace add xuannm/product-design-skills
codex plugin add xnm-product-design@product-design-skills
```

**Update:** `codex plugin marketplace upgrade product-design-skills`.

### Other assistants

- **With access to repositories:** point the assistant at this one. [AGENTS.md](AGENTS.md) tells it what to do.
- **Any chat:** attach a file from [`bundles/`](bundles). Each file is one complete skill.

## Start here

Attach your material and say what you need, in any language. To be sure that the library is used, start with `$xnm`:

- `$xnm Review this interface.`
- `$xnm Create a user flow for signing up.`
- `$xnm Build a design system from this concept.`
- **Vietnamese:** "Luồng đăng nhập này mình còn quên trường hợp nào?"
- **Vietnamese:** "Trang thanh toán này rối quá, sửa chỗ nào trước?"

| Where | How to call it |
| --- | --- |
| Claude app, Claude Code | `/xnm-product-design:xnm` |
| ChatGPT | `@`, then choose the plugin or `xnm` |
| Codex | `$`, then choose `xnm` |

`xnm` alone shows a menu. `xnm list` shows all skills, `xnm find <query>` finds the fitting ones.

## What you can ask

| You want to | Say | Guide |
| --- | --- | --- |
| Know what to fix on a screen | "Review this screen and tell me what to fix first." | [Example](docs/examples/first-review/README.md) |
| Find forgotten cases | "Which cases did I forget in this flow?" | [States](docs/states.md) |
| Get a prototype | "Make a prototype from this." | [Prototypes](docs/prototypes.md) |
| Check a page in a browser | "Open this and check it at phone size." | [Browser check](docs/browser-check.md) |
| Work in Figma | "Put these three screens into Figma." | [Figma](docs/figma.md) |
| Give an interface its own look | "Find us a look." | [Visual quality](docs/visual-quality.md) |
| Make or repair a design system | "Make a design system from this screen." | [Design systems](docs/design-system.md) |
| Compare design and build | "Design and build, what is different?" | [Build check](docs/build-check.md) |
| Write in the voice of your brand | "Read our voice file and rewrite the onboarding." | [Brand voice](docs/brand-voice.md) |
| Learn from research | "What did we learn from these interviews?" | [Research](docs/research.md) |
| Compare with competitors | "Here is our page and three others. Where are we behind?" | [Benchmark](docs/benchmark.md) |
| Decide the direction | "What would make people come to us?" | [Strategy](docs/strategy.md) |
| Settle everyday behaviour | "They have just saved. What do they see now?" | [Daily software](docs/practice.md) |
| Design within technical limits | "This is what the backend can do. Which screens follow?" | [Technical context](docs/technical-context.md) |
| Carry a job through several steps | What you have, and what you want at the end | [Workflows](docs/workflows/README.md) |

New to it? Read the [guide for designers](docs/workflows/designer-guide.md) or the [guide for design leads](docs/workflows/lead-guide.md). Something not available? See [when something is missing](docs/missing.md).

### Commands

| Command | Does |
| --- | --- |
| `/xnm-product-design:xnm-start-design` | Plans the design work for a goal |
| `/xnm-product-design:xnm-new-feature` | Carries one feature step by step to a prototype to try in the browser or on a phone |
| `/xnm-product-design:xnm-compare-competitors` | Shows how other products solve it |
| `/xnm-product-design:xnm-draw-flow` | Works out and draws a flow |
| `/xnm-product-design:xnm-review-screen` | Reviews a screen |
| `/xnm-product-design:xnm-find-edge-cases` | Finds missing cases and error states |
| `/xnm-product-design:xnm-write-spec` | Writes the specification of a design |
| `/xnm-product-design:xnm-before-handover` | Checks a design before it goes to developers |
| `/xnm-product-design:xnm-prepare-study` | Makes the Word and Excel files for a study |
| `/xnm-product-design:xnm-learn-from-interviews` | Turns interview notes into findings |

In Claude Code the menu shows `xnm` and these commands. Claude uses the other skills by itself; to ask for one, name it in your sentence.

## Skills

| Area | For |
| --- | --- |
| Research | Interviews, surveys, tests, analysis, metrics, benchmarks |
| Strategy | Direction, roadmap, priorities |
| Analysis | Requirements, processes, business rules, models |
| Design | Ideas, prototypes, structure, content, work in Figma |
| Interaction design | Flows, forms, onboarding, states, motion, notifications |
| UI design | Look, layout, type, colour, icons, charts |
| Design system | Tokens, components, patterns, governance |
| UX writing | Writing and reviewing interface texts |
| Specification | Specs, use cases, traceability, decisions, release notes |
| Review | Apps, sites, accessibility, visual design, conversion, build |

Every skill with its description: [catalogue](SKILLS.md).

### Industry and topic packs

Knowledge of a field is added when your request makes the field clear, or when you add its flag.

| Field | Flag |
| --- | --- |
| SaaS, B2B | `--saas` |
| Fintech | `--fintech` |
| E-commerce | `--ecommerce` |
| Health | `--health` |
| Privacy | `--privacy` |
| Legal | `--legal` |

More: [industry packs](docs/industry-packs.md).

### Translation

To translate and check texts in several languages, add [globalization-skills](docs/localization.md). It is optional.

## Requirements

| You need | For |
| --- | --- |
| Web search | Research and benchmarks |
| Figma connection (Figma MCP server) | Reading and writing designs |
| Python | Skills with scripts, Word and Excel files |

## Good to know

- Nothing is written to your design file, spreadsheet or tracker without your approval.
- Confirm numbers quoted from standards and laws against the current document.
- Legal and compliance points are risks for a specialist to check, not legal advice.

## Help and licence

Questions and faults: [open an issue](https://github.com/xuannm/product-design-skills/issues). Pull requests are not accepted.

[CC BY-ND 4.0](LICENSE): use and share it unchanged, with credit to xuannm. [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Changelog](CHANGELOG.md)

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
