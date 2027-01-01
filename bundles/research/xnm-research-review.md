# xnm-research-review

> Check whether research conclusions hold and are enough to decide on: insights, findings, a report or your own reading, against the evidence. Use for is this insight reliable, how valid is this result, challenge my conclusions, what am I assuming, is this biased, or can we decide on this data. Not for raw notes (xnm-qualitative-analysis), joining several sources (xnm-research-synthesis), a plan or guide before the study (xnm-discovery-plan), a calculation alone (xnm-ux-statistics) or a design (xnm-review-summary).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Research Review

Use when somebody is about to rely on a conclusion. The question is never whether research is good in general, but whether this evidence carries this statement for this decision. A sound conclusion is confirmed in a few lines; a review that always finds something is worth nothing.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-research-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## Inputs
- The conclusions, and the evidence they rest on. Without the evidence only wording and logic can be judged; say so and name what to send.
- The decision that waits for it, what it costs to be wrong, and whether it can be taken back.

## Process
1. **Decision first.** What will be done with this? A small change that can be undone needs less than a price, a removal, or something that can hurt somebody; the least for each: `enough-evidence.md` in the references of `xnm-discovery-plan`. If the decision is not stated, judge for the one the material suggests and name it.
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

## File: `references/biases.md`

# Eight biases: signs, checks, what they touch

Read with `xnm-research-review`, after the kinds of validity (`validity.md`). A bias is one way in which a kind of validity breaks. This table helps to miss none; it is not a list to print.

**Name a bias only when the material shows a sign of it.** "There may be confirmation bias" fits every report ever written and helps nobody. No sign, but nothing said about it either, and it could turn the decision: ask one question. Otherwise say nothing.

## The table
| Bias | Signs in the material | How to check | Touches | Usually pushes |
|---|---|---|---|---|
| **Confirmation:** we find what we expected | the aim is "to confirm"; every theme supports the plan; contradictions stand in a footnote or nowhere; terms or segments were changed until it fitted | write down what would show the statement wrong, then look for exactly that in the raw material; ask for what was expected beforehand | Meaning, Number | towards the first idea |
| **Interviewer:** the one who asks shapes the answer | leading or loaded questions, praise ("great!"), the answer uses the interviewer's words, results differ between moderators | read the question before each quotation that carries weight; set aside answers that were led and see what is left; compare moderators | Measure, Meaning, Cause if moderators differ between versions | towards what the question suggested |
| **Selection:** some could not get into the sample | one channel, customers only, volunteers, a panel, one language, office hours, own device needed | list who the decision concerns, mark who had no way in, ask how they could differ; compare with known figures of the whole group | Carrying over; Cause if groups were not formed by chance | depends on who is missing: say which way |
| **Survivorship:** only those who stayed are seen | present users explain why people leave; a rating at the last step; averages of active accounts; "our best customers do X" | begin the count at the start: how many entered, how many are still there; look for those who gave up, cancelled or never began; does X also occur among those who left? | Carrying over, Cause | mostly towards a better picture than the true one |
| **Social desirability:** people say what sounds good | health, money, safety, privacy, diligence, children; "of course I always check"; praise face to face, complaints in anonymous channels | hold what was said against what was done, in the same people if possible; look for a last concrete case behind the general answer; compare with an anonymous source | Measure | towards the accepted answer |
| **Recall:** memory fills gaps | "usually", "about ten times last year", reasons given months later, exact figures from memory | is there a dated event, a receipt, a log, a diary? Keep the event, treat frequency, order and duration as an estimate | Measure | no fixed direction: recent and striking events often weigh more |
| **Observer effect:** watched people act differently | they read everything, try longer than anybody would at home, apologise, think aloud while being timed, tidy up before the visit | compare with data nobody watched (logs, unmoderated); did behaviour change over the session or in later sessions? Task success under watch is not success at home | Real use, Measure | often towards more patience and care; stress can do the opposite |
| **Allegiance:** the judge has a stake in the result | who designed or proposed it also tested, analysed and reported it; the own solution got more help, time or kinder words; a target or a budget hangs on it | ask who made it, who chose the tasks, who read the notes; were all versions treated alike? Somebody without a stake reads the raw material for the statements that carry the decision | Meaning, Measure, Cause | towards the own solution |

## Easily confused
- **Selection and survivorship:** never had a way in, or was in and dropped out. The repair differs: another way to recruit, or a search for those who left.
- **Social desirability and observer effect:** what they *say* to look good, or what they *do* because somebody is there.
- **Confirmation and allegiance:** an expectation, which anybody can have, or an interest in the result. The first is met by looking for the opposite, the second by another pair of eyes as well.
- **Interviewer and allegiance:** how the question was put, or who gains from the answer. When the designer leads the interview, report the one that can be shown.

