# xnm-behavior-analytics-review

> Read behavioural data about a live product and turn it into findings and research questions. Use to find where people struggle, or to check what a heatmap really shows. Not for defining success metrics (use xnm-ux-metrics-heart), significance calculations (use xnm-ux-statistics) or running an experiment (use xnm-ab-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Behavior Analytics Review

Use when analytics exports, heatmaps or session recordings are available. This data shows what people did, at scale, and nothing about why. The skill reads each source for what it can support and hands the open questions to qualitative research.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-behavior-analytics-review.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The question: which task, page or flow, and what decision.
- The data: funnel or event exports, heatmap images, recordings, search logs, form field data; the period, the audience, the devices.
- How it was collected: sampling, consent, known tracking gaps.

## Process
1. **Check the data first.** Period long enough, sample size, device split, bots and internal traffic removed, tracking that changed mid-period.
2. **Funnel:** where the largest drop is, split by device, new or returning, and entry source. A drop is a location, not a cause.
3. **Paths:** loops, back-and-forth between two pages, exits to search or help.
4. **Heatmaps:** read each type for what it is.
   | Type | Shows | Common misreading |
   |---|---|---|
   | Click or tap map | Where people click, including on things that are not clickable | Many clicks do not mean success; they can mean confusion |
   | Scroll map | How far people scroll | Colour bands depend on page length and screen size; compare by device |
   | Move map | Where the pointer went | Not a measure of where people looked |
   Heatmaps on pages with dynamic content, carousels or personalisation mix different screens: check before reading.
5. **Recordings:** sample by segment and by outcome (completed, abandoned), not the most dramatic ones; watch for rage clicks, dead clicks, repeated field edits, hesitation before a step; count how many recordings show each pattern.
6. **Search logs and forms:** top queries, queries with no result, fields with most corrections or abandonment.
7. **Triangulate:** each observation becomes a finding only with a second, independent source; two charts built from the same event are one source. Name the underlying data of each. When interviews, a survey or tickets are to be read together with this data, or contradict it, go on with `xnm-research-synthesis`. Keep what was observed (the number) apart from the suggested cause; otherwise it is a hypothesis with a proposed method to test it (`xnm-usability-test-plan`, `xnm-user-interviews`, `xnm-ab-test-plan`).

## Rules
| Code | Rule |
|---|---|
| BHV-01 | Every number states its period, audience, device and sample |
| BHV-02 | Behaviour is described; motives are never inferred from clicks |
| BHV-03 | A heatmap is read with its type, its sample and its device; no conclusion from colour alone |
| BHV-04 | Recordings are counted ("7 of 30"), not narrated as anecdotes |
| BHV-05 | Recordings and logs are handled as personal data: masked inputs, consent in place, nothing identifying in the report |
| BHV-06 | Findings are separated from hypotheses, each hypothesis with a way to test it |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Cause from clicks | "Users don't trust the checkout." | "38% leave at the payment step; on mobile 52%. Why is not shown by this data." |
| Heatmap | "The red area is what users like." | "18% of clicks on this page land on the product photo, which does nothing: dead clicks." |
| Scroll map | "Nobody reads below the fold." | "On screens under 700 px high, 30% reach the button; on larger screens 80%." |
| Recordings | "One user rage-clicked eleven times." | "7 of 30 sampled recordings show repeated taps on the photo; sampled evenly from completed and abandoned sessions." |
| Number without frame | "Conversion is 3%." | "3.1% of 41,000 sessions, 1 to 30 June, all devices, internal traffic removed." |
| Next step | "Redesign the page." | A hypothesis with a way to test it: five usability sessions on the payment step |

## Output
```
# Behaviour analytics review – <flow> – <period>
## Question · Data sources and their limits
## Observations (what, where, how many, which segment, source)
## Findings (two sources or more)
## Hypotheses and how to test each
## Tracking gaps to fix
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
