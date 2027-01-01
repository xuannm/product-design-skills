# xnm-research-synthesis

> Bring together what several studies or kinds of data say about one question: interviews with surveys, tests with analytics, old studies with new ones. Use to explain why people say one thing and do another, and to find what repeats, contradicts, changed or is missing. Not for one set of notes (xnm-qualitative-analysis) or analytics (xnm-behavior-analytics-review), a calculation (xnm-ux-statistics), judging a finished conclusion (xnm-research-review), keeping findings in project files (xnm-research-repository) or slides (xnm-findings-presentation).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/joining-sources.md`

# Joining sources: comparing, relating, showing

Read with `xnm-research-synthesis` when sources differ in kind or time, or when a matrix or register is wanted.

## Can they be joined?
| Look at | Ask | Typical trap |
|---|---|---|
| People | The same group? Who could not get in? | Survey among subscribers, analytics of all visitors |
| Period | The same weeks? A season, a campaign, a failure in between? | December against March |
| Version | Same product, same flow, same price? A half-finished rollout? | Interviews before the redesign, data after it |
| Question | Were people asked the same thing, in the same words? | "Would you use" against "did you use" |
| Definition | Does "active", "completed", "order" mean the same? Did it change? | "Completed" first meant the last page, later the payment |
| Unit | People, accounts, devices, visits, events? | 40% of visits is not 40% of people |
| Base | All, or only those who got that far or answered? | "90% satisfied", asked at the end only |
| Selection | Chosen, volunteered, complained, stayed? | Tickets show those who write; those who left are in no source |
| Conditions | Alone or watched, own device, real money? | Success in a moderated test, failure on a train |
| Quality | Gaps, tracking faults, leading questions, few answers? | An event that stopped firing on one browser |

Two sources with the same bias do not confirm each other. Signs and checks: `biases.md` in the references of `xnm-research-review`.

Outcome for each pair: **join**, **join with the difference stated**, or **do not join** (report side by side). Missing information about a source is itself a limit: say what is not known and which way it could push the result.

## What each kind of evidence can carry
| Evidence | Good for | Weak for |
|---|---|---|
| Said, few people (interviews, diaries) | why, how it is lived, words, unexpected things | how many; what they will do |
| Said, many people (survey) | how many hold a view, in the group that answered | why; how often somebody really does it |
| Seen, few people (test, observation) | where and how it goes wrong | how common; whether they would do it at home |
| Recorded, many people (analytics, logs) | what happened, where, how often | why; who the person is; what they wanted |
| Experiment | whether this change caused this difference, here | why; whether it holds elsewhere or later |
| Came in by itself (tickets, reviews) | that a problem exists, its words, its worst form | how common; those who stay silent |
| A report by somebody else | pointers, earlier definitions | as strong as what it rests on, and no more |

Strength depends on the question: ten observations beat a thousand answers to "can they do it", and lose to them in "how many want it".

## Several studies over time
Put them in order with version and question. Then sort each finding:

| Kind | Holds when |
|---|---|
| Repeated | seen again in other people or by another method |
| New | first seen now. Was it asked before? If not, it may be old |
| Changed | same question, group and measure, other result; name what happened in between, as a possible reason |
| Contradicted | same conditions, opposite result |
| Only for some | holds in one group or situation; name it |
| Out of date | rests on a version, price or rule that no longer exists. Kept, marked, not deleted |
| To confirm | matters for a decision and rests on one weak source |

The newest study does not win because it is new. An old careful one can still hold where nothing changed.

## Several figures for the same thing
Three studies with 61%, 70% and 48%: put them side by side with interval, people, version and wording. Do not count how many studies were "significant", and do not take the plain average.
- The intervals overlap widely and the conditions are alike: one range, from the lowest to the highest that still fits.
- They differ more than chance allows: look for what differs (table above). That difference is the finding.
- A weighted total (meta-analysis) only for studies alike in question and measure, and with somebody who knows the method.

## Matrix
| Finding | Interviews (n, date) | Survey (n, base) | Analytics (unit, period) | Tickets | Relation | How sure, and why |
|---|---|---|---|---|---|---|
| F1 … | 5 of 8: P1, P3… | not asked | 34% of visits | same people as P1, P3 | complementary | moderate: two independent sources; mobile only |

"Not asked", "no answer" and "no" are three different cells.

## Registers, when several people go on with it
- **Contradictions:** ID · statement A with source · statement B with source · differences between the sources · possible explanations · check that decides · state (open, explained, settled by whom).
- **Gaps:** ID · question · decision that waits for it · what is known · cheapest way to answer · who is missing from all sources.
- **Insight card:** use the fields of `xnm-research-review`.
- **Theme map:** a table theme → subtheme → evidence IDs. A drawing only when asked for.

Do not hand over a register nobody asked for. In a short answer, two sentences for the most important contradiction are worth more.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
