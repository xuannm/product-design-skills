# Worked examples of the workflows

Synthetic example: product, people, documents and values are invented. This holds for all three examples.

Each example shows a job from the request to the results that a designer would hand over: the input files, the choice of the workflow, the results in between, the session card and a review checklist.

| Example | Starts from | Ends with | Workflow |
|---|---|---|---|
| [1 From a requirement to a prototype](1-requirement-to-prototype/README.md) | a PRD and a developer's note | a [prototype to click through](1-requirement-to-prototype/prototype.html), states, open points | WF-03 |
| [2 From a design to the handoff](2-design-to-handoff/README.md) | seven frames, requirements, messages | a specification, a package for developers, an approval that covers only a part | WF-07, then WF-08 |
| [3 An API has changed](3-api-change-impact/README.md) | two versions of an interface, a live feature | what is touched, updates in order, what to test again | WF-10 |

## What to look at
| You want to see | Read |
|---|---|
| how a request leads to a workflow, or to a single skill | "Why this workflow" in each README |
| how facts, assumptions and questions are kept apart | [requirements.md](1-requirement-to-prototype/requirements.md) of example 1 |
| how a contradiction is handled | C-1 in example 1, OI-1 in example 2, TQ-001 in example 3 |
| how one workflow hands over to the next | "What went from one to the other" in example 2 |
| what counts as an approval | "Approved, and not approved" in example 2 |
| how a change is followed | "Before the change" and "After the change" in example 3 |

## Run the checks
Every command in the examples is run from the top folder of the repository, and its printed output is the true one. Scripts that find gaps end with exit code 1; in these examples the gaps are meant. All of it is tested by:

```
python3 evals/scripts/run_script_evals.py
```

## What the examples do not show
- They are not a recorded run of an assistant, and they do not measure how good its results are. They show what the workflows ask for. Results of a real run will differ.
- The approvals and decisions in them belong to invented people.
- The scripts check structure: links, states, IDs. Whether a requirement is right, or a text is understood, a person has to judge.
- The prototype was walked by script. It was not looked at in a browser and not tested with users.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
