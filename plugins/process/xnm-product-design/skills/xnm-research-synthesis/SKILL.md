---
name: xnm-research-synthesis
description: "Bring together what several studies or kinds of data say about one question: interviews with survey results, usability tests with analytics, feedback with tickets, old studies with new ones. Use to explain why people say one thing and do another, to find what repeats, contradicts or changed, and where evidence is missing. Not for one set of notes or transcripts (use xnm-qualitative-analysis), one set of analytics (use xnm-behavior-analytics-review), a calculation (use xnm-ux-statistics), judging a finished conclusion (use xnm-research-review), keeping findings in project files over time (use xnm-research-repository) or slides (use xnm-findings-presentation)."
---

# Research Synthesis

Use when more than one source speaks about the same question. Two sources that disagree are often both right about different people, moments or versions; two that agree are sometimes the same source twice. Look at that first, then join.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-research-synthesis.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The sources: notes, survey, analytics, test results, tickets, earlier reports. For each: who, when, how collected, which product version.
- The question or decision they are to answer.
- Raw data is stronger than a report about it. With reports only, say that their analysis was taken over.

## Process
1. **One line for each source, before any finding.** Who was in it and who could not be, when, version, what was asked or recorded, what one row counts (person, visit, event), how people came in, whether it shows what people **say** or what they **do**, and whether it was an **experiment**. Unknown stays "not stated".
2. **Which sources are one?** Two charts from one event, a report and the study it quotes, a ticket and the review of the same person, a survey sent to the people who were interviewed: one piece of evidence. Say which you treated as one.
3. **May they be compared?** Go through population, period, version, question, definition of the measure, unit, selection, quality, conditions: `references/joining-sources.md`. A difference that decides is stated beside the finding, not in an appendix. Recalculate figures whose parts are there, on the same base.
4. **Read each source alone** and write down what it says to the question. Raw notes go through `xnm-qualitative-analysis`, analytics through `xnm-behavior-analytics-review`, figures through `xnm-ux-statistics`.
5. **Join by finding, not by source.** For each finding give the relation: **convergent** (independent sources, same direction), **complementary** (each answers another part, such as how often and why), **contradictory** (cannot both hold for the same people, time and version), **inconclusive** (too weak or not comparable), **gap** (nobody asked).
6. **Take a contradiction apart** before explaining it: other people? other time or version? other definition or base? said against done? one led, broken or selected? If one of these is shown in the material, say so. If not, list two or three explanations with what each would predict, and the one check that tells them apart. It stays open.
7. **Look for what the count hides:** needs people work around without naming them, a group in no source, a finding that holds only in one situation, a small group that is shut out or harmed.
8. **Write** the answer: what can be said now, what cannot, what to find out next. Then the findings, strongest first, with sources and relation. Where two studies could not be compared, the next step is the one that makes the next comparison possible: the same question, group and definition once more.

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
| SYN-09 | No figure for confidence. In words, with the reason: how sure and why |
| SYN-10 | Quotations and counts follow `xnm-qualitative-analysis`: verbatim, people and not mentions, original language kept |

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
| Trend | "Satisfaction fell from 4.2 to 3.6." | "The first survey asked customers after a purchase, the second everybody. A fall is not shown." |
| Contradiction | "On balance, users like it." | "New customers finish it, returning ones go round it. Together they look like 'half like it'." |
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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
