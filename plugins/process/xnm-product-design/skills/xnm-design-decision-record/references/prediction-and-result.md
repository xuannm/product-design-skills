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
