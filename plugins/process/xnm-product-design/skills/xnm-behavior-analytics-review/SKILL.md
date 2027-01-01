---
name: xnm-behavior-analytics-review
description: "Read the data of a live product (activation, retention, cohorts, engagement, churn, funnels, heatmaps) and turn it into findings, causes to check and improvements worth making. Use to find where people struggle or leave, why a figure moved, or what an improvement could bring. Not for defining success metrics (xnm-ux-metrics-heart), significance calculations (xnm-ux-statistics) or running an experiment (xnm-ab-test-plan)."
user-invocable: false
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
