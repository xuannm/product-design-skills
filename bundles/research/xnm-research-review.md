# xnm-research-review

> Check whether research conclusions hold and are enough to decide on: insights, findings, a report or your own reading, against the evidence. Use for questions such as is this insight reliable, challenge my conclusions, what am I assuming, can we decide on this data, or for a second reading by a separate session. Not for analysing raw notes (use xnm-qualitative-analysis), joining several sources (use xnm-research-synthesis), checking a plan or a guide before the study (use xnm-discovery-plan), a calculation alone (use xnm-ux-statistics) or a design (use xnm-review-orchestrator).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Research Review

Use when somebody is about to rely on a conclusion. The question is never whether research is good in general, but whether this evidence carries this statement for this decision. A sound conclusion is confirmed in a few lines; a review that always finds something is worth nothing.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-research-review.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The conclusions, and the evidence they rest on. Without the evidence only wording and logic can be judged; say so and name what to send.
- The decision that waits for it, what it costs to be wrong, and whether it can be taken back.

## Process
1. **Decision first.** What will be done with this? A small change that can be undone needs less than a price, a removal, or something that can hurt somebody. If the decision is not stated, judge for the one the material suggests and name it.
2. **Take each statement apart:** who, does or thinks what, how often, why, therefore what. Each part needs its own evidence; often the first two hold and the last three do not.
3. **Go back to the evidence yourself.** Recount people, recalculate figures, find each quotation word for word with its question. For files, `evidence_check.py` of `xnm-qualitative-analysis` compares quotations. Do not trust the summary, the headline or the number of sources.
4. **Look for what speaks against it,** and for what is not mentioned: people left out, answers taken back, the other explanation, the group nobody asked.
5. **Judge** each statement: holds · holds, but only for … · reword · not shown · wrong. Give the reason in one line and the wording that the evidence does carry.
6. **Say what it is ready for** (below), and the smallest thing that would change this.

A statement that holds is left as it is. A slip of wording that changes no conclusion is offered as optional, after the yes, and does not turn the yes into a "not yet". No rewording for taste, no request for more participants out of habit, no invented motive to make a plain finding sound deeper.

## Serious faults come first
One of these is named at the top and is never balanced by what is good elsewhere: something made up; words changed so that the meaning changes; people counted wrongly in a way that carries the claim; evidence against it kept silent; a cause claimed without a design that can show one; a result carried over to people who were not in it; a figure that recalculation does not confirm. The other checks: `references/insight-and-confidence.md`.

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
| Doubt | "The sample is small." | "Five people show that it happens. 'Most customers' is not shown; write 'five of five we met'." |
| Verdict | "Fairly reliable, 70%." | "Moderate: seen in the test and in the data, on phones only; nobody over 60 was in either." |
| Recommendation in disguise | Accepted: "Users need a dashboard." | "That is a solution. The notes show: they add up three lists by hand every Friday." |
| Cause | "The new page raised sales." | "Sales rose in the week of the new page, which was also the week of the discount. The page is one explanation." |
| Clean case | Four cautious remarks | "Yes, this holds: 9 of 10 stopped at the same field, and the recordings show it. Go ahead." |

## Output
```
# Review – <what> – <date>
## Ready for <decision>: <outcome>, because …
## Serious faults
## Statement by statement | # | Statement | Verdict | Why (evidence) | Wording that holds |
## What speaks against it, and other explanations
## What is assumed
## What would change the outcome
## Who read what (only with a second reading)
```

---

## File: `references/insight-and-confidence.md`

# From evidence to insight, how sure, and the checks

Read with `xnm-research-review`, or when insights are written for others to use.

## The ladder
| Step | Answers | Example (invented) |
|---|---|---|
| Evidence | what was said or recorded | "I type it into my own sheet first." (P2) |
| Observation | what happened in one case | P2 keeps a second list beside the tool |
| Finding | what happened across cases | 6 of 8 keep a second list |
| Interpretation | what it probably means | they do not rely on the tool to hold what they typed |
| Insight | why it is so, for whom, in which situation, and what follows for the design | People who are interrupted often keep a second list because the tool forgets half-filled entries |
| Need | what they have to get done, without a solution | to be able to stop in the middle and lose nothing |
| Opportunity | where helping would matter | interrupted entry |
| Design hypothesis | if we …, then …, because …; wrong if … | if entries are kept, second lists disappear within a month; wrong if they stay |
| To validate | cheapest check | keep entries for 20 people, ask to see their lists |

Climb only as far as the evidence reaches, and say at which step it stops. A finding with no known reason is a good finding. Each step names the one below it.

## The insight card
Insight ID · statement · for whom · situation · what they do · why (**said**, **shown** or **assumed**) · need · evidence IDs · what speaks against it · other explanations · quality of the evidence · how sure and why · limits · what it means for the design · what to validate. Leave out fields nobody needs; never fill one to complete the card.

