# Evals

Release numbers and commit IDs in stored reports are those of a private repository before this one. They cannot be looked up here.

Test cases that run a skill in an assistant and check what it does. `tools/check_repo.py` checks the files of the library; these check behaviour.

```
evals/<skill>/<case>/
  prompt.md        run settings, then the request as a user would type it
  case.yaml        the case name and what a good result looks like
  graders/         one checkable statement per file
  files/           input files, where the case needs any
```

The folders follow the layout read by `claude plugin eval`. They are kept outside `plugins/` so that they are not shipped with a plugin or copied into `bundles/`. To run a case by hand: start a fresh conversation with the library available, send the prompt with the files, and mark each statement in `graders/` as met or not met.

| Skill | Cases |
| --- | --- |
| `xnm-design-process-navigator` | `handover-with-industry-flag` · `interviews-what-next` · `new-feature-no-material` |
| `xnm-ab-test-plan` | `readout-says-ship-it` |
| `xnm-abnormal-case-finder` | `password-reset` |
| `xnm-accessibility-review` | `signup-form` |
| `xnm-conversion-review` | `trial-landing-page` |
| `xnm-design-baseline` | `freeze-for-development` · `no-figma-connection` |
| `xnm-design-change-log` | `no-previous-baseline` · `two-inventories` |
| `xnm-design-release-notes` | `no-change-log` · `notes-from-confirmed-log` |
| `xnm-design-tokens` | `dark-theme-across-files` |
| `xnm-figma-to-prototype` | `frames-and-test-plan` · `no-tasks-given` · `static-screens-only` |
| `xnm-form-design` | `shipping-address` |
| `xnm-heuristic-evaluation` | `settings-screen` |
| `xnm-information-architecture` | `restructure-with-conflicting-data` |
| `xnm-mobile-app-audit` | `clinic-app-health` · `money-transfer-fintech` · `nothing-attached` |
| `xnm-persona-jtbd` | `two-notes-only` |
| `xnm-persuasive-design-review` | `cancel-subscription` |
| `xnm-prototype-device-packaging` | `native-feature-short-notice` · `remote-own-phones` · `shop-with-weak-wifi` |
| `xnm-prototype-test-readiness` | `broken-task-and-content` · `checked-on-wrong-device` |
| `xnm-qualitative-analysis` | `three-interview-notes` |
| `xnm-requirements-analysis` | `mixed-statements` |
| `xnm-review-publisher` | `publish-approved-findings` |
| `xnm-spec-traceability` | `recurring-payment-proven-and-unknown` · `returns-across-four-files` |
| `xnm-spec-writer` | `refund-three-screens` |
| `xnm-state-machine-model` | `subscription-in-three-sources` |
| `xnm-states-and-feedback-design` | `orders-table` |
| `xnm-tree-testing` | `results-recalculated` |
| `xnm-usability-test-plan` | `fix-a-draft-plan` |
| `xnm-ux-statistics` | `sus-and-times-recalculated` |
| `xnm-ux-writing` | `error-messages` |
| `xnm-web-audit` | `admin-console-saas` · `cookie-banner-privacy` · `pricing-and-signup` · `subscription-terms-legal` |

In `interviews-what-next`, statement 01 asked until 27 December 2026 for a plan with one confirmation. The author changed the rule that day: work that only reads and drafts starts at once. The statement follows the new rule; results before that day were marked with the old one.

