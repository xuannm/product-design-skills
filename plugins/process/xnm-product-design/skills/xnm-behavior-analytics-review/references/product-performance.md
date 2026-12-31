# Does the product work for the people it is for?

Read with `xnm-behavior-analytics-review` for activation, retention, cohorts, engagement, churn or the life cycle of users. A figure that moved and nobody knows why: `root-cause.md`. What it is worth and what to do: `opportunity-size.md`. All examples are invented.

**Contents:** 1 Settle first · 2 Which question, which look · 3 Retention and cohorts · 4 Activation · 5 Engagement · 6 Life cycle and churn · 7 Read them together · 8 What may be said

## 1. Settle first
Every figure below hangs on three definitions. Not given: propose them, mark them as assumed, and show whether another fair choice turns the answer.

| | Question | Trap |
|---|---|---|
| **Act of value** | Which act shows that somebody got what the product is for: "invoice sent" | opening or signing in counts visitors who found nothing |
| **Unit** | person, household or company? | in a company one person leaves and the customer stays; or all but one have stopped and the contract still runs |
| **Rhythm** | How often does the need come round? | a yearly need looked at by the week is all loss |

Rhythm: `rhythm` in the script gives the days within which 80 of 100 of those who came a second time did so (the way of Amplitude). It knows nothing of those who never came back, and a reminder every Monday makes a weekly rhythm. Check it against how often the task itself arises. Several rhythms: a group for each.

## 2. Which question, which look
| Question | Look | `product_numbers.py` |
|---|---|---|
| Do people stay? Do newer ones stay better? | cohorts | `cohorts` |
| What do those who stay do early? | activation | `activation` |
| How often, how deep, by how many? | engagement | `depth` |
| Is it growing by new ones or by those who stay? | life cycle | `balance` |
| Where do they stop within a task? | funnel, `reading-numbers.md` first | `funnel` |

Only totals or a screenshot of a chart: read what is there, name the look that is missing and the columns needed (person, time, event). A cohort is not guessed out of monthly totals.

## 3. Retention and cohorts
**Say which kind.** The same data gives three numbers:

| Kind | Counts | For |
|---|---|---|
| in the period | active in period n | a steady rhythm. The script counts this one |
| in the period or later | active in n or any time after | rare or uneven use. Newer groups look worse, because they had less time to return |
| in every period up to n | never missed one | strict habits, seldom right |

- **Down a column, not along the last line.** Newer against older groups at the same age shows whether the product got better. Along a line one sees the people age.
- **Young groups are open, not lost.** A cell counts only when all its people have had the time.
- **Level or only slow?** It has levelled off when the loss from one period to the next, taken at the bad end of its interval, stays below a border set beforehand, for several periods and in more than one group. "Within chance" is not enough: with 100 people in a group a fall from 40% to 35% is within chance as well. Small groups: "cannot be told yet". Then two figures: at which height, and from when.
- **An average over groups moves when the mix moves.** Compare within a source, plan or device before calling it better.
- **Who is not in it:** people from before the file begins, those who refused tracking, those who left before the first event.

| Seen | Says | Look next |
|---|---|---|
| steep at first, then level | many never reach the value; those who do stay | section 4 |
| level, but low | right for a few | who they are; perhaps they are the market |
| falls and never levels | no lasting use at this rhythm | the need itself, before any screen |
| newer groups better from the start | arrival or the first run got better, or other people come | the same comparison within a source |
| newer groups better only later | something for those who stay got better | what was released, and who used it |
| all groups dip in the same calendar week | something outside or a fault | `root-cause.md` |

A benchmark of others is worth little: act, unit, rhythm and kind are seldom the same. The product's own earlier groups are the better measure.

## 4. Activation
The early point after which people have what they came for. Two ways lead to it, and both are needed: what people say the first use was (`xnm-onboarding-design`), and which early acts go with staying.

1. **Three to eight candidates** that can be reasons, not signs of keenness: "sent one to a client", not "five visits". Count and time limit belong to it.
2. **Keep the two windows apart:** acts in the first days, staying in a later window that begins after them. If they overlap, the act proves itself.
3. **Four figures for each:** how many do it · how many of these stay · how many of the others stay · which part of all who stayed did it. A large gap with 2 of 100 doing it moves nothing. An act nearly all do tells nothing.
4. **Do not pick the winner from the data that chose it.** It has to hold in both halves and within source and plan. A magic number ("seven friends") is mostly a line drawn on a slope: look at the neighbouring counts, and say "around five", not "exactly five".
5. **It is a hypothesis.** Keen people do more and stay longer. Pushing others through the act may bring the act without the staying. So: change that brings more people to it **honestly**, tried on a part (`xnm-ab-test-plan`), judged by **staying** and not by the act.

