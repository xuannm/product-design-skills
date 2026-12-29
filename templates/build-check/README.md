# Checking a build against its design

Cases, defects over several builds, and whether enough was looked at to recommend acceptance.

| File | For |
| --- | --- |
| [Design-Implementation-QA.xlsx](Design-Implementation-QA.xlsx) | your project, empty |
| [Design-Implementation-QA.example.xlsx](Design-Implementation-QA.example.xlsx) | a filled example; shop, builds and people are invented |

On GitHub, open a file and choose **Download raw file**. The same two files are inside the installed plugin. If your team has a list of its own, keep it: the assistant takes its columns and numbers.

## Five minutes
1. `02-Baseline`: which design, which build.
2. `03-Test-Matrix`: a row for each screen and state that matters. All begin with *Not tested*.
3. "Check these pictures against the design and fill in the workbook." You see the rows before they are written.

## The sheets
| Sheet | Holds |
| --- | --- |
| 01-Summary | counts by itself, with formulas: share tested, open defects, recommendation |
| 02-Baseline | design, build, tolerance, how much has to be tested |
| 03-Test-Matrix | cases and results |
| 04-Defects | one row for a cause; further places name it under *Root* |
| 05-Exceptions | agreed deviations, with a name and an end |
| 06-Weights | areas, together 100; a gate if something has to hold in any case |
| 07-Builds, 08-Acceptance | what changed from build to build; who decided what |

*Not tested*, *Blocked* and *Not applicable* never count as passed. *Verified* and *Closed* need a retest with evidence. The recommendation is no acceptance: that is given by the person responsible.

More: [Built as designed?](../../docs/build-check.md)

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