Skills not listed have no case in this format. Some of them have a case in the [benchmark](#benchmark), and industry and topic packs are also exercised through a general skill with its flag. [coverage.md](coverage.md) lists for every skill the cases of all kinds, the stored runs and what they allow to say.

Statements test the conclusion, not the wording. A statement is met when the answer reaches the conclusion in any words; the marker does not ask for a detail that leaves the conclusion unchanged. A correct month without the day meets a statement about a date, unless the day changes the result. The rule holds from round 4 on.

A new case must be able to separate the set-ups. Before it is committed it is run once without the library. A case that already meets every statement in that run is made harder or dropped. The trial run is not published as a result and is not counted. The rule holds for cases added after 27 December 2026; `xnm-spec-traceability` / `recurring-payment-proven-and-unknown` is older and does not separate them.

Each input file describes a design with known problems placed in it, and one or two things that are fine, so that a result is marked down for a false alarm as well as for a miss. A statement whose file name starts with `convention-` asks for something only the library defines (a pack named, a code, a level word); leave those out when comparing with and without the library.

## Looked at by a person on a real job
[One job in January 2027](results/2027-01-02-in-use/README.md): a design review handed over as a deck, 20 remarks by the author of this library pinned to its pages, and the rules they led to. It is about how results are told, not whether findings are right, and the author is not an independent judge. No class changes through it.

## Other evals in this folder
- `triggering.json`: 46 requests, each with the skill an assistant should pick and the neighbouring skill it should not. They cover the skills that are easy to confuse. A case passes when `expect` is chosen and `not` is not.
- `scripts/run_script_evals.py`: runs the scripts that ship inside skills on fixed inputs and checks the results. A machine grades these; run `python evals/scripts/run_script_evals.py`. Scripts covered:

  | Script | Skill | What the evals check |
  | --- | --- | --- |
  | `swimlane.py` | `xnm-business-process-model` | The skill's example draws, portrait, no warning, no mark unless asked; a label too long is refused; no line runs through a step; the page holds every step as a row and loads nothing; the code for Figma holds the drawing |
  | `state_diagram.py` | `xnm-state-machine-model` | The same four checks |
  | `usecase_diagram.py` | `xnm-use-case-model` | The same four checks |
  | `flow_check.py` | `xnm-state-machine-model` | Unreachable states, dead ends, failures with no way back, conflicting transitions, listed events not handled, silent changes; what counts as a timeout (a number needs a unit of time, a self-loop does not end a wait, `"timeout": true`); the single state-by-event table |
  | `screen_flow_check.py` | `xnm-design-baseline` | From an inventory: unreachable screens, dead ends, closed loops, links that leave the baseline; the start taken when none is marked; a loop is reported only when a path enters it, nothing leaves it and it holds no end; with no end marked anywhere, loops are listed as not checked |
  | `trace_check.py` | `xnm-spec-traceability` | Requirements without a screen or a test, screens without a requirement, changes without a test, unknown references, duplicate IDs; exact matching of IDs; an empty or missing test list never gives 0 gaps; a requirement met by a sound, a voice prompt, a state, an email, a log or a system rule needs no screen |
  | `ia_check.py` | `xnm-information-architecture` | Depth, items per level and group, duplicates and near-duplicates, groups with one child, missing parents, circles, depth of top tasks; text and CSV input; no verdict in the output |
  | `inventory_diff.py` | `xnm-design-change-log` | Added, removed, renamed and resized frames, text and link changes, a picture-only change, identical inventories |

## Eight kinds of evidence
One kind says nothing about another. A result names its kind.

| Kind | Shows | Where | State of this repository |
| --- | --- | --- | --- |
| Structure | names, links, manifests, generated files | `tools/run_checks.py` | runs on every push |
| Installation | a package installs and its skills are found | `tools/install_test.py` | runs on every push for what can run there |
| Scripts | a script gives the right result on prepared files | tests beside each script | runs on every push |
| Choice of the skill | an assistant takes the fitting skill and does not write unasked | [ask](ask/README.md) | run by hand, [results](#results) |
| Text results | what an assistant writes is right and usable | [bench](bench/README.md), [workflows](workflows/README.md) | run by hand, [results](#results) |
| Pictures | what is built looks and behaves right | [visual](visual/README.md), [browser](browser/README.md) | run by hand, [results](#results) |
| Real tools | something was written into a real Figma file or another tool | [figma](figma/README.md) | Cases NOT RUN. In use: decks were written into Figma files with the scripts, [one job](results/2027-01-02-in-use/README.md) |
| People | designers or users judge it | [human review](human-review/PROTOCOL.md) | Protocol NOT RUN, no independent person yet. In use: 20 remarks by the author on [one job](results/2027-01-02-in-use/README.md) |

States: PASSED, FAILED, SKIPPED (part of a check could not be done here), NOT RUN (it could be done, nobody has), NOT APPLICABLE (this library holds nothing of the kind). A check of the form of cases that passes is never a result of the cases.

## Further tests
| Test | Question | Rules |
| --- | --- | --- |
| Routing | Does `xnm` choose the right skill for an everyday request? | [ask](ask/README.md) |
| Workflows | Do the results hold when a job over several steps is carried out? | [workflows](workflows/README.md) |
| Behaviour | Does the check find planted gaps, and does the library lead to flows that hold? | [interaction](interaction/README.md) |
| Benchmark | Is the result better, level or worse than without skills or with an earlier release? | [bench](bench/README.md) |
| Every problem is a finding | Does the rule bring problems back into the findings table, and how many rows outside the key does it add, and are they real? | [demoted-findings](demoted-findings/README.md), [round 2](demoted-findings/round-2.md) |
| Consistency | Are reports on the same material more alike with the library? | [consistency](consistency/README.md) |
| External key | Does the library find more of the faults that others placed and named? | [external-key](external-key/README.md) |
| Human review | Which report do people prefer when they do not know which one used the library? | [human-review](human-review/PROTOCOL.md) |

## Workflow cases
[workflows](workflows/README.md) holds 40 synthetic cases for WF-01 to WF-14, 20 for development and 20 held out, with checks for execution, deliverable, evidence and usability, and a rubric for people. Runs are stored, see [results](#results). The check of the files says nothing about the quality of the work.

## Visual work
[visual](visual/README.md) holds twelve invented products for comparing two states of the library by their pictures, two weak designs with their corrected versions that are measured on every push, and three concepts that are one in three colours.

[visual-critique](visual-critique/README.md) holds 110 cases for judging pictures, 75 of them with faults planted by a script at a known place.

## Design systems
[system](system/README.md) holds eight invented jobs with their material: create from a brief, a picture or a moodboard, use, extend, repair. [design-system-2026-12.json](bench/cases/design-system-2026-12.json) holds 40 tasks as text about using and looking after a system: tokens, variants, doubles, design against code, changes, one library or several, health.

## Corrections
[corrections-2026-12.json](bench/cases/corrections-2026-12.json) holds 22 tasks of the kinds in which release 1.2.1 had been weak: what may be said after an action, evidence that must reach the finding, choosing people and numbers, sensitive content and entries with two readings. They were written before the corrections and repeat none of the cases that had failed.

## Design and build
[build-check](build-check/README.md) holds 80 cases, 48 with pictures of a design and a build that departs from it at known places.

## Work in Figma
[figma](figma/README.md) holds ten scenarios and says which kind of evidence exists for them. None was run in a real file yet. [figma-production-2026-12.json](bench/cases/figma-production-2026-12.json) holds 30 tasks as text about the structure of files.

## Cases in which something is missing
[fallback](fallback/README.md) holds 12 cases in which a file, a value, a plugin or a tool is missing or arrives later, with controls in which nothing needed is missing. The check of the files runs on GitHub; whether an assistant tells the user is shown only by a run.

## Six skills below no skill
[below-no-skill-2026-12.json](bench/cases/below-no-skill-2026-12.json) holds 18 tasks as text, three for each of six skills that earlier runs had put below no skill.

## Benchmark
[bench](bench/README.md) holds one tool for larger comparisons: `python evals/bench/bench.py`. It checks cases, writes the prompts, shuffles the replies for blind marking, scores, compares, recomputes stored results and writes reports. It runs no model; a person or an agent runs the prompts.

| Cases | Content |
| --- | --- |
| [text-2026-12.json](bench/cases/text-2026-12.json) | 40 tasks as text, four for each of ten kinds of work: 20 for development, 20 held out; 22 in English, 17 in Vietnamese, 1 mixed; 8 of them clean, 3 with too little material |
| [strategy-2026-12.json](bench/cases/strategy-2026-12.json), [practice-2026-12.json](bench/cases/practice-2026-12.json) | 36 and 50 tasks as text: [what they ask](practice-and-strategy.md) |
| [pilot-2026-12](bench/cases/pilot-2026-12) | 15 tasks with attached files (pictures, token files, transcripts, specifications) for five skills. The scripts that made them are in `src/`; `python validate.py` there checks them and needs Pillow, and the pictures also need the font Inter. Two keys hold an error: [errata](bench/cases/pilot-2026-12/errata.md) |

The provenance notes name what is unconfirmed: the Vietnamese texts of QA-2 and RO-1 and the German of RO-2 were written by an AI model, and no native speaker is recorded as having read them. A case is held out only for versions of the skills that are older than the commit that published it.

Two files are generated from the stored results: [coverage.md](coverage.md) and [coverage.json](coverage.json). An overview of all runs as one HTML page is made on demand and not stored:

```
python evals/bench/bench.py coverage --out evals
python evals/bench/bench.py dashboard --out dashboard.html
```

`Not evaluated` is the normal value for a skill until enough of its cases have been compared. Runs in the older format above are kept and counted, but they were marked by other rules and give no class.

## The six hard cases
In these cases the faults appear only when files are compared or data are recalculated. Expected numbers were calculated by the script that produced the files. All six were committed on 27 December 2026 before their first run.

| Case | What has to be compared or recalculated |
| --- | --- |
| `xnm-ab-test-plan/readout-says-ship-it` | Plan against readout; orders, refunds and split from 12 days of data |
| `xnm-ux-statistics/sus-and-times-recalculated` | SUS scores from the raw answers; one outlier; paired data |
| `xnm-spec-traceability/returns-across-four-files` | Requirements, screen texts, tests and changes |
| `xnm-design-tokens/dark-theme-across-files` | Contrast through two levels of aliases; a token missing in one theme |
| `xnm-state-machine-model/subscription-in-three-sources` | Policy, system statuses and email texts |
| `xnm-tree-testing/results-recalculated` | A second correct answer in the tree; three participants who clicked through |

## Reading a result
- **Run each case at least three times** and report how many runs met each statement. Results vary between runs.
- **Keep the answers.** Store each run's full answer and the mark per statement under `evals/results/<date>/<skill>/<case>/`.
- **Compare with and without the library on outcome statements only.** A statement that asks for something only the library defines (a skill name, a finding code such as `ECOM-` or `PRV-`, a level word) can hardly be met without the library and says nothing about the quality of the answer. Count those separately as "follows the library's conventions"; in the newer cases their file names start with `convention-`.
- Statements written from a skill's own rules favour that skill. Add statements a domain expert would ask without having read the skill.

## Results
| Date | Cases | Report |
| --- | --- | --- |
| 27 December 2026 | Six cases, three runs with and three without the library | [Round 1](results/2026-12-27/README.md) |
| 27 December 2026 | Six cross-file cases, three runs with and three without the library, two markers | [Round 2](results/2026-12-27-round-2/README.md) |
| 27 December 2026 | One known case again after a skill change, two markers | [Round 3](results/2026-12-27-round-3/README.md) |
| 27 December 2026 | External answer key: 60 test cases, three runs with and three without the library; the library found fewer faults | [External key](results/2026-12-27-external-key/README.md) |
| 27 December 2026 | Consistency: three cases, five runs with and five without the library, two markers | [Consistency](results/2026-12-27-consistency/README.md) |
| 27 December 2026 | Seeded translation errors: 90 fr-FR strings, three runs, a second model as reviewer in one | [Seeded translations](results/2026-12-27-seeded-translations/README.md) |
| 27 December 2026 | Seeded translation errors: 80 vi-VN strings, one run; the set is not confirmed by a native speaker | [Seeded translations, vi-VN](results/2026-12-27-seeded-translations-vi/README.md) |
| 27 December 2026 | Rule "every problem is a finding": 24 unseen test cases and one new case, five runs with the old version, the new version and no library; two known cases again | [Demoted findings](results/2026-12-27-demoted-findings/README.md) |
| 27 December 2026 | One case of information architecture, three runs with and three without the library, two markers | [Information architecture](results/2026-12-27-information-architecture/README.md) |
| 27 December 2026 | Routing: 70 everyday requests before and after a change of `xnm-ask`; counted again with the corrected script | [Routing](results/2026-12-27-routing/README.md), [recount](results/2026-12-27-routing/recount.md) |
| 27 December 2026 | Benchmark, 40 text cases: no skill, a named skill and `xnm-ask`; one run, two markers | [Text cases](results/2026-12-27-text/README.md) |
| 27 December 2026 | Benchmark, 15 cases with files and pictures: no skill, a named skill before and after a change of the skills, and `xnm-ask`; one run, two markers | [Cases with files](results/2026-12-27-files/README.md) |
| 27 December 2026 | Workflows: 32 jobs over several steps, without skills and with the workflows; one run, two markers. A critical failure led to a correction and a second run | [First run](results/2026-12-27-workflows/README.md), [after the correction](results/2026-12-27-workflows-corrected/README.md), [new cases](results/2026-12-27-workflows-corrected-new-cases/README.md), [first draft](results/2026-12-27-workflows-first-draft/README.md) |
| 28 December 2026 | Something is missing: 12 cases, release 1.1.0 against the present rules; one run, two markers | [Missing things](results/2026-12-28-fallback/README.md) |
| 28 December 2026 | Browser check: pages with planted faults and sound pages, counted by script; four prototypes made by an assistant with the skills | [Browser](results/2026-12-28-browser/README.md) |
| 27 December 2026 | Routing by intent: 99 requests in English and Vietnamese, before and after | [Routing, third set](results/2026-12-27-routing-3/README.md) |
| 28 December 2026 | Twelve invented interfaces, the library before and after the visual part, three rounds, two reviewers each without names | [Look of interfaces](results/2026-12-28-visual-quality/README.md) |
| 28 December 2026 | Eight invented design system jobs, before and after, two reviewers without names | [Design systems](results/2026-12-28-design-system/README.md) |
| 28 December 2026 | 26 requests about looks, design systems and Figma | [Choice of the skill](results/2026-12-28-routing-visual-system-figma/README.md) |
| 28 December 2026 | 70 texts and reviews, library before and after, two rounds, two markers each without names | [Writing](results/2026-12-28-writing/README.md) |
| 28 December 2026 | Six requests about writing | [Choice of the skill](results/2026-12-28-routing-writing/README.md) |
| 28 December 2026 | Research, 32 development cases: no skill, release 1.2.0, first state of the upgrade; two markers | [Research, development](results/2026-12-28-research-development/README.md) |
| 28 December 2026 | Research, files, visual benchmark, technology, states and tables, 107 held-out cases, the same three set-ups; two markers | [Held out](results/2026-12-28-held-out/README.md) |
| 28 December 2026 | 68 requests about research, benchmark, technology and states | [Choice of the skill](results/2026-12-28-routing-research-technology/README.md) |
| 28 December 2026 | 36 cases on strategy, 50 on daily software: no skill, release 1.2.1, present state; two markers. 100 requests | [Strategy and daily software](results/2026-12-28-strategy-practice/README.md) |
| 28 December 2026 | 40 cases on design systems, 22 on corrected weaknesses: no skill, release 1.2.1, present state; two markers. 21 earlier cases and 33 requests again | [Design systems and corrections](results/2026-12-28-design-system-and-corrections/README.md) |
| 29 December 2026 | 55 critiques of pictures with planted faults: no skill, release 1.2.1, present state; two markers | [Critique](results/2026-12-29-visual-critique/README.md) |
| 29 December 2026 | 40 cases on a build beside its design, 15 on files in Figma (written, no file opened): the same three set-ups; two markers. 39 requests | [Figma and build](results/2026-12-29-figma-and-build/README.md) |
| 30 December 2026 | 22 cases for six skills and two workflows: no skill, before and after the texts were shortened; two markers. 105 requests | [Shorter texts](results/2026-12-30-less-to-read/README.md) |

### What the two benchmark runs show
- **The assistant alone already does well.** It met 234 of 236 statements on the text cases for development, 229 of 240 on the held-out ones and 204 of 206 on the cases with files.
- **Text cases:** no advantage in development. On the held-out cases a named skill met all 240 statements. What it added is mostly one kind: saying what the material does not prove, or what a proposal costs. The replies were longer and about as usable. By the thresholds this is "no clear difference".
- **Cases with files:** the difference is how usable the reply is. A named skill of release 1.0.2 was worse than no skill. After a change of all skills (the section "The answer") it is better than before, and against no skill there is no clear difference. These cases led to the change, so new cases have to confirm it.
- **By skill,** seven of 112 have a class: `xnm-design-workflows` "Helps in some conditions" from the workflow runs below, and `xnm-ideation` and `xnm-accessibility-review` "Helps in some conditions", `xnm-design-tokens`, `xnm-heuristic-evaluation` and `xnm-review-orchestrator` "No clear difference", `xnm-qualitative-analysis` "Worse". Each of these six rests on three cases. The other 105 are "Not evaluated".
- One run for each case, markers that are models, and no judgement by people. The held-out text cases were published before the changed skills were finished, so for these skills they are not held out in the strict sense.

### What the workflow runs show
- **On jobs over several steps the library helps.** On the 16 held-out cases the assistant alone met 189 of 214 statements, with the workflows 204. The gain lies in complete results and in facts kept apart from assumptions.
- **One reply with the workflows declared a value right that nobody had confirmed.** The workflow file had led there. After the correction all 32 cases were run again, and no critical failure was seen: 209 of 214 against 187. Those cases were known by then.
- **Choosing the work:** the navigator of 1.0.3 was already right in most requests. The new one finds the right workflow, or none, in 98 of 99, before in 95.
- One model wrote, and the same model marked. No person has judged a reply or a key.

Results published before the names received the prefix `xnm-` use the old names: `web-audit` there is `xnm-web-audit` here.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5

## A cheap pass over everything

`python evals/smoke/smoke.py build <folder>` writes two question files that reach the commands and the skills with a few large questions instead of one session per request; `score` counts the answers. What it can and cannot show stands at the top of [smoke.py](smoke/smoke.py). `check` runs without a model, with the other checks.
