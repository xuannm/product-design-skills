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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
