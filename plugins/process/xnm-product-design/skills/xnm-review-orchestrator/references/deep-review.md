# A review that goes deep

For `--deep`, "a thorough review", a costly or disputed decision, or a design that has been repaired several times. A quick review stays quick: it takes only "Try to refute it" for its critical findings.

**Order:** frame → separate looks → refute → causes → direction → last time → report.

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

## 2. Try to refute it
Take every critical and major finding, and each one whose repair is costly. **Go back to the material**, not to your own text: reading one's own reasons again mostly confirms them, and an assistant that corrects itself without looking anything up does not reliably get better.

| Question | If not |
|---|---|
| Is it really there, at this place, in this version? | drop it |
| Would somebody meet it in a real task? Who? | lower it or drop it |
| Is it a fault, or is it meant? Look for a reason in the brief, the users, the brand, a decision on record | drop it, or say what the choice costs (part 4) |
| Does something else on the screen or in the flow already take care of it? | drop it or make it narrower |
| Does the principle named hold here? (`principles.md` in the references of `xnm-heuristic-evaluation`) | another reason, or none: then it is taste |
| Is the repair better than what is there, also for the others who use it? | keep the finding, change the proposal |

Each finding ends as **stands**, **narrower**, **lower**, **to verify** or **dropped**. A risk to safety, health, money, data or access is not dropped because proof is missing: it becomes "to verify", with who can tell. What was really seen is not dropped because it is unwelcome.

Then ask the other way round: **what did no look see?** Screens nobody opened, states nobody drew, users nobody thought of. These go under "not judged".

In the report one line: "Of 24 points, 17 stood; 4 were dropped, 3 are to be verified." Name a dropped point only if the reader is likely to raise it.

## 3. Causes
`root-causes.md`. This is the main part of a deep review: the reader decides about causes, not about 17 rows.

## 4. The direction, not only the faults
A design can be free of faults and still be the wrong answer; and one with faults can be right at the core.

1. **What does it trade?** Name one to three trades with both sides and who pays: "Everything on one page: quick for those who come back, much at once for those who come first." No trade in sight: look at what the opposite design would do better.
2. **The strongest case for it.** Write in two or three sentences how its designer would defend it at their best, so that they would say "yes, that is why". Reasons on record go first; otherwise mark it as assumed. If you cannot, you have not understood it yet: ask before you judge.
3. **Is there a direction that serves the goal better?** At most two, truly different in how the task is done, not in the look. For each: what gets better, what gets worse, what has to be true for it. No drawings and no redesign unless asked.
4. **Verdict:** **keep the direction** and correct · **change one part** (which) · **think again** (why, and what first). Add what would change this verdict. To keep it is a full result; do not invent an alternative to have one.

A decision on record is quoted, and opened again only with new evidence. "Think again" shortly before the release also says what can still go out and what the delay costs. Points of the direction are for a person to decide and get no level; only faults have levels.

## 5. What happened last time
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

## The report
Order: verdict on the direction in one or two sentences → what lies behind it → improvements in order → the findings table → what works and stays → last time → not judged. Leave out what is empty. The first half page has to be enough for the person who decides.

**Sources:** how much evaluators differ: Morten Hertzum and Niels Ebbe Jacobsen, "The Evaluator Effect: A Chilling Fact About Usability Evaluation Methods", International Journal of Human-Computer Interaction 15 (2003). Self-correction without outside feedback: Jie Huang and others, "Large Language Models Cannot Self-Correct Reasoning Yet" (ICLR 2024), about reasoning tasks, carried over to reviews by us. The looks, the questions and the states are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