## A stake is not a fault
In a small team the designer often tests the design. That alone breaks nothing: it is said openly, and the statements that carry the decision get a second reader. It becomes a fault when the material shows unequal treatment or evidence kept silent.

**The same holds for an assistant.** If the solution, the study or the conclusions came from you earlier in this conversation, you have a stake as well. Say so in one sentence, look first for what speaks against your own proposal, and offer a reading by somebody or a session that has not seen it (`second-reading.md`).

## How to write it
Sign → effect on this statement → direction → wording that holds or cheapest check. In plain words; the name of the bias only if it helps the reader.

| Weak | Strong (invented) |
|---|---|
| "Possible survivorship bias." | "The rating is asked on the last page. 310 of 900 who began never saw it, so 4.6 describes those who finished. The true picture is probably worse. Ask 20 of the others." |
| "The researcher may be biased." | "The designer moderated and helped twice with the new version, never with the old one (sessions 3 and 5). Without these two, 4 of 6 participants finish with the new version and 4 of 6 with the old: no difference is shown." |
| "Participants may have been influenced by observation." | nothing, when no sign is there and the finding is that people failed: patience under watch would only have hidden more failures |

Several biases in the same direction weigh more than one. Several in opposite directions do not cancel out: say that the direction is open.

**Sources:** confirmation: Jennifer Junge, "Confirmation Bias in UX", Nielsen Norman Group (2022). Observer effect: Mayya Azarova, "The Hawthorne Effect or Observer Bias in User Research", Nielsen Norman Group (2023); McCambridge, Witton and Elbourne, Journal of Clinical Epidemiology (2014), who find that taking part in research often changes behaviour but that there is no single Hawthorne effect, which is why a sign is asked for here. Recall and social desirability: Tanner Kohler, "10 Survey Challenges and How to Avoid Them", Nielsen Norman Group (2023). Allegiance: Munder and others, "Researcher allegiance in psychotherapy outcome research", Clinical Psychology Review (2013), an overview of 30 meta-analyses with a moderate association (r = 0.26) between the researchers' preference and the result; it comes from psychotherapy, and we know of no such figure for design research. Selection as a threat: Shadish, Cook and Campbell, see `validity.md`. Interviewer and survivorship, the signs, the usual directions and the distinctions are common research practice in our own arrangement.

---

## File: `references/insight-and-confidence.md`

# From evidence to insight, how sure, and the checks

Read with `xnm-research-review`, or when insights are written for others to use.

## The ladder
| Step | Answers | Example (invented) |
|---|---|---|
| Evidence | what was said or recorded | "I type it into my own sheet first." (P2) |
| Observation | what happened in one case | P2 keeps a second list beside the tool |
| Finding | what happened across cases | 6 of 8 participants keep a second list |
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

The level is never higher than the weakest kind of validity the statement needs (`validity.md`).

After a release the result moves a level only if the prediction was written before and could have failed, by one step at most: `prediction-and-result.md` in the references of `xnm-design-decision-record`.

One careful test can be strong for "this can go wrong here" and weak for "how often". The level belongs to a statement, not to a study. Low confidence with great harm is a reason to look at once, not to wait.

## Checks
Material: changes what may be concluded. Minor: worth correcting. Mention minor ones briefly or not at all.

| Check | Usually |
|---|---|
| Claim without evidence; evidence, person or figure that does not exist | material |
| Quotation altered, shortened against its meaning, or an answer to a leading question shown without it | material when the claim rests on it |
| Count or base wrong; mentions, sessions or events counted as participants; the same source twice | material when the claim rests on it |
| Contradicting evidence missing | material |
| Cause without a design that can show it | material |
| Carried over to another group, market, version | material |
| Method cannot answer the question | material |
| Not significant read as equal; many comparisons, one reported; base changed; small percentages | material when the claim rests on it |
| Recommendation that follows from no finding | material for that recommendation |
| Assumption not named; limits missing; wording stronger than the evidence | minor to material |
| Source not given although it can be found | minor |

**Sources:** that the level belongs to a finding and comes from method, coherence, amount and fit of the data: compare GRADE-CERQual, Lewin and others, Implementation Science (2018), whose levels are high, moderate, low and very low. It was made for reviews of published studies; our levels, the ladder and the checks are our own.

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
| **C Challenger** | sources, the joined findings | the strongest case against each: other explanation, missing people, passage that contradicts, the weakest kind of validity (`validity.md`) |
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

## File: `references/validity.md`

# Validity, one kind after another

Read with `xnm-research-review` for a report, a decision with consequences, a cause, a comparison, a score, or when somebody asks how valid a result is. For one plain finding, run through it in your head and write only what decides.

