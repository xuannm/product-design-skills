# xnm-cognitive-walkthrough-goms

> Expert inspection of one task, step by step, with no users. Use to predict where a first-time user will fail, what anybody could do wrong where an error is costly, and how long an expert will take, before testing. Not for a broad review against principles (xnm-heuristic-evaluation), and not for testing with real people (xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Cognitive Walkthrough & GOMS

Use when you need to answer "can a first-time user work out what to do" and "how long does this task take, with how many looks at the screen" before real users are available. The input is a Figma screen flow and the task goal. It gives a grounded estimate for comparing two options or screening tasks that need a real test.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-cognitive-walkthrough-goms.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Part 1 – Cognitive walkthrough
For each step of the flow, answer 4 questions (Wharton, Rieman, Lewis, Polson):
1. Will the user try to achieve the effect of this step? (do they know they need this step?)
2. Will the user see the control they need?
3. Will the user recognise that the control leads to the effect they want? (are the label and icon clear?)
4. After acting, will the user understand they are closer to the goal? (feedback)
Score each question: Pass / Risk / Fail, with the reason and the assumption about the user (persona: first-time user, older user, occasional user). A "Fail" on question 2 or 3 is where the user gives up.

**A wrong step costs money, health, rights or data, or cannot be taken back:** also ask what people who know the way could do wrong at each operation, who notices and until when it can be put right: `references/predicting-errors.md`.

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
