# Checks, packages and releases

For maintainers: what runs on GitHub, what each result shows, and how to run the same on a computer.

## The layers
| Layer | What is checked | Where |
| --- | --- | --- |
| Repository | Names, files, codes, manifests, links, generated sections, documentation | `tools/check_repo.py`, `tools/sync_skills.py --check` |
| Other library | Copied file formats are the ones recorded from globalization-skills; the library itself is not read | `tools/companion.py --check` |
| Skills | The scripts of the skills on prepared files | `evals/scripts/run_script_evals.py` |
| Workflows | Form, steps, results, circles, what is done when something is missing | `tools/check_workflows.py`, `tools/check_dependencies.py` |
| Routing | The requests are well formed, and stored decisions give the stored numbers | `evals/ask/check_requests.py` |
| Fallback | Cases in which something is missing are well formed | `evals/fallback/check_cases.py` |
| Browser, form | Cases for work in a browser, and whether the stored evidence of the examples still belongs to their files | `evals/browser/check_cases.py` |
| Browser, run | Pages with planted faults, sound pages, scenarios of the examples, rules of axe-core | `evals/browser/test_page_run.py`, `test_page_check.py` |
| Benchmark | Cases, stored folders, scores counted again, known misses | `evals/bench/bench.py`, `evals/workflows/check_regressions.py` |
| Native starter | The Android and the iPhone project of `xnm-native-prototype` build with the tools of the runner, start on an emulator and a simulator, and the main task on Android gives the right words for each answer. Only when that skill's scripts change. Nothing about a real phone or a signature | `.github/workflows/native.yml` |
| Pictures | Every picture of the documentation belongs to its source, and names only skills that exist. Whether it is right and looks good, a person sees | `tools/draw_pictures.py --check` |
| Lectures | `docs/skills/` has one card for every skill, with a question, its foundation and how firm it is, a limit and an example; every work named is listed in `sources.md`. Whether a card is true, a reader sees | `tools/check_skill_pages.py` |
| Figures of the lectures | They belong to their source, have a description, are shown on a page, and no text leaves its box or is crossed by a line | `tools/draw_figures.py --check` |
| Packages | Every archive for Claude, ChatGPT and the Gemini app (there the library as one skill, `tools/one_skill.py`) is valid and builds twice to the same bytes | `tools/build_packages.py` |
| Installation | The command-line tools of Claude Code and Codex install the plugins and see exactly the skills of the folders | `tools/install_test.py` |
| Kept out | Texts the author keeps out are in no file, version, commit message or pull request | `tools/check_kept_out.py`, on GitHub |
| Release | Evidence of this very commit is complete, and the archives are the checked ones | `tools/release_ready.py` |

No layer asks a model. A green run shows that the files are in order and can be installed. It does not show that an assistant picks the right skill or that its answer is good; that is measured by hand, see [evals](../evals/README.md).

## On a push and a pull request
```mermaid
flowchart TD
  P["Push or pull request"] --> C["check: tools/run_checks.py"]
  C -- "failed" --> F["Red: the table names the check"]
  C -- "passed" --> I["install: Claude Code and Codex"]
  C -- "passed" --> B["browser: pages in Chromium"]
  I --> S["Summary and evidence files"]
  B --> S
```

- A pull request gets the quick form: the marketplace and the packages. The main branch also gets a part of the library, a second installation and the upgrade from the latest release.
- One failed check does not stop the others, so one run shows everything.
- The job `browser` is the only one that installs a browser. It opens pages of this repository and no address outside. Its versions of `playwright` and `axe-core` are fixed in the workflow.

## The words for a result
| Word | Meaning |
| --- | --- |
| passed | It ran and found nothing |
| failed | It ran and found something. The run is red |
| skipped | Left out on purpose, with the reason |
| missing authorization | It needs access that nobody gave, or that has ended |
| unavailable | A tool, a checkout or an answer of GitHub was not there |
| not applicable | The question does not arise here |

Only the first word is a pass. The summary of each run shows them apart, with commit and version.

## With another library
This library works alone, and nothing here needs access to another repository. `docs/companion.json` records names, formats and shared scripts of globalization-skills; the check compares the copies here with that record. After a change there, run `python tools/companion.py ../globalization-skills`.

## A release
```mermaid
flowchart TD
  V["New number in VERSION on main"] --> B["build: archives, read back from disk"]
  B --> C["All checks for this commit"]
  C --> R["tools/release_ready.py"]
  R -- "something failed or is missing" --> X["No release"]
  R -- "ready" --> P["Publish the same archives"]
```

- Only evidence of the same commit counts. Results of another commit, of a part of the checks or of files that were not committed count as missing.
- The archives are built once. What was checked is what is published.
- A new number is set only with `tools/set_version.py`, when the author asks for a release. It reaches people who installed the plugin in Claude Code as soon as it is on `main`: let the checks pass on a branch first, then bring it to `main`, where "Packages" releases it by itself once all checks have passed again.

## On a computer
```
python tools/run_checks.py                      everything except the installation and the browser
python evals/browser/test_page_check.py         needs playwright and a browser
python tools/run_checks.py --layer routing      one layer
python tools/run_checks.py --list               all layers and commands
python tools/install_test.py --scenarios        needs claude and codex on the PATH
python tools/build_packages.py                  writes dist/
python tools/build_packages.py --verify dist    reads the archives back
```

## Texts that stay out
The job `kept-out` looks for texts the author does not want here. The list is the repository secret `KEPT_OUT`, one text a line, and is written nowhere else: do not put an entry in a file, a commit message, an issue or a pull request. The log can be read by everybody, so it says only that something was found.

- **It is red:** set the same list as the environment variable `KEPT_OUT` on a computer and run `python tools/check_kept_out.py --where`. The history is looked through too, so a new commit alone does not make it green. Ask the author before anything in the history is changed.
- **It says "NOT CHECKED":** the secret is not set, or the run belongs to a pull request from a fork, which gets no secrets. That is no pass.
- **It runs after a push.** It stops a release, not the push itself. What pictures and PDF files show is not read.

## Safety
- Every job may only read. One job, `release`, may write, and it runs only for a new version on the main branch after all checks.
- Actions are fixed to a commit; the comment behind each names the version. To update one, look up the commit of the new tag and change both.
- No checkout keeps its credentials. Every job has a time limit. A newer push to a pull request ends the older run.
- Archives are searched for credentials, development files and links out of the folder.

## When something is red
| Message | Do |
| --- | --- |
| Generated sections are not up to date | `python tools/sync_skills.py`, then `python tools/build_universal.py`, and commit |
| `... recorded ..., counted now ...` in routing | `score.py` counts differently now. If that is right, run `python evals/ask/check_requests.py --record` and explain it in the commit |
| `is gone from` in the known misses | A rule against a known miss was removed or renamed. Put it back, or name the new one in `evals/workflows/regressions.json` |
| `can be missing, but no capability declares it` | Add the skill and the step to the table in `references/missing.md` |
| `codex is not installed` on a computer | Install it, or leave the installation to GitHub |

## What is not covered
- claude.ai, Claude Desktop and ChatGPT on the web, uploads through their pages, and the rules of a workspace.
- Whether an answer is good, or whether a skill is found by an assistant.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