**Validity belongs to a statement, not to a study or a method.** The same test can carry "this can go wrong here" and not "this is why sales fell". So never "the study is valid": say which statement, for whom, for which decision.

**Contents:** 1. What kind of statement is it? · 2. The kinds · 3. Is the threat a real one here? · 4. The state of each kind · 5. How to show it

## 1. What kind of statement is it?
It decides which kinds are looked at. The others do not arise; a study that wants to understand is not blamed for having no control group.

| The statement says | Look at |
|---|---|
| **It happens:** this problem, need or behaviour exists | V1, V5; for what people said or meant also "Meaning" |
| **How many, how often** | V1, V2, V4 |
| **A differs from B; it went up** | V1, V2, V4; V3 as soon as a reason is given |
| **This caused that** | V1, V2, V3; V4 and V5 for use elsewhere |
| **A score of something unseen:** satisfaction, trust, effort, ease | V1 first and hardest, then as "how many" |
| **Why, what it means to them** | Meaning, V1, V5 |
| **They will do it** | V1 (does this sign foretell it?), V4, V5 |

A sentence that holds two statements ("half give up because it is long") is taken apart first.

## 2. The kinds
**V1 Measure: does what was recorded stand for what the statement says?** (construct validity)

| Threat | Looks like | What answers it |
|---|---|---|
| The idea is not defined | "engagement", "trust", "easy" with no meaning given | the definition, and the wording that uses the measure's own name |
| A stand-in | time on page read as interest; clicks as success; "would use" as use | a second measure of another kind; the later behaviour itself |
| Only one task, one item, one method | ease shown by one question after one task | another task, item or method that agrees |
| The sign mixes two things | a long visit: absorbed or lost? | what separates the two, such as a recording or whether the goal was reached |
| Reaction to being studied | politeness to the maker, watched behaviour, guessing what is wanted, the charm of the new | neutral person, logs, a look some weeks later |
| Home-made scale | "UX score 8.2" | an established questionnaire, unaltered; or report the single items |
| A scale that works differently in two groups | countries, languages or ages ranked by a mean score | a check that the items work alike; otherwise a measure without a scale, or each group against itself (`measurement.md` in the references of `xnm-survey-design`) |

**V2 Number: is the pattern really there, and how large?** (statistical conclusion validity)

| Threat | Looks like | What answers it |
|---|---|---|
| Too few to see it | "no difference" from a small sample | the interval; "not shown" instead of "equal" |
| Searched until found | one of many segments or measures is reported, or the test was stopped when it looked good | what was fixed beforehand; all comparisons shown |
| Rows that are not separate | sessions, visits, attempts or mentions counted as participants | participants as the unit; events only with the number of participants behind them, or "number of people unknown" |
| Noisy measure or uneven sessions | different moderators, prompts, tracking gaps; a score with no word on its reliability | the same procedure; how much is missing; the reliability in this data |
| Real but tiny | "significant" with no size | the size, against what would change the decision |

Calculations: `xnm-ux-statistics`.

**V3 Cause: did this bring it about, and not something else?** (internal validity)

| Threat | Looks like | What answers it |
|---|---|---|
| Order in time | heavy users rate it higher: which came first? | the sequence |
| Different people | those who chose the new version were keener already | assignment by chance; the same people before and after |
| Something else happened | a campaign, season, price, failure in the same weeks | a group without the change in the same period |
| It would have changed anyway | people learn; a very bad week is followed by a normal one | a longer series before the change |
| Who dropped out | only those who finished are compared | count from the start, for each group |
| Practice and order | version B always second | order changed between people |
| Measuring changed | new event definition, new wording | the same measure on both sides |

**V4 Carrying over: does it hold for the people, places, versions and times of the decision?** (external validity)

| Threat | Looks like | What answers it |
|---|---|---|
| Other people | customers for non-customers, experts for beginners, one country for all | somebody from the missing group; or the limit in the sentence |
| Other version of the thing | a prototype, an early release, another price | what changed, and whether it touches the finding |
| Other place, device or market | desktop for phone | one check there |
| Other outcome | easier to use, therefore bought more | that outcome itself |
| Other time | before a rule, a season or a competitor changed things | the date, and what has happened since |

A few people chosen for their differences can show that something exists, and a mechanism may hold elsewhere. How common it is, they do not show.

**V5 Real use: did people behave as they would without us?** (ecological validity)
Compare five things with real life: **person** (own goal, own data, own money), **task** (theirs or given; told where to look?), **surroundings** (noise, hurry, interruption, other people), **thing** (device, connection, speed, real content), **help** (a moderator who waits, prompts or explains). Name only the difference that could change this statement. Nearer to life is not always better: a rough prototype at a desk is often enough to find a problem, and seldom enough for how long it takes, how often it happens or whether people will come back.