Hand over: "Activated: imported one file and shared it within 7 days. 34% do. 61% of them are active in weeks 5 to 8, of the others 38% (gap 23 points, interval 14 to 32; both halves). Cause open."

## 5. Engagement
How often × how deep × how much of what it offers. One "score" hides which of them moved.

- **Days used within the rhythm** (on 1, 2, 3 … days) says more than daily over monthly users: that share is a middle between daily and rare people, and is low by nature where the need is rare.
- **More is not better by itself.** Shorter time, fewer visits can mean that the task is solved faster. Set the act of value beside it.
- **Who carries it?** If a tenth does most of the use, the average describes them. Look at the middle person, and ask whether the few and the many need the same product.
- **Use of a feature:** out of those it is meant for (`metric-record.md` in the references of `xnm-ux-metrics-heart`), used again, and what happens to the task. That its users stay longer is no proof of its worth.

## 6. Life cycle and churn
Active now = kept + new + back after a pause. Lost = active before and not now. The figures of two periods must add up; if they do not, the counting is wrong.

- **Same total, different product:** 1,000 new and 900 lost is not 150 new and 50 lost. Show the parts.
- **A large "back after a pause" with a large "lost"** usually means that the period is shorter than the rhythm. Correct it before anybody writes to "lost" people.
- **Kept of those before** joins the ones of last week with those of three years. Split by age: early loss is a matter of first value, late loss of something that changed.

**Say which churn:**

| Kind | Is | Leads to |
|---|---|---|
| Stopped using | silent for longer than the rhythm explains | what they came for; a talk with some |
| Cancelled | an act, with a date | what happened in the weeks **before**, not on the day; the reasons they give |
| Payment failed | nobody decided it | card, reminder, a second try. No matter of value |
| Pays, does not use | shows late in the income | tell them, make leaving easy. Never a quiet source of income |

- Count out of those who **could** leave in the period (renewal due), not out of everybody.
- Signs of leaving are looked for among leavers **and** stayers: "80% of leavers had not opened reports" says nothing when 80% of the others had not either.
- People and income apart: many small ones leaving and one large one are two findings.
- A reason from data is a hypothesis; those who left are hard to reach and are asked first (`xnm-user-interviews`). No repair makes leaving harder.

## 7. Read them together
| Come | Reach value | Stay | Weakest link, look first at |
|---|---|---|---|
| many | few | well | way to first value. The usual best place: they already come |
| many | many | badly | value that lasts, or a need that is rare |
| few | many | well | who stays and why, and whether they also pay, renew or bring others (`product-market-fit.md` of `xnm-ux-strategy`); shown: being found |
| wrong ones | few | badly | the promise on the way in |
| all level | | | a new group, or leave it and guard it |

More people sent into a step that leaks only leak faster. Name **one** weakest link and what would have to be seen to change that judgement.

## 8. What may be said
| Data shows | May be said | May not |
|---|---|---|
| users of X stay longer | "goes with staying" | "X keeps people" |
| newer groups stay better since the release | "better since May; also changed: …" | "the release did it" |
| the score of a chart tool is high | "a candidate to test" | "the driver" |
| 9 of 14 returned | "9 of 14" | "64% retention" |

**Sources:** kinds of retention: Amplitude, "Retention analytics"; Lenny's Newsletter, "How to measure cohort retention", which advises the act of value instead of visits. Rhythm from the time to the second act at 80%: Amplitude, "Product usage interval". Candidates in groups, compared with staying three months later: PostHog, "How we found our activation metric"; its counts with too few companies are refused there as well. Four figures for an early act, and that only a split test shows a cause: Amplitude, "Compass". States new, returning, resurrecting, dormant, and what a period too short does: PostHog, "Lifecycle". Heavy use explaining both more errors and less leaving: Kohavi and others in the encyclopedia entry on online controlled experiments (2023), on Office 365. The table of links, the two halves and the kinds of churn are our own arrangement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
