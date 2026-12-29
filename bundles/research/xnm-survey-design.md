# xnm-survey-design

> Design or review a survey for product research. Use when the team needs numbers from many people: how many, how often, how satisfied. Not for understanding reasons in depth (use xnm-user-interviews) or for finding usability problems (use xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Survey Design

Use when the question is "how many" or "how much" and the people can report the answer accurately about themselves. A survey measures what people say; it cannot observe behaviour and is poor at explaining why.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-survey-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The decision to inform and the few numbers that would change it.
- The population, how it can be reached, and the expected response rate.
- Where the survey sits in the product cycle (before design, during testing, after release).

## Process
1. **Method check.** For each thing the team wants to learn, say whether a survey can answer it. Move "why" questions to interviews and "can they use it" questions to testing.
2. **Analysis first.** For every planned question, write how the answer will be analysed and which decision it feeds. Drop questions with no use.
3. **Questions.** Draft in the order: screening, behaviour, attitude, demographics last. Keep it as short as the decisions allow and state the expected time.
4. **Sampling.** Who is invited, how, and what bias that introduces (customers only, volunteers, one channel). The ways to choose, and why quotas or a panel are no random draw: `choosing-people.md` in the references of `xnm-discovery-plan`. State the sample size needed for the precision wanted, with the reasoning; for comparing groups, the size per group.
5. **Pilot** with a few people from the population, watching for misread questions, then revise.
6. **Analysis plan.** Tables and charts per question, cross-tabs planned in advance, how open answers will be coded (`xnm-qualitative-analysis`).

## Rules for questions
| Code | Rule |
|---|---|
| SUR-01 | One idea per question (no "fast and easy") |
| SUR-02 | Neutral wording; no loaded or leading words |
| SUR-03 | Answer options are complete and do not overlap; include "none" or "not applicable" where real |
| SUR-04 | Scales are balanced, labelled, and used the same way throughout |
| SUR-05 | Ask about a specific period or the most recent occasion, not "usually" |
| SUR-06 | No question about future behaviour treated as a forecast |
| SUR-07 | Nothing required that a respondent may not know or may not want to say |
| SUR-08 | Standard instruments (SUS, NPS, SEQ) are used unchanged, or not called by those names |
| SUR-09 | Personal data is asked only when needed, with the purpose stated |
| SUR-10 | A general rating stands before the particular ones, and nothing earlier names the answer to a later question; long lists change their order |
| SUR-11 | Where one answer looks better than the other (health, money, diligence), the wording makes both acceptable |

## Analysing results that are provided
Check completion rate, speeders and straight-lining; report sample size with every figure; give ranges, not only point values; do not generalise beyond the sampled population; keep statistically weak differences labelled as such. When the survey is to be read beside other data, hand it to `xnm-research-synthesis` with the exact question, who was invited and who answered.

When reviewing a questionnaire, change only what breaks a rule, and say which questions can stay as they are.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Leading | "How useful do you find our improved search?" | "How easy or difficult was it to find what you were looking for?" |
| Double question | "Rate the speed and accuracy of results." | Two questions, one per quality |
| Unbalanced scale | Excellent / Very good / Good / Fair | Very difficult / Difficult / Neither / Easy / Very easy |
| Missing option | "Which device do you use?" Phone / Laptop | …plus Tablet, Other, and "I don't use it" where that is possible |
| Recall over a long period | "How many times did you contact support last year?" | "In the last 30 days, did you contact support?" then how many times |
| Sample statement | "Customers want dark mode (62%)." | "62% of the 214 newsletter subscribers who answered (9% response rate) chose dark mode; subscribers are not typical of all customers." |

## Output
```
# Survey – <topic> – <date>
## Decision to inform · what a survey can and cannot answer here
## Questionnaire (question, type, options, why it is asked, how it is analysed)
## Sampling, sample size and known bias
## Pilot notes
## Analysis plan
## Findings (only when data is provided), with sample sizes and limits
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
