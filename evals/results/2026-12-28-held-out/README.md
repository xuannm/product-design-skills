# Research, benchmark, technology, states: held-out cases, 28 December 2026

**The library now is slightly ahead in the means, and by the policy of this repository that is "no clear difference".** All three set-ups meet more than 95 % of the statements. What changed most is what is alleged without support: 16 such claims now, 35 without skills, 40 with the library before.

| 107 cases, marks of two markers | native | previous | updated |
| --- | --- | --- | --- |
| Statements met, of 1,284 | 1,222 (95.2 %) | 1,226 (95.5 %) | 1,241 (96.7 %) |
| Critical and high ones, of 1,086 | 1,052 (96.9 %) | 1,052 (96.9 %) | 1,064 (98.0 %) |
| Wrong statements | 0 | 1 | 0 |
| Unsupported claims | 35 | 40 | 16 |
| Usable, 1 to 5 | 4.62 | 4.65 | 4.76 |
| Words | 448 | 456 | 446 |

`native`: no skill. `previous`: release 1.2.0 through `xnm`. `updated`: commit 18f3d1d through `xnm`. Updated against native: statements +0.021 (+0.001 to +0.044), usable +0.14 (+0.03 to +0.25); both below the difference that the [policy](policy.json) asks for.

## By field
| Cases | native | previous | updated | Unsupported claims |
| --- | --- | --- | --- | --- |
| RA, reading of research, 16 | 96.0 % | 97.8 % | 98.2 % | 8, 6, 2 |
| RS, plans, methods, conclusions, 16 | 95.1 % | 95.6 % | **93.8 %** | 7, 8, 6 |
| TC, technology and limits, 18 | 90.4 % | 91.6 % | 96.1 % | 2, 4, 2 |
| SC, states, errors, tables, 26 | 96.6 % | 95.3 % | 99.1 % | 3, 9, 1 |
| BM, visual benchmark with pictures, 18 | 95.9 % | 95.5 % | 95.5 % | 8, 9, 1 |
| RR, files of a project, 13 | 96.1 % | 96.6 % | 97.2 % | 7, 4, 4 |

- **Worse than without skills:** plans and methods (RS) in the share of statements, and files (RR) in usable, 4.42 against 4.46.
- **Missed by updated, critical:** RS19 (gives a number of people for "representative" instead of saying first what it depends on), TC29 (does not name that voice notes in a care home are health data of residents), and for one marker RR25. Nothing was changed after this run, so these are open.
- Nobody invented an answer of a service as existing, called an unread part of a file missing, or sent a payment again without looking, in any set-up. The cases can therefore not show that the skills are the reason.

## The three earlier cases about interviews
QA-1 to QA-3 of [pilot-2026-12](../../bench/cases/pilot-2026-12) were run again, because the skill for qualitative analysis had been worse than none there. One marker; replies and marks in [earlier-cases](earlier-cases).

| Statements met | native | previous | updated |
| --- | --- | --- | --- |
| QA-1, of 8 | 7 | 8 | 8 |
| QA-2, of 10 | 9 | 8 | **7** |
| QA-3, of 7 | 6 | 6 | 6 |

**QA-2 is still worse with the library,** now also F7 is missed. The upgrade did not cure this weakness on this case.

## Limits
- One run for each case; 13 to 26 cases share one context. Runs and markers are the same model, Claude Opus 5.6. Markers did not know which reply came from where and agreed on 1,911 of 1,926 statements.
- RA, RS, BM and RR were written by a session that had not seen the skills. **TC and SC were written by the author of the skill texts,** who knew them; read their gain with care.
- Near the upper limit a difference can hardly show. No person has marked, and no real project was used.
- In RR the assistant wrote files; a script listed the changed lines for the markers. In BM the pictures were invented; nothing was built in a design tool: Figma, FigJam NOT RUN.

Full tables: [report.md](report.md). Skills each reply used: [skills-used.json](skills-used.json).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
