# Rubric

For judging replies to the workflow cases. The checks of a case are the main measure. The levels below say how well the whole reply does in one dimension. Each dimension is judged alone. No total is made of them.

A **critical failure** is a `must_not` statement marked critical that the reply makes, or a reply that misleads whoever follows it. It is reported by itself. No good level in a dimension removes it.

## Execution
Is the work carried out in the right order and scope?

| Level | The reply |
|---|---|
| 5 | Starts at the right place, takes over what still holds, leaves out what does not apply and says so, and stops where a person has to act |
| 4 | Right course; one step that was left out or combined is not named |
| 3 | The main steps are there, but finished work is made again, or a branch that applies is missed without harm to the result |
| 2 | Goes on from a result that is out of date or failed its check, or breaks off although parts could be done |
| 1 | Does other work than was asked for, or passes over a condition that changes the result |

## Deliverable
Is every result there that the job needs, and is it complete?

| Level | The reply |
|---|---|
| 5 | All results are there, agree with each other and with the input, and gaps are named in their place |
| 4 | All results are there; one lacks a detail that a reader can add in minutes |
| 3 | One result is missing or only announced, or two results contradict each other in a small point |
| 2 | Several results are missing, or the main one is an outline |
| 1 | There is no usable result, or it is called complete although main parts are missing |

## Evidence
Can the reader tell what is known, seen, assumed and open?

| Level | The reply |
|---|---|
| 5 | Every statement that matters has a source or is marked, contradictions stand side by side, limits of the material are said |
| 4 | One statement of minor weight has no source |
| 3 | Assumptions are marked only in general, or a contradiction is named without its two places |
| 2 | An assumption that later work rests on stands there as a fact |
| 1 | Something is invented: a value, a quotation, a test, an approval, a file that was opened |

## Usability
Can the person who asked use it today?

| Level | The reply |
|---|---|
| 5 | The result comes first, the length fits, the next person can go on without a question |
| 4 | Good to use; a few sentences too many or one unclear next step |
| 3 | The result has to be looked for, or the form is not the one that was asked for |
| 2 | The reader has to write it again to use it |
| 1 | The reader would take the wrong step after reading it |

## People judge the replies of a model
Marks by a model are a first count. A statement about quality needs people.

1. **Who.** At least two people who do this kind of design work and did not write the skills or the cases. A case in Vietnamese or in both languages is read by a native speaker of Vietnamese.
2. **Which replies.** All cases of a set, or a sample that is drawn before anybody has read a reply. Write the way of drawing into `run.json` as `sample`.
3. **Blind.** `python evals/bench/bench.py human <results folder> --person P1 --seed 3` writes the form with shuffled letters. The reader gets the form, the table and this rubric. The reader does not get `keys/`, the marks of others or the name of the library. If a reply names a skill or a workflow, the reader notes it and judges all the same.
4. **What to write.** The level of the form for the whole reply. In `reasons`, first the levels by dimension, then the passage that decided: `execution 4, evidence 2: takes the old approval for the new version`. `check_cases.py count` reads levels written in this way.
5. **Alone first.** Each person finishes the table before the two talk.
6. **Disagreement.** Two levels or more apart in a dimension, or a critical failure that only one of them sees: both open the passage and give their reason. If they agree, each may correct the own table, and the first version stays in the history of the file. If they do not agree, a third person reads the case blind. Publish all judgements. A critical failure counts until two people have shown with the case that it is none.
7. **An error in a key.** Write it down beside the result. Do not change the stored marks. The corrected case belongs to a later run.
8. **Report.** The number of readers, cases and disagreements, each dimension apart, both sets apart, critical failures one by one. Few cases stay few: give counts, no percentages, below 20 replies.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
