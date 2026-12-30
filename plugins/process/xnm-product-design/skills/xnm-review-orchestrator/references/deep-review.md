# A review that goes deep

For a deep review: asked for, or called for by risk, size or a release (the table of depths in the skill). A quick or standard one opens this page only for the part its step names: 2 for what counts as evidence, 3 for critical findings, 7 for an earlier review.

**Order:** frame → separate looks → evidence → refute → causes → solution → what first → last time → report. None of these is left out in a deep review; one that has no result gets one line that says so.

**Contents:** 1. Separate looks · 2. Only what has evidence · 3. Try to refute it · 4. Causes · 5. The solution, not only the faults · 6. What first: impact and effort · 7. What happened last time · The check before it goes out · The report

## 1. Separate looks
Two experts who review the same screens find different faults: in eleven studies any two of them agreed on 5 to 65 % of the problems. One look, however careful, is one sample. So look several times, each time as somebody else and with another question.

| Look | As whom | Asks | With |
|---|---|---|---|
| **Task** | somebody who does this for the first time and wants to be done | Do I know what to do, see it, understand what happened? | `xnm-cognitive-walkthrough-goms` |
| **Trouble** | somebody for whom it goes wrong: refused, interrupted, wrong entry, nothing there | What do I see now, what is lost, how do I get on? | `xnm-abnormal-case-finder` |
| **Eye** | somebody who sees the picture for five seconds | What comes first, what belongs together, what is this? | `xnm-visual-design-review` |
| **Everyday** | somebody who does it for the hundredth time, or in a hurry | What holds me up, what do I have to remember or repeat? | `xnm-heuristic-evaluation` |
| **Left out** | somebody who reads badly, uses the keyboard, has little time, money or trust | What stops me, what is hidden from me? | `xnm-accessibility-review`, `xnm-persuasive-design-review` |

Take three to five that fit the design and add the look of the industry pack. The chain of skills chosen in step 2 fills them; a look without its skill is done with its question alone.

- **Write each list before beginning the next,** and do not read the earlier ones meanwhile. Begin each look at the picture again, not at the notes.
- Where sessions with an empty context can be started and the user has agreed to the cost, give each look its own, with the material and its question, without the findings of the others and without what the user hopes for. How: `second-reading.md` in the references of `xnm-research-review`.
- Then merge. Note at each finding which looks saw it. Something seen by one look only is not weaker for it; go back to the place and see.

**Say what it was.** Several looks in one conversation are one reviewer with several questions, and several sessions of one model share their blind spots. Neither is "reviewed by five experts". Write: "looked at in four passes by one assistant".

## 2. Only what has evidence
A point enters the findings only with all four: **where** (screen, element, version), **what is seen there**, **what it does to whom in which task**, and **what this rests on**:

| Rests on | Is | Can carry |
|---|---|---|
| **measured** | a value with its two inputs or its tool | the fact; the effect still needs a reason |
| **data** | a test, analytics, tickets, with source, date, number of people | how often, for whom |
| **rule** | a requirement, a standard, a decision on record, the design system, with its place | that it departs from it |
| **observed** | seen in the picture, the file or the running page, and anybody can look | that it is there |
| **inferred** | concluded: what a tap would do, what people will think | never more than "to verify" until somebody looks |

No place, or nothing seen: out. Do not look for evidence for a point one likes; look at the place and write what is there.

**Opinion, or a finding?** Take away "I", "feels", "modern", "clean", "dated", "nicer", "users will not like it". Is something left that somebody else can see, and a person whose task gets harder? If yes, write that. If no, it is taste: leave it out, or one line under "matters of taste" if the user asked for them. "Best practice" and "other apps do it" are no evidence either; name what goes wrong here.

## 3. Try to refute it
**Every finding, small ones too.** Critical and major ones get all six questions, minor ones the first three. **Go back to the material**, not to your own text: reading one's own reasons again mostly confirms them, and an assistant that corrects itself without looking anything up does not reliably get better.

| Question | If not |
|---|---|
| Is it really there, at this place, in this version? | drop it |
| Would somebody meet it in a real task? Who? | lower it or drop it |
| Is it a fault, or is it meant? Look for a reason in the brief, the users, the brand, a decision on record | drop it, or say what the choice costs (part 5) |
| Does something else on the screen or in the flow already take care of it? | drop it or make it narrower |
| Does the principle named hold here? (`principles.md` in the references of `xnm-heuristic-evaluation`) | another reason, or none: then it is taste |
| Is the repair better than what is there, also for the others who use it? | keep the finding, change the proposal |

Each finding ends as **stands**, **narrower**, **lower**, **to verify** or **dropped**. A risk to safety, health, money, data or access is not dropped because proof is missing: it becomes "to verify", with who can tell. What was really seen is not dropped because it is unwelcome.

