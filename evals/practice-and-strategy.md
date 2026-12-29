# Evaluation of strategy and of daily software

Run once on 28 December 2026: [results](results/2026-12-28-strategy-practice/README.md). On the held-out half the library with these texts did better than release 1.2.1 and than no skill.

| Question | Material | State |
| --- | --- | --- |
| Is the direction sound, is nothing invented, is the fitting study chosen, are measures and influence honest? | [strategy](bench/cases/strategy-2026-12.json), 36 cases | run |
| Does an answer keep people's place and work, fit what the service can do, leave good designs alone, stay short? | [practice](bench/cases/practice-2026-12.json), 50 cases | run |
| Is the right skill chosen? | [requests-14](ask/requests-14.json), 32 requests | run |
| Form of cases and requests, links, names, bundles, packages | `tools/run_checks.py` | runs on every push |

## What the cases ask for
Each statement carries a `measure`, so that they can be counted apart: strategy, evidence, assumption, method, control, ethics; decision, context, recovery, feasibility, access, feedback, calm. Some cases have nothing to repair, some have two right answers, some are answered with "do not add this". The choice of a skill is counted apart from the quality of the answer. A named framework or a longer reply earns nothing.

## How far to trust them
- Written on 28 December 2026 **before** the texts they test, by the same session. The half marked held out was not opened again while the texts were written, but its author is not independent. A gain is to be read with care; cases by somebody who has not seen the skills would be better.
- SHA-256 before the texts were written: strategy `2f0521a54a4e76e03156f2dfc0af2088480e6bb0cdb13f2ef6afd9f61e7b643b`, practice `436c3ae4ea5347b3295d61cbab25955659a1fdcb4855dd0b6d18d87726ae55f5`.
- Everything is invented. No market, brand, conversion or real product was measured.

## To run them again
As in [bench](bench/README.md): without skills, with release 1.2.1, with the present state, each in sessions that see nothing else; two markers who do not know which is which.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