**Meaning: is this reading of people's words to be trusted?** (for qualitative material, in place of V2 and V3; trustworthiness after Lincoln and Guba)

| Ask | Looks sound | Looks weak |
|---|---|---|
| **Credible:** would they recognise themselves? | several passages for each person, a second source, cases that do not fit are discussed; participants were shown the reading | one quotation for each theme; the question suggested the answer |
| **Transferable:** can a reader judge whether it fits elsewhere? | who, where, when and under which conditions is described | "users" |
| **Dependable:** can the way from notes to theme be followed? | guide, changes to it and coding steps are kept | themes appear from nowhere |
| **Confirmable:** does it come from the material, not from hope? | evidence IDs; the researchers say what they expected and their part in the product | the maker interviewed, read and concluded alone |

That participants agree with a reading supports it and does not prove it. Do not ask such work for significance, a random sample or a percentage.

## 3. Is the threat a real one here?
A threat that can be imagined is no finding: every study has all of them. Three questions, and it is reported only if the first two are answered with something from the material:
1. **How** would it have worked here, step by step?
2. **What shows it,** or makes it likely? If the material is silent, it is a question to the author, not a fault.
3. **Which way does it push?** Towards the claim: the claim loses. Against it: the claim holds in spite of it and may even be stronger (people were helped, and still failed). Unknown: say so.

The eight biases met most often in product research, with their signs and checks: `biases.md`.

One cause of doubt is reported once, under the kind where it does most harm to the statement.

## 4. The state of each kind
| State | Means | What follows |
|---|---|---|
| **Holds** | the likely threats are answered by the design or the data | nothing to add |
| **Limited** | holds within a border that can be named | the border goes into the sentence |
| **Broken** | a real threat could by itself produce this result | not shown, or wrong; if the decision rests on it, a serious fault |
| **Cannot be judged** | the material does not say | name the one thing to ask for |
| **Does not arise** | this kind of statement does not need it | not mentioned |

**The weakest kind that the statement needs sets the limit** for how sure it can be. A large sample does not repair a wrong measure, and a clean experiment does not carry its result to other people. No points, no sum, no average.

- V1 broken: stop there. The other kinds would judge a statement about something else.
- V3 broken, V1 and V2 hold: drop the "because", keep the difference.
- V4 or V5 limited: keep the statement, name the group or situation; ready with limits.
- Cannot be judged, and it could turn the decision: find out more first. Could not turn it: say it in half a line and go on.

Strict control and closeness to life pull against each other. Do not ask one study for both: ask which one this decision needs more, and whether a second source covers the other.

## 5. How to show it
Within the table of statements, in plain words: "holds for those who finished; nobody who gave up was asked". The names of the kinds are for you, unless the reader uses them. For a full report or when validity was asked for, one row for each statement that matters:

| Statement | Measure | Number | Cause | Carrying over | Real use | Meaning | What limits it |
|---|---|---|---|---|---|---|---|

Leave out columns in which nothing arises.

**Example** (invented). "The new form made ordering easier: the score rose from 62 to 74, so we roll it out in all countries." Known: 40 participants, all customers in one country; everybody saw the old form first.

| Statement | Measure | Number | Cause | Carrying over | Real use | What limits it |
|---|---|---|---|---|---|---|
| The new form is easier, because of the redesign, everywhere | holds: known questionnaire, unaltered | cannot be judged: no interval | broken: old form always first, practice pushes towards the claim | broken: one country for all | limited: invented orders | order of the forms |

Wording that holds: "In one country, 40 customers rated the new form higher after having used the old one. Whether the form or the practice did it is open." Outcome: find out more first. Smallest check: the same test with half the people starting with the new form. The other countries come after that, beginning with the one whose addresses or payment differ most.

**Sources:** V1 to V4 and most of their threats: William R. Shadish, Thomas D. Cook and Donald T. Campbell, "Experimental and Quasi-Experimental Designs for Generalized Causal Inference" (2002), here put into the words of product research, read through later articles that cite it: Matthay and Glymour, "A Graphical Catalog of Threats to Validity", Epidemiology (2020), and Petursdottir and Carr, Behavior Analysis in Practice (2018). Threats in UX studies: Raluca Budiu, "Internal vs. External Validity", Nielsen Norman Group (2021). Measures and scales: Jeff Sauro, "Assessing the Validity of Your Research", MeasuringU (2014). Real use: Marcilly and others, "Usability Evaluation Ecological Validity: Is More Always Better?", Healthcare (2024); it studied one device with 30 people. Meaning: the criteria of Lincoln and Guba as described by Korstjens and Moser, European Journal of General Practice (2017). The choice by kind of statement, the states, the rule of the weakest kind and the five things of real use are our own arrangement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
