---
name: xnm-survey-design
description: "Design or review a survey for product research. Use when the team needs numbers from many people: how many, how often, how satisfied, or which items of a list matter most and least (MaxDiff, best-worst scaling); also whether a scale is reliable and whether scores of groups, countries or languages may be compared. Not for understanding reasons in depth (xnm-user-interviews) or for finding usability problems (xnm-usability-test-plan)."
user-invocable: false
---

# Survey Design

Use when the question is "how many" or "how much" and the people can report the answer accurately about themselves. A survey measures what people say; it cannot observe behaviour and is poor at explaining why.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-survey-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The decision to inform and the few numbers that would change it.
- The population, how it can be reached, and the expected response rate.
- Where the survey sits in the product cycle (before design, during testing, after release).

## Process
1. **Method check.** For each thing to be learned, can people report it about themselves? "Why" goes to interviews, "can they use it" to a test, what a log already holds to the log.
2. **Analysis first.** For every question: how the answer is analysed and which decision it feeds. No use, no question.
3. **Questions.** Several answers that will make one score, a scale that is changed or translated, or groups that will be compared by a score: `references/measurement.md` before the wording is fixed. Order: screening, behaviour, attitude, personal details last unless they decide who takes part. An open question on a topic stands before the closed ones that would name the answers. As short as the decisions allow; state the expected time.
   Which of many items matter most: people rate nearly everything as important. From about 8 items on, let them choose the most and the least important in small sets: `references/maxdiff.md`, sets and scores with `scripts/maxdiff.py`.
4. **Sampling.** Who is invited, how, and what bias that brings: `choosing-people.md` in the references of `xnm-discovery-plan`. The size for the precision wanted, per group if groups are compared, calculated with `xnm-ux-statistics` and set against how many will answer. A form that shuts nobody out: `including-people.md` in the references of `xnm-discovery-plan`.
5. **Pilot** with a few people from the population: let them say in their own words what each question asks and how they came to their answer. Revise. If the options of a closed question are a guess, ask it openly in the pilot and take them from the answers.
6. **Analysis plan.** Tables per question, cross-tabs named in advance, how open answers will be coded (`xnm-qualitative-analysis`).

## Rules for questions
| Code | Rule | Weak | Strong |
|---|---|---|---|
| SUR-01 | One idea per question | "Rate the speed and accuracy of results." | Two questions |
| SUR-02 | Neutral wording. A corrected question or scale still measures the same: the quality asked about (useful stays useful and does not become easy), the thing it is asked of and the period. A change on purpose is named | "How useful do you find our improved search?" | "How useful or not useful is the search for what you need to do?" |
| SUR-03 | Options complete, not overlapping, with "none" or "does not apply" where real | "Which device do you use?" Phone / Laptop | …plus Tablet, Other, "I don't use it" |
| SUR-04 | Scales balanced, labelled, the same way throughout | Excellent / Very good / Good / Fair | Very poor / Poor / Neither poor nor good / Good / Very good |
| SUR-05 | A specific short period or the last occasion | "How many times did you contact support last year?" | "In the last 30 days, did you contact support?" then how many times |
| SUR-06 | An answer about the future is no forecast | "Would you use it?" as demand | What they did, paid or gave up last time |
| SUR-07 | Nothing required that people may not know or want to say | Income, required | "Prefer not to say" |
| SUR-08 | Standard instruments (SUS, NPS, SEQ) unchanged, or not called by those names | SUS with eight items | All ten, word for word |
| SUR-09 | Personal data only when needed, with the purpose | Date of birth "for statistics" | Age group, and what it is for |
| SUR-10 | The general rating before the particular ones; nothing earlier names the answer to a later question | Ten complaints, then "How satisfied are you?" | The rating first |
| SUR-11 | Where one answer looks better (health, money, diligence), both are made acceptable | "Do you read the terms?" | "Some people read them, others skip them. What did you do last time?" |
| SUR-12 | Ask about the thing itself, not for agreement with a statement: people tend to agree. A standard instrument keeps its form | "The app is easy to use. Agree?" | "How easy or difficult is the app to use?" |
| SUR-13 | Options without a natural order change place from person to person; scales keep theirs | The same brand always first | Order drawn for each person |
| SUR-14 | To measure change, the words, the scale, the place in the questionnaire, the way of asking and the group stay the same. If one has to change, whether old results still compare is judged anew; not shown: a new series (`references/measurement.md`, part 1) | A better wording or scale in the second wave, the line drawn on | The old one kept; or both once in the same wave, each for a random half, and the break marked |
| SUR-15 | A score made of several items comes with its reliability in this data; scores of groups or languages are ranked only if the scale was shown to work alike in them | "Satisfaction: A 4.4, B 3.8, so A is happier" | "A answered 0.6 higher; whether the scale works alike was not checked" |

## Analysing results that are provided
Check completion, speeders and straight-lining; in paid panels and open links also doubled devices, contradictions and open answers that fit any question. A single trap question no longer keeps out programs that answer like people; a known way of inviting does more. Rules for leaving somebody out are fixed before the results are seen, and the number left out is given. Sample size and response rate stand with every figure, ranges beside point values, the whole distribution rather than only a mean. Weak differences are labelled so, and nothing is said about people who were not sampled: "62% of the 214 newsletter subscribers who answered (9% response rate) chose dark mode; subscribers are not typical of all customers", not "customers want dark mode (62%)". To be read beside other data: `xnm-research-synthesis`, with the exact question, who was invited and who answered.

Those who gave up before the question, answers that sound good, and memory: signs and checks in `biases.md` in the references of `xnm-research-review`.

When reviewing a questionnaire, change only what breaks a rule, and say which questions can stay. A corrected question still measures what the decision needs; if the old one measured the wrong thing, say so and name the change.

## Output
```
# Survey – <topic> – <date>
## Decision to inform · what a survey can and cannot answer here
## Questionnaire (question, type, options, why it is asked, how it is analysed)
## Sampling, sample size and known bias
## Pilot notes
## Scores: reliability, and what allows a comparison (only if there are any)
## Analysis plan
## Findings (only when data is provided), with sample sizes and limits
```

**Sources:** Pew Research Center, "Writing Survey Questions" (order, agreement, options, pretest, change over time, two versions for random halves).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
