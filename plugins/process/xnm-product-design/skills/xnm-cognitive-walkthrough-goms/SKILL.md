---
name: xnm-cognitive-walkthrough-goms
description: "Expert inspection of one task, step by step, with no users. Use to predict where a first-time user will fail, what anybody could do wrong where an error is costly, what is missed in demanding work with much to watch and many interruptions, and how long an expert will take, before testing. Not for a broad review against principles (xnm-heuristic-evaluation), and not for testing with real people (xnm-usability-test-plan)."
user-invocable: false
---

# Cognitive Walkthrough & GOMS

Use when you need to answer "can a first-time user work out what to do" and "how long does this task take, with how many looks at the screen" before real users are available. The input is a Figma screen flow and the task goal. It gives a grounded estimate for comparing two options or screening tasks that need a real test.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-cognitive-walkthrough-goms.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
- **Hick**: flag moments of quick choice among many equal actions. In a list one reads, propose order, headings or search first.
- **Fitts**: compute `ID = log2(D/W + 1)` for the primary actions; a far, small target is a red flag.
- **Memory load** (Miller): nothing has to be carried across screens, such as a confirmation code or a reference number.
- **Jakob**: an unfamiliar pattern needs a reason.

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
