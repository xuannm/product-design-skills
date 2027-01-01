# xnm-design-decision-record

> Record a design decision so that it can be found, understood and reopened: options, evidence, what was chosen and why, who decided, and what would change it. Use when a design choice is made or challenged, to write down a prediction before a release, or to see afterwards whether it came true. Not for what changed between two versions (xnm-design-change-log), open questions to engineering (xnm-technical-input-to-design), choosing measures (xnm-ux-metrics-heart) or an experiment (xnm-ab-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Decision Record

Use when a design choice is made that someone will later ask about: why is it this way, who agreed, can we change it? A decision that lives only in a meeting or a chat thread is made again every few months, usually worse. A record takes ten minutes and saves the argument.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-decision-record.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The question that had to be decided, and the screens, flows or rules it concerns.
- The options that were on the table, including the ones rejected.
- The evidence: research findings, test results, analytics, requirements, constraints from engineering, law or brand, review findings.
- Who took part and who had the authority to decide.
- After a release: the prediction, if one was written, and the numbers.

## Process
1. **Decide whether it deserves a record.** Record a decision when it is hard to reverse, was disputed, departs from a pattern or a guideline, trades one user group or goal against another, or rests on evidence that may change. Routine choices that follow the design system need none.
2. **State the question** as one sentence that could have been answered differently: "Do we ask for the account before or after showing the price?"
3. **List the options** actually considered, at least two, each with what it would mean for the user and what it would cost. Include "do nothing" where it was a real option. An option that was out because it broke a must stands with that must and its source, also if it was best for the rest. Not compared yet: `compare-options.md` in the references of `xnm-review-summary`.
4. **Attach the evidence** to each option, with its source and its strength:
   | Strength | Meaning |
   |---|---|
   | Measured | From a test, a study or analytics of this product; give the number and the sample |
   | Observed elsewhere | From a benchmark or published research; give the source |
   | Constraint | A requirement, a law, a technical limit; give the ID or the document |
   | Judgement | The team's experience; say whose |
   Strength says where the evidence comes from. How sure a finding is, is another question: take over its level from `xnm-research-review` with its ID.
   Evidence that argues against the chosen option is recorded too.
5. **Record the decision:** the option chosen, the reason in two or three sentences, and the trade-off accepted, in plain words: what was given up, and for whom.
6. **Record who decided and how:** the person with the authority, those consulted, the date, and anyone who disagreed and why. A decision nobody owned is recorded as `not decided`.
7. **State what would reopen it:** the conditions under which the decision should be looked at again (a metric below a value, a new regulation, a technical limit removed, a date, somebody ranking what matters differently, if that would have turned the choice).
8. **Say what you expect,** if the decision rests on an insight others will use again, was disputed, or is costly to undo: who will do what differently, the value now, which result would show it wrong, when to look. Afterwards compare, find the link that broke, and propose what it changes in the insight: `references/prediction-and-result.md`. A routine decision gets no prediction.
9. **Link it:** to the screens (frame names and node IDs), to the requirements (`REQ-`), to review findings, to the changes that implement it (`CHG-` in `xnm-design-change-log`), and to earlier decisions it replaces.
10. **Give it an ID** that is never reused (`DEC-001`) and a status: `not decided`, `proposed`, `decided`, `superseded by DEC-…`, `reversed`. A record is never edited to say something else: a new record supersedes it.
11. **Keep the records where the team looks:** one list, newest first, with ID, question, decision in one line, date and status. In Figma, after the user approves writing to the file, a page `Decisions` with one card per record and a small `DEC-012` tag next to the frames it concerns, in a separate locked layer.

## Rules
| Code | Rule |
|---|---|
| DDR-01 | The record states a question that had more than one reasonable answer |
| DDR-02 | At least two options are described, with the consequence of each for the user |
| DDR-03 | Every piece of evidence has a source and a strength; evidence against the choice is included |
| DDR-04 | The trade-off is named: what was given up, and for whom |
| DDR-05 | A named person decided; disagreement is recorded, not smoothed over |
| DDR-06 | The record says what would reopen the decision |
| DDR-07 | It links to the screens, requirements and changes it concerns |
| DDR-08 | Records are never rewritten; a later decision supersedes the earlier one and both stay |
| DDR-09 | Nothing is invented: a reason, a number or an agreement that nobody can confirm is written as `not recorded` |
| DDR-10 | Nothing is written to a Figma file or a tracker without the user's approval |
| DDR-11 | A prediction is written before the release, can turn out wrong, and is not changed afterwards. One written later is called an explanation |
| DDR-12 | A result that did not come is not blamed on the insight until measuring, reach, other events and the solution have been looked at |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Question | "Checkout design" | "Do we require an account before payment?" |
| Options | Only the chosen one | "A: account first. B: guest checkout, account offered after payment. C: account optional at the address step" |
| Evidence | "Users prefer it" | "Test of 12 March, 8 participants: 5 abandoned at the account wall (Measured). Fraud team needs an email for every order (Constraint, REQ-PAY-004)" |
| Trade-off | Not mentioned | "We give up marketing consent at sign-up for about a third of buyers, to remove the main cause of abandonment" |
| Decider | "The team agreed" | "Decided by the product owner on 14 March; the CRM lead disagreed: fewer accounts" |
| Reopen | Never | "Review if account creation after purchase stays below 20 % for a quarter" |
| Expected | "Users will be happier" | "Abandoned at the account step: from 38% to below 25%. Wrong if still above 33% after six weeks" |
| Afterwards | "It worked, sales are up" | "Cannot tell yet: 29%, but the campaign ran in the same weeks, and few new buyers saw the guest option. Move it up, look again in June" |
| Later change | The old record edited | "DEC-031 supersedes DEC-012" and both are kept |

## Output
```
# DEC-<number> – <the question> – <status> – <date>
## Context: what had to be decided, and what it concerns (screens with node IDs, flows, rules)
## Options: option · what it means for the user · cost
## Evidence: statement · source · strength · supports or argues against which option
## Decision and reason
## Trade-off accepted
## Decided by · consulted · disagreed (and why)
## Expected: what, value now, wrong if, look on (only if worth it) · later: result, outcome, what it changes
## Reopen when
## Links: requirements · findings · changes · supersedes or superseded by
```
And the list:
```
| ID | Question | Decision | Date | Status |
```

**Sources:** context, decision, status and consequences, and a new record instead of an edited one: Michael Nygard, "Documenting Architecture Decisions" (2011), here carried over from software to design. The prediction is our own addition.

---

## File: `references/prediction-and-result.md`

# Say before the release what you expect, and compare afterwards

Read with `xnm-design-decision-record` when a decision goes out into the world, or when numbers after a release are to say whether the thinking was right. After the fact nearly every result looks as if one had known it. Only what was written before can turn out wrong, and only that teaches.

## Is it worth one?
Yes, if the decision rests on an insight that others will use again, was disputed, cost much or is hard to undo. One to three for a release. No, for a correction nobody doubts. If real users can be split by chance, plan an experiment (`xnm-ab-test-plan`); its hypothesis is the prediction.

## Before the release
| Field | Question | Example (invented) |
|---|---|---|
| Based on | which insight and which decision are at stake? | IN-07, DEC-012 |
| Expected | who will do what differently, by about how much? | calls about availability fall from about 40 to below 25 a week |
| Measure | what is counted, out of what (`metric-record.md` in the references of `xnm-ux-metrics-heart`) | calls with the question "is it there?", noted by hand |
| Before | several weeks, not one; **missing now is missing for ever** | 41, 38, 40, 42 |
| Wrong if | which result would make us give it up? | still 35 or more in weeks 5 to 8 |
| On the way | what must be true first: is it seen, is it used? | half of the visitors of a tool page open the time |
| Compared with | what should *not* change if we are right? | calls about opening hours |
| Written, released, look on | dates; late enough for the charm of the new to be gone | 2 April, 4 May, 29 June |

**The question that makes it a test:** would this also happen if the insight were wrong? If yes, the prediction is too easy. "Satisfaction improves" cannot fail. An effect that nobody can estimate gets a direction and a border: "falls clearly, at least by a quarter".
From now on it is not changed. If something new becomes known before the release, a new entry replaces it, with the reason.

## After the release: five questions, in this order
The first "no" to questions 1, 2, 3 or 5, or a "yes" to 4 that nothing can take out again, ends it: the outcome is **cannot tell**, and the insight stays as it was.

1. **Was it written before, and is it unchanged?** If not, see "Nothing was written" below.
2. **Was it measured as planned?** Same count, complete, long enough. A result that is surprisingly good or bad is first checked as a fault of measuring.
3. **Did it reach people as designed?** Built as meant (`xnm-design-build-parity`), seen, used. What nobody saw proves nothing about their need; that it was not seen is a finding about the solution.
4. **Did something else happen in these weeks?** Season, price, campaign, failure. Look at what should not have changed.
5. **Can the usual ups and downs be told from the change?** Against the weeks before, or with `xnm-ux-statistics`.

Then the outcome, against what was written and not against what one would like now: **held · partly · not held · cannot tell**. Between the expected value and the border under "Wrong if" lies "partly".

## What it does to the insight
A release tests a chain: the insight is right → this solution meets it → people use it → the number moves. When the number does not move, find the link that broke before giving up the first.

| Seen | The insight | The solution | Next |
|---|---|---|---|
| Held, and it could well have failed | up by one level at most | keep | name for whom; the cause only as far as the comparison shows it |
| Held, but would probably have come anyway, or for another reason | stays | open | a sharper prediction next time |
| Partly: for some people | stays, with the group in the sentence | keep for them | a group found only afterwards is a new hypothesis |
| Not held: used, and the difficulty is still there | stays | did not meet it | the next solution for the same need |
| Not held: the difficulty is gone, and people behave as before | down by one level; another reason must exist | works, for something else | ask those who stayed as they were |
| The opposite happened, also after a second look at the measuring | contradicted, with both sides | reopen the decision | `xnm-research-review` |
| Cannot tell | stays | open | what was missing, a new date, or leave it |

- Levels are those of `xnm-research-review`, or the project's own. **Strong** needs independent confirmation; one release is one source.
- A good number can come from harm: people search more when they find less. Look at the measure that must not get worse.
- One release never settles why. Five conversations with people behind the number often do more than another month of counting.

## Put it back
Propose, then write after a yes (`xnm-research-repository`):
1. The result as a new entry of evidence, with source, dates, version and unit (participants or events). Its ID goes into the prediction as `Result ID`.
2. In the insight: the new ID under evidence or under `Contradicted by`, how sure before and after, the reason. The sentence itself is not rewritten; a narrower one is a new entry that replaces it.
3. What else rests on it: `research_book.py trace --from <insight>`. When an insight sinks, these decisions are looked at again.
4. The decision: stays, reopened, or superseded by a new record.

`research_book.py check` names predictions whose day has come, that cannot fail, that were written after the release, or whose result was not kept.

## Nothing was written before the release
Say so first. Then ask those who decided what they expected, **before** showing them the numbers, and look for it in the old brief or the decision record. What is found is noted with its date and with what was already known. The comparison then gives a hypothesis and raises no level; clear evidence against an insight still counts and can lower it. Write a prediction for the next change now.

## After about ten predictions
Look at them together. Did those resting on strong insights hold more often than those on weak ones? If not, the levels are given too freely. Did all hold? Then they were too safe. Where does the chain usually break: insight, solution, reach or measuring? This is about how the team learns. It is never a mark for a person, or predictions become harmless.

## Answer
Asked "did it work?": the outcome in one sentence, what was expected and what came, the link that broke or what else explains it, what changes in what we believe, one next step.

**Example** (invented). "Partly. We expected fewer than 25 calls a week, and 35 or more would have been wrong; it is 31, down from 40, and calls about opening hours did not change. Regular members ring less, new ones as before: only two of ten new members opened the time. So IN-07 stays at moderate, the line is not seen by new members, and the next step is its place on the page, not another study of why people ring."

## Where this comes from
Writing predictions down first, and saying what was already known: Nosek, Ebersole, DeHaven and Mellor, "The preregistration revolution", PNAS (2018), written for science and used here in a light form. Keeping apart a wrong idea and a poor delivery, and asking what else contributed: Treasury Board of Canada Secretariat, "Theory-Based Approaches to Evaluation: Concepts and Practices". A good number from harm: a fault at Bing gave poor results, and queries and income rose; slides of a talk by Ronny Kohavi at ACM RecSys (2012), which also say that most tested ideas do not improve the measure they were made for. The five questions, the table and the rule of one level at a time are our own arrangement: a judgement, no standard.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
