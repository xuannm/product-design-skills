---
name: xnm-heuristic-evaluation
description: "Expert review of a design against general usability principles. Use for a quick, principle-based review of any interface. Not for the fixed checklists of a channel (use xnm-mobile-app-audit or xnm-web-audit), one task walked step by step (use xnm-cognitive-walkthrough-goms), or how the screen looks (use xnm-visual-design-review)."
user-invocable: false
---

# Heuristic Evaluation

Use when the user asks for a "heuristic evaluation", an "expert review", a "Nielsen review", or needs a structured expert assessment before user testing. Unlike the audit skills built on measurable rules, a heuristic evaluation is expert judgement, so always state that it is a grounded opinion, not a measurement.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-heuristic-evaluation.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project research
Look whether the project keeps research: in this conversation, its instructions, its files or their configuration. None: go on, without a question and without a word about it. Some: look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. How to look it up, word it and where it stands: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Heuristic sets
### A. Nielsen's 10 (every channel)
| # | Heuristic | Check question |
|---|---|---|
| N1 | Visibility of system status | Does a slow or remote action show it is being processed? Is a mode active or only ready? |
| N2 | Match with the real world | Are technical terms explained? Do diagrams and icons match the real object? |
| N3 | User control and freedom | Can it be cancelled midway? Undo for light actions? A clear way out of any mode? |
| N4 | Consistency and standards | Same action in the same place on every screen? Platform conventions followed? Same across channels? |
| N5 | Error prevention | Confirmation of risky or irreversible actions? Invalid input blocked with a reason? Protection against mis-touch? |
| N6 | Recognition rather than recall | Options shown instead of codes to remember? Recent items and suggestions offered? |
| N7 | Flexibility and efficiency | Shortcuts for experienced users without making it hard for new ones? |
| N8 | Minimalism | Is everything on screen needed for the task at hand? |
| N9 | Recognise, diagnose, recover from errors | Does an error give the cause and the next step? |
| N10 | Help | Short, in-context guidance that can be reviewed later? |

### B. Shneiderman's 8 golden rules (added when reviewing interaction)
Consistency; shortcuts for experienced users; feedback for every action; dialogs with a clear end; simple error prevention and handling; easy reversal; the user in control; reduced short-term memory load.

### C. Norman (when reviewing physical controls and voice assistants)
Affordance (a button looks pressable), signifier (a sign of what to do), mapping (control ↔ effect, layout ↔ real position), feedback, constraint, conceptual model (the user understands what the system is doing), naming errors: slip (a hand error) vs mistake (a wrong understanding).

For software people work in, look at each screen with `questions.md` in the references of `xnm-abnormal-case-finder` before scoring: heuristics find what looks wrong, these questions what goes wrong in use.

### D. Industry heuristics
An industry pack can add its own set (codes D1, D2, …) and its own check questions for set A. Use them together with A to C.

### E. Laws and principles
To explain why something seen is a problem: `references/principles.md` holds well-known laws (Fitts, Hick, Jakob, Gestalt, peak and end) and principles from books (Krug, Norman, Weinschenk, Lidwell, Rams), each with what to look for, when it stops being true and how it is misused. Look there after a problem was seen, not before, and name the principle beside the heuristic code. It is no list to go through, and a principle alone is no finding.

## Severity scale (Nielsen 0–4)
0 not a problem · 1 cosmetic · 2 minor · 3 major (high priority) · 4 catastrophe (must fix before release). Derived from 3 factors: frequency, impact when it occurs, persistence.

## Level conversion
Skills write levels in three ways. They are one scale:

| Published level | Checklist skills and packs | Heuristic scale | Meaning |
|---|---|---|---|
| Critical | C | 4 | The user is harmed or misled, loses money, data or access, or cannot finish a main task |
| Major | M | 3 | A main task is slowed or often goes wrong, or a group of users is excluded |
| Minor | m | 2 and 1 | Friction or polish outside the main tasks |
| Not reported | – | 0 | Judged not to be a problem |

Convert every finding to the published level before merging or publishing. When two skills or a pack rate the same problem differently, keep the higher published level and cite every code. If they judged different conditions (another state, market or group of users), keep each level with its condition instead. "To verify" is a verification state of a finding, not a level.

