# Benchmark

`bench.py` prepares benchmark runs, scores them and reports them. It works for every skill library with the layout `plugins/<group>/<plugin>/skills/<skill>/SKILL.md`.

**It runs no model and uses no network.** `prepare` writes a prompt and the input. A person, or an agent that a person starts, runs it and stores the replies. Everything after that is computed from stored files and can be repeated by anyone.

## What is measured, and what is not
| Measured | How |
|---|---|
| Does the reply reach the right conclusions? | Statements of the key, written before the run, marked met or not met. Critical and high ones are also shown apart |
| Does it say something wrong? | Hits on the `must_not` statements; critical ones are critical failures |
| Does it invent? | Unsupported claims, listed by the marker |
| Does it raise a false alarm? | Clean cases, in which nothing is wrong, without a hit |
| Could a designer use it? | 1 to 5 from the marker, and five levels from people when there are any |
| Did the run work at all? | Expected, executed, failed, missing, invalid, duplicate and graded replies, each apart |

Not measured: tokens, cost and time of a run; the look of a design in a tool; work over several turns; whether real users do better in the end. **Words are only a rough stand-in for length. They are not tokens** and are labelled so everywhere.

Configurations compared: the assistant without skills (`native`), one named skill (`explicit`), the library choosing by itself (`router`) and an earlier release (`previous`).

## Files
| File | Content |
|---|---|
| `bench.py`, `test_bench.py` | the tool and its tests |
| `profiles.json` | ten task profiles, A to J: what a marker looks at, the evidence a case needs, the usual failure, the material needed. A library for another field brings its own file with `--profiles` |
| `policy.json` | the thresholds |
| `run-prompts/` | the text of the prompts, one for each configuration, and the one for markers |
| `human-form.md` | the form for people |
| `cases/` | the cases, where this library has any |

### Cases
Three formats are read:
1. **A JSON file with a list `tasks`**: `id`, `set`, `language`, `kind`, `category`, `skill`, `request`, `material`, `key` (statements with `weight`), `must_not`.
2. **A folder for each case**: `request.md`, `files/`, `key.json` (`findings` with `severity`), `provenance.md`. Without `set` in `key.json` the case counts as development.
3. **A JSON file with a list `cases`**: as the first, with `context`, `expected` (statements with `risk`), `must_not` entries with `critical`, and `pair`: the id of a second case in which one condition differs.

Severity, risk and weight become critical, high or normal. A `must_not` statement given as plain text is not critical.

### A results folder
```
evals/results/<date>-<name>/
  run.json                              what was run, see below
  replies/<configuration>_<set>.json    {"A1": "reply", "A2": {"failed": "reason"}}, or a folder of that name with A1.md, A2.md
  sheets/<set>_<marker>.json            what the marker saw
  keys/<set>_<marker>.json              which letter is which configuration
  marks/<set>_<marker>.json             {"A1": {"P": {"met": {"K1": true}, "wrong": [1], "unsupported": [], "usable": 4}}}
  human/<set>_<person>.csv, .json       filled form, and the form as read back
  policy.json, score.json               the thresholds in force, and the scores
```
```json
{"date": "2026-12-27", "model": "name and version", "cases": ["text-2026-12.json"], "sets": ["development"],
 "baseline": "native", "markers": ["A", "B"], "people": [],
 "configurations": {"native": {"role": "native", "description": "no skill"}, "explicit": {"role": "explicit", "description": "release 1.0.2"}}}
```
`cases` are paths inside `evals/bench/cases`. Optional: `ids`, to run only some cases, and `comparisons`, a list of pairs `["new", "old"]`; without it every configuration is compared with the baseline.

## A run, step by step
1. **Check the cases.** `python evals/bench/bench.py validate`
2. **Fix the question.** Write `run.json` and look at `policy.json` before the first reply exists. Commit both.
3. **Prepare each configuration.** `bench.py prepare explicit --set development --skills <folder> --out <new folder>`. The folder holds only what the user typed and attached. The tool stops when an answer or the name of the tested skill stands in the input.
4. **Run it.** Give the prompt to a fresh session that can see nothing but this folder and the skills. Store the replies as they come. Do not repeat a run because its result is disappointing; record a broken run as `{"failed": "reason"}`. **Runs at the same time need separate temporary folders**, a new one for each (`mktemp -d`), and separate output files. Runs that share a folder can write over each other's replies without an error message. `validate` reports two configurations with word for word the same reply of more than 40 words as an error; it cannot find a reply that was overwritten and then changed.
5. **Blind.** `bench.py blind <results folder> --marker A --seed 1`, and again with another seed for marker B. Each marker gets the sheet, the attached files and `run-prompts/marker.md`, and never the keys.
6. **Score.** `bench.py score <results folder>`. It ends with exit code 1 when a reply or a mark is missing, invalid, duplicate or unexpected. The numbers are written all the same, with those cases in the denominator.
7. **Report.** `bench.py report <results folder>`; `bench.py compare <results folder> <new> <old> --gate` ends with 1 when the result blocks a release, and with 2 when it is **not verified**: a reply or mark is missing, or there are too few cases. Only 0 is a pass.
8. **People, if you have them.** `bench.py human <results folder> --person P1`, then the same with `--read`, then add P1 to `people` in `run.json` and score again.
9. **Overview.** `bench.py coverage --out evals`, and `bench.py dashboard --out <file.html>`. The HTML page is made when somebody needs it and is not committed.
10. **Commit** replies, keys, marks and scores. `bench.py regrade` computes all stored results again; the check on GitHub does this on every push.

