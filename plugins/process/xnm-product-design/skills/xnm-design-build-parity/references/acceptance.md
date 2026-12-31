# Defects over several builds, and acceptance

## The workbook
`assets/Design-Implementation-QA.xlsx`, and `.example.xlsx` with an invented project; `python scripts/qa_book.py template` writes one. Optional: a team that has its own list keeps it, with its columns, words and numbers. Rows are shown before they are written (`scripts/tech_book.py apply`), and "written" is said after reading again.

| Call | Gives |
|---|---|
| `qa_book.py summary book.xlsx` | cases, share tested, open defects by severity with each cause once, recommendation, entries that contradict themselves |
| `qa_book.py retest old.xlsx new.xlsx` | resolved, still open, reopened, new, gone, closed without evidence |

The first sheet comes to the same recommendation by formulas. A workbook written before this rule keeps its old formulas: trust `summary`, or move the rows into a new workbook.

**Root** names the cause itself. A place is not counted again while its cause is open and at least as severe; otherwise it counts itself. A root that is missing, the defect itself, a circle or only another place is reported, and the defect counts.

## The life of a defect
New · Confirmed · Assigned · In progress · Ready for retest · Verified · Closed; Reopened, Deferred, Accepted exception.
- "Fixed" by the developers is **Ready for retest**. Verified and Closed need a picture or a run of the build that fixed it.
- The number stays for ever. What comes back is reopened under its old number; what broke beside it is new.
- Gone from the list is not resolved. Deferred is open.
- An exception has a name under it and an end.

## A new build
Old list and new pictures side by side: each open one: gone, still there, no evidence. Then the neighbours of what was changed. First sentence for the manager: what is still in the way.

## May it be accepted?
In this order:
1. **Not ready:** an open S0, also one that is only a place of a milder cause, more S1 than agreed (nothing said: none), a failed gate, a main scenario of a UAT that failed. No number of passed cases outweighs it.
2. **Safety decision open:** somebody may get hurt, and those responsible for safety have not decided. No recommendation until then; a retest does not replace it.
3. **Insufficient evidence:** a main scenario not tried, design or build not named, pictures of another build, too few cases looked at (nothing said: under 80 % of what applies), results without evidence.
4. **Conditionally ready:** something is open, not tested, deferred, or agreed and not covered. Say what, and what it risks.
5. **Ready for acceptance:** looked at, nothing open.

A workbook kept by hand counts dangers, main scenarios and gaps from 02-Baseline: `Possible dangers not decided`, `Main scenarios failed`, `Main scenarios not tested`, `Agreed and not covered`, each with its number.

Points of what was tested say nothing about the rest; the share that was tested always stands beside them. Not tested, blocked and not applicable are never passed. No forecast of saved time, no "98 % pixel perfect". The answer is a recommendation; the person responsible accepts.

## The list for whoever repairs it
It is read without the report beside it. **Go through the agreed conditions, not through the findings:** each half of each condition ("saved, and within six minutes") is shown, or has its line, also when the pictures show no defect.

`No. | seen, in which build and how often | what it must do (which condition) | closed when, with the number agreed | who | by when`

- "Closed when" asks neither more nor less than what was agreed. Anything stricter is marked as a wish.
- No date or no name in the material: an open place that somebody has to fill, before it is sent.
- What we saw little of (few people, one place, one device) stands in the summary for those who decide.

**For a manager,** five to eight lines: the recommendation and its reason · how much was looked at · open by severity, against the last build · causes with many places · what is not known · the next two steps.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