Then ask the other way round: **what did no look see?** Screens nobody opened, states nobody drew, users nobody thought of. These go under "not judged".

In the report one line: "Of 24 points, 17 stood; 4 were dropped, 3 are to be verified." Name a dropped point only if the reader is likely to raise it.

## 4. Causes
`root-causes.md`. This is the main part of a deep review: the reader decides about causes, not about 17 rows.

## 5. The solution, not only the faults
A design can be free of faults and still be the wrong answer; and one with faults can be right at the core.

1. **What does it trade?** Name one to three trades with both sides and who pays: "Everything on one page: quick for those who come back, much at once for those who come first."
2. **The strongest case for it.** Write in two or three sentences how its designer would defend it at their best, so that they would say "yes, that is why". Reasons on record go first; otherwise mark it as assumed. If you cannot, you have not understood it yet: ask before you judge.
3. **Goal, needless steps, simpler ways, alternatives with what they cost:** `solution-critique.md`. In a deep review at least the goal and the steps; alternatives when the goal is not served, or served only in part.
4. **Verdict:** **keep the direction** and correct · **change one part** (which) · **think again** (why, and what first). Add what would change this verdict. To keep it is a full result.

A decision on record is quoted, and opened again only with new evidence. "Think again" shortly before the release also says what can still go out and what the delay costs. Points about the solution are for a person to decide and get no level; only faults have levels.

## 6. What first: impact and effort
Put **improvements** in order, not single findings: one change at a cause can settle five.

- **Impact:** high, if it removes a critical fault or helps most people in the main task; medium, if it helps some people there or most people elsewhere; low otherwise. Say in half a line why: which findings, whose task. Without data on how many, "most" is an assumption, called so.
- **Effort:** small, if words, order or existing parts change on a screen or two; medium, if a part or a screen is made new; large, if the flow, the data, the service or several teams change. **This is an estimate from the design.** The people who will build it have the last word; ask them for the ones where the order hangs on it.

| | Small effort | Large effort |
|---|---|---|
| **High impact** | **now** | **plan**, with a quick repair meanwhile |
| **Low impact** | **with other work** at the same place | **leave**, and say so |

Medium impact goes between. Critical faults and duties by law come first whatever the effort; if the real repair is large, its quick repair is first. An improvement that others need goes before them. More than about ten, or several people who decide: `xnm-prioritization`.

## 7. What happened last time
Look for an earlier review: `runs/`, a tracker of `xnm-review-publisher`, a critique record, decisions (`DEC-`). None: go on without a word about it. Otherwise give each earlier finding one state:

| State | When | In the report |
|---|---|---|
| **fixed** | looked at again at its place, the effect is gone | one line, all together |
| **remains** | still there | keeps its number; say since when |
| **moved** | gone here, but the same cause shows elsewhere | with the cause: the repair did not reach it |
| **rejected** | somebody decided against it, with a reason | not raised again |
| **accepted for now** | known, to be done later | one line with the date or condition |
| **not seen** | not in the material this time | never "fixed" |

New findings go on from the last number. **A rejected finding is raised again only** when its reason no longer holds, there is new evidence, or somebody can be harmed; then quote the earlier decision and say what is new. Rejected without a reason: ask once what it was, and write it down. When half of the "fixed" ones have "moved", repairs miss the cause: say that first.

Keep the record where the project already keeps such notes, otherwise offer to: number, finding, cause, state, decision and reason, date, who. Nothing goes into a design file or a tracker without a yes.

## The check before it goes out
Where Python runs: write the review as JSON and run `python scripts/review_check.py review.json` (the form stands at the top of the script). It stops a finding without place, effect or evidence, one that nobody tried to refute, a cause without a rival, an alternative without a drawback, a critical fault that no improvement takes up, and an order that hides it. Correct what it names; do not fill a field only to get past it. It reads the form. **Whether the finding is true it cannot know**, and the report does not call itself "verified" because of it. Without Python go through the same points by hand and say so.

## The report
Order: verdict on the solution in one or two sentences → what lies behind it → improvements with impact, effort and what to do now → the findings table → what works and stays → last time → not judged. Leave out what is empty. The first half page has to be enough for the person who decides.

**Sources:** how much evaluators differ: Morten Hertzum and Niels Ebbe Jacobsen, "The Evaluator Effect: A Chilling Fact About Usability Evaluation Methods", International Journal of Human-Computer Interaction 15 (2003). Self-correction without outside feedback: Jie Huang and others, "Large Language Models Cannot Self-Correct Reasoning Yet" (ICLR 2024), about reasoning tasks, carried over to reviews by us. The looks, the kinds of evidence, the questions, the scale for impact and effort and the states are our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
