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

## File: `scripts/product_numbers.py`

```python
#!/usr/bin/env python3
"""How a live product does, counted from an export: who comes back, who is gained and lost, where people stop, what moved a share, what a repair could bring.
Standard library only, no network, changes no file.

  python product_numbers.py rhythm events.csv --event order --watch 60
        how long until people do it a second time: the period in which "active" makes sense
  python product_numbers.py cohorts events.csv --start sign_up --back order --every 7 --periods 8 [--group month]
        of those who began, how many did it again in each period after their own start
  python product_numbers.py balance events.csv --event order --every 28
        people active in each period: kept, new, back after a pause, lost
  python product_numbers.py depth events.csv --event order --days 28
        on how many days people did it, and how much of the use hangs on a few
  python product_numbers.py activation events.csv --start sign_up --try "import>=1,share>=1,edit>=5" --first 7 --back edit --kept 28-56 [--by plan]
        which early act goes with staying, checked in the older and in the newer half of the people. A hypothesis, never a cause
  python product_numbers.py funnel events.csv --steps view,cart,pay --within 7 [--by device]
        people, not events; steps in this order, counted from the first step of each person
  python product_numbers.py split groups.csv
        why a share moved between two periods: the groups themselves, or who came. Columns: group,base_1,hits_1,base_2,hits_2
  python product_numbers.py factors "visitors 41000 44000" "share that buys 0.031 0.026" "worth of an order 40 41"
        a result that is a product of factors: how much of its change each one carries
  python product_numbers.py size --people 12000 --now 62 --to 64 67 70 [--then 40 50 60] [--best 71] [--need 400]
        what lifting one step could bring in a period: low, middle, high

events.csv holds one row for each event, with the columns person, time (2026-03-14 or 2026-03-14T10:22:00) and event; other names: --columns user_id,ts,name.
--until 2026-06-30 says up to when the export is complete; without it the last event in the file counts. Shares are given in per cent. --json gives the figures.
People whose time is not over yet are left out of a cell and never counted as lost.
What it cannot see: whether an event means what its name says, one person with two accounts, people who refused tracking, why anything happened.
Exit code: 0 calculated, 2 wrong call or unusable data.
"""
import argparse, csv, json, math, pathlib, re, sys
from datetime import datetime, timedelta, timezone


class Bad(ValueError):
    pass


# --- reading ----------------------------------------------------------------------------------------------------------------------
def rows_of(path):
    path = pathlib.Path(path)
    with path.open(encoding="utf-8-sig", newline="") as f:
        first = f.readline()
        f.seek(0)
        sign = "\t" if path.suffix.lower() == ".tsv" else ";" if first.count(";") > first.count(",") else ","
        reader = csv.DictReader(f, delimiter=sign)
        rows = list(reader)
    if not rows:
        raise Bad("no rows in %s" % path.name)
    return rows, reader.fieldnames


def moment(text):
    try:
        t = datetime.fromisoformat(text.strip().replace("Z", "+00:00"))
    except ValueError:
        raise Bad("not a time I can read: %r; write 2026-03-14 or 2026-03-14T10:22:00" % text)
    return t


def events_of(path, names="person,time,event", by=None):
    """[(person, time, event, group)], in order of time."""
    rows, there = rows_of(path)
    wanted = [n.strip() for n in names.split(",")]
    if len(wanted) != 3:
        raise Bad("--columns needs three names: person, time, event")
    for n in wanted + ([by] if by else []):
        if n not in there:
            raise Bad("no column %r; there are: %s" % (n, ", ".join(there)))
    out = []
    for i, r in enumerate(rows, 2):
        cells = [(r[n] or "").strip() for n in wanted]
        if "" in cells:
            raise Bad("line %d: person, time or event is empty; decide first what such rows are" % i)
        out.append((cells[0], moment(cells[1]), cells[2], (r[by] or "").strip() or "(empty)" if by else None))
    aware = {e[1].tzinfo is not None for e in out}
    if len(aware) > 1:
        raise Bad("some times have a time zone and some have none")
    if aware == {True}:
        out = [(p, t.astimezone(timezone.utc).replace(tzinfo=None), e, g) for p, t, e, g in out]
    return sorted(out, key=lambda e: e[1])


def up_to(events, until):
    """The events of the time in which the export is complete, and its end."""
    if not until:
        return events, events[-1][1]
    end = moment(until)
    if end.tzinfo:
        end = end.astimezone(timezone.utc).replace(tzinfo=None)
    if len(until.strip()) == 10:                            # a day counts to its end
        end += timedelta(days=1)
    events = [e for e in events if e[1] < end]
    if not events:
        raise Bad("no event before the end given")
    return events, end


def known(events, *names):
    there = {e[2] for e in events}
    for n in names:
        if n not in there:
            raise Bad("no event %r; there are: %s" % (n, ", ".join(sorted(there)[:20])))


def above_zero(**named):
    for n, v in named.items():
        if v <= 0:
            raise Bad("%s has to be above zero" % n)


# --- calculations: each gives a dictionary ------------------------------------------------------------------------------------------
def firsts(events, start):
    began = {}
    for p, t, e, _ in events:
        if e == start:
            began.setdefault(p, t)
    return began


def rhythm(events, event, watch=60, until=None):
    """Days from the first to the second day with the event, for people who were watched long enough."""
    above_zero(watch=watch)
    events, end = up_to(events, until)
    known(events, event)
    days = {}
    for p, t, e, _ in events:
        if e == event:
            days.setdefault(p, set()).add(t.date())
    began = firsts(events, event)
    ripe = [p for p in began if began[p] + timedelta(days=watch) <= end]
    if not ripe:
        raise Bad("nobody could be watched for %g days" % watch)
    gaps = []
    for p in ripe:
        d = sorted(days[p])
        if len(d) > 1 and (d[1] - d[0]).days <= watch:
            gaps.append((d[1] - d[0]).days)
    gaps.sort()
    at = lambda q: gaps[max(0, math.ceil(q * len(gaps)) - 1)] if gaps else None
    return {"event": event, "watched_days": watch, "people": len(ripe), "came_a_second_time": len(gaps), "half_within": at(.5), "eighty_of_100_within": at(.8), "ninety_of_100_within": at(.9)}


def depth(events, event, days=28, until=None):
    above_zero(days=days)
    events, end = up_to(events, until)
    known(events, event)
    if end - timedelta(days=days) < events[0][1].replace(hour=0, minute=0, second=0, microsecond=0):
        raise Bad("the file covers fewer than %d days" % days)
    on, times = {}, {}
    for p, t, e, _ in events:
        if e == event and t >= end - timedelta(days=days):
            on.setdefault(p, set()).add(t.date())
            times[p] = times.get(p, 0) + 1
    if not on:
        raise Bad("nobody did it in these days")
    order = sorted(times.values(), reverse=True)
    top = max(1, math.ceil(len(order) / 10))
    lengths = [min(len(d), days) for d in on.values()]
    return {"event": event, "days": days, "people": len(on), "people_by_number_of_days": {str(k): lengths.count(k) for k in sorted(set(lengths))},
            "middle_number_of_days": sorted(lengths)[(len(lengths) - 1) // 2], "top_tenth_people": top, "share_of_events_by_top_tenth": sum(order[:top]) / sum(order)}


def gap(x1, n1, x2, n2):
    """Difference of two shares with its 95 % interval (Agresti-Caffo)."""
    if not n1 or not n2:
        return None
    a, b = (x1 + 1) / (n1 + 2), (x2 + 1) / (n2 + 2)
    e = 1.959964 * math.sqrt(a * (1 - a) / (n1 + 2) + b * (1 - b) / (n2 + 2))
    return {"difference": x1 / n1 - x2 / n2, "low": max(-1.0, a - b - e), "high": min(1.0, a - b + e)}


def activation(events, start, tries, first, back, kept, until=None):
    """Early acts beside later use. The later window begins after the early one, and only people who were watched to its end count."""
    if not 0 < first <= kept[0] < kept[1]:
        raise Bad("the window of staying has to begin when the first days are over: --first 7 --kept 28-56")
    events, end = up_to(events, until)
    known(events, start, back, *(t[0] for t in tries))
    began = firsts(events, start)
    ripe = [p for p in began if began[p] + timedelta(days=kept[1]) <= end]
    if len(ripe) < 2:
        raise Bad("fewer than two people were watched for %g days" % kept[1])
    early, stayed, group = {}, set(), {}
    for p, t, e, g in events:
        if p in began and t >= began[p]:
            age = (t - began[p]).total_seconds() / 86400
            if e == start and p not in group:
                group[p] = g
            if age < first:
                early[(p, e)] = early.get((p, e), 0) + 1
            if e == back and kept[0] <= age < kept[1]:
                stayed.add(p)
    ripe.sort(key=lambda p: began[p])
    half = len(ripe) // 2

    def table(people, act, least):
        did = [p for p in people if early.get((p, act), 0) >= least]
        rest = [p for p in people if early.get((p, act), 0) < least]
        x, y = sum(p in stayed for p in did), sum(p in stayed for p in rest)
        return {"did": len(did), "did_and_stayed": x, "did_not": len(rest), "did_not_and_stayed": y, "gap": gap(x, len(did), y, len(rest))}
    out = []
    for act, least in tries:
        r = {"act": "%s at least %d times" % (act, least), **table(ripe, act, least), "older_half": table(ripe[:half], act, least)["gap"], "newer_half": table(ripe[half:], act, least)["gap"]}
        names = {group[p] for p in ripe}
        if names != {None}:
            r["groups"] = {g: table([p for p in ripe if group[p] == g], act, least) for g in sorted(names)}
        out.append(r)
    return {"start": start, "first_days": first, "back": back, "kept": list(kept), "people": len(ripe), "stayed": sum(p in stayed for p in ripe), "too_recent": len(began) - len(ripe), "acts": out}


def factors(items):
    """A product of factors, before and after. The change is divided by logarithms, so that the parts add up."""
    if len(items) < 2:
        raise Bad("at least two factors are needed")
    if any(v <= 0 for _, a, b in items for v in (a, b)):
        raise Bad("every factor has to be above zero before and after")
    a, b = math.prod(i[1] for i in items), math.prod(i[2] for i in items)
    whole = a if math.isclose(a, b) else (b - a) / math.log(b / a)
    return {"before": a, "after": b, "change": b - a, "factors": [{"factor": n, "before": x, "after": y, "ratio": y / x, "part_of_change": whole * math.log(y / x)} for n, x, y in items]}


def cohorts(events, start, back, every=7, periods=8, group="month", until=None):
    above_zero(every=every, periods=periods)
    events, end = up_to(events, until)
    known(events, start, back)
    began, did = firsts(events, start), {}
    for p, t, e, _ in events:
        if e == back and p in began and t >= began[p] and not (start == back and t == began[p]):
            did.setdefault(p, set()).add(int((t - began[p]).total_seconds() // (every * 86400)))

    def name(t):
        return t.strftime("%Y-%m") if group == "month" else (t - timedelta(days=t.weekday())).strftime("%Y-%m-%d")

    def line(people):
        cells = []
        for k in range(periods + 1):
            ripe = [p for p in people if began[p] + timedelta(days=every * (k + 1)) <= end]
            cells.append({"period": k, "of": len(ripe), "count": sum(k in did.get(p, ()) for p in ripe), "whole": len(ripe) == len(people)})
        return cells
    groups = {}
    for p, t in began.items():
        groups.setdefault(name(t), []).append(p)
    return {"start": start, "back": back, "every": every, "file_begins": str(events[0][1]), "complete_until": str(end),
            "groups": [{"began": g, "people": len(ps), "cells": line(ps)} for g, ps in sorted(groups.items())], "all": {"people": len(began), "cells": line(list(began))}}


def balance(events, event, every=28, until=None):
    above_zero(every=every)
    events, end = up_to(events, until)
    known(events, event)
    first, times = events[0][1], [(p, t) for p, t, e, _ in events if e == event]
    count = int((end - first).total_seconds() // (every * 86400))
    if count < 3:
        raise Bad("the file covers fewer than three whole periods of %g days; take a shorter period or a longer export" % every)
    active = [set() for _ in range(count)]
    before, begin = set(), end - timedelta(days=every * count)          # seen before the first whole period
    for p, t in times:
        if t < begin:
            before.add(p)
        else:
            active[min(count - 1, int((t - begin).total_seconds() // (every * 86400)))].add(p)
    seen, out = before | active[0], []
    for i in range(1, count):
        now, last = active[i], active[i - 1]
        new = now - seen
        out.append({"ends": str(end - timedelta(days=every * (count - 1 - i))), "active": len(now), "kept": len(now & last), "new": len(new),
                    "back_after_a_pause": len(now - last - new), "lost": len(last - now), "active_before": len(last)})
        seen |= now
    return {"event": event, "every": every, "file_begins": str(first), "periods": out}


def funnel(events, steps, within, by=None, until=None):
    above_zero(within=within)
    if len(steps) < 2 or len(set(steps)) != len(steps):
        raise Bad("at least two different steps are needed")
    events, end = up_to(events, until)
    known(events, *steps)
    span = timedelta(days=within)
    mine = {}
    for p, t, e, g in events:
        if e in steps:
            mine.setdefault(p, []).append((t, e, g))
    reached, groups, young, outside = {}, {}, 0, 0
    for p, list_ in mine.items():
        first = next(((t, g) for t, e, g in list_ if e == steps[0]), None)
        if not first:
            outside += any(e == steps[-1] for _, e, _ in list_)
            continue
        if first[0] + span > end:
            young += 1
            continue
        window = [(t, e) for t, e, _ in list_ if first[0] <= t <= first[0] + span]
        depth, at = 1, first[0]
        for s in steps[1:]:
            hit = next((t for t, e in window if e == s and t >= at), None)
            if hit is None:
                break
            depth, at = depth + 1, hit
        reached[p] = (depth, {e for _, e in window})
        groups.setdefault(first[1], []).append(p)
    if not reached:
        raise Bad("nobody has had the whole %g days yet" % within)

    def line(people):
        return [sum(reached[p][0] > i for p in people) for i in range(len(steps))]
    finished = [p for p in reached if steps[-1] in reached[p][1]]
    out = {"steps": steps, "within": within, "people": line(list(reached)), "too_recent": young, "reached_the_end_without_the_first_step": outside,
           "reached_the_end": len(finished), "of_these_without": {s: sum(s not in reached[p][1] for p in finished) for s in steps[1:-1]}}
    if by:
        out["by"], out["groups"] = by, {str(g): line(ps) for g, ps in sorted(groups.items(), key=lambda x: -len(x[1]))}
    return out


def split(rows):
    """Parts of the change of a share: inside the groups, and by who came. They add up exactly."""
    n1, n2 = sum(r[1] for r in rows), sum(r[3] for r in rows)
    if len(rows) < 2 or len({r[0] for r in rows}) != len(rows):
        raise Bad("at least two groups are needed, each once")
    for g, b1, h1, b2, h2 in rows:
        if not (0 <= h1 <= b1 and 0 <= h2 <= b2):
            raise Bad("group %r: hits have to lie between 0 and the base" % g)
    if not n1 or not n2:
        raise Bad("one of the two periods is empty")
    t1, t2 = sum(r[2] for r in rows) / n1, sum(r[4] for r in rows) / n2
    middle, out = (t1 + t2) / 2, []
    for g, b1, h1, b2, h2 in rows:
        if not b1 and not b2:
            continue
        r1 = h1 / b1 if b1 else h2 / b2                     # a group that is new or gone changes who came, not how a group behaves
        r2 = h2 / b2 if b2 else r1
        s1, s2 = b1 / n1, b2 / n2
        out.append({"group": g, "share_of_base_1": s1, "share_of_base_2": s2, "rate_1": r1 if b1 else None, "rate_2": r2 if b2 else None,
                    "inside": (s1 + s2) / 2 * (r2 - r1), "who_came": (s2 - s1) * ((r1 + r2) / 2 - middle)})
    moves = [r["rate_2"] - r["rate_1"] for r in out if None not in (r["rate_1"], r["rate_2"])]
    change = t2 - t1
    against = bool(moves) and change != 0 and all(m * change <= 0 for m in moves) and any(m * change < 0 for m in moves)
    return {"rate_1": t1, "rate_2": t2, "change": change, "inside": sum(r["inside"] for r in out), "who_came": sum(r["who_came"] for r in out),
            "total_runs_against_every_group": against, "groups": sorted(out, key=lambda r: -abs(r["inside"] + r["who_came"]))}


def size(people, now, to, then=None, best=None, need=None):
    then = then or [100.0]
    above_zero(people=people)
    if len(to) != 3 or len(then) not in (1, 3):
        raise Bad("give low, middle and high: --to 64 67 70, and one or three values for --then")
    if any(not 0 <= v <= 100 for v in [now, *to, *then] + ([best] if best is not None else [])):
        raise Bad("shares lie between 0 and 100 per cent")
    if sorted(to) != to or sorted(then) != then:
        raise Bad("low, middle and high have to rise")
    then = then * 3 if len(then) == 1 else then
    gain = lambda t, d: people * (t - now) * d / 1e4
    out = {"low": gain(to[0], then[0]), "middle": gain(to[1], then[1]), "high": gain(to[2], then[2]),
           "width_from": {"the lift": gain(to[2], then[1]) - gain(to[0], then[1]), "what follows": gain(to[1], then[2]) - gain(to[1], then[0])}}
    if best is not None:
        out["if_all_were_like_the_best_group"] = gain(best, then[1])
        out["high_goes_beyond_the_best_group"] = to[2] > best
    if need is not None:
        if not then[1]:
            raise Bad("nothing follows from the step, so no lift is enough")
        wanted = now + need * 1e4 / (people * then[1])
        out["share_needed"] = wanted if wanted <= 100 else None
    return out


# --- output -------------------------------------------------------------------------------------------------------------------------
def pc(a, b):
    return "%.1f %%" % (100 * a / b) if b else "–"


def lines_of(kind, r):
    if kind == "cohorts":
        ks = range(len(r["all"]["cells"]))
        yield "Did %r again, by period of %g days after the own %r. Period 0 is the first one." % (r["back"], r["every"], r["start"])
        yield "began | people | " + " | ".join(str(k) for k in ks)
        for g in r["groups"]:
            yield "%s | %d | %s" % (g["began"], g["people"], " | ".join(pc(c["count"], c["of"]) if c["whole"] else "open" for c in g["cells"]))
        yield "all whose time is over | %d | %s" % (r["all"]["people"], " | ".join("%s of %d" % (pc(c["count"], c["of"]), c["of"]) for c in r["all"]["cells"]))
        yield "open: not everybody of this group has had the time yet. In the last line the people differ from cell to cell: compare groups down a column, not this line with itself."
        yield "The file begins %s and is taken as complete until %s. Who began before that is unknown here and may look new." % (r["file_begins"], r["complete_until"])
        if r["start"] == r["back"]:
            yield "Start and return are the same event, so period 0 counts only a second time within the first period."
    elif kind == "rhythm":
        yield "%d people were watched for %g days after their first %r; %s did it on a second day." % (r["people"], r["watched_days"], r["event"], "%d (%s)" % (r["came_a_second_time"], pc(r["came_a_second_time"], r["people"])))
        if r["half_within"] is not None:
            yield "Of those, half within %d days, 80 of 100 within %d, 90 of 100 within %d." % (r["half_within"], r["eighty_of_100_within"], r["ninety_of_100_within"])
            if r["eighty_of_100_within"] > r["watched_days"] / 2:
                yield "The 80 lie late in the time watched: watch longer, the true rhythm may be slower."
        yield "Only people who came back are in these days. The rhythm of the task itself is asked of people, not read here."
    elif kind == "depth":
        yield "%d people with %r in the last %d days; the middle one on %d day(s)" % (r["people"], r["event"], r["days"], r["middle_number_of_days"])
        yield "days: people | " + " | ".join("%s: %d" % x for x in r["people_by_number_of_days"].items())
        yield "The most active tenth (%d people) did %s of it." % (r["top_tenth_people"], "%.0f %%" % (100 * r["share_of_events_by_top_tenth"]))
    elif kind == "activation":
        span = lambda g: "–" if not g else "%+.1f points (%+.1f to %+.1f)" % (100 * g["difference"], 100 * g["low"], 100 * g["high"])
        yield "%d people, watched to day %g after %r; %d (%s) did %r in days %g to %g. Not yet watched long enough: %d." % (r["people"], r["kept"][1], r["start"], r["stayed"], pc(r["stayed"], r["people"]), r["back"], r["kept"][0], r["kept"][1], r["too_recent"])
        yield "act in the first %g days | did it | stayed of these | stayed of the others | difference | part of all who stayed" % r["first_days"]
        for a in r["acts"]:
            yield "%s | %d (%s) | %s | %s | %s | %s" % (a["act"], a["did"], pc(a["did"], r["people"]), pc(a["did_and_stayed"], a["did"]), pc(a["did_not_and_stayed"], a["did_not"]), span(a["gap"]), pc(a["did_and_stayed"], r["stayed"]))
            yield "   older half %s · newer half %s" % (span(a["older_half"]), span(a["newer_half"]))
            for g, t in a.get("groups", {}).items():
                yield "   %s: %s of %d · %s of %d · %s" % (g, pc(t["did_and_stayed"], t["did"]), t["did"], pc(t["did_not_and_stayed"], t["did_not"]), t["did_not"], span(t["gap"]))
        if len(r["acts"]) > 1:
            yield "%d acts were tried. The best of many looks better than it is: trust only what holds in both halves." % len(r["acts"])
        yield "Keen people do more and stay longer. This does not show that leading others to the act makes them stay."
    elif kind == "factors":
        yield "From %.6g to %.6g: %+.6g" % (r["before"], r["after"], r["change"])
        yield "factor | before | after | times | part of the change"
        for f in r["factors"]:
            yield "%s | %g | %g | %.3f | %+.6g" % (f["factor"], f["before"], f["after"], f["ratio"], f["part_of_change"])
        yield "Right only if the factors really multiply to the result. It says where the change sits, not why."
    elif kind == "balance":
        yield "People with %r in periods of %g days" % (r["event"], r["every"])
        yield "period ends | active | kept | new | back after a pause | lost | kept of those before"
        for p in r["periods"]:
            yield "%s | %d | %d | %d | %d | %d | %s" % (p["ends"][:10], p["active"], p["kept"], p["new"], p["back_after_a_pause"], p["lost"], pc(p["kept"], p["active_before"]))
        yield "New means not seen before in this file, which begins %s: the first lines count old customers as new." % r["file_begins"][:10]
    elif kind == "funnel":
        def one(name, n):
            return "%s | %s" % (name, " | ".join("%d (%s, step %s)" % (v, pc(v, n[0]), pc(v, n[i - 1])) if i else str(v) for i, v in enumerate(n)))
        yield "People who got this far within %g days of their first %r" % (r["within"], r["steps"][0])
        yield "group | " + " | ".join(r["steps"])
        yield one("all", r["people"])
        for g, n in r.get("groups", {}).items():
            yield one(g, n)
        yield "Left out, time not over: %d. Reached the end without the first step: %d." % (r["too_recent"], r["reached_the_end_without_the_first_step"])
        for s, n in r["of_these_without"].items():
            if n:
                yield "%d of %d who reached the end never had %r: it can be skipped, or it is not always recorded. The loss there is no real loss." % (n, r["reached_the_end"], s)
    elif kind == "split":
        p = lambda v: "%+.2f points" % (100 * v)
        yield "From %.2f %% to %.2f %%: %s" % (100 * r["rate_1"], 100 * r["rate_2"], p(r["change"]))
        yield "inside the groups: %s · by who came: %s" % (p(r["inside"]), p(r["who_came"]))
        yield "group | share of base | rate | inside | who came"
        rate = lambda v: "–" if v is None else "%.1f %%" % (100 * v)
        for g in r["groups"]:
            yield "%s | %s to %s | %s to %s | %s | %s" % (g["group"], rate(g["share_of_base_1"]), rate(g["share_of_base_2"]), rate(g["rate_1"]), rate(g["rate_2"]), p(g["inside"]), p(g["who_came"]))
        if r["total_runs_against_every_group"]:
            yield "The total moves against every single group. Report the groups, not the total."
        yield "This divides the change by the groups given. Another division gives another picture, and none of them says why."
    else:
        n = lambda v: "{:,.0f}".format(v).replace(",", " ")
        yield "More people with the result in a period: low %s · middle %s · high %s" % (n(r["low"]), n(r["middle"]), n(r["high"]))
        wide = r["width_from"]
        if max(wide.values()) > 0:
            yield "Most of the width comes from %s: find that out first." % max(wide, key=wide.get)
        if "if_all_were_like_the_best_group" in r:
            yield "If everybody were like the best group: %s. A ceiling to compare with, no forecast." % n(r["if_all_were_like_the_best_group"])
            if r["high_goes_beyond_the_best_group"]:
                yield "The high value goes beyond the best group there is. Say why that should be possible."
        if "share_needed" in r:
            yield "To bring what is needed, the step has to reach %s." % ("%.1f %%" % r["share_needed"] if r["share_needed"] is not None else "more than 100 %: it cannot")
        if r["low"] <= 0:
            yield "The low case brings nothing or a loss: say so beside the middle one."
        yield "Holds only for the figures put in. Low and high are chosen by somebody and are no confidence interval."


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="kind", required=True)

    def add(name, file=True):
        p = sub.add_parser(name)
        if file:
            p.add_argument("file")
        if file and name != "split":
            p.add_argument("--columns", default="person,time,event")
            p.add_argument("--until")
        p.add_argument("--json", action="store_true")
        return p
    p = add("cohorts")
    p.add_argument("--start", required=True)
    p.add_argument("--back", required=True)
    p.add_argument("--every", type=float, default=7)
    p.add_argument("--periods", type=int, default=8)
    p.add_argument("--group", choices=("week", "month"), default="month")
    p = add("rhythm")
    p.add_argument("--event", required=True)
    p.add_argument("--watch", type=float, default=60)
    p = add("depth")
    p.add_argument("--event", required=True)
    p.add_argument("--days", type=int, default=28)
    p = add("activation")
    p.add_argument("--start", required=True)
    p.add_argument("--try", dest="acts", required=True)
    p.add_argument("--first", type=float, required=True)
    p.add_argument("--back", required=True)
    p.add_argument("--kept", required=True)
    p.add_argument("--by")
    p = add("factors", file=False)
    p.add_argument("items", nargs="+")
    p = add("balance")
    p.add_argument("--event", required=True)
    p.add_argument("--every", type=float, default=28)
    p = add("funnel")
    p.add_argument("--steps", required=True)
    p.add_argument("--within", type=float, required=True)
    p.add_argument("--by")
    add("split")
    p = add("size", file=False)
    p.add_argument("--people", type=float, required=True)
    p.add_argument("--now", type=float, required=True)
    p.add_argument("--to", type=float, nargs="+", required=True)
    p.add_argument("--then", type=float, nargs="+")
    p.add_argument("--best", type=float)
    p.add_argument("--need", type=float)
    a = ap.parse_args(argv)
    try:
        if a.kind == "cohorts":
            r = cohorts(events_of(a.file, a.columns), a.start, a.back, a.every, a.periods, a.group, a.until)
        elif a.kind == "rhythm":
            r = rhythm(events_of(a.file, a.columns), a.event, a.watch, a.until)
        elif a.kind == "depth":
            r = depth(events_of(a.file, a.columns), a.event, a.days, a.until)
        elif a.kind == "activation":
            tries, kept = [re.fullmatch(r"\s*(.+?)\s*(?:>=\s*([1-9]\d*))?\s*", x) for x in a.acts.split(",")], re.fullmatch(r"([\d.]+)-([\d.]+)", a.kept)
            if not all(tries) or not kept:
                raise Bad("write --try \"import>=1,edit>=5\" and --kept 28-56")
            r = activation(events_of(a.file, a.columns, a.by), a.start, [(m.group(1), int(m.group(2) or 1)) for m in tries], a.first, a.back, tuple(map(float, kept.groups())), a.until)
        elif a.kind == "factors":
            found = [re.fullmatch(r"(.+?)\s+([\d.]+)\s+([\d.]+)", x.strip()) for x in a.items]
            if not all(found):
                raise Bad("write each factor as \"name before after\", with 1000.5 and not 1,000.5")
            r = factors([(m.group(1), float(m.group(2)), float(m.group(3))) for m in found])
        elif a.kind == "balance":
            r = balance(events_of(a.file, a.columns), a.event, a.every, a.until)
        elif a.kind == "funnel":
            r = funnel(events_of(a.file, a.columns, a.by), [s.strip() for s in a.steps.split(",")], a.within, a.by, a.until)
        elif a.kind == "split":
            rows, there = rows_of(a.file)
            wanted = ["group", "base_1", "hits_1", "base_2", "hits_2"]
            if set(wanted) - set(there):
                raise Bad("the columns have to be: %s" % ", ".join(wanted))
            try:
                r = split([(x["group"], *(int(x[c]) for c in wanted[1:])) for x in rows])
            except (TypeError, ValueError) as e:
                raise e if isinstance(e, Bad) else Bad("bases and hits have to be whole numbers without separators")
        else:
            r = size(a.people, a.now, a.to, a.then, a.best, a.need)
    except (Bad, OSError, UnicodeDecodeError) as e:
        print("Not calculated: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(r, indent=1) if a.json else "\n".join(lines_of(a.kind, r)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