## Process
1. Fix the scope, the users, the context of use, and two or three typical tasks to walk through. A problem is a problem for someone doing something: without users and tasks the evaluation produces opinions.
2. Go through each screen (`get_screenshot`, `get_metadata`) in two passes: pass 1 by task, following the flow as a user would; pass 2 by heuristic, screen by screen.
3. Write each finding as described under "Writing a finding", and rate it with the scale above.
4. Go back over the list: open the place of each level 3 and 4 again and try to refute it (is it there, would somebody meet it, is it meant, does the principle hold here?), merge duplicates, drop anything that is taste, and move violations of measurable rules (contrast, target size, missing translation) to the matching audit skill.
5. With several evaluators (three to five find far more than one): each works alone first, then merge, de-duplicate, take the median level but keep each evaluator's own level and reason beside it, and mark items seen by one person only. Where two evaluators differ by two levels or more, look at the evidence together before merging; a single well-argued Critical is not averaged away. The assistant can act as one evaluator; it does not replace several independent experts. How it looks several times with different questions, and what it may claim then: `deep-review.md` in the references of `xnm-review-orchestrator`.
6. When several findings look related, or somebody asks how to improve: `root-causes.md` in the same place.

## Writing a finding
A finding has five parts: **where** (screen and element), **what the user meets** (observable, in the user's terms), **why it is a problem** (the heuristic, and the consequence for this user in this task), **how bad** (level, with frequency, impact and persistence), and **a direction for the fix**.

| | Weak | Strong |
|---|---|---|
| Vague | "The booking flow is confusing (N8)." | "Booking, step 4: the cleaning fee appears for the first time on the summary, after dates and guests are entered. A user who compared prices on the listing is now shown a higher total with no explanation (N1, N5)." |
| A solution dressed as a problem | "Add a progress bar." | "Booking, steps 1 to 5: nothing shows how many steps remain or which step this is. Users cannot judge whether to continue now or later (N1). Direction: show the steps." |
| Taste | "The green looks dated." | Not a finding. If the colour hurts legibility, measure it and pass it to the audit skill |
| Heuristic quoted, no consequence | "Violates consistency and standards." | "The primary action is bottom-right on the listing and top-left on the payment screen. A user who has learned the position will tap Cancel when they mean to pay (N4)." |
| Level with no reasoning | "Severity 4." | "Level 3: every guest meets it (frequency high); it causes a wrong belief, not a loss (impact medium); it recurs on each booking (persistent)." |
| Assumed, stated as seen | "The button does nothing when tapped." (from a static screen) | "No pressed or loading state is drawn for Reserve. If the build follows the design, the user gets no feedback for a remote action (N1). To verify on the build." |

Checks before a finding goes in the report:
- Would a user actually meet this in one of the tasks? If it needs an unlikely path, say so and lower the frequency.
- Does it name one screen and one element? "Throughout the app" needs at least two located examples.
- Is the consequence stated for the user, not for the design ("inconsistent" is a property; "taps the wrong button" is a consequence)?
- If two heuristics fit, choose the one that points to the fix and mention the other in brackets.
- If it rests on behaviour that static screens cannot show (timing, animation, what happens after a tap), mark it "to verify".

More worked examples and the severity guide: `references/examples.md`. To rate or compare how something behaves: `references/interaction-quality.md`.

## What this method does and does not find
It finds violations of known principles quickly and cheaply, before any user is recruited. It over-reports minor issues, misses problems that come from users' own knowledge and goals, and cannot say how often a problem occurs in real use. Treat levels 3 and 4 as hypotheses to confirm with `xnm-usability-test-plan`, and say so in the report.

## Output
```
# Heuristic Evaluation – <scope> – <date>
Evaluators: <n> · Tasks: <…> · Context: <…>
Summary by level: 4: <n> · 3: <n> · 2: <n> · 1: <n>
## Findings (sorted by level)
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Reason for the level | Proposed fix | Confidence | Evaluators who saw it |
Code is the heuristic (N1 to N10, or a pack's code). Level is 0 to 4 here; "Level conversion" turns it into the published level.
## What lies behind them (cause, findings, how sure, change at the cause), if several share one
## Most violated heuristics (bar chart)
## What works well (to keep)
## Recommended verification with real users
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
