# Instructions for AI agents

This repository is a library of design skills, not a software project. If a user points you here and asks for design work, use the skills instead of improvising.

## How to use the skills

1. Read `SKILLS.md`. It lists every skill with a one-line description and its path.
2. If the user states a goal and hands over material without naming a skill, start with `xnm`: its table "The shortest way" says what to do with a request, its table of owners names the skill, `references/chains.md` holds the chains for a larger goal, and `xnm-design-workflows` runs a job of several steps to its result, or resumes one. Otherwise choose the skill whose description matches the request. Descriptions say what a skill is not for and which skill to use instead: follow those pointers. If several still fit, use `xnm` to choose (or `xnm-review-orchestrator` for a review, `xnm-glob` for a writing or translation project).
3. Note the industry if the user gives one (`--fintech`, `Industry: health`, or the product described). General skills carry no industry knowledge; if a pack skill named `xnm-<industry>-pack` is available (for example `xnm-fintech-pack`), read its file named after the skill you are running and apply it on top.
4. Open that skill's `SKILL.md` and follow it as your working instructions for the task. Read the files it names under `references/` or `scripts/` when the step in hand needs them.
5. If you cannot read a skill folder, use the single-file version in `bundles/<area>/<skill>.md` (for example `bundles/review/xnm-web-audit.md`); the areas stand in `tools/areas.json`.

## What the skills assume

- Web search, for the research skills.
- A Figma connection (the Figma MCP server) for skills that read or write designs. Names such as `get_metadata` and `get_screenshot` are that server's tools; use whatever equivalent you have.
- A way to run Python, for the skills with scripts and for reading Word and Excel files.

When one of these is missing, say what you could not do. Do not guess a result, and do not report a check as passed when it did not run.

## Shared conventions

IDs, levels, the findings table and status words are the same in every skill: see `docs/conventions.md`. When you merge the output of several skills, convert levels with its table and keep the standard findings columns.

## Rules that hold in every skill

- Every finding or claim carries its evidence and a source. No source, no claim.
- Numeric thresholds quoted from standards are reference values: confirm them against the current document before treating them as criteria.
- Flag legal and compliance risks; do not conclude compliance.
- Do not write to a user's design file, spreadsheet or tracker until they have approved what will be written.

## If you are asked to change this repository

