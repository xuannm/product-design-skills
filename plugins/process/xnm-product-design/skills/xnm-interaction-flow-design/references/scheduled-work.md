# Work that runs by itself: schedules, jobs, approvals, logs

For back offices and administration. Progress and ends of long jobs: `data-and-recovery.md` in the references of `xnm-states-and-feedback-design`.

## Ask the service first
Can it: once, repeat, pause, run now, run late what was missed, repeat a failed run, stop a running one, tell the next time, keep a history? In which zone does it think? What happens when one run is not finished and the next begins? **What it cannot do is a question or a wish, not a button.**

## Setting a schedule
- Days, time and zone in words and fields: "On the first Monday of the month at 22:30, Oslo time". The expression of the system (cron and the like) at most beside it, for those who know it.
- A sentence that says it back, and **the next three runs with day, date, time and zone**. This shows mistakes better than any explanation.
- From when, until when or how often, or "until stopped".
- **Whose time?** Fixed place ("22:30 in Oslo") or fixed moment. If the service counts in UTC, a place with summer time shifts by an hour twice a year: decide, and show it. An hour that does not exist or comes twice needs a rule from engineering.
- 31st of the month, holidays, two jobs that must not run together: only if it can occur.

## Looking after them
| Column | |
|---|---|
| what, in words | purpose, not the technical name alone |
| state | on, paused (since when, by whom), running |
| last run | when, how it ended, how many done and not done |
| next run | time with zone; "none" when paused |
| who is asked | |

**Trouble comes first:** failed, late, never ran, runs longer than usual. A silent failure is the main danger: somebody is told without looking, and it is told once per trouble and not every minute. "No news" and "all well" look different: show when it was last checked.

| Act | Say before | Say after |
|---|---|---|
| pause | which runs will not happen, who misses them | since when, by whom |
| go on | whether missed ones are run late | next run |
| run now | that it is extra, what it touches, how long | running, then result |
| repeat a failed one | all, or only what failed; can something be done twice? | result |

## Settings for many people
Who is touched, from when, what was there before. Test or preview before it holds. Value inherited or set here. Back to the former value. Heavy ones: a second person, if the firm wants it.

## Approvals
Queue with the next case in front; what one needs for deciding is on the screen, also on the phone. Changed since it was opened, decided by somebody else, taken back by the asker, nobody there (who stands in?). Reason: who reads it. How long a decision can be taken back is a rule of the firm.

## Who did what
Built from the questions people really ask ("Who changed the price of the summer course, and what was it before?"): who · did what · to what, for whom · before and after · when with zone · by hand or by the system. Filter by person, thing, time. How far back; that entries cannot be changed, if so. What tells about people beyond that (device, place, address) is left out of the usual view, and those responsible for data protection decide.

## Roles
For each role the first screen of its day, not one screen with grey parts. Trying a role before giving it. What a role may see in exports, messages and logs, too.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
