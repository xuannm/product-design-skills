# xnm-behavior-analytics-review

> Read behavioural data about a live product and turn it into findings and research questions. Use to find where people struggle, or to check what a heatmap really shows. Not for defining success metrics (xnm-ux-metrics-heart), significance calculations (xnm-ux-statistics) or running an experiment (xnm-ab-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Behavior Analytics Review

Use when analytics exports, heatmaps or session recordings are available. This data shows what people did, at scale, and nothing about why. The skill reads each source for what it can support and hands the open questions to qualitative research.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-behavior-analytics-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `analysis`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Cause from clicks | "Users don't trust the checkout." | "38% leave at the payment step; on mobile 52%. Why is not shown by this data." |
| Number without frame | "Conversion is 3%." | "3.1% of 41,000 visits, 1 to 30 June, all devices, internal traffic removed." |
| Number not checked | "Half give up at the profile. Redesign it." | "The profile can be filled in later, so part of this half has lost nothing. First count who fills it in within a week." |
| Hypothesis | "People are confused by the form." | "The form refuses postcodes with a space. If so, errors on that field are high on phones that add one, and flat elsewhere." |
| Next step | "Redesign the page." | "Look at the error log of the field today. Only if it is flat: five sessions on the payment step." |

## Output
```
# Behaviour analytics review – <flow> – <period>
## Question · Data sources and their limits
## Observations (what, where, how many, which segment, source)
## Can the numbers be trusted? (what was checked, what is open)
## Findings (descriptive, explanatory or causal, with the evidence for each)
## Hypotheses, in the order to test (who, why, what would show it wrong, cheapest look)
## Tracking gaps to fix
```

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
