# xnm-cognitive-walkthrough-goms

> Expert inspection of one task, step by step, with no users. Use to predict where a first-time user will fail, what anybody could do wrong where an error is costly, what is missed in demanding work with much to watch and many interruptions, and how long an expert will take, before testing. Not for a broad review against principles (xnm-heuristic-evaluation), and not for testing with real people (xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Cognitive Walkthrough & GOMS

Use when you need to answer "can a first-time user work out what to do" and "how long does this task take, with how many looks at the screen" before real users are available. The input is a Figma screen flow and the task goal. It gives a grounded estimate for comparing two options or screening tasks that need a real test.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-cognitive-walkthrough-goms.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Part 1 – Cognitive walkthrough
For each step of the flow, answer 4 questions (Wharton, Rieman, Lewis, Polson):
1. Will the user try to achieve the effect of this step? (do they know they need this step?)
2. Will the user see the control they need?
3. Will the user recognise that the control leads to the effect they want? (are the label and icon clear?)
4. After acting, will the user understand they are closer to the goal? (feedback)
Score each question: Pass / Risk / Fail, with the reason and the assumption about the user (persona: first-time user, older user, occasional user). A "Fail" on question 2 or 3 is where the user gives up.

**A wrong step costs money, health, rights or data, or cannot be taken back:** also ask what people who know the way could do wrong at each operation, who notices and until when it can be put right: `references/predicting-errors.md`.

**Several things to watch at once, often interrupted, decisions under pressure** (dispatch, support, operations, clinics): what people must know, may miss and need to get back into the work: `references/demanding-work.md`. The result is a prediction; no workload score without people.

## Part 2 – KLM-GOMS time estimate (Card, Moran, Newell), adjusted for touch
Operators and reference values (replace with your own measurements if any; label as estimates):
| Operator | Meaning | Reference |
|---|---|---|
| M | Mental preparation / decision | ~1.2 s (original KLM 1.35 s) |
| P | Pointing to a target (Fitts) | ~0.8–1.1 s; longer when farther/smaller |
| T | Tap | ~0.2 s |
| D | Drag / swipe | ~0.5–1.0 s |
| H | Homing: moving the hand between input devices (keyboard ↔ pointer, or hand to the screen) | ~0.4 s each way |
| R | Waiting for the system response | per the spec |
| G | Glance at the screen to find/confirm | ~0.5–1.5 s depending on density |
Rules for placing M: before each menu choice and before entering a value; not inside a practised sequence. Write the operator string for each step (for example `H G M P T R G`), add up the total, count the Gs and the total G time.

## Part 3 – Laws applied
- **Hick**: choice time grows with log2(n+1) of the number of options for equally likely options one knows → flag moments of quick choice among many equal actions. In a list one reads, propose order, headings or search first.
- **Fitts**: pointing time depends on distance/size → compute the index of difficulty `ID = log2(D/W + 1)` for the primary actions; a far, small target is a red flag.
- **Miller / memory load**: do not require carrying information across screens (a confirmation code, a reference number).
- **Jakob**: users bring expectations from the other products they use → an unfamiliar pattern needs a reason.

Where these stop being true (Hick is no reason to nest menus or to show fewer things), and more of them: `principles.md` in the references of `xnm-heuristic-evaluation`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Task | "Use the settings." | "A first-time user turns off email notifications", with the correct action sequence written first |
| Answer to a question | "Yes, it is intuitive." | "No: the control is labelled Preferences; a user looking for notifications has no cue to open it." |
| Who is the user | The designer's own knowledge | A stated user: what they know, what they have never seen |
| Time estimate | "About 10 seconds" by feel | The operator string and its sum, with the assumptions (expert, no errors) |
| Using the estimate | "The task takes 8.4 s." | "Expert, error-free time is about 8 s; a first-time user will take longer. Compare designs, do not quote it as a measured time." |

## Process
1. Take the task goal, start point, persona and context of use.
2. Build the correct step sequence (happy path) from Figma (`get_metadata`, prototype link, `get_screenshot`); measure button size and position for Fitts.
3. Run the 4-question walkthrough per step; write the KLM string per step.
4. Summarise: estimated total time, number of glances, total glance time → compare with the thresholds of the industry pack, if any, **for screening only**; a formal conclusion needs a real test (`xnm-usability-test-plan`).
5. Compare options if any (A vs B) in the same table.

## Output
```
# Walkthrough – <task> – <date>
Persona · Context · Steps · Estimated total <s> · Glances <n> · Total glance time <s>
## Step table
| # | Step | Screen (node-id) | Q1 | Q2 | Q3 | Q4 | KLM string | Time | Note |
## Expected drop-off points and why
## Errors that would be costly (only when looked at): operation · what goes wrong · noticed by whom · put right until · remedy
## Proposals to cut steps / reduce glances (estimated saving)
## Assumptions and limits of the estimate
```

**Sources:** the four questions: Cathleen Wharton, John Rieman, Clayton Lewis and Peter Polson, "The Cognitive Walkthrough Method: A Practitioner's Guide" (1994). The operators: Stuart Card, Thomas Moran and Allen Newell, "The Keystroke-Level Model" (1980); the values for touch and glances are estimates to be replaced by your own.

---

## File: `references/demanding-work.md`

# Demanding work: much to watch, often interrupted, decided under pressure

Open this when at least one is true: several things have to be watched at once · people are regularly called away in the middle of a step · a decision is due in minutes and a wrong one is costly · somebody waits long for something rare · people must take over when an automatic function stops. Dispatch, support desks, operations, clinics, trading, live events.

**Not for** an ordinary task done in a hurry: a draft, undo and a clear screen are enough there. What a single operation can get wrong: `predicting-errors.md`. What the system does wrong: `xnm-abnormal-case-finder`.

**Contents:** 1 The worst hour · 2 What they must know · 3 Two things at once · 4 Interruptions · 5 Too much, too little · 6 Practised people · 7 Predicted, reported, measured · 8 Large systems · The result · Example · Sources

Take only the parts that fit.

## 1. The worst hour
Describe it before judging any screen: what they want to achieve, what runs at the same time, who calls or walks in, what is done off the screen, how long there is to decide. It comes from people who do the work (`contextual-inquiry.md` and `expert-decisions.md` in the references of `xnm-user-interviews`). Without them it is an assumption and is marked as one.

## 2. What they must know
One line for each decision, not for each screen (after Endsley's goal-directed task analysis):

| Goal → decision | Sees | Understands: what it means for the goal | Expects: what comes next, by when | Where is it today? |
|---|---|---|---|---|

The last column finds the faults: on another screen, worked out in the head, remembered, nowhere. The three kinds of knowing are not steps in a fixed order; practised people often start from what they expect.

| Rule | Costs | Not, or otherwise |
|---|---|---|
| **Show the meaning, not only the value:** "misses the 3 pm window", not "42 min late" | hides how it was reckoned; a wrong rule misleads everybody | the raw value stays one step away. No agreed rule: show the value and ask |
| **Show what is coming** when acting early helps | a forecast is believed more than it deserves | only with a basis, and with its horizon; else the course so far |
| **The whole stays in view** while one case is open: a narrow strip with number, worst case, change | room for the case | one case at a time with nothing waiting: leave it out |
| **Loud is what costs most if missed,** not what changed last or belongs to the loudest team | less important things are found later | all sources share one scale, or each makes itself the most urgent |
| **Arrange by goal** | the same value may stand twice | people compare one kind across many cases, or know the place by heart: keep that order |
| **An automatic function says** what it does, on what basis, and when it will hand over | one more thing to watch | nobody could or would act on it: a log is enough |

**How much should the system do by itself?** More automation helped while it worked, and people did worse when it failed; the loss was sharpest where the system also chose the action and no longer only prepared the facts (18 experiments; the effect on overview was modest and mixed). So: where it can be wrong and a wrong act is costly, it gathers, ranks and explains, and a person chooses. It acts alone where a mistake is harmless or can be taken back, or where a person would be too slow; then the taking over is designed and tried like any other task.

## 3. Two things at once
First ask whether they really happen **at the same moment**. Mostly people switch: then go to part 4.

If they do overlap, they disturb each other more the more they share (multiple resource theory, Wickens): the same eyes, the same ears, both in words or both in space, both needing a decision or a hand.

| Overlap | Do | Mind |
|---|---|---|
| Both need the eyes | bring them into one view; or give the short, rare one a sound | a sound seizes attention whether it deserves it or not, and is gone when it is over: always with something seen as well |
| Reading or typing while talking or listening | nothing spoken by the system; a few words, figures, a picture | dictation is no help to somebody on the phone |
| Both need a decision | another channel does **not** help: delay one, take it away, give it to somebody else | |
| One is truly routine | leave it | routine ends with the first exception |

It says which of two arrangements will disturb more. It gives no figure for how well people will do, and no point from which it is too much.

## 4. Interruptions
**When may it come?** Whether it is a message at all, its channel and its owner: `xnm-notification-design`.

| Situation | Way | Price |
|---|---|---|
| Harm grows within seconds or a few minutes | **at once**, the work stays visible | more errors in both |
| The person can judge it. **The usual choice** | **announced**, they choose the moment | dealt with later, or forgotten: it stays visible and gets louder at a stated time |
| The system knows for sure that a step has just ended | **held** until then, with a longest wait | a wrong guess is worse than announcing; without a reliable sign do not use it |
| Many small ones without hurry | **collected** at set times | late, and the times may fit nobody |

**Leaving.** Do not cover the work. Give a moment to finish the thought, unless there is harm; two to eight seconds helped in laboratory tasks. What is half entered is kept (`behaviour.md` in the references of `xnm-interaction-flow-design`).

**Coming back.** People need their goal back, not only their data:
- the same place, looking the same. What changed meanwhile is marked, not rearranged; a changed look alone slowed people down;
- **the last thing done and the next thing due:** "4 of 7 entered. Next: weight". A cursor in a field is not enough after ten minutes;
- half done never looks like done. Where doing it twice or not at all does harm, the screen says which it was, from a record and not from memory;
- after hours, or for somebody else: what is open, why it was left, what it waits for, who has it now.

A short task that starts anew each time needs none of this. On shared screens, what is private is hidden first.

**Do not promise time saved.** In one study interruptions at a good moment annoyed people much less and felt less hurried, while the time measured did not differ (16 people). Practice also makes people better at resuming.

## 5. Too much, too little
Predict load without a score: at the worst hour, what runs at once, what is held in the head, how many decisions, and **time needed against time available**. Remedies, strongest first: take work away (typing twice, reckoning, looking up) · spread it over time or people · put it in order · carry it for them (notes, lists, state) · train. Look at what a removed step protected.

- **Many alarms:** something that needs no act is a state, not an alarm. One cause gives one alarm, with its consequences under it. Count the worst hour, not the average. Control rooms of the process industry work with about one alarm in ten minutes for each person, and call more than ten in ten minutes a flood. These are reference values of that trade (ISA-18.2, EEMUA 191), to be checked in the current text; elsewhere count and ask.
- **Too little is a load as well.** Waiting for something rare is tiring, and it gets missed. Do not build on somebody who stares: the system calls, says that it is still watching, and the person has something sensible to do.

## 6. Practised people
In a familiar situation they mostly do not compare options. They recognise the case, take the first way that fits and play it through in the mind (recognition-primed decision, Klein). That is only worth trusting where the work is **regular enough to be learned and people soon see how it ended**. Feeling sure proves nothing.

| Situation | Design |
|---|---|
| Daily, regular, quick feedback | the whole case at once, signs that belong together side by side, fixed places, keys; the usual way ready, and beside it **what does not fit** |
| Rare for everybody, also for old hands | steps to follow, the state of each, whom to ask |
| Late or no feedback on how it ended (selection of people, long forecasts) | criteria fixed before, options side by side, a second look apart from the first; show later how it went |
| Must be justified to others, or options really compete | comparison and reasons, also for old hands |
| New people | the same screen; say what the practised one sees in it: "both late **and** same route: probably the road" |

- **Do not tidy away a sign because it looks redundant.** Ask first what they read from it.
- A proposal shown before their own judgement steers it. Where their judgement is the safeguard, they decide first and see the proposal afterwards; it costs time, so not everywhere.
- One product, not two: the quick way is added to the plain one. How fast the work goes: `daily-work.md` in the references of `xnm-web-audit`.

## 7. Predicted, reported, measured
Every statement carries one of three words:

| | Rests on | May say | May not say |
|---|---|---|---|
| **Predicted** | this page, a design, a walkthrough | "could miss a new case while typing, because …" | a workload score, "overloaded", "people keep the overview" |
| **Reported** | interviews, ratings by people who did it | "these 12 rated effort highest" | that they performed badly, or well |
| **Measured** | what they did, in which setting | "8 of 12 noticed it within a minute, in a simulation" | that it is so on a real night shift |

**Nobody fills in a workload scale for users:** not an expert, not an assistant, not "as an estimate".

Which measure for which question, with its traps: `measuring-load.md` in the references of `xnm-usability-test-plan`.

**No data yet: what may be decided?**
- **Now, from the design:** missing or old values, something carried in the head, the work covered by a message, no way back to the place, two sources both loudest. Cheap and easy to undo.
- **Only with people who do the work:** taking information away, order and limits of alarms, what is automatic, moving what they find by place. Until then a proposal, with the question that would settle it.
- **Never from a design:** how many people a shift needs, that it is safe, that load is acceptable.

## 8. Large systems
Cognitive work analysis (Rasmussen, Vicente) describes not the right sequence but the **limits within which every way of working must stay**, in five views: purpose and means of the domain, activities, strategies, cooperation, skills. It is worth it for control rooms, hospitals, networks: many people and systems, and situations nobody foresaw. It is heavy, needs specialists and long access to the work; do not present a page of notes as one. For everything smaller take its best question: **which limits always hold, whichever way somebody works?** Show how near they are, not only the next step.

## The result
Up to about seven lines, the heaviest first:

| Moment | Must know or do | What gets in the way, where | Basis | Change | What it costs | How to find out |
|---|---|---|---|---|---|---|

Basis: predicted, reported (by whom) or measured (how). Levels follow the consequence, as in every review.

## Example (invented: a desk that sends out repair technicians)
| Moment | Must know or do | What gets in the way | Basis | Change | Costs | Find out |
|---|---|---|---|---|---|---|
| Phone call while assigning a job | which job, who was chosen | the call window covers the list; afterwards the list has re-sorted | predicted | call at the side; the list holds still, "2 new" to press; the job says "technician chosen, not sent" | new jobs are seen a little later | interrupt in a test, count jobs sent twice or not at all |
| Six jobs turn late together | that one closed road is the cause | six red lines, six sounds | reported by two dispatchers | one line "6 jobs, same road", one sound, the six under it | a wrong grouping hides a different cause: it can be opened | replay a bad day |

**Weak:** "Mental demand is about 75 of 100, so simplify the screen." **Strong:** "Predicted: the job number is carried from the call to the list. Bring it along. Whether the desk is overloaded cannot be said without watching a shift."

## Sources
Read for this page, unless marked. What has no source here is judgement from practice: the prices and exceptions, the order of remedies, the tables of parts 6 and 7.
- **Situation awareness:** Endsley, "Situation Awareness Misconceptions and Misunderstandings" (2015), https://journals.sagepub.com/doi/10.1177/1555343415572631; principles in her slides (2012), https://ndia.dtic.mil/wp-content/uploads/2012/armaments/WednesdayEndsley.pdf.
- **Automation:** Onnasch, Wickens, Li and Manzey (2014), https://core.ac.uk/download/187203188.pdf
- **Attention:** Wickens, "Multiple Resources and Mental Workload" (2008), https://interruptions.net/literature/Wickens-HF08.pdf
- **Interruptions:** four ways compared, 36 people, a laboratory game: McFarlane (2002), https://www.interruptions.net/literature/McFarlane-HCI02_2.pdf · a moment to prepare: Trafton and others (2003), 17 people, https://interruptions.net/literature/Trafton-IJHCS03.pdf · pause and unchanged look: Hodgetts and Jones (2006), https://www.interruptions.net/literature/Hodgetts-JEP_LMC06.pdf · good and bad moments: Adamczyk and Bailey (2004), https://hci.rwth-aachen.de/materials/conferences/CHI2004/1p271.pdf
- **Alarms:** figures as given by IChemE, Safety Centre guidance on alarm rationalisation, https://www.icheme.org/media/17392/lc-0151_21-lead-process-safety-metrics-alarm-rationalisation-final.pdf; the standards themselves were not read
- **Practised people:** Klein on his model and its critics (2021), https://www.psychologytoday.com/ca/blog/seeing-what-others-dont/202102/the-rpd-model-criticisms-and-confusions; Kahneman and Klein, "Conditions for Intuitive Expertise" (2009), summary only, https://pubmed.ncbi.nlm.nih.gov/19739881/
- **Cognitive work analysis:** Naikar and Elix (2016), https://pmc.ncbi.nlm.nih.gov/articles/PMC4924480

---

## File: `references/predicting-errors.md`

# What could anybody do wrong here?

Read when a wrong step costs money, health, rights, data or another person's trust, or cannot be taken back: a transfer, a dose, a deletion for a whole team, access for a stranger. The four questions of the walkthrough ask whether a **newcomer finds** the way. This asks what goes wrong for **people who know it**, too: they are in a hurry, interrupted, or sure of themselves.

Not for a whole product. One to three tasks; for ordinary screens the walkthrough and undo are enough.

## 1. Take the task apart
Goal, then parts, then single operations, with the order that holds between them.

```
0 Pay a new supplier            order: 1, 2, 3; if the supplier exists, leave out 1
  1 Enter the supplier          1.1 find the account number on the invoice · 1.2 type it · 1.3 compare it
  2 Set the payment             2.1 amount · 2.2 date
  3 Release it                  3.1 read the summary · 3.2 confirm · 3.3 see that it went out
```
- Stop dividing where a slip would no longer have a consequence of its own.
- What happens **off the screen** counts: reading a letter, measuring, asking a colleague. So does **checking**, which most flows leave out.
- Take the task as it is really done. From a design alone it is an assumption; say so.

## 2. Ask each operation what fits it
| Kind of operation | Could be | Often in software |
|---|---|---|
| **Doing** | left out · twice · too soon · too much or little · on the wrong thing | the row above; Enter sends; a decimal point; the button that was "Next" is now "Send" |
| **Looking up** | not found · wrong one · incomplete | two people with one name; old value; unit not seen |
| **Checking** | not done · too early · done by habit | a summary confirmed unread; a tick before it is complete |
| **Telling** | not told · unclear · to the wrong one | handing over to a colleague; a note nobody sees |
| **Choosing** | the wrong one · none | two options that differ in one word; a default nobody noticed |

Write down only what a sensible person could do **here**, and what in the design invites it. Empty boxes stay empty.

**Slip or mistake?** Somebody who meant the right thing and did another (slip) is helped by distance, difference and undo. Somebody who meant the wrong thing (mistake: wrong belief about the rule, state or unit) confirms every question with conviction; only showing the state and the consequence helps. A step that was forgotten needs a reminder at the place where it is due. Who breaks a rule on purpose usually has a reason: look for what the rule costs them.

## 3. One line for each
| # | Operation | What goes wrong, and what invites it | Then | Noticed by whom, when | Can be put right until | Consequence | Remedy |
|---|---|---|---|---|---|---|---|

- **Order:** heavy and noticed too late · heavy · light and frequent. The level comes from the consequence, as in every review.
- **How often** is said only when somebody has data; otherwise "not known". No percentages, no sum of errors.
- **Noticed too late** is the most useful column: the summary that shows the same wrong number again notices nothing.

## 4. Remedies, strongest first
1. **Take the operation away:** the invoice is read by the product, the unit is fixed.
2. **Make the wrong one impossible or hard:** limits from the case itself, things that look alike moved apart, nothing dangerous where the finger already is.
3. **Make it seen in time:** compare with an *independent* source (name of the account holder, the last dose), not with the entry itself.
4. **Make it reversible:** undo, a time to call it back, a draft.
5. **A second person,** if they see the original and may say no. One who only confirms adds nothing.
6. **A question, a warning, a training:** last. A question that always comes is answered by habit.

Each remedy is a new operation: go through step 2 once more for it. A step that protects is not cut for the sake of time in Part 2.

## What it is worth
A prediction, not an observation: write "could", never "users do". The method finds many errors and invents some. In a study with a ticket machine, people who had just learned it found more real errors than a group that only searched by general principles, but also raised more false alarms than those who used the other method tested; asked again, they agreed only moderately with themselves (r about 0.4 to 0.6). So two people do it apart and join their lists, somebody who knows the work strikes out what cannot happen, and the heavy ones are tried with people (`xnm-usability-test-plan`). It does not compare two designs by the number of lines. No chance of an error is calculated: that needs data that a design team does not have.

What the **system** does wrong is another list: `xnm-abnormal-case-finder`.

## Example (invented, a clinic's order form)
| # | Operation | What goes wrong, and what invites it | Then | Noticed | Until | Consequence | Remedy |
|---|---|---|---|---|---|---|---|
| 1 | 2.1 set the dose | 50 instead of 5.0: field without unit, the point is dropped when pasted | ten times the dose is ordered | the summary repeats "50"; perhaps the pharmacy | the order is filled | Critical | Unit fixed in the field; the usual range from the clinic's own list; compare with the last order |
| 2 | 1.1 find the patient | the row above: two people with one surname, birth date in another column | order for somebody else | nobody in the form | the order is filled | Critical | Name with birth date in each row and at the top of the form |

**Sources:** taking the task apart and asking by kind of operation follow hierarchical task analysis and SHERPA (Systematic Human Error Reduction and Prediction Approach), as described and tested by Neville Stanton and Christopher Baber, "Error by design: methods for predicting device usability", Design Studies (2002); the kinds are shortened and the examples are ours. Slips, lapses, mistakes and violations: James Reason, *Human Error* (1990), not read again for this page. The order of the remedies is our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
