---
name: xnm-research-review
description: "Check whether research conclusions hold and are enough to decide on: insights, findings, a report or your own reading, against the evidence. Use for questions such as is this insight reliable, challenge my conclusions, what am I assuming, how valid is this result, is this biased, can we decide on this data, or for a second reading by a separate session. Not for analysing raw notes (use xnm-qualitative-analysis), joining several sources (use xnm-research-synthesis), checking a plan or a guide before the study (use xnm-discovery-plan), a calculation alone (use xnm-ux-statistics) or a design (use xnm-review-orchestrator)."
user-invocable: false
---

# Research Review

Use when somebody is about to rely on a conclusion. The question is never whether research is good in general, but whether this evidence carries this statement for this decision. A sound conclusion is confirmed in a few lines; a review that always finds something is worth nothing.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-research-review.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- The conclusions, and the evidence they rest on. Without the evidence only wording and logic can be judged; say so and name what to send.
- The decision that waits for it, what it costs to be wrong, and whether it can be taken back.

## Process
1. **Decision first.** What will be done with this? A small change that can be undone needs less than a price, a removal, or something that can hurt somebody. If the decision is not stated, judge for the one the material suggests and name it.
2. **Take each statement apart:** who, does or thinks what, how often, why, therefore what. Each part needs its own evidence; often the first two hold and the last three do not.
3. **Go back to the evidence yourself.** Recount participants (not mentions, sessions or events), recalculate figures, find each quotation word for word with its question. For files, `evidence_check.py` of `xnm-qualitative-analysis` compares quotations. Do not trust the summary, the headline or the number of sources.
4. **Look for what speaks against it,** and for what is not mentioned: people left out, answers taken back, the other explanation, the group nobody asked.
5. **Go through validity,** only the kinds this statement needs, and only threats the material makes likely: `references/validity.md`.

   | Kind | Question | Needed for |
   |---|---|---|
   | **Measure** | Does what was recorded stand for what is claimed? | every statement |
   | **Number** | Is the pattern really there, and how large? | how many, differences, causes |
   | **Cause** | Could something else have brought it about? | "because", "led to", "thanks to" |
   | **Carrying over** | Does it hold for the people, places, versions and times of the decision? | how many, differences, forecasts, every wider use |
   | **Real use** | Would they have done the same without us? | behaviour, problems, forecasts |
   | **Meaning** | Is the reading of their words credible, and can it be followed back? | why, needs, themes |
   Then look for signs of eight biases: confirmation, interviewer, selection, survivorship, social desirability, recall, observer effect, and the allegiance of somebody who judges a solution of their own, you included: `references/biases.md`.
6. **Judge** each statement: holds · holds, but only for … · reword · not shown · wrong. Give the reason in one line and the wording that the evidence does carry.
7. **Say what it is ready for** (below), and the smallest thing that would change this.

A statement that holds is left as it is. A slip of wording that changes no conclusion is offered as optional, after the yes, and does not turn the yes into a "not yet". No rewording for taste, no request for more participants out of habit, no invented motive to make a plain finding sound deeper.

## Serious faults come first
One of these is named at the top and is never balanced by what is good elsewhere: something made up; words changed so that the meaning changes; participants counted wrongly in a way that carries the claim; evidence against it kept silent; a cause claimed without a design that can show one; a result carried over to people who were not in it; a figure that recalculation does not confirm. The other checks: `references/insight-and-confidence.md`.

## Rules
| Code | Rule |
|---|---|
| RVW-01 | Every fault names the passage and the evidence that shows it; a suspicion is worded as a question |
| RVW-02 | How sure, how serious, how frequent, how important for the business and how easy to build are five things and never one score |
| RVW-03 | Confidence in words with its reason: strong, moderate, weak, hypothesis, insufficient. No percentage |
| RVW-04 | Many weak or repeated sources do not outweigh a direct and careful one |
| RVW-05 | Serious faults are not averaged away, and no overall mark is given |
| RVW-06 | A plain description that is true stays, also when no deeper insight can be shown |
| RVW-07 | A motive nobody expressed or showed is an assumption, however plausible |
| RVW-08 | A review in the same conversation is a second reading, not an independent one, and says so |
| RVW-09 | Disagreement that the evidence does not settle is reported with both sides |
| RVW-10 | What holds is said to hold, as plainly as what does not |
| RVW-11 | Validity is judged for a statement and its use, never for a study as a whole. The weakest kind that the statement needs limits how sure it can be; strength in another kind does not make up for it |
| RVW-12 | A threat counts when the material shows how it worked here and which way it pushed. One that is only possible is a question or is left out. The same for a bias: no sign, no mention |

## Ready for what?
| Outcome | Means |
|---|---|
| **Ready to decide on** | The statements this decision needs hold. Remaining doubts would not change it |
| **Ready, with limits** | Holds for a named group, situation or step. Say what may be done now and what may not |
| **Find out more first** | One named gap could turn the decision, and closing it costs less than being wrong |
| **Not enough evidence** | The statements it needs are not shown. Say what the material is still good for |

If the step is small and can be undone, trying it carefully with a measure may be the best way to learn. Say so instead of asking for another study.

## A second pair of eyes
Asked for an independent check, or the decision is costly, disputed or hard to undo: `references/second-reading.md`. It says how separate sessions are used, what they may not see, how differences are settled at the source, and what to write when only this conversation is available. The user's own conclusions, and yours from earlier in this chat, are read with the same severity.

## How much to show
A question about one insight: verdict, reason, a better wording, one check; under 200 words when nothing serious is wrong. Several conclusions: a table with one row each. A report or a decision with consequences: the template. No list of the checks that found nothing.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Verdict | "Fairly reliable, 70%." | "Moderate: seen in the test and in the data, on phones only; nobody over 60 was in either." |
| Recommendation in disguise | Accepted: "Users need a dashboard." | "That is a solution. The notes show: they add up three lists by hand every Friday." |
| Cause | "The new page raised sales." | "Sales rose in the week of the new page, which was also the week of the discount. The page is one explanation." |
| It holds | Four cautious remarks | "Yes, this holds: 9 of 10 participants stopped at the same field, and the recordings show it. Go ahead." |

## Output
```
# Review – <what> – <date>
## Ready for <decision>: <outcome>, because …
## Serious faults
## Statement by statement | # | Statement | Verdict | Why (evidence) | Wording that holds |
## Validity (only if asked for, or for a full report) | Statement | one column for each kind that arises | What limits it |
## What speaks against it, and other explanations
## What is assumed
## What would change the outcome
## Who read what (only with a second reading)
```

**Sources:** kinds of validity, biases and levels each have theirs in the references. What a review does not do, and the four outcomes, are our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
