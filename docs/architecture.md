# Architecture

How the library is put together, how it is used, checked and distributed. The [README](../README.md) shows three more diagrams: [how it works](../README.md#how-it-works), [the two layers](../README.md#architecture) and [how a skill is chosen](../README.md#how-skills-are-chosen). Others stand where they explain something: [how a workflow runs](workflows/README.md#how-a-workflow-runs), [a library for one field](workflows/README.md#with-a-library-for-one-field), [prototype first](workflows/designer-guide.md#prototype-first), [from a draft to the hand-over](workflows/lead-guide.md#from-a-draft-to-the-hand-over), [what a request leads to](asking.md#what-a-request-leads-to), [follow-ups](asking.md#follow-ups) [how the choice is tested](asking.md#how-it-is-tested), [how the research skills hang together](research.md#how-the-skills-hang-together), [from a picture to a chance](benchmark.md#from-a-picture-to-a-chance), [what makes up the technical context](technical-context.md#the-file), [where states come from](states.md#where-it-comes-from), [from a goal to a measure](strategy.md#from-a-goal-to-a-measure) and [which page is read for what](practice.md#which-page-is-read-for-what).

In every diagram a dashed line means optional: it applies only in the case the text names. Each diagram is repeated in words below it.

- [Using the library across the design process](#using-the-library-across-the-design-process)
- [Inside a skill](#inside-a-skill)
- [How the libraries work together](#how-the-libraries-work-together)
- [How quality is checked](#how-quality-is-checked)
- [How the plugin is built and distributed](#how-the-plugin-is-built-and-distributed)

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
  screens --> review["Review<br/>xnm-review-orchestrator"]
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

[HMI Design Skills](https://github.com/xuannm/HMI-design-skills) is a companion library for screens, sounds and controls inside a vehicle. It adds in-vehicle skills, workflows of its own and an automotive pack for the general skills here. This library does not need it.

```mermaid
flowchart TB
  request["Your request"] --> entry["xnm"]
  entry --> place{"Where is the product used?"}
  place -->|"on a screen in the vehicle"| vehicle["In-vehicle skill or workflow<br/>of HMI Design Skills"]
  place -->|"on a phone, on the web, in an office"| general["General skill or workflow<br/>of this library"]
  pack["Automotive pack of HMI Design Skills"] -.-> general
  vehicle --> result["One result<br/>same IDs, levels and findings table"]
  general --> result
```

In words: with both libraries installed, `xnm` decides by the place of use. A screen in the vehicle gets an in-vehicle skill, or a workflow of the companion when the job has several steps; general skills do the parts that are the same for every product. The phone app or website of a car maker gets a general skill, with the automotive pack on top. Both follow the same conventions, so their findings fit into one table.

Dashed: the pack is added only when the product belongs to a vehicle. The dependency runs one way: the companion names skills of this library, and no skill here names one of the companion. Either library can be removed without harm to the other.

### Texts in other languages

Translation, its checks and terms in several languages live in a third library, [globalization-skills](https://github.com/xuannm/globalization-skills), which names neither of the two others. Skills here hand a request file over and read a result file: [with it and without it](localization.md).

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

In words: the three skills for writing are built from their source, every other skill is edited in place. Assistants that read the repository follow the branch `main`. The workflow `packages.yml` builds the archives and publishes a release when `VERSION` holds a new number. `bundles/` holds each skill as one file for assistants without plugins.

| Step | Automatic | By hand |
| --- | --- | --- |
| Generated files (the three skills for writing, `bundles/`, `SKILLS.md`) | The check fails when `bundles/` or `SKILLS.md` is out of date | Running the build scripts and committing the result |
| Archives | Built and validated by `packages.yml` when `plugins/`, `VERSION`, the marketplace file or the builder changes on `main` | |
| New version number | | `tools/set_version.py`, when the author decides on a release |
| Release | Published by `packages.yml` after the repository check and the build, when the number is new | |
| Update of an installed plugin | From the repository: as the assistant updates its marketplaces | From an archive: upload the new one |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
