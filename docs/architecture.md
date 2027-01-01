# Architecture

How the library is put together, how it is used, checked and distributed. The short way in is [the method in pictures](method.md). Other diagrams stand where they explain something: [how a workflow runs](workflows/README.md#how-a-workflow-runs), [with another library](workflows/README.md#with-another-library), [prototype first](workflows/designer-guide.md#prototype-first), [from a draft to the hand-over](workflows/lead-guide.md#from-a-draft-to-the-hand-over), [what a request leads to](asking.md#what-a-request-leads-to), [follow-ups](asking.md#follow-ups) [how the research skills hang together](research.md#how-the-skills-hang-together), [from a picture to a chance](benchmark.md#from-a-picture-to-a-chance), [what makes up the technical context](technical-context.md#the-file), [where states come from](states.md#where-it-comes-from), [from a goal to a measure](strategy.md#from-a-goal-to-a-measure) and [which page is read for what](practice.md#which-page-is-read-for-what).

In every diagram a dashed line means optional: it applies only in the case the text names. Each diagram is repeated in words below it.

- [The two layers](#the-two-layers)
- [How skills are chosen](#how-skills-are-chosen)
- [Using the library across the design process](#using-the-library-across-the-design-process)
- [Inside a skill](#inside-a-skill)
- [How the libraries work together](#how-the-libraries-work-together)
- [How quality is checked](#how-quality-is-checked)
- [How the plugin is built and distributed](#how-the-plugin-is-built-and-distributed)

## The two layers

The library is one plugin with two layers: general skills hold the method, and packs hold the knowledge of a field that is added to it.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="pictures/inside-narrow-dark.svg">
  <source media="(max-width: 640px)" srcset="pictures/inside-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="pictures/inside-dark.svg">
  <img src="pictures/inside.svg" alt="xnm is the one entry. Behind it stand skills to understand, shape, write and check. Knowledge of a field, such as fintech or health, joins when needed. Globalization Skills can be added.">
</picture>

In words: the general skills follow the design process, from understanding users to the final check. Industry packs and topic packs can be added to any of them. Dashed means optional: a pack is read only when the request belongs to its field.

| Layer | Holds | Depends on |
| --- | --- | --- |
| General skills | The method. No industry knowledge | Nothing |
| Industry packs | What one field adds: users, rules, vocabulary, typical failures, law | The general skills, by name |
| Topic packs | Knowledge that cuts across fields: data privacy, legal risk | The general skills, by name |

The dependency runs one way, so an industry can be added or removed without touching a general skill. Three rules keep packs safe to combine:

1. **Every general skill responds to every pack.** A pack has detailed files for the skills it changes most and a domain brief that every other skill falls back on.
2. **Finding codes never collide.** A pack's own checks carry its tag (`FIN-PAY-01`, `PRV-CNS-01`).
3. **Each problem is reported once**, with every applicable code and the strictest level.

More: [industry packs](industry-packs.md).

## How skills are chosen

What `/xnm-product-design:xnm` does with a request:

```mermaid
flowchart TB
  ask["/xnm-product-design:xnm"] --> said{"Is there a request?"}
  said -->|"no"| tasks["Greets and shows a short menu"]
  said -->|"yes"| clear{"Is it clear, with the material it needs?"}
  clear -->|"unclear, or something new<br/>without a brief"| question["Asks what is open, a few at a time,<br/>with choices, and waits"]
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

In words: without a request you see a greeting and a menu of six lines. A clear request starts at once. Something new without a brief gets desk research and a proposal, then the few questions that are left, and nothing is designed before the answer. Another unclear request gets one question, and only when the choices lead to different work. Missing material or a missing skill is named, and the possible part is done. When no skill of the library fits, the answer says so. Dashed means optional: a pack is added when the field is clear from the product or from a flag; a workflow hands it to each of its skills.

The choice is made by the assistant from the descriptions of the skills, so it can be wrong. Say what you wanted instead, or add `--explain` to see the reasons.

- `xnm` chooses the skill for a request in plain words, and plans and runs a chain of skills for a larger goal.
- A design review is led by `xnm` as well: it asks what is wanted and chooses the skills that look; `xnm-review-summary` joins what they found. `xnm-glob` chooses for a translation project, in a [library that can be added](localization.md).
- `xnm-design-workflows` carries a job of several steps to its result, or takes it up again. `xnm` hands over to it.
- Skills that are easy to confuse name each other in their descriptions ("not for X, use Y"), so an assistant can tell them apart.

## What is read, and when
Everything an assistant reads for a job takes room from the job itself. So the library is read in layers, each only when the one before calls for it.

| Layer | Read | Holds |
| --- | --- | --- |
| Descriptions | in every conversation, as far as the app shows them | what a skill does, when to use it, its neighbours |
| `SKILL.md` | when the skill runs | the rules and steps that every job of this skill needs |
| `references/` | when a line of the skill asks for the file | what only some jobs need: long tables, one platform, one workflow, the written report, examples |
| `scripts/` | run, not read | checks and files |

- **The shortest way first.** A question gets an answer without a skill. A request that one skill clearly fits goes to that skill and past the entry. `xnm` opens its own references only for the rarer cases: something new, several goals, two readings, something missing.
- **One level of routing.** A specialist does not route again. The skill that leads loads the skill of a step when the step begins.
- **Depth is chosen by the user,** by a word or from three choices to click. Complexity, scope and risk say which one is advised, and a part with a risk is looked at closely at every depth. Room is never a reason for less depth.
- **A rule stands once.** Rules that every skill needs because it can run alone are generated into it from `tools/sync_skills.py`, so each word there counts about a hundred times.
- **What is never moved or cut to save room:** an expert rule, a threshold with its source, an exception, a rule of safety, privacy, money or law. A rule that decides whether a reference is needed stands in the skill, not in the reference.

## Using the library across the design process

One example: a new product or feature with nothing decided yet. Skills prepare the work and analyse the results; people hold the interviews and the test sessions, shown with round ends.

```mermaid
flowchart TB
  frame["Frame and prepare<br/>xnm-discovery-plan<br/>xnm-user-interviews"] --> talk(["People hold the interviews"])
  talk --> sense["Make sense of the notes<br/>xnm-qualitative-analysis<br/>xnm-research-synthesis<br/>xnm-persona-jtbd"]
  sense --> explore["Explore<br/>xnm-ideation<br/>xnm-prototype-plan"]
  explore --> plan["Plan the test<br/>xnm-usability-test-plan"]
  plan --> sessions(["People run the test sessions"])
  sessions --> screens["Design the screens<br/>xnm-interaction-flow-design<br/>xnm-states-and-feedback-design"]
  screens --> review["Review<br/>xnm-review-summary"]
  review --> specify["Specify<br/>xnm-spec-writer"]
  specify --> gaps["Find missing cases<br/>xnm-abnormal-case-finder"]
  gaps --> trace["Check coverage<br/>xnm-spec-traceability"]
```

In words: frame the problem and write an interview guide, stop for the interviews, analyse the notes, explore ideas and plan a prototype and a test, stop for the sessions, design the screens, review them, write the specification, look for missing cases and check that every requirement is covered.

This joins two of the usual chains of `xnm` with the workflow for a specification from `xnm-design-workflows`. The chains, and the goals that have a workflow, are in [chains.md](../plugins/process/xnm-product-design/skills/xnm/references/chains.md). You can start at any stage: the material you hand over decides where. One chain has at most six skills, and a longer route is shown as phases. A step whose input does not exist yet is not run, and no participant or answer is invented to fill the gap.

## Inside a skill

A skill is a folder. The assistant first sees only the description; it reads the rest when the skill is chosen.

```mermaid
flowchart TB
  description["Description in SKILL.md<br/>what it does, when, what it is not for"] --> body["Text of SKILL.md<br/>inputs, process, checks, output"]
  body -.-> references["references/<br/>details for one step"]
  body -.-> scripts["scripts/<br/>calculations, checks, drawings"]
  body --> industry["Section Industry<br/>the same in every general skill"]
  industry -.-> file["The pack's file named after the skill"]
  industry -.-> brief["The pack's domain-brief.md<br/>when it has no such file"]
  body --> result["Result in the format of the skill"]
```

In words: the description leads to the skill. Its text gives the procedure and the output format, and names files under `references/` and `scripts/` where a step needs them. The section "Industry" tells a general skill how to find an industry or topic pack.

Dashed: not every skill has references or scripts, and a pack is read only when the field is known. Scripts need an assistant that can run Python. The names of sections differ a little between skills; IDs, levels and the findings table do not ([conventions](conventions.md)).

## How the libraries work together

This library works alone. When other libraries are installed beside it, their entry skills are found in the session by their descriptions; no list of them is kept here. [One page](../plugins/process/xnm-product-design/skills/xnm/references/together.md) holds the rules, and a script checks the files:

```mermaid
flowchart TB
  user["Request"] --> lead["The entry skill that took it<br/>leads"]
  lead -->|"handoff/1"| part["Owner of a part"]
  part -->|"handoff-result/1"| lead
  lead --> answer["One answer:<br/>nothing lost, each problem once,<br/>open points with who can answer"]
```

In words: one skill leads, each part has one owner and is made once, and a part goes one step out and back. Either library can be removed without harm.

### Texts in other languages

Translation, its checks and terms in several languages live in a separate library, [globalization-skills](https://github.com/xuannm/globalization-skills), which names no other. Skills here hand a request file over and read a result file: [with it and without it](localization.md).

## How quality is checked

Two kinds of check exist. Machines check the files on every push and pull request. How well an assistant works with a skill is tested by hand.

```mermaid
flowchart TB
  push["Push or pull request"] --> job["Job check in check.yml"]
  job --> repo["tools/check_repo.py<br/>names, codes, links, packages, generated files"]
  job --> tests["Tests of the tools"]
  job --> scripts["run_script_evals.py<br/>scripts of the skills on fixed inputs"]
  job -->|"when it passes"| install["Job install<br/>tools/install_test.py"]
  subgraph manual["Started by a person"]
    cases["Cases in evals/<br/>written before the run"] --> runs["Runs in an assistant<br/>with and without the library"]
    runs --> marks["Marks per statement"]
    marks --> stored["Answers and marks<br/>in evals/results/"]
  end
  stored -.->|"may lead to a change"| push
```

In words: a push starts the job `check`, which runs the repository check, the tests of the tools and the script evals. When it passes, the job `install` installs the plugin in Claude Code and in Codex and counts the skills they find. Apart from that, a person starts runs of the cases in `evals/`, and the answers and marks are stored.

Dashed: a stored result may lead to a change; nothing forces one. No workflow runs a skill in an assistant, and no release waits for these runs or for the job `install`. A failed check does not undo a push; it is corrected by a new commit.

The stored results are mixed: better with the library in some cases, no difference in others, worse in some. In the two largest comparisons the assistant without skills already met nearly every statement. Each result is listed with its limits in [evals](../evals/README.md#results). Most skills are not evaluated: they have no case, or too few for a statement ([coverage](../evals/coverage.md)).

## How the plugin is built and distributed

`plugins/` is the only source of what is installed. It reaches people in three ways: straight from the repository, as an archive of a release, or as a single file.

```mermaid
flowchart TB
  source["sources/xnm-ux-writing/"] -->|"build.py"| plugins["plugins/"]
  plugins -->|"build_universal.py"| bundles["bundles/ and SKILLS.md"]
  bundles --> chat["Any chat assistant"]
  plugins --> main["Branch main, read as a marketplace"]
  main --> apps["Claude, Claude Code, Codex, ChatGPT workspace"]
  plugins -->|"build_packages.py"| archives["Two archives<br/>for Claude and for ChatGPT"]
  archives --> version{"Number in VERSION already released?"}
  version -->|"yes"| artifact["Kept with the workflow run only"]
  version -->|"no"| release["GitHub release with the archives"]
  release --> upload["Upload in Claude or ChatGPT"]
```

In words: the three skills for writing are built from their source, every other skill is edited in place. Assistants that read the repository follow the branch `main`; Claude Code takes a new copy from there only when the version in the manifest of the plugin has changed. The workflow `packages.yml` builds the archives and publishes a release when `VERSION` holds a new number. `bundles/` holds each skill as one file for assistants without plugins.

| Step | Automatic | By hand |
| --- | --- | --- |
| Generated files (the three skills for writing, `bundles/`, `SKILLS.md`) | The check fails when `bundles/` or `SKILLS.md` is out of date | Running the build scripts and committing the result |
| Archives | Built and validated by `packages.yml` when `plugins/`, `VERSION`, the marketplace file or the builder changes on `main` | |
| New version number | | `tools/set_version.py`, when the author decides on a release |
| Release | Published by `packages.yml` after the repository check and the build, when the number is new | |
| Update of an installed plugin | From the repository: as the assistant updates its marketplaces | From an archive: upload the new one |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
