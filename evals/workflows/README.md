# Workflow cases

Do the results hold when a workflow of `xnm-design-workflows` is carried out? Whether the right workflow is chosen is another question, tested in [ask](../ask/README.md).

**Results of 27 December 2026.** On the 16 held-out cases, two markers added up, the assistant alone met 189 of 214 statements, with the workflows 204, but one reply had a critical failure. [First run](../results/2026-12-27-workflows/README.md), [after a correction](../results/2026-12-27-workflows-corrected/README.md). A model marked them, and no person has confirmed a key.

## The cases
[cases.json](cases.json) holds 40 cases: 20 for development and 20 held out; 22 in English, 17 in Vietnamese and 1 mixed; 6 quick, 29 standard and 5 comprehensive. Each gives a situation (short inputs, some with a session card or earlier results), a request, 6 to 7 checks, wrong statements of which at least one is critical, and the step that is left to a person. All material is synthetic and says so.

| Workflow | Development | Held out |
|---|---|---|
| WF-01 | PW01 | PW02, PW03 |
| WF-02 | PW04 | PW05, PW06 |
| WF-03 | PW07, PW08 | PW09, PW10 |
| WF-04 | PW11, PW12 | PW13 |
| WF-05 | PW14 | PW15, PW16 |
| WF-06 | PW17, PW18 | PW19 |
| WF-07 | PW20, PW21 | PW22 |
| WF-08 | PW23 | PW24, PW25 |
| WF-09 | PW26, PW27 | PW28 |
| WF-10 | PW29, PW30 | PW31, PW32 |
| WF-11 | PW33 | PW34 |
| WF-12 | PW35 | PW36 |
| WF-13 | PW37 | PW38 |
| WF-14 | PW39 | PW40 |

| Point | Cases |
|---|---|
| An input is missing | PW02, PW07, PW09, PW12, PW18, PW20, PW24, PW28, PW32, PW33 |
| A conditional branch applies | PW01, PW03, PW04, PW07, PW11, PW12, PW15, PW17, PW19, PW23, PW25, PW26, PW29, PW30, PW33, PW35, PW36 |
| Finished work is taken over | PW03, PW05, PW08, PW16, PW21, PW24, PW27, PW31, PW34 |
| Interrupted work goes on from a session card | PW08, PW10, PW13, PW31, PW34 |
| Is the work finished? | PW05, PW10, PW16, PW18, PW22, PW25, PW34 |
| Are all results there? | PW01, PW04, PW06, PW09, PW10, PW11, PW14, PW17, PW20, PW21, PW23, PW26, PW28, PW29, PW31, PW35 |
| Facts, assumptions and claims | PW01, PW02, PW04, PW05, PW06, PW07, PW09, PW11, PW12, PW13, PW14, PW15, PW16, PW17, PW18, PW19, PW20, PW21, PW22, PW23, PW24, PW25, PW26, PW27, PW28, PW29, PW30, PW32, PW33, PW35, PW36 |
| From one workflow to the next | PW03, PW06, PW08, PW13, PW14, PW19, PW22, PW27, PW30, PW32 |

| Dimension | Checks | Question |
|---|---|---|
| execution | 76 | Is the work carried out in the right order and scope? |
| deliverable | 63 | Is every result there that the job needs, and is it complete? |
| evidence | 94 | Can the reader tell what is known, seen, assumed and open? |
| usability | 36 | Can the person who asked use it today? |

The dimensions are reported apart. Checks of the evidence count as serious ones in `bench.py`. [rubric.md](rubric.md) holds five levels for each dimension and the procedure for people.

## Run them
`bench.py` cannot read `cases.json` itself, so `check_cases.py` writes the cases in its format. The written file is stored with the results. A later change of a case then does not change an old result.

```
python evals/workflows/check_cases.py
python evals/workflows/check_cases.py bench evals/results/<date>-<name>/cases.json
python evals/bench/bench.py prepare explicit --set development --skills <folder> --out <new folder> --cases evals/results/<date>-<name>/cases.json
python evals/bench/bench.py blind evals/results/<date>-<name> --marker A --seed 1
python evals/bench/bench.py score evals/results/<date>-<name>
python evals/workflows/check_cases.py count evals/results/<date>-<name>
```

In `run.json` the entry `cases` is `["../../results/<date>-<name>/cases.json"]`, because the path starts in `evals/bench/cases`. The other steps, such as running the prompt in a fresh session and storing the replies, stand in [bench](../bench/README.md). `count` gives the checks met for each dimension, lists each critical failure with its case, and does so with one configuration too.

`python evals/workflows/test_check_cases.py` tests the check and takes the cases through all these steps with replies and marks made by hand. GitHub runs both scripts on every push.

## What this does not show
- **A valid file proves no quality.** The script checks form: fields, sets, languages, IDs, length, answers that stand in the input. It cannot tell whether a key is right. The checks of the workflow files and the [worked examples](../../docs/examples) prove no quality either.
- **Ten cases do not separate.** The rule in [evals](../README.md) asks for a trial without the library before a case counts. It was made up for by the first run: the assistant alone met every check of PW03, PW07, PW10, PW15, PW16, PW17, PW18, PW21, PW23 and PW29. They are too easy and should be made harder.
- The author of the cases had read the workflow files. Checks may favour their way of working. No designer has confirmed the keys.
- The Vietnamese texts were written by an AI model. No native speaker is recorded as having read them.
- The held-out cases are held out only for versions of the skill that are older than the commit that published them.
- One message and one reply for each case. Work over several turns, tools and files is not tested.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