## Weak insights
| Looks like | Test | Repair |
|---|---|---|
| Observation repeated: "Users click twice" | Does it say why, or for whom? | Call it a finding; it may still be useful |
| True of anything: "Users want it simple" | Could it stand in any other report? | Say what exactly, where, for whom |
| Too wide: "Customers do not trust us" from four people | Who was not in the material? | Name the group and the number |
| Cause from the air: "because they are in a hurry" | Did anybody say or show it? | "The reason is not known" with the ways to find out |
| No consequence: "Some use phones" | What would the team do differently? | Drop it, or say what depends on it |
| Solution in disguise: "They need a filter" | Is there another way to help? | The difficulty behind it |
| Smooth: nobody disagrees | Who said the opposite? | Add the exception |
| Assumed need | Which evidence ID? | Move it to the assumptions |

## How sure
Think through what applies; write only what decides.

| Raises | Lowers |
|---|---|
| first hand, about a real recent case | heard from others, "would", long ago |
| seen or recorded, where the claim is about doing | only said, where the claim is about doing |
| a method that can answer this kind of question | a method that cannot |
| several sources that do not depend on each other | the same people, event or report again |
| the same direction, exceptions explained | contradictions left open |
| the groups the decision concerns are in it | one group, volunteers, only those who stayed |
| same version, market and situation as the decision | something decisive has changed since |
| neutral question, clean data | leading question, gaps, hopes of the one who asked |

| Level | Means |
|---|---|
| **Strong** | Direct evidence by a fitting method, confirmed independently or so clear that chance and selection are poor explanations; nothing serious against it, for the group named |
| **Moderate** | Direct evidence with a known limit, or several weaker kinds that are independent and agree |
| **Weak** | Few or indirect sources, or a limit that could turn it |
| **Hypothesis** | Fits what is known, nobody has looked |
| **Insufficient** | Cannot be told from this, in either direction |

One careful test can be strong for "this can go wrong here" and weak for "how often". The level belongs to a statement, not to a study. Low confidence with great harm is a reason to look at once, not to wait.

## Checks
Material: changes what may be concluded. Minor: worth correcting. Mention minor ones briefly or not at all.

| Check | Usually |
|---|---|
| Claim without evidence; evidence, person or figure that does not exist | material |
| Quotation altered, shortened against its meaning, or an answer to a leading question shown without it | material when the claim rests on it |
| Count or base wrong; mentions counted as people; the same source twice | material when the claim rests on it |
| Contradicting evidence missing | material |
| Cause without a design that can show it | material |
| Carried over to another group, market, version | material |
| Method cannot answer the question | material |
| Not significant read as equal; many comparisons, one reported; base changed; small percentages | material when the claim rests on it |
| Recommendation that follows from no finding | material for that recommendation |
| Assumption not named; limits missing; wording stronger than the evidence | minor to material |
| Source not given although it can be found | minor |

---

## File: `references/second-reading.md`

# A second reading

Read with `xnm-research-review` when an independent check is wanted or the decision is costly, disputed or hard to undo.

## How deep
| Case | Do |
|---|---|
| Summary, small step that can be undone | Read once more yourself against the sources. No other session |
| Ordinary synthesis others will build on | One separate reading of the evidence, then compare |
| High stakes, disputed, hard to undo | Separate reading, then a challenger, then a check of the disputed passages. At most four sessions |

Say beforehand what it costs in time if it is more than one extra session, and ask when the user did not ask for depth. Nothing here needs a paid service.

## Five jobs, not five skills
| Job | Gets | Gives |
|---|---|---|
| **A Analyst** | sources, question | findings with evidence |
| **B Second reader** | sources, question, nothing from A: no findings, themes, hopes or hints | findings of its own, with evidence |
| **C Challenger** | sources, the joined findings | the strongest case against each: other explanation, missing people, passage that contradicts |
| **D Evidence check** | sources, list of claims and quotations | per claim: stands there, stands there differently, not found. A script does the letters |
| **E Joiner** | all results, sources | the answer, with open disagreement |

For the ordinary case only B is a new session; D is the script and a look at each disputed place; E is you.

## With separate sessions
Only when a tool that starts a session with an empty context is really there (an agent or a task that sees only what it is given).
1. Finish A and store it. Write the request for B with the question in neutral words and the paths of the sources. Leave out what A found, what the user hopes for, and "please confirm".
2. Wait for B before looking for agreement. Do not correct B towards A.
3. Compare by finding: both · only A · only B · opposite. Something only one of them saw is not wrong; go to the source.
4. Settle at the source: whoever is right by the passage is right. If the passage bears both readings, both stay, as an open disagreement with what would settle it.
5. If another model is installed and the user has named it, B may run on it. Say which one read what. Send the material nowhere the user has not agreed to.

Two sessions of the same model share habits and blind spots. Agreement between them shows that a reading can be repeated, not that it is true.

## Without separate sessions
Read again in this order: put the conclusions aside; go through the sources from the last to the first and list only what speaks against them; look for the strongest other explanation; recount; then compare. Start the result with one sentence: **"This is a second reading in the same conversation, not an independent check: I know the first conclusions, so shared mistakes can stay unseen."** Offer the way to a real one: a new chat with the sources and the question only, or a colleague who was not in the sessions.

## What to write
"Who read what": which sessions, same or other model, what each could see, what was checked by script, what was not. Never "independently verified", "cross-checked by several reviewers" or "peer reviewed" for roles played in one conversation. Not run is written as not run.

| Point | First reading | Second reading | At the source | Result |
|---|---|---|---|---|

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
