# XNM Design Intelligence

Expert design skills for your AI assistant. **Product Design Skills** · [Globalization Skills](https://github.com/xuannm/globalization-skills)

## Product Design Skills

Your AI assistant works like an experienced product designer: it reviews screens, draws flows, finds missing cases, reads interviews, writes specifications and more. You say what you need, it chooses how.

**114 skills in 1 plugin.** For designers, product managers, researchers and developers. Any product, any language. You do not have to learn the skills.

[How to call it](#how-to-call-it) · [How it works](#how-it-works) · [Example](#see-it-on-a-real-task) · [Why it works this way](#why-it-works-this-way) · [Install](#getting-started) · [Start here](#start-here) · [What you can ask](#what-you-can-ask) · [What is inside](#what-is-inside) · [Problems](#when-something-goes-wrong) · [All skills](SKILLS.md) · [Latest release](https://github.com/xuannm/product-design-skills/releases/latest)

## How to call it

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/pictures/call-it-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="docs/pictures/call-it-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/pictures/call-it-dark.svg">
  <img src="docs/pictures/call-it.svg" alt="The same request in three apps. Claude: /xnm, then “Review this screen and tell me what to fix first.” ChatGPT: @xnm, then the same sentence. Codex: $xnm, then the same sentence.">
</picture>

One name, **`xnm`**, then your request in your own words and any language. In Claude, type **`/xnm`** and choose `xnm` from the list; its full name there is `/xnm-product-design:xnm`. In ChatGPT it is **`@xnm`**, in Codex **`$xnm`**.

Attach the screen as a picture or a Figma link. Not installed yet? [Getting started](#getting-started). More to try: [Start here](#start-here).

## How it works

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/pictures/how-it-works-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="docs/pictures/how-it-works-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/pictures/how-it-works-dark.svg">
  <img src="docs/pictures/how-it-works.svg" alt="The sentence “Guests give up when they pay for a room. What do we repair first?” is read in four parts: the question, the field, the result and the material. xnm chooses xnm-conversion-review and xnm-travel-pack, leaves two other skills for later or out, and gives one list, the worst first. You decide.">
</picture>

It reads what you mean, not single words, and takes the fewest skills that give the result. For something new it proposes the steps first and waits for your yes.

### Skills that work together

A larger job goes through several skills. Here from requirements to something people can try:

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/pictures/together-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="docs/pictures/together-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/pictures/together-dark.svg">
  <img src="docs/pictures/together.svg" alt="Five skills in a row, from requirements to flow, prototype, forgotten cases and review. Each takes what the last one made; what does not hold in the review goes back to the prototype.">
</picture>

You can stop or turn at any point. A small, clear request goes straight to one skill.

## See it on a real task

**One sentence:** "Review this screen and tell me what to fix first." The product, a rental for small boats, is invented.

<a href="docs/examples/case-sign-up/README.md"><img src="docs/pictures/case-sign-up.svg" width="100%" alt="Before: a sign-up form with four faint fields, a red field without words, a ticked box and two pale buttons. After: the page of Skerry, a boat rental, with two labelled fields, the error “Add 3 more characters. 5 of 8 so far.”, an empty box and one strong button. Done: “Your account is ready”, with email, offers off, and “Find a boat”."></a>

| | |
| --- | --- |
| **First design** | Four fields without labels, a box already ticked, two buttons that look the same |
| **What the AI found** | Consent nobody gave (1), an error that explains nothing (2), a main button that looks switched off: contrast 1.8:1, needed 4.5:1 (3) |
| **What was decided** | Ask only for email and password. Offers only by choice. No "Reset". The button stays active and says what it does. The phone number is asked at the first booking |
| **After** | Two fields instead of four, contrast 5.2:1, an error that says how to repair it, and a next step when it is done. Checked again in a browser |
| **Still for people** | Legal looks at the consent, the team at the password rule, and a test with users shows whether more people finish. Nobody has measured that yet |

[Read the whole case](docs/examples/case-sign-up/README.md), with what was turned down and why, and the new screen to try.

## Why it works this way

**It looks first, then asks.** Most of what a designer would ask can be found out. So you answer only what nobody else can know.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/pictures/research-first-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="docs/pictures/research-first-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/pictures/research-first-dark.svg">
  <img src="docs/pictures/research-first.svg" alt="You say one sentence. xnm looks how others solve it, proposes a brief with reasons and asks one to four questions. After a few clicks from you it goes on step by step.">
</picture>

**Every finding can be checked,** and **who made a design does not judge it.** [The method in pictures](docs/method.md) shows both, and why.

## Getting started

Install one plugin, `xnm-product-design`. It holds everything.

### Claude app: web and desktop

1. Open **Customize** → **Plugins**.
2. Select **Add** → **Add marketplace** → **Add from a repository**.
3. Paste `https://github.com/xuannm/product-design-skills`.
4. Install `xnm-product-design`.
5. **Start a new chat.** The skills are not in chats that were already open.

### Another app

Open the one you use:

<details>
<summary><b>Claude Code</b></summary>

```
/plugin marketplace add xuannm/product-design-skills
/plugin install xnm-product-design@product-design-skills
```

Then `/reload-plugins`, or start Claude Code again.

</details>

<details>
<summary><b>ChatGPT</b></summary>

1. Download `xnm-product-design-chatgpt.zip` from the [latest release](https://github.com/xuannm/product-design-skills/releases/latest). Do not unpack it.
2. Open **Plugins** → **Add** → **Upload plugin** and choose the file.

**For a whole workspace,** an admin opens **Admin console** → **Plugins** → **Add** → **Import marketplace** and enters `https://github.com/xuannm/product-design-skills`.

What you see depends on your plan and role.

</details>

<details>
<summary><b>Codex</b></summary>

```
codex plugin marketplace add xuannm/product-design-skills
codex plugin add xnm-product-design@product-design-skills
```

</details>

<details>
<summary><b>GitHub Copilot, VS Code, Cursor, Gemini CLI</b></summary>

**GitHub Copilot CLI**

```
copilot plugin marketplace add xuannm/product-design-skills
copilot plugin install xnm-product-design@product-design-skills
```

**VS Code:** open the Command Palette, choose **Chat: Install Plugin from Source** and enter `https://github.com/xuannm/product-design-skills`.

**Cursor,** with [Node.js](https://nodejs.org) installed:

```
npx skills add xuannm/product-design-skills --skill '*' -a cursor -g
```

**Gemini CLI**

```
gemini skills install https://github.com/xuannm/product-design-skills --path plugins/process/xnm-product-design/skills
```

The three commands were tried on 31 December 2026 and brought in every skill. The way through VS Code comes from its documentation and was not tried.

</details>

<details>
<summary><b>Gemini app, and assistants that take one skill</b></summary>

1. Download `xnm-product-design-gemini.zip` from the [latest release](https://github.com/xuannm/product-design-skills/releases/latest). Do not unpack it.
2. Open [gemini.google.com](https://gemini.google.com) on a computer. On the page **Skills** choose **Create** → **Upload**, pick the file, then **Create**.
3. Start a new chat and say what you need. The skill can also be picked with `/`.

The whole library is one skill here, because Gemini takes one skill in an upload. Most scripts are left out: what they would have checked is reported as not checked. Skills that need a connection to Figma, a browser to steer or a developer's computer are not in it.

For the assistant of your organisation: if it takes a skill with a `SKILL.md`, give it the same file. If it takes only documents, unpack the file, add its contents as knowledge, and put the text of `SKILL.md` into the instructions.

</details>

<details>
<summary><b>Any other assistant, or no way to install</b></summary>

Attach a file from [`bundles/`](bundles) to your chat. Each file is one complete skill. An assistant that can open repositories finds its instructions in [AGENTS.md](AGENTS.md).

</details>

<details>
<summary><b>Claude app, from a downloaded file</b></summary>

Download `xnm-product-design-claude.zip` from the [latest release](https://github.com/xuannm/product-design-skills/releases/latest), then **Plugins** → **Add** → **Upload plugin**.

</details>

### Get the newest version

| App | Do this |
| --- | --- |
| Claude app | **Plugins** → menu of the marketplace → **Check for updates**, or turn on **Sync automatically**. Then start a new chat |
| Claude Code | `/plugin marketplace update product-design-skills`, then `/reload-plugins` |
| ChatGPT | Open the plugin → **Upload new version**. In a workspace the admin selects **Sync now** |
| Codex | `codex plugin marketplace upgrade product-design-skills` |
| Installed from a file | Download the new file and upload it again |

**To get new releases by themselves,** turn this on once:

- **Claude app:** **Customize** → **Plugins** → menu of the marketplace → **Sync automatically**.
- **Claude Code:** type `/plugin`, open **Marketplaces**, choose `product-design-skills` and turn on auto-update. It is off until you do. A new release is then fetched after you start a session; `/reload-plugins` loads it at once.

**Which version do I have?** In Claude Code, run `claude plugin list` in your terminal and compare with the [latest release](https://github.com/xuannm/product-design-skills/releases/latest).

## Start here

You need to remember one name: **`xnm`**. Call it, say what you need, and attach your material.

| App | Type this, then your request |
| --- | --- |
| Claude app, Claude Code | `/xnm`, then choose `xnm` (full name: `/xnm-product-design:xnm`) |
| ChatGPT | `@`, then choose `xnm` |
| Codex | `$xnm` |

**Try it now.** Copy one line, and put the command of your app in front:

- "Review this interface and tell me what to fix first."
- "Create a user flow for signing up."
- "Which cases did I forget in this flow?"

The same in Vietnamese, or in any other language:

- **Vietnamese:** "Trang thanh toán này rối quá, sửa chỗ nào trước?"
- **Vietnamese:** "Luồng đăng nhập này mình còn quên trường hợp nào?"

**What happens then**

1. `xnm` reads your request and your files, and chooses the right skill. You do not have to know which one.
2. For something new it first looks up how others solve it, shows you what it found with sources, and proposes a brief with reasons. Then it asks the few things only you know, with choices to click where the app offers that: whether the proposal fits, what is fixed, what you want to get. It waits for your answer, then advises the steps and lets you confirm them, and stops again where a choice is yours. A small or clear job starts at once. In a hurry? Say "just draw it" and it names its assumptions instead.
3. You get the result, and one suggestion for the next step. Send that sentence back to go on.

Nothing to ask yet? Send `xnm` alone and you get a short menu.

## What you can ask

Find the line that looks like your situation. Say it in your own words, or use the command.

| You have | You get | Say, for example | Command |
| --- | --- | --- | --- |
| A rough idea or a goal | The topic led to its end, step by step | "We want guests to rebook without calling us. Take me through it." | `xnm` |
| A topic to understand | Research in full, with a recommendation | "How do others let people split a bill, and what do users complain about?" | `xnm-research` |
| One thing that others do too | Their pictures and documents collected, or compared | "Collect how ticket apps show a delayed train, pictures and help pages." | `xnm-benchmark` |
| An agreed concept | The design system and all screens | "Here is the concept. Build the system and the screens from it." | `xnm-build-from-concept` |
| Several designs, or a task | Three ways compared, and a test plan | "Make three versions of the booking page and tell me how to test them." | `xnm-compare-designs` |
| Comments or feedback on a topic | The next version, and what changed | "Here are the notes of the meeting. Make version 2." | `xnm-continue-topic` |
| Work that others have to agree to | Slides to align and decide | "I meet the engineers on Monday. Prepare the slides." | `xnm-prepare-presentation` |
| A member's design, or the whole product | A verdict with remarks, or ideas to improve | "A colleague handed this in. What do I answer?" | `xnm-review` |
| Menus nobody finds their way in | A better structure | "Nobody finds the invoices. Look at our menu." | `xnm-review` |
| Feedback from customers | Solutions, or answers with reasons | "Forty customers wrote. What do we solve, what do we turn down?" | `xnm-feedback` |
| A technical document | What the design has to do, and questions for the engineers | "Read this interface document. What does it mean for the screens?" | `xnm-read-technical-documents` |
| A finished design | The official UX and UI documents | "These screens are agreed. Write the documents." | `xnm-write-design-documents` |
| Issues in a design or a released document | The corrections, with the places marked | "Here are 18 issues from the test. Correct them and show what changed." | `xnm-fix-issues` |
| A change request | An answer to send, what it touches, then the change | "Sales asks for a second delivery address. What do we answer?" | `xnm-change-request` |
| A baseline that is due | Ready or not, what goes in, and the list of changes | "We freeze the design on Friday. What is missing?" | `xnm-prepare-baseline` |
| A build, videos or notes of a test | Scenarios for the UAT, or its report | "Here are the videos of Thursday's test. Write the report." | `xnm-uat` |
| Findings, issues and topics | A plan for the team, or its state | "Make the plan for March from these findings." | `xnm-plan-team-work` |
| A design system in use | Doubles, gaps, and what a change touches | "We have four kinds of switch. Clean this up." | `xnm-manage-design-system` |
| Anything else | The right start | "Here is what I have. What now?" | `xnm` |

In Claude the full command is `/xnm-product-design:` and the name in the last column. In other apps say the sentence.

**To send to your team:** the [quick guide](docs/quick-guide.md) shows the same on one page.

## Get a better answer

- **Attach the real thing:** a screenshot, a Figma link, a document, your notes.
- **Say what you want at the end:** "a list for the developers", "half a page for my manager".
- **Say what is settled:** "the layout is fixed", "comments only, do not change the file".
- **Say how deep, if you want to decide it:** otherwise you get three choices to click, quick, standard or deep, with what each gives and leaves out, and one is advised. "Only the three biggest problems", "the normal extent" or "as thorough as you can" settles it.
- **Go on in the same chat:** "shorter", "now the error state", "take option 2".

## When something goes wrong

| You see | Do this |
| --- | --- |
| `xnm` is not in the list | Start a new chat. In Claude Code type `/reload-plugins` |
| The answer looks like any other answer | Begin with the command of your app. Without it the assistant decides by itself whether it uses the skills |
| Fewer skills in the menu than you expected | That is right: Claude Code lists `xnm` and the commands. The others are used when they are needed. To ask for one, write its name in your sentence |
| It did something else than you meant | Say what you wanted instead. To see why it chose so, ask "How did you choose?" |
| It cannot open your link | Attach a picture or an export |

Still stuck? [Open an issue](https://github.com/xuannm/product-design-skills/issues) with your sentence and what you expected. Leave out confidential content.

## What is inside

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/pictures/inside-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="docs/pictures/inside-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/pictures/inside-dark.svg">
  <img src="docs/pictures/inside.svg" alt="xnm is the one entry. Behind it stand skills to understand, shape, write and check. Knowledge of a field, such as fintech or health, joins when needed. Globalization Skills can be added.">
</picture>

One plugin holds the general skills and all packs. A pack adds what its field needs: users, rules, typical mistakes. Dashed means only when your request needs it. The two libraries work alone; with both installed they share a job and give one answer.

## More you can ask

| You have | You get | Say, for example |
| --- | --- | --- |
| A place where people watch, decide and are interrupted | What they must know for each decision, what disturbs them, how they find back; what is predicted stays apart from what was measured | "In our control room for water pumps, alarms come in bunches. What should be seen first?" |
| A process with several parties | A BPMN drawing walked for dead ends and for two who wait for each other, also as a `.bpmn` file for other tools | "Draw how our library borrows a book from another library. We need the file too." |
| A product that needs pictures | What they say and promise, directions for a photographer, one manner several people can draw in | "Which pictures suit an app for choirs, and what should they not promise?" |
| A layout for one size | What stays, moves or changes on other windows and with large text | "Our planner works on a laptop. What happens on a phone and on a foldable?" |
| A hard choice about the product | What sets it apart, what is given up, what one customer brings, what would have to be true | "What can our recipe service give up to be clearly better at one thing?" |

## More you can do

| Topic | Guide |
| --- | --- |
| How it works and why, in pictures | [The method](docs/method.md) |
| What each skill is at heart, on which theory it stands, and why the library is built like this | [The lectures](docs/skills/README.md) |
| How to ask, with many examples | [Asking in plain words](docs/asking.md) |
| A job of several steps, from a brief to the handover | [Workflows](docs/workflows/README.md), [for designers](docs/workflows/designer-guide.md), [for design leads](docs/workflows/lead-guide.md) |
| A first review, shown in full | [Example](docs/examples/first-review/README.md) |
| Prototypes, and checking a page in a browser, also against your own colours, sizes and distances | [Prototypes](docs/prototypes.md), [browser check](docs/browser-check.md) |
| Work in Figma, design systems | [Figma](docs/figma.md), [design systems](docs/design-system.md) |
| A look of its own | [Visual quality](docs/visual-quality.md) |
| States and everyday behaviour | [States](docs/states.md), [daily software](docs/practice.md) |
| Research, benchmark, strategy | [Research](docs/research.md), [benchmark](docs/benchmark.md), [strategy](docs/strategy.md) |
| Texts in the voice of your brand | [Brand voice](docs/brand-voice.md) |
| Technical limits; design against build | [Technical context](docs/technical-context.md), [build check](docs/build-check.md) |
| Texts in several languages | [Translation](docs/localization.md), an optional library |
| Something is not available | [When something is missing](docs/missing.md) |

Looking for one skill? [SKILLS.md](SKILLS.md) lists all of them, and `xnm find <what you need>` finds the fitting ones.

### Your industry

Knowledge of a field is added when your request makes the field clear. To be sure, add its flag, for example `--fintech`.

| Field | Flag |
| --- | --- |
| SaaS, B2B | `--saas` |
| Fintech | `--fintech` |
| E-commerce | `--ecommerce` |
| Health | `--health` |
| Travel, hotels, tickets | `--travel` |
| Rides, delivery, fleets | `--mobility` |
| Homes: buying, renting, living in a building | `--property` |
| Smart home | `--smart-home` |
| Robots and drones | `--robotics` |
| Privacy | `--privacy` |
| Legal | `--legal` |

More: [industry packs](docs/industry-packs.md).

## Requirements

Most requests need nothing but the plugin. Some need more:

| You need | For |
| --- | --- |
| Web search | Research and benchmarks |
| Figma connection (Figma MCP server) | Reading and writing designs |
| Python | Skills with scripts, Word and Excel files |

## Good to know

- Nothing is written to your design file, spreadsheet or tracker without your approval.
- Confirm numbers quoted from standards and laws against the current document.
- Legal and compliance points are risks for a specialist to check, not legal advice.

## Licence

[CC BY-ND 4.0](LICENSE): use and share it unchanged, with credit to xuannm. Pull requests are not accepted. [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Changelog](CHANGELOG.md)

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
