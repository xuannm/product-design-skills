---
name: xnm-research-synthesis
description: "Bring together what several studies or kinds of data say about one question: interviews with surveys, tests with analytics, old studies with new ones. Use to explain why people say one thing and do another, and to find what repeats, contradicts, changed or is missing. Not for one set of notes (xnm-qualitative-analysis) or analytics (xnm-behavior-analytics-review), a calculation (xnm-ux-statistics), judging a finished conclusion (xnm-research-review), keeping findings in project files (xnm-research-repository) or slides (xnm-findings-presentation)."
user-invocable: false
---

# Research Synthesis

Use when more than one source speaks about the same question. Two sources that disagree are often both right about different people, moments or versions; two that agree are sometimes the same source twice. Look at that first, then join.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-research-synthesis.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `study`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The sources: notes, survey, analytics, test results, tickets, earlier reports. For each: who, when, how collected, which product version.
- The question or decision they are to answer.
- Raw data is stronger than a report about it. With reports only, say that their analysis was taken over.

## Process
1. **One line for each source, before any finding.** Who was in it and who could not be, when, version, what was asked or recorded, what one row counts (participant, session, event), how people came in, whether it shows what people **say** or what they **do**, and whether it was an **experiment**. Unknown stays "not stated".
2. **Which sources are one?** Two charts from one event, a report and the study it quotes, a ticket and the review of the same person, a survey sent to the people who were interviewed: one piece of evidence. Say which you treated as one.
3. **May they be compared?** Go through population, period, version, question, definition of the measure, unit, selection, quality, conditions: `references/joining-sources.md`. A difference that decides is stated beside the finding, not in an appendix. Recalculate figures whose parts are there, on the same base.
4. **Read each source alone** and write down what it says to the question. Raw notes go through `xnm-qualitative-analysis`, analytics through `xnm-behavior-analytics-review`, figures through `xnm-ux-statistics`.
5. **Join by finding, not by source.** For each finding give the relation: **convergent** (independent sources, same direction), **complementary** (each answers another part, such as how often and why), **contradictory** (cannot both hold for the same people, time and version), **inconclusive** (too weak or not comparable), **gap** (nobody asked).
6. **Take a contradiction apart** before explaining it: other people? other time or version? other definition or base? said against done? one led, broken or selected? If one of these is shown in the material, say so. If not, list two or three explanations with what each would predict, and the one check that tells them apart. **Before that check is made, write down which result would make you give up each account;** if none would, it is not a check. The cheapest look that separates them beats a second round of the study whose answer you prefer. It stays open until then.
7. **Look for what the count hides:** needs people work around without naming them, a group in no source, a finding that holds only in one situation, a small group that is shut out or harmed.
8. **Write** the answer: what can be said now, what cannot, what to find out next. Then the findings, strongest first, with sources and relation. Whether a further study is worth it at all: `enough-evidence.md` in the references of `xnm-discovery-plan`; planning two that fit together: its `combining-studies.md`. Where two studies could not be compared, the next step is the one that makes the next comparison possible: the same question, group and definition once more.

## Rules
| Code | Rule |
|---|---|
| SYN-01 | Every finding names its sources and the relation between them |
| SYN-02 | Evidence that comes from the same people, event or report counts once |
| SYN-03 | A contradiction is never settled by an average, by the number of sources, or by calling one method better in general |
| SYN-04 | What people say and what they do are both evidence, for different questions. Neither corrects the other by itself |
| SYN-05 | Sources that differ in people, period, version or definition are compared only with that difference stated; where it decides, they are not joined |
| SYN-06 | A change over time is claimed only when question, group and measure stayed the same, or the difference is shown not to matter |
| SYN-07 | Only an experiment, or a design as strong, shows a cause. Two things that move together, or follow each other, do not |
| SYN-08 | A finding from one small group stays, with its group, above all when it concerns access, exclusion, privacy, money or harm |
| SYN-09 | How sure is said with the levels of `xnm-research-review` (strong, moderate, weak, hypothesis, insufficient) and the reason, never with a figure |
| SYN-10 | Quotations and counts follow `xnm-qualitative-analysis`: verbatim, original language kept, and its four units: participant, source, session, event. "Three sources" says nothing about how many participants, and the reverse |

## How much to show
| Asked | Give |
|---|---|
| "Why does the survey say A and the data B?" | The answer in two or three sentences, the difference that explains it, what stays open, one check |
| "What do we know about X?" | What is firm, what is likely, what is contradicted, what nobody looked at, each with its sources |
| A synthesis to work from, several studies | The template below, with a matrix from `references/joining-sources.md` where more than five findings meet more than three sources |

Do not explain triangulation to the reader. Write the difference, not its name: "the survey asked members only", not "sampling frames are incompatible".

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Said against done | "Users lie in surveys." | "81% of those who answered say they compare prices; 12% of visits open the comparison. The survey counts people over a month, the data single visits, so both can be true." |
| Three sources agree | "Confirmed by interviews, tickets and reviews." | "Two sources: four of the tickets were written by people we also interviewed." |
| Better number, worse words | "Completion rose, ship it." | "More people finish, and several no longer know what they set up. Look at what happens after: corrections, calls, coming back." |
| Wanted then, unused now | "They lied in the interviews." | "Nine of ten said they would use it; 4% do. First check whether people find it, then whether they need it." |
| Next step | "More research is needed." | "Split the data by first and later visits. If the gap closes, the survey is explained and no study is needed." |

## Output
```
# Synthesis – <question> – <date>
## What we can say now · What we cannot · What to find out next
## Sources (who, when, version, says or does, counts what, limits; which are one)
## Findings (statement, sources, relation, for whom and when, how sure and why)
## Contradictions (what stands against what, explanations, the check that decides)
## Single and small-group findings that matter
## Gaps (question, why it matters, cheapest way to close it)
```

**Sources:** agreeing, adding to each other, contradicting and silent sources: Alicia O'Cathain, Elizabeth Murphy and Jon Nicholl, "Three techniques for integrating data in mixed methods studies", BMJ (2010). "Inconclusive" and the check that decides are our own addition.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
