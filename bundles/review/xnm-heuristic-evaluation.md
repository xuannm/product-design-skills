# xnm-heuristic-evaluation

> Expert review of a design against general usability principles. Use for a quick, principle-based review of any interface. Not for the fixed checklists of a channel (xnm-mobile-app-audit or xnm-web-audit), one task walked step by step (xnm-cognitive-walkthrough-goms), or how the screen looks (xnm-visual-design-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Heuristic Evaluation

Use when the user asks for a "heuristic evaluation", an "expert review", a "Nielsen review", or needs a structured expert assessment before user testing. Unlike the audit skills built on measurable rules, a heuristic evaluation is expert judgement, so always state that it is a grounded opinion, not a measurement.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-heuristic-evaluation.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
Consistency; usable by everybody (new and experienced, all ages, abilities and devices: explanations for some, shortcuts for others); feedback for every action; dialogs with a clear end; simple error prevention and handling; easy reversal; the user in control; reduced short-term memory load.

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

Asked to repair or build it afterwards: new work, its owner is in the table of `xnm`.

---

## File: `references/examples.md`

# Heuristic evaluation: worked examples and severity guide

Read with `xnm-heuristic-evaluation`. The examples use an invented app for collecting parcels from lockers.

## Setting the level

Rate three factors, then combine them. Do not start from the number.

| Factor | Low | Medium | High |
|---|---|---|---|
| Frequency: how many users, how often | An unusual path, or a small group | Many users, sometimes | Most users, in a main task |
| Impact: what happens to them | Brief hesitation | Lost time, a wrong belief, a repeated step | Task fails, data or money lost, harm |
| Persistence: once they know | Avoided after the first time | Workaround needed every time | No workaround |

| Level | Typical combination |
|---|---|
| 4 Catastrophe | High impact with medium or high frequency; or any risk of irreversible loss or harm, whatever the frequency |
| 3 Major | High impact but rare; or medium impact that most users meet and cannot learn around |
| 2 Minor | Medium impact, occasional or learnable; or low impact that everyone meets every time |
| 1 Cosmetic | Low impact, noticed by few, fix only if time allows |
| 0 | On reflection, not a usability problem |

When in doubt between two levels, state both and what would decide it ("3 if the owner usually answers within the hour, 4 if it takes days").

## Worked findings

**1. Success shown before it is true**
- Where: the screen shown right after "Open locker".
- What the user meets: a green tick and "Locker open" while the app is still waiting for the locker to answer.
- Why: the system reports a state that does not exist yet (N1, visibility of system status). The user pulls at a door that is still locked, or walks away believing the parcel is released.
- Level: 4. Every user meets it; when the locker does not answer the parcel is not collected and the user finds out late; it recurs on every collection.
- Direction: show "Opening…" until the locker confirms, then the result, including failure and what to do.

**2. An irreversible action one tap away**
- Where: Settings, "Forget all saved lockers".
- What the user meets: one tap clears every saved location; no confirmation, no undo.
- Why: error prevention (N5) and user control (N3). A slip in a settings list destroys a setup the user built over months.
- Level: 4 despite low frequency: the loss cannot be undone.
- Direction: undo for a period, or a confirmation that says how many lockers will be removed.

**3. Status with no age**
- Where: the parcel list, "Ready to collect" label.
- What the user meets: a status with no time of last update.
- Why: N1. The user cannot tell a current fact from a stale one, and learns the difference only by travelling to the locker.
- Level: 3. Most users, in the main task; the cost is a wasted trip; it cannot be learned around.
- Direction: show when the status was last confirmed, and mark stale items.

**4. Code to remember**
- Where: collection screen.
- What the user meets: a six-digit code shown on one screen that must be typed on the locker after the app has moved to another screen.
- Why: recognition rather than recall (N6): the user must carry the code in memory or go back and forth.
- Level: 2. Everyone meets it, the cost is seconds, and users learn to write it down.
- Direction: keep the code visible until the locker confirms.

**5. A finding that should be dropped**
- Draft: "The home screen has too much white space (N8)."
- Check: N8 is about content that competes with what the task needs, not about how full the screen looks. No task is slowed. This is taste: drop it, or pass it to `xnm-visual-design-review` with a principle and an effect.

**6. A finding that belongs elsewhere**
- Draft: "The notification switch is too small (N5)."
- Check: size is measurable against the platform minimum. Report it once, in `xnm-mobile-app-audit` or `xnm-accessibility-review`, with the measured value. Keep the heuristic report for judgement.

## Common mistakes

- **Listing heuristics, not problems.** Going through N1 to N10 and writing one line each produces a form, not an evaluation. Start from the tasks.
- **One finding, many screens.** "Inconsistent buttons" hides five different problems with different fixes. Locate each.
- **Double counting.** The same cause reported under N4 and N6 inflates the count. One finding, one main heuristic.
- **Severity inflation.** If more than a third of the findings are level 3 or 4, re-rate: the scale has stopped discriminating.
- **Only negatives.** Record what works, with the heuristic it satisfies, so that a redesign does not remove it.
- **Certainty.** The result is expert judgement. Write "likely", say what would confirm it, and recommend the user test that would.

---

## File: `references/interaction-quality.md`

# Rating how something behaves

For "does this flow work", comparisons of two versions, and rounds of correction. Not for look (rubric of `xnm-visual-design-review`).

**What the rating rests on:** a running thing that was tried; a prototype with simulated answers; a written behaviour; pictures. Say which. A text that names a state does not show that the state works, and no rating shows what people really do.

**Critical failures come first and are not made up for by points:** entered work lost without a word; "done" where nothing is confirmed; a heavy action that can happen twice by accident; no way to finish the main task; what is shown contradicts what is; a needed control some of the intended people cannot use; an assumption handed on as a rule.

0 missing or contradictory · 1 serious gaps · 2 the main path works, important gaps · 3 professional, the exceptions that matter here are dealt with · 4 robust, fitting, easy also the hundredth time.

| Key | Weight | 3 looks like |
|---|---|---|
| `task` | 15 | the task can be finished, and one knows when it is |
| `logic` | 15 | every state has a way in and out; what is shown is what is |
| `paths` | 12 | other ways in, back, stop, and the exceptions that occur here |
| `errors` | 12 | slips are hard, mistakes cheap, nothing entered is lost |
| `feedback` | 10 | sent, accepted and completed are told apart |
| `effort` | 10 | nothing asked twice, nothing to remember; protective steps only where it is heavy |
| `consistency` | 8 | the same thing works the same everywhere |
| `accessibility` | 8 | keyboard, focus and messages thought through; tested or "not tested". Never called conformance |
| `continuity` | 5 | after a break one goes on where one was |
| `specification` | 5 | others can build and test it from what is written |

What cannot occur here gets no value and a reason: a switch needs no rule for two devices. Rate: `python scripts/interaction_check.py rate review.json` of `xnm-interaction-flow-design`:
```json
{"reviewer": "separate session", "critical": ["'Paid' appears before the bank has answered"],
 "scores": {"task": {"value": 3, "seen": "booking cancelled in two presses"}, "continuity": {"value": null, "why": "one press, nothing to go back to"}}}
```
All ten keys are needed, each with a value and what was seen, or without one and why.

---

## File: `references/principles.md`

# Laws and principles that explain a finding

Known laws of psychology and principles from design books, in our own words, each with the point where it stops being true.

**How to use it.** First see what goes wrong and for whom. Then look here for what explains it, and check that its condition holds in this case. Usually one principle per finding, seldom two. Never go down the list and write a line for each. **A principle alone is no finding**, and a design that breaks one and works is no fault.

| | |
|---|---|
| Weak | "Violates Hick's law: too many options." |
| Strong | "The filter shows 34 materials in no order. Somebody who wants oak reads up to 34 lines; sorted by name, or with a field to type in, it is one look." |

**When two pull apart:** safety and access come first, then what the person came to do, then ease for the many, then looks. Say which one gave way.

**Contents:** Is it clear at once? · Can I see what to do, and what happened? · What does the eye do? · What does it ask of memory and effort? · How does it feel, and what remains? · Does it hold as a whole? · Leave out · Where it comes from

## Is it clear at once?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Self-evident** (Krug) | each question a page raises costs a little attention and goodwill | labels one has to interpret, things that may or may not be pressed | expert tools may ask to be learned, if it pays every day |
| **People scan** (Krug) | they look for what fits their aim and take the first thing that seems good enough | the word they look for is missing from headings, links, buttons | contracts, instructions and articles are read; give them room |
| **Fewer words** (Krug) | what says nothing hides what does | welcome texts, instructions nobody needs, the same thing twice | cutting a condition, a price or a warning is hiding it |
| **Where am I** (Krug) | on any page one should see where one is, what is here, and where else one can go | deep links and pages opened from search, with no name, no way up | one step of a checkout may leave the navigation out on purpose |
| **Information scent** (Pirolli, Card) | people follow the words that promise what they seek | vague or invented menu names; the click leads to something else | the three-click rule: how sure each step is counts, not how many there are |
| **Jakob's law** (Nielsen) | people expect things to work as on the other sites they use | a well-known thing that behaves in its own way | no ban on anything new: where the new way is clearly better, or the known one is bad |
| **Conceptual model** (Norman) | people act on their idea of how it works | saved or not, here or everywhere, mine or shared: the screen does not say | explaining the technology instead of the effect |

## Can I see what to do, and what happened?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Signifiers** (Norman) | what can be done needs a perceivable sign | flat text that is a button, gestures with no hint, a box that only looks pressable | an arrow and a "tap here" on everything |
| **Mapping** (Norman) | controls arranged like the things they act on need no learning | an order of switches that differs from the order of things; a button far from what it changes | |
| **Constraints** (Norman) | what cannot be done wrongly needs no error message | free text for a date, impossible combinations offered | a disabled button without a reason is a riddle |
| **Feedback; gulf of evaluation** (Norman) | after an action one must see whether it worked | no reaction, or "done" before it is confirmed | a message for each small thing is noise |
| **Forgiveness** (Lidwell and others; Tognazzini) | slips happen: make them hard, cheap and reversible, and never lose entered work | no undo, a form emptied by an error | a question before everything is clicked away unread; undo is better where it is possible |
| **Response times; Doherty threshold** | about 0.1 s feels immediate, 1 s keeps the thought, 10 s the attention; quicker answers make people work more fluently | a wait without a sign, a long one without a way out | 400 ms comes from work at IBM terminals around 1982: a direction, no limit to pass or fail |

## What does the eye do?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Proximity** (Gestalt) | near things belong together | a label nearer to the wrong field; equal distances everywhere | |
| **Similarity** (Gestalt) | alike in look means alike in kind | a link and a heading in one style; one action in three styles | |
| **Common region, connection** (Palmer; Palmer and Rock) | a shared ground, frame or line binds, and can outweigh nearness and likeness | a border that cuts a group in two; a button outside the card it belongs to | frames around everything bind nothing |
| **Simplest form; alignment** (Gestalt) | the eye takes the simplest order it can find; common edges make one | many edges that almost meet, shapes hard to read | an edge broken on purpose, once, draws the eye |
| **Von Restorff effect** | the one that differs is noticed and remembered | three things stand out; the one that matters does not | works once per view; never by colour alone |
| **Signal and noise** (Lidwell and others) | whatever informs nothing weakens what does | lines, icons and badges without a job | dense is not noisy: tools for daily work may be full |
| **Attention goes to the task** (Mack and Rock; Simons and Chabris) | people miss what is in plain view when busy with something else | a message at the edge while the work is in the middle; a change nobody announces | "make it bigger": place it where the work is |
| **Banner blindness** | what looks like advertising is skipped | important news in a coloured box at the side | |
| **Aesthetic-usability effect** (Kurosu and Kashimura) | what looks good seems easier to use, and small faults are forgiven | praise for the look while the task failed: trust what people did | not found in every study; in one, bad use made the look seem worse (Tuch and others). Does not carry over heavy faults |

## What does it ask of memory and effort?
Working memory, recognising, choice, defaults, loss, other people, habits: conditions and misuse stand in `how-people-decide.md` in the references of `xnm-interaction-flow-design`. Here only what to look for.

| Principle | Look for on the screen |
|---|---|
| **Working memory** (Miller; Cowan) | a code, a price or a choice that must be carried to the next screen; things to compare that are never seen together |
| **Recognition before recall** | an empty field where people do not know what is possible; no recent items; icons without a word |
| **Too many choices** | options that are alike, in no order, with nothing to tell them apart. The number alone proves nothing |
| **Good defaults** (Tognazzini) | the usual case has to be set by hand each time; a default that serves the seller |

| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Hick's law** (Hick; Hyman) | choosing among equally likely, known signals takes longer with their number, more and more slowly | many equal actions at a moment when one has to react quickly | it does not say "show fewer": the time grows so slowly that one list can beat two nested ones, and for a list one reads, order and search matter more (Liu and others) |
| **Fitts's law** | a target is reached faster when it is near and large | small or far main actions; "Delete" right beside "Edit" | making everything large; a dangerous action need not be quick to reach. The least size is a matter for accessibility |
| **Steering law** (Accot and Zhai) | moving through a narrow passage takes time and care | menus inside menus that close when the pointer slips | pointers, less so fingers |
| **Progressive disclosure** | first what most need, the rest one step away | rare settings among the daily ones | hiding a cost, a risk or a condition; hiding what people compare |
| **Cognitive load** (Sweller) | attention spent on the interface is missing for the task | calculating, translating or looking elsewhere because of the design | not every effort is bad: before something heavy, a pause protects |
| **Chunking** | parts with a meaning are taken in more easily | long numbers in one piece, a form without sections | a number of parts as a rule |
| **Tesler's law** | some complexity cannot be removed, only moved | the person does what the system could: formats, codes, looking up | "simpler" that moves the work to support or to a later screen |
| **Postel's law**, used for forms | accept what people type in many forms, give out one clear form | "wrong format" for a space in a phone number | guessing where a wrong guess costs: amounts, dates, dosages. Show how it was understood. Its use between machines is disputed (RFC 9413) |
| **Active user** (Carroll and Rosson) | people begin at once and do not read the introduction | a tour before the first use; help only in a manual | where a mistake is dangerous, teach first |
| **Flexibility and ease pull apart** (Lidwell and others) | what can do everything is harder to use for each thing | one screen for beginners, experts and administrators | not a reason to take from experts what they need daily |
| **80/20** | a small part is used most | the frequent thing as small as the rare one | the figures are no measurement. The rare part may be the vital one: cancelling, help, access |

## How does it feel, and what remains?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **Peak and end** (Kahneman, Fredrickson and others) | a past experience is judged mostly by its strongest moment and its end | a worst moment nobody worked on; an end that just stops | about what is remembered, not what is good for the task; confetti does not cover a bad middle |
| **Goal gradient** (Hull; Kivetz and others) | nearer to the goal, people try harder | no sign of what is left; the hardest step last without a word | an invented start or progress is deception. In questionnaires a steady progress bar did not keep more people on average (Villar and others) |
| **Unfinished things pull back** (Ovsiankina; Zeigarnik) | people tend to take up an interrupted task again | no way back to a draft, no sign of where one was | that unfinished things are *remembered* better was not confirmed by a review of the studies (Ghibellini and Meier). No reason for red dots |
| **First and last** (Ebbinghaus) | of a series, the ends are remembered best | the important thing in the middle of something heard, or seen once | says little about lists that stay in view |
| **Being in control** | waiting and automatic things are borne if one sees what happens and can stop it | the system acts and says nothing | |

## Does it hold as a whole?
| Principle | Says | Look for | Stops, or is misused |
|---|---|---|---|
| **As little design as possible** (Rams) | keep what carries the purpose, leave out the rest | parts whose removal nobody would notice | empty is not simple: removing labels, states or help makes it harder |
| **Honest** (Rams) | it promises no more than it is | a finished look on something uncertain; a cost that comes late; results that are advertising | → `xnm-persuasive-design-review` |
| **Long-lasting** (Rams) | not tied to a fashion | effects that serve only to look new | a campaign may be of its moment |
| **Consistency** | the same thing looks and works the same; what works differently looks different (Tognazzini) | one action with two names, two behaviours under one icon | no aim in itself: alike where the tasks differ is a fault (Grudin) |

## Leave out
- **"At most seven menu items."** Miller wrote about what is held in memory, not about what stays in view.
- **"At most three clicks."** No data behind it.
- **The golden ratio** as a reason. Studies of whether people prefer it contradict each other and depend on how they were done (Green). Judge the proportion one sees.
- **Scarcity, loss, what others do** as advice for more effect. They are named only to recognise pressure: `xnm-persuasive-design-review`.
- **Percentages without a source**, such as how many seconds or how much of the page people read.

Numbers in this file explain; none is a limit to pass or fail.

## Where it comes from
**Books:** Steve Krug, *Don't Make Me Think, Revisited* (3rd edition 2014) · Don Norman, *The Design of Everyday Things* (revised 2013) · Susan Weinschenk, *100 Things Every Designer Needs to Know About People* (2nd edition 2020), for memory, attention, mistakes and motivation · William Lidwell, Kritina Holden and Jill Butler, *Universal Principles of Design* · Dieter Rams, ten principles for good design, [vitsoe.com](https://www.vitsoe.com/gb/about/good-design) · Bruce Tognazzini, [First Principles of Interaction Design](https://asktog.com/atc/principles-of-interaction-design/) · Jon Yablonski, [Laws of UX](https://lawsofux.com/), a good overview.

**Read for this file, as an abstract or a page:** Liu and others, "How Relevant is Hick's Law for HCI?" (CHI 2020) · Accot and Zhai, "Beyond Fitts' Law" (CHI 1997) · Palmer, "Common region" (Cognitive Psychology, 1992) · Tuch and others, "Is beautiful really usable?" (Computers in Human Behavior, 2012) · Alaybek and others on peak and end, 174 effects (Organizational Behavior and Human Decision Processes, 2022) · Kivetz, Urminsky and Zheng on the goal gradient (Journal of Marketing Research, 2006) · Villar, Callegaro and Yang on progress bars, 32 experiments (Social Science Computer Review, 2013) · Ghibellini and Meier, [doi 10.1057/s41599-025-05000-w](https://doi.org/10.1057/s41599-025-05000-w) (2025) · Green, "All that glitters" (Perception, 1995) · Grudin, "The Case Against User Interface Consistency" (1989) · RFC 9413 (2023) · Nielsen Norman Group on the [three-click rule](https://www.nngroup.com/articles/3-click-rule/), the [aesthetic-usability effect](https://www.nngroup.com/articles/aesthetic-usability-effect/) and the [active user](https://www.nngroup.com/articles/paradox-of-the-active-user/).

**Named from general knowledge, not read again:** the books themselves (their ideas were checked against publishers' pages and summaries), and the first studies by Hick, Hyman, Fitts, Miller, Cowan, Hull, von Restorff, Ebbinghaus, Zeigarnik, Ovsiankina, Sweller, Pirolli and Card, Palmer and Rock, Kurosu and Kashimura. Look one up before quoting a figure from it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