- Documentation: `README.md` is only for people who install and use the library: how to install, how to ask, what there is. No history, no comparison with earlier versions, no reasons for a change, no test results, nothing for maintainers; these belong in `CHANGELOG.md`, `docs/architecture.md`, `docs/ci.md` and `evals/`. `docs/architecture.md`, `docs/asking.md` and the pages in `docs/workflows/` explain the library with Mermaid diagrams. When names, workflows or counts change, change the text and the diagrams too; `tools/check_docs.py`, which `tools/check_repo.py` runs, finds wrong names, numbers and links, not a wrong statement. It does not draw a diagram: parse a new one with the package `mermaid` in a folder outside the repository, or look at it on GitHub.
- Pictures for readers are drawn from `docs/pictures/<name>.html` by `python tools/draw_pictures.py`, for light, dark and narrow windows: change the source, draw, and look at the result. Two or three short sentences beside a picture say why; how a skill works in detail stays in the skill. `docs/method.md` holds them all. The README inside the plugin is what a directory shows as its page: it has to be complete without its one picture.
- Example requests in the documentation and the skills are your own. Never take one from `evals/ask/` or `evals/workflows/`, not in similar words either. Vietnamese is allowed only as an example request: in a line that starts with `**Vietnamese:**`, and on the asking pages (`README.md`, `docs/asking.md`, `docs/workflows/`) also in a list.
- The library is general and stands alone. What belongs to one field lives in a pack. The only other library that a file, commit, branch, issue or pull request here may name or describe is globalization-skills. How skills work with whatever else is installed stands in `references/together.md` of `xnm`, which names none; that page, `together.py` and its test are the same in globalization-skills, apart from the last line of the page.
- Texts in other languages belong to globalization-skills, which a user can add. Skills here may name its skills and say what is done without them (`docs/localization.md`); that library names nothing of this one. Nothing here may need, read, download or install another library, in its checks neither: `docs/companion.json` is a record that `python tools/companion.py ../globalization-skills` writes. Do not bring translation methods back here.
- Nothing from a real project goes into this repository: no customer, product, screen, signal, token, log or person. Examples and cases are invented and say so. Results of work with a user stay with the user and are never committed here.
- Commands are short entry points in `plugins/process/xnm-product-design/commands/`: under 150 words, naming only skills of the plugin. They hold no method of their own and are not counted as skills. Each ends with one next step. In the menu of Claude Code stand only the entry skill and the commands: `tools/sync_skills.py` writes `user-invocable: false` into every other skill, and `docs/quick-guide.md` shows the same list.
- The library is one plugin, `xnm-product-design`; do not divide it. Edit skills under `plugins/process/xnm-product-design/skills/`. A new skill also needs its place in `tools/areas.json`. The three skills for writing are generated: edit `sources/xnm-ux-writing/src/` and run `python build.py` there. The old names of plugins stand under `renames` in the marketplace file, so that installed users are led over; keep them. The `## Industry` section of the general skills is generated by `python tools/sync_skills.py`: change it there, never in a skill.
- After any change, run `python tools/sync_skills.py`, then `python tools/build_universal.py` to regenerate `SKILLS.md` and `bundles/`. Then run `python tools/run_checks.py`: GitHub runs the same on every push (`.github/workflows/check.yml`, explained in `docs/ci.md`); a push that fails it must be fixed by a new commit.
- Licence and feedback: CC BY-ND 4.0. The library accepts issues only; do not open pull requests, and do not publish forks or modified copies.
- History: add each change as a new commit on `main`. Pull before you push, and do not amend published commits or force-push.
- Packages: never commit an archive. `tools/build_packages.py` builds them from `plugins/`; the two manifests of the plugin hold the same description, author, links, licence and keywords. `tools/build_packages.py`, `tools/install_test.py`, `tools/test_build_packages.py`, `tools/check_repo.py`, `tools/check_docs.py`, `tools/test_check_docs.py`, `tools/check_workflows.py`, `tools/test_check_workflows.py`, `tools/test_install_test.py`, `tools/run_checks.py`, `tools/release_ready.py`, `tools/test_run_checks.py`, `tools/companion.py`, `tools/test_companion.py`, `tools/check_dependencies.py`, `tools/test_check_dependencies.py`, `tools/check_kept_out.py`, `tools/test_check_kept_out.py`, `tools/draw_pictures.py`, the scripts in `evals/ask/`, `evals/workflows/` and `evals/fallback/`, `evals/bench/bench.py` with its test, and `.github/workflows/packages.yml` hold nothing that is true only here: keep them general, and change them together with their tests. Those that `docs/ci.md` of globalization-skills lists are the same file there, byte for byte: change them here first and copy them.
- Versions: three numbers, set only with `tools/set_version.py` and only when the author asks for a release. `VERSION`, both manifests of the plugin and `CHANGELOG.md` always agree; the marketplace entries carry no `version`. Claude Code brings installed users a new copy only when the number changes, so what is on `main` after a release waits for the next one. Which number moves, from the next release on: the third for corrections of what is there; the second when something is added that a user can call or fill in (a skill, workflow, command, script, workbook); the first when something is removed, renamed or answers differently on purpose.
- A rule of the craft is never taken out because a benchmark showed no difference. A few tasks cannot show what a rule is worth in a rare case. Take one out only when it is wrong, stands elsewhere word for word in meaning, or its subject is gone, and say which in the commit. To save tokens, say it in fewer words or move it to a page that is opened when its case is at hand.
- A new or changed skill: write what it does in the first sentence of the description, then when to use it, then "Not for … (xnm-…)" with its neighbours, in as few words as keep it apart from them: the descriptions of all skills are in every conversation. `tools/sync_skills.py` builds the skill index of `xnm` from it, so there is no list to maintain by hand. Then add at least two requests to `evals/ask/`, one of which must not lead to the skill, with the outcome written before the first run.
- A new or changed workflow: a file `references/wf-NN-<slug>.md` in `xnm-design-workflows`, with the fields, headings and columns of `wf-03-requirement-to-prototype.md`, at most about 900 words. It names existing skills and holds no method. Each step takes an input or the result of an earlier step, and each result is taken later or stands under "Results".
  1. Add the row to the table in its `SKILL.md`, to "Goals with a workflow" in `references/chains.md` of `xnm`, and to the table and the Vietnamese list in `docs/workflows/README.md`. An ID is never used again for something else.
  2. A skill of another library in a step needs a row, with that step, in `references/missing.md`. Run `python tools/check_workflows.py` and `python tools/check_dependencies.py`. They check the form, not whether the way of working is good.
  3. Add at least two requests to `evals/ask/`, one of which must not lead to the workflow, and one case to `evals/workflows/cases.json` (`python evals/workflows/check_cases.py` checks it). Write the outcomes before the first run. While the author has put cases on hold, name the workflow with the reason under `without_cases` in that file instead; the check prints it at every run.
- Work in a browser: `xnm-browser-check` holds the only scripts that open a page. Another skill refers to it and brings none of its own. After a change of its scripts run `python evals/browser/test_page_run.py` and `python evals/browser/test_page_check.py`; after a change of a page in `docs/examples/prototypes/` run its scenarios again and replace its evidence.
- Coverage of the evals: `evals/coverage.md` and `evals/coverage.json` are generated. After a change of the skills' names, the cases or the stored results, run `python evals/bench/bench.py coverage --out evals` and commit these two files; delete the CSV file it also writes.
- To add an industry, follow `docs/industry-packs.md`: industry knowledge goes into that industry's plugin, never into a general skill. A pack written by someone other than the author is for use inside their own organisation only; the licence does not allow it to be published.
- All content is in English, apart from test material and the example requests named above.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
