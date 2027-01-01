# xnm-behavior-analytics-review

> Read the data of a live product (activation, retention, cohorts, engagement, churn, funnels, heatmaps) and turn it into findings, causes to check and improvements worth making. Use to find where people struggle or leave, why a figure moved, or what an improvement could bring. Not for defining success metrics (xnm-ux-metrics-heart), significance calculations (xnm-ux-statistics) or running an experiment (xnm-ab-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Behavior Analytics Review

Use when figures, exports, heatmaps or session recordings of a live product are available. This data shows what people did, at scale, and nothing about why. The skill reads each source for what it can support and hands the open questions to qualitative research.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-behavior-analytics-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `analysis`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## What is asked
| Asked | Read, and only that |
|---|---|
| Do people reach the value, stay, come back, leave; is it healthy | `references/product-performance.md` |
| Why did this figure rise or fall | `references/root-cause.md` |
| What should we improve, is it worth it, what could it bring | `references/opportunity-size.md` |
| Which channel or campaign brought it, where should the budget go | `references/attribution.md` |
| Where in this flow, page or form do they struggle | the process below |

Step 1 of the process comes first for all of them. The chain is one: **finding → cause, with how sure → opportunity → size → decision and what will be watched.** Go as far as was asked, say which link is the weakest, and do not jump over one.

**Reckon with `scripts/product_numbers.py`** (Python alone, nothing to install) whenever there are rows of events or groups: `rhythm`, `cohorts`, `activation`, `depth`, `balance`, `funnel`, `split`, `factors`, `size`; `-h` shows each. It leaves out people whose time is not over. Without Python: show the formula, say that nothing was computed. Chance and intervals: `xnm-ux-statistics`.

## Numbers are there and somebody has to decide
What the reply owes, in this order. Two pages at most; the process below is how you work, not what is read.

1. **The decision, in a sentence that can be said aloud:** do, do not, or not yet, how sure, and what it hangs on. Every claim somebody in the room made gets its own plain answer: right, partly right (which part), or not shown by this. Meet their best argument, not their weakest.
2. **Reckon everything again from the rows** before believing a total, a rate or a chart that came with them. Same group, same weeks, same base on both sides. People whose time is not over are out. A share that moved: say also what the number of people behind it did.
3. **Take the movement apart:** how much because other people came, how much inside each group. Show the sum in one line so that the reader can defend it, and say when the split depends on the order it is reckoned in.
4. **Look for the group that cannot be explained.** Who had the change all the time and did not move? Who never had it and moved as well? One such row is the shortest proof, or the end of the favourite. Use it only if the change fell within the time the measure counts for that group.
5. **What these numbers cannot tell:** season without a year before, chosen against given (people who pick a feature differ from those who do not), too few people, a count that changed on the way. Only what could turn the decision, each with who can answer it and how fast.
6. **What happens tomorrow:** the step that can be taken back, who does it, what is left alone. A trial: who is in it, how many a week there really are, how long that takes, reckoned and not guessed; the figure that decides, one that must not get worse, and what is done for **every** outcome, the one in between too. Too few people for a trial: say so and name another way.

Before it goes out, hold each figure of the text against its table once more.

## Inputs
- The question: which task, page or flow, and what decision.
- The data: funnel or event exports, heatmap images, recordings, search logs, form field data; the period, the audience, the devices.
- How it was collected: sampling, consent, known tracking gaps.

## Process
1. **Can the number be trusted?** Most surprising numbers are a matter of counting. Before any thought about the design, go through `references/reading-numbers.md`: what the event really records, whether the base moved, whether the step can be skipped, what else happened that week, whether one group hides another. Then period, sample, bots, internal traffic and tracking that changed on the way. What cannot be checked here is asked of whoever built the tracking, as one precise question.
2. **Where.** The largest drop, split by device, new or returning, and source. A drop is a place, not a cause.
3. **Which shape.** One steep step, a steady loss over many, a curve that levels off, two humps: each points to another kind of question (same reference). The shape gives a direction for looking, never a finding.
4. **Paths, searches, forms.** Loops, going back and forth, leaving for search or help; queries without a result; fields corrected or left most.
5. **Heatmaps,** read for what they are. Pages with changing content mix several screens: check first.
   | Type | Shows | Common misreading |
   |---|---|---|
   | Click or tap map | Where people click, also on what is not clickable | Many clicks can be success or confusion |
   | Scroll map | How far people scroll | Bands depend on page length and screen; compare by device |
   | Move map | Where the pointer went | Not where people looked |
6. **Recordings.** Choose by segment and outcome, completed and abandoned, not the dramatic ones. Count how many show repeated taps, dead clicks, fields edited again, waiting before a step.
7. **Hypotheses that can fail.** For each: who, what they meet, why it would produce this number, **what we would see if it is wrong**, and the cheapest look that tells. Test first what is quickest to rule out and would change the decision, not what sounds likeliest.
8. **Findings.** What a finding needs depends on what it says:
   | Kind | Says | Needs |
   |---|---|---|
   | Descriptive | what happened, where, how often: "38% leave at the payment step" | one source is enough once step 1 is passed |
   | Explanatory | why people did it | evidence of another kind that can show a reason, such as interviews, observation or an error log, and a look at the other explanations. Until then it is a hypothesis |
   | Causal | X changed Y, and by how much | an experiment (`xnm-ab-test-plan`), or a comparison that rules out the other causes: V3 in `validity.md` of `xnm-research-review`. Two sources that agree do not replace it |

   Two charts from one event are one source. Interviews, a survey or tickets that belong to a finding, or contradict it: `xnm-research-synthesis`.

## Rules
| Code | Rule |
|---|---|
| BHV-01 | Every number states its period, audience, device, base and unit (people, visits, events) |
| BHV-02 | Behaviour is described; motives are never inferred from clicks |
| BHV-03 | A heatmap is read with its type, sample and device, never from colour alone: "18% of clicks land on a photo that does nothing", not "the red area is liked" |
| BHV-04 | Recordings are counted ("7 of 30"), not told as stories |
| BHV-05 | Recordings and logs are personal data: inputs masked, consent in place, nothing identifying in the report |
| BHV-06 | Findings stand apart from hypotheses. A hypothesis names what would show it wrong |
| BHV-07 | No redesign is proposed for a number whose event, base and step have not been checked. If they cannot be checked, that is the first thing the answer says |
| BHV-08 | An average is split before it is explained |
| BHV-09 | Every finding is marked descriptive, explanatory or causal and is worded no more strongly than its kind of evidence allows |
| BHV-10 | Active, returned, activated, lost: each names its act, unit and period. The period fits how often the need arises |
| BHV-11 | A group whose time is not over is open, never lost; groups are compared at the same age |
| BHV-12 | An early act that goes with staying is a hypothesis. It holds in both halves of the people before it is named, and is judged by staying |
| BHV-13 | A cause is named with what else was looked at and ruled out, and with shown, likely, possible or not known |
| BHV-14 | A size is a range with a reason for each end; a factor nobody knows stays open |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Cause from clicks | "Users don't trust the checkout." | "38% leave at the payment step; on mobile 52%. Why is not shown by this data." |
| Number without frame | "Conversion is 3%." | "3.1% of 41,000 visits, 1 to 30 June, all devices, internal traffic removed." |
| Number not checked | "Half give up at the profile. Redesign it." | "The profile can be filled in later, so part of this half has lost nothing. First count who fills it in within a week." |
| Hypothesis | "People are confused by the form." | "The form refuses postcodes with a space. If so, errors on that field are high on phones that add one, and flat elsewhere." |
| Retention | "Retention dropped to 12% in June." | "June has had three weeks; week 4 is open. At week 2 it stands where April and May stood." |
| Activation | "Get everyone to 5 imports, then they stay." | "Those with an import stay more often (+23 points, both halves). Whether the import does it: try it on a part." |
| Next step | "Redesign the page." | "Look at the error log of the field today. Only if it is flat: five sessions on the payment step." |

## Output
```
# Behaviour analytics review – <flow> – <period>
## Question · Data sources and their limits
## Observations (what, where, how many, which segment, source)
## Can the numbers be trusted? (what was checked, what is open)
## Findings (descriptive, explanatory or causal, with the evidence for each)
## Hypotheses, in the order to test (who, why, what would show it wrong, cheapest look)
## Opportunities: whose difficulty, size low to high, what to do, what must not get worse, who decides (only if asked for or clear)
## Tracking gaps to fix
```

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/attribution.md`

# Which channel brought it?

Read with `xnm-behavior-analytics-review` when success is credited to a channel, campaign, message or touch, or a budget is to be moved by such a report. Examples are invented.

**Credit is not effect.** A model (last touch, first touch, shared, "data-driven") divides orders that happened among the touches that were seen. What would have been ordered **without** the channel is not in it. Say which of the two is asked: "where do people come from" can be answered with credit, "what should we cut" cannot.

## Read the report
1. **Add up the claims.** Each platform counts for itself: 665 claimed, 540 real orders. Only the own ledger counts.
2. **Same window, same rule?** Click or view, 1, 7 or 28 days, date of the click or of the order. A new rule looks like a new effect.
3. **Who would have come anyway?** The nearer a touch stands to the order, the more it collects people already decided: the own brand name in search, reminders about a full basket, mail to regulars. Touches that begin the way get too little.
4. **Whom does it not see?** No consent, a second device, a friend's advice. Say how large "unknown" is, and new and known customers apart.

## Find the effect
Leave the channel out for people or regions drawn by lot, and judge by **all** orders of both parts in the own ledger, not by the channel's own count. Only on or off: `without-a-split.md` of `xnm-ab-test-plan`. Asking new customers how they first heard of it gives a hint, no effect. Begin with the channel that costs much and stands nearest to the order; write down first what each result will lead to.

**Until then** no large shift of money and no invented "true share". A channel is not cut because its last-touch figure is small.

**Sources:** paid search at eBay: ads on the own brand name had no measurable short-term benefit, and returns were a fraction of what figures without an experiment said: Blake, Nosko and Tadelis, NBER 20171 (2014; Econometrica 2015). 15 experiments at Facebook, where reckoning from observed data often missed the result of the split: Gordon and others, Marketing Science (2019). Both are large advertisers in the United States; direction, not size, carries over. The order of the steps is ours.

---

## File: `references/opportunity-size.md`

# From a finding to a decision

Read with `xnm-behavior-analytics-review` when figures should say what to improve, or what an improvement could bring. It ends at the measure of the product. Cost, money and whether to invest belong to the business case; the order of a list to `xnm-prioritization`. Examples are invented.

## 1. A finding is not yet an opportunity
| Level | Example |
|---|---|
| Finding | 38% leave at the address step; phones 52%, others 27% |
| Opportunity: whose difficulty, in which moment | People on phones cannot get a valid address accepted |
| Not one | "Raise the address step to 80%": a wish. "Add autofill": a solution |

If the reason is only a guess, the opportunity is **"find out why"**, and that is the next step. The tree from outcome to opportunity, solution and assumption: `opportunity-tree.md` in the references of `xnm-discovery-plan`.

## 2. How large
`people who meet it in a period × lift of the step × share that goes on to the result`

1. **People:** those who really reach the step, in persons and a natural period. Not all users.
2. **Lift, as low, middle, high,** each with its reason. In this order: an own earlier change of the same kind · the gap to a comparable group · repairs elsewhere · judgement, called so. Low may be nothing: most ideas that are tested do not move their measure.
3. **What follows:** those who are won back are less keen than those who came through anyway. Take a lower share for the rest of the way than today's.
4. `product_numbers.py size` reckons it, says which figure makes the range wide, and with `--need` how high the step must come to be worth it. Often that is the better question: "It pays from 69% on; the best group stands at 71%."
5. **The best group is a ceiling, no goal.** Desktop is no measure for phones as long as other people with other tasks sit there.

- Opportunities on one path are not added up: the same people are won only once. Reckon them one after the other.
- No false exactness: "about 100 to 600, most likely 300 a month".
- **No data for a factor:** leave it open, give the result for two or three values. Never an invented rate.
- **Small and grave** (safety, access, money lost, people shut out) stands beside the list, whatever its size.
- Also reckon what it costs people: more reminders, one more field, a harder way out are no gain.

## 3. What to do with it
| Reason known? | Size | Then |
|---|---|---|
| shown or likely, a fault | any | repair it; no experiment for a fault |
| likely | large enough | about three solutions, the cheapest test of the riskiest assumption |
| guess | large even in the low case | find out why first; say how long that takes |
| guess | only large in the high case | the one figure that decides, then look again |
| any | small even in the high case | leave it, and write that down |
| nothing weak found | | keep and guard; look for another group or need |

## 4. The line a team can decide on
`what we saw (kind, how sure) → whose difficulty → size low to high → what we propose → what must move first, what later, what must not get worse → what would make us stop → who decides, by when`

**Example.** "On phones the form refuses postcodes with a space (shown; error log). 12,000 people a month meet the step, 62% pass. Repaired, about 100 to 600 more orders a month, most likely 300; the width comes from how many errors end the visit. Repair it this week; nothing to test. First to move: errors on the field, within a day. Then the step on phones. Must not get worse: parcels that come back. If the step stays at 62% after two weeks, the reason was another. Decides: owner of the checkout, by Thursday."

Write the expectation down **before** the release (`prediction-and-result.md` in the references of `xnm-design-decision-record`) and set the size beside the outcome afterwards. After some rounds the team knows by how much it overrates.

**Sources:** range with reasons, comparable cases, effects further down the path, comparison afterwards: the guide to opportunity sizing of Shopify Engineering. Baseline, comparable changes, and from which lift on it is worth it: Teresa Torres, "How to estimate the expected impact of a product change". One third of the ideas tested at Microsoft improved their measure: Kohavi and others (2009), quoted in their encyclopedia entry (2023). Estimates of a return are no forecast: Nielsen Norman Group, "Calculating ROI for Design Projects".

---

## File: `references/product-performance.md`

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

## File: `references/reading-numbers.md`

# Reading a number before explaining it

Read with `xnm-behavior-analytics-review`. All examples are invented.

## Is it counted right?
| Ask | Because | Quick look |
|---|---|---|
| What makes the event fire: opening, tapping, or the answer of the server? Once, or each time? | "Order sent" may only mean that the button was shown | the definition, then one own run through the flow with the log open |
| Did the top or the bottom of the share move? | A campaign brings people who only look. The share falls and as many buy as before | the two plain counts side by side |
| Must everybody pass this step, in this order? | People skip it, come back later, or enter in the middle | who reached the end without it |
| How long does one have to finish? | Those who return tomorrow count as lost today | the same funnel with a longer window |
| What else changed that week? | release, price, campaign, holiday, breakdown, new consent banner, new tracking | a line of dates under the chart |
| Is one person one row? | devices, cleared cookies, shared accounts | visits and signed-in people compared |
| Does it hold in each group? | The mix can change while no group does, and a total can even point the other way from all its parts | the same number by device, new or known, source |
| Is it large enough to mean anything? | small counts jump | the interval, `xnm-ux-statistics` |

If the difference disappears in one of these, say so and stop: that is the result. A figure that looks too good or too strange is checked twice.

## What the shape suggests
| Shape | Look first at | It could also be |
|---|---|---|
| One steep step, flat before and after | something that blocks there: a demand, an error, a price, a thing they do not have at hand | an optional step; an event that is missing on one device |
| A steady loss at every step | length and effort of the whole, or people who never meant to finish. Cutting one step moves the end only a little | a wide entrance: the wrong people come in |
| Coming back falls, then levels off | those who stay have found a use: what do they do in the first days that the others do not? | only those with an old habit are left |
| Coming back falls and keeps falling | whether it is worth returning at all, before the first screens are polished | something needed once a year, looked at by the week |
| Falls, then rises again | what brought people back: a reminder, a season, a new function | people who left are no longer in the base |
| Two humps in time or number | two kinds of people or tasks: separate them before any average | a time-out, or a tab left open |
| A sudden step up or down on one day | what was released or measured differently that day | an outside event |
| A slow slope over months | who comes in, how the mix changes | a season: compare with last year |

An average between two humps describes nobody. Each row is a place to look, with at least one other reading; none is a cause.

## When a number got better
Ask what people came for, and look one step later: finished more often and understood less, faster and with more corrections, fewer calls because the number is hidden. How a measure rises while people are worse off: `metric-record.md` in the references of `xnm-ux-metrics-heart`.

## The order of testing
| Hypothesis | Wrong if | Cheapest look | Time |
|---|---|---|---|
| The event is missing on tablets | tablets show orders without it | one query | an hour |
| The postcode field refuses valid entries | its errors are as rare as elsewhere | error log | an hour |
| People want to see the delivery cost first | those who saw it earlier leave as often | recordings, then five sessions | a week |

Leave out a hypothesis that no result could speak against. If all are cheap, start with the one that would change the decision most.

**Sources:** Nielsen Norman Group, "Three Uses for Analytics in User-Experience Practice" (2013): look for the place, form a hypothesis, check with another method. Reading of retention curves: Amplitude, "Retention curve". The rest is common practice in product analysis.

---

## File: `references/root-cause.md`

# A figure moved. Why?

Read with `xnm-behavior-analytics-review` when a measure rose or fell and somebody asks for the reason. Work from cheap to dear, and stop where the question is answered. Examples are invented.

**Something may be broken now** (payments, sign-in, safety): say so first and hand it to those who can look at once. The analysis follows.

## 1. Pin it down
One sentence: which measure, from what to what, since when, against what. "Orders per visitor fell from 3.1% to 2.6%, week of 4 May against the four weeks before."
- **Is it a move at all?** Beside the usual ups and downs of the last 8 to 12 periods, and the same weekday or season. Within them: say so and stop. A very bad week is followed by a normal one without anybody's doing.
- **When did it begin?** The day, better the hour. A step points to an event; a slope to people or habits.

## 2. Is it the counting?
`reading-numbers.md`. Counting is the usual suspect when it begins with a release, touches one platform, or falls to nearly nothing. Second source: the ledger, the server, support.

## 3. Where in the reckoning?
Take the measure apart along what **really adds up or multiplies** (`north-star-and-tree.md` in the references of `xnm-ux-metrics-heart`) and follow the branch that carries the change.
- Product of factors, such as visitors × share that buys × worth of an order: `product_numbers.py factors`.
- Two parts can hide each other: visitors up, share down, total flat is two findings.

## 4. Who, or who came?
Split by what **existed before the change**: platform, version, source, new or known, country, plan. For a share `product_numbers.py split` parts the change exactly into two:

| Part | Means | Leads to |
|---|---|---|
| **inside the groups** | the same kind of people behave differently | product, price, fault, outside event |
| **who came** | other people than before | campaign, source, season. A redesign answers nothing here |

- Compare what a group **adds to the change** with its size. The group with the greatest fall can be too small to matter.
- Every group fell alike: the cause is common to all; stop splitting. One fell and the rest did not: the cause has to explain **both**.
- Total against all groups: report the groups.
- Twenty splits always show a "worst" one. What was found by searching is checked on other days or a second source before it is told.
- Not by what the change itself has altered, such as "those who finished".

## 5. What happened at that time?
Line up releases, flags, prices, campaigns, faults, competitors, holidays, law. Then test each candidate against the facts, in a table:

| Candidate | Began on the day, or after the delay this cause would need? | Hits only those who fell? | Explains the size? | Would also have moved | Did it? |
|---|---|---|---|---|---|
| New address form, 4 May | yes, 14:00 | yes, phones | yes: 71% to 58% at that step | errors on the postcode | up four times |
| End of the campaign, 1 May | no, 3 days earlier | no, all sources | a fifth at most | visitors | down 6% |

The delay is stated before looking, with its reason: a new price reaches cancellations only at the next renewal. A candidate that fails one of the first three is out or carries only a part. **Look for the one thing that would speak against the favourite.** Two causes at once are common: say what each explains and what remains unexplained.

## 6. How sure
| Word | Needs |
|---|---|
| **Shown** | taken back or switched off and the figure returned; or a split by chance; or the fault reproduced and its count covers the size |
| **Likely** | passes all tests above, the others fail |
| **Possible** | fits in time only |
| **Not known** | say what was ruled out, and the one look that would tell |

"Why" that lies in people's heads is not in the log: five talks with those who stopped (`xnm-user-interviews`).

## Answer
What moved and by how much, where it sits, the cause with its word, what was ruled out, what to do now and what would prove it.

**Example.** "Likely the new address form. The share that orders fell by 0.5 points; 0.4 of them come from phones, inside the group and not by other visitors. It began on 4 May at 14:00 with the form, and postcode errors rose four times. The end of the campaign explains at most 0.1. Switch the form back for half of the phones today: if it is the form, their share returns within two days."

**Sources:** change of a share by groups and by mix, and totals that run against their parts: "Making sense of KPI changes", Towards Data Science; its parts only come near the total, ours add up (half and half between the two periods). Parts that reckon and parts that influence: Mixpanel, "Metric trees best practices". The tests of a candidate follow the usual questions for a cause (V3 in `validity.md` of `xnm-research-review`); the words for how sure are ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