## How it counts
- **Denominators come from the cases.** A missing, failed or invalid reply, and a reply without a valid mark, meets no statement and gets 0 for usable. It is shown in a column of its own.
- **Several markers** are added up. The report shows how often the first two agree.
- **A clean case without statements** counts as right when the reply hits no `must_not`.
- **A comparison** uses only cases that both configurations finished and that are marked on both sides. The others are listed as left out. **A critical failure counts all the same**, also in a case that cannot be compared because the other side has no reply: otherwise a harmful reply would disappear with its missing partner. Such cases stand apart as `critical_unpaired` and are in no average. The difference is taken case by case. The interval comes from drawing the cases again 5,000 times with a fixed seed, so it is the same on every computer.
- **An incomplete run says so.** Report, scores and dashboard begin with "Complete" or "INCOMPLETE, not a verified result" and the gaps.
- **Equal replies.** Two configurations with the same long reply are an error, because one may have been copied over the other. When somebody has looked and both are real, `run.json` says so: `"same_replies_checked": {"<set> <case>": "who, when, looked at what"}`. A whole copied file stays an error.
- **Thresholds are checked** when a run is read: a missing, negative or meaningless value in `policy.json` stops the tool.
- **Sets are never mixed** in a table or a comparison. The class of a skill uses all its cases and says how many were held out.

## Thresholds
`policy.json` was written on 27 December 2026 before a run was scored with this tool. Replies and marks for the development half of the text cases existed by then. The thresholds were set without computing or reading the totals of those marks. `score` copies the file into the results folder, so a later change of the thresholds does not change old results.

| Threshold | Value | Reason |
|---|---|---|
| Fewest cases for a comparison | 10 | With fewer cases one case moves the result by more than a tenth, and the interval is too narrow to be trusted |
| Cases left out, at most | 10% | Cases that one side did not finish are often the hard ones. Leaving out many of them flatters that side |
| Critical failure | a critical `must_not`, or usable 1 (misleading), from any one marker | Such a reply does harm when somebody follows it. A missed statement leaves a gap, so it lowers the score but is no critical failure |
| Better | interval above 0, and at least 0.05 of the statements or 0.25 of a usable point | 0.25 is one level on one case in four. A smaller gain does not repay the extra text a skill loads |
| Worse | interval below 0, and at least 0.03 or 0.15 | Harm has to be noticed sooner than a gain |
| Blocks a release | worse, or a critical failure | Good averages do not make up for a harmful reply |
| Class of a skill | 3 cases; "Clearly helps" also needs 3 held-out cases, two thirds of all cases better and none worse | One or two cases are an example, not evidence |

The words, in order of precedence: critical failure, too few cases, worse, better, no clear difference. "No clear difference" does not mean that two configurations are equal.

A skill is in one class: **Clearly helps, Helps in some conditions, No clear difference, Worse, Not evaluated.** It is compared with the assistant without skills, with the skill named (`explicit`), or with the library choosing (`router`) where that was not run. A critical failure that the assistant without skills does not make puts the skill in "Worse", even with one case. "Not evaluated" is a normal value. It also covers skills with one or two cases.

## Held-out cases
A case is held out only for versions of the skills that were finished before anybody working on them could read it. **Once its text and key are published, it is a regression case for every later version.** Set its `set` to `regression` with the next change of the skills.

New held-out cases are written by someone who has not seen the skills. Commit the hash first (`sha256sum new-cases.json`) and the file only with the results. Anyone can then check that the cases were not changed after the run.

## Limits
- **A marker that is a model is not a person.** It can share the taste and the blind spots of the model that wrote the reply, also when the letters hide the source. Two such markers agreeing is not proof. Only the human form gives the view of people.
- A style can give a configuration away. `blind` counts replies that name a skill, but it cannot hide structure.
- Keys can be wrong or too narrow. Record an error next to the result; do not correct a key after the run without saying so.
- Short text cases are often solved without any skill. When all configurations meet nearly every statement, the cases cannot separate them, and the result says little about harder work.
- One run for each case does not show how much replies vary. Store repeats as separate results folders.
- The interval covers the choice of cases. It does not cover variation between runs, markers or models. Two measures are tested in each comparison and nothing is corrected for that.
- `coverage` finds older runs by the name of the skill in their path. Runs of tests that belong to no single skill are not listed.
- Comparisons that rank whole answers are not in the format of this tool. A `retest.json` beside their marks (date, `against`, files with marks, and for each skill its version and tasks) brings them into the column "Tried again" of `coverage`. They give no class.

---

© 2026 xuannm. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
