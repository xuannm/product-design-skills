---
name: xnm-survey-design
description: "Design or review a survey for product research. Use when the team needs numbers from many people: how many, how often, how satisfied, or which items of a list matter most and least (MaxDiff, best-worst scaling); also whether a scale is reliable and whether scores of groups, countries or languages may be compared. Not for understanding reasons in depth (use xnm-user-interviews) or for finding usability problems (use xnm-usability-test-plan)."
user-invocable: false
---

# Survey Design

Use when the question is "how many" or "how much" and the people can report the answer accurately about themselves. A survey measures what people say; it cannot observe behaviour and is poor at explaining why.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-survey-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
| SUR-02 | Neutral wording that still measures the same thing: useful stays useful and does not become easy | "How useful do you find our improved search?" | "How useful or not useful is the search for what you need to do?" |
| SUR-03 | Options complete, not overlapping, with "none" or "does not apply" where real | "Which device do you use?" Phone / Laptop | …plus Tablet, Other, "I don't use it" |
| SUR-04 | Scales balanced, labelled, the same way throughout | Excellent / Very good / Good / Fair | Very difficult / Difficult / Neither / Easy / Very easy |
| SUR-05 | A specific short period or the last occasion | "How many times did you contact support last year?" | "In the last 30 days, did you contact support?" then how many times |
| SUR-06 | An answer about the future is no forecast | "Would you use it?" as demand | What they did, paid or gave up last time |
| SUR-07 | Nothing required that people may not know or want to say | Income, required | "Prefer not to say" |
| SUR-08 | Standard instruments (SUS, NPS, SEQ) unchanged, or not called by those names | SUS with eight items | All ten, word for word |
| SUR-09 | Personal data only when needed, with the purpose | Date of birth "for statistics" | Age group, and what it is for |
| SUR-10 | The general rating before the particular ones; nothing earlier names the answer to a later question | Ten complaints, then "How satisfied are you?" | The rating first |
| SUR-11 | Where one answer looks better (health, money, diligence), both are made acceptable | "Do you read the terms?" | "Some people read them, others skip them. What did you do last time?" |
| SUR-12 | Ask about the thing itself, not for agreement with a statement: people tend to agree. A standard instrument keeps its form | "The app is easy to use. Agree?" | "How easy or difficult is the app to use?" |
| SUR-13 | Options without a natural order change place from person to person; scales keep theirs | The same brand always first | Order drawn for each person |
| SUR-14 | To measure change, the words, the place in the questionnaire, the way of asking and the group stay the same | A better wording in the second wave | The old one kept; the new one beside it once |
| SUR-15 | A score made of several items comes with its reliability in this data; scores of groups or languages are ranked only if the scale was shown to work alike in them | "Satisfaction: A 4.4, B 3.8, so A is happier" | "A answered 0.6 higher; whether the scale works alike was not checked" |

## Analysing results that are provided
Check completion, speeders and straight-lining. Sample size and response rate stand with every figure, ranges beside point values, the whole distribution rather than only a mean. Weak differences are labelled so, and nothing is said about people who were not sampled: "62% of the 214 newsletter subscribers who answered (9% response rate) chose dark mode; subscribers are not typical of all customers", not "customers want dark mode (62%)". To be read beside other data: `xnm-research-synthesis`, with the exact question, who was invited and who answered.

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

**Sources:** Pew Research Center, "Writing Survey Questions" (order, agreement, options, pretest, change over time).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
