# xnm-review-orchestrator

> Review a design, or choose between several designs of one thing: picks the review skills that fit, runs them, merges the findings into one report with causes and improvements; judges the solution itself. Use when asked to review a design and no single review skill is named, which option to take and what it gives up, why a design does not work, whether it serves the business goal, which steps are needless, or what a simpler way would be. Not for work outside review (xnm), research conclusions (xnm-research-review) or for sending approved findings to the team (xnm-review-publisher).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Review Orchestrator

For requests in general terms: "review this design", "check before handover", or a Figma link with no word about what is needed. This skill checks nothing itself: it chooses and runs the specialist skills, merges the results, leads them back to their causes and says what to improve. A step whose skill is not installed is skipped and reported as skipped. Work outside review goes to `xnm`; a request that came from there is not sent back.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-review-orchestrator.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result. The pack's file for this skill lists the industry's channels and its own audit and topic skills; pass the industry to every skill you run.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Step 1 – Diagnosis
Work these out from the material and the request; state in one line what you assumed. More than one screen and the aim, the material, the part, the depth or the place of the result is open: ask in short rounds by `references/review-intake.md`, the aim first, and wait. One screen: ask once and briefly, only for what would change which skills run.
1. **Channel and industry:** mobile app, web, or a channel an industry pack adds. The industry decides the pack each skill applies.
2. **Stage:** exploration (flow not fixed) · fixing the flow · finishing the UI · before dev handover · after release.
3. **Inputs:** Figma links with node-ids (UX, UI), translation Excel, specs, use cases, test or analytics data, brand or client guideline.
4. **Goal:** release blockers · full review · which of several designs to take (`references/compare-options.md`, no chain of skills needed) · is this the right solution, what can go, what else could one do (`references/solution-critique.md`, no chain of skills needed) · prepare a critique · one specific area.
5. **Markets and languages** (right to left, the law that applies).
6. **Depth:** asked once, as above. The column "It holds for" says which one to advise.

| Depth | It holds for | The review |
|---|---|---|
| Quick (`--quick`, "just the main problems") | one element or state, an early idea, a question about it | One pass, at most three skills |
| Standard (`--standard`, "the normal extent") | a screen, a flow or a few screens of ordinary risk | The channel audit and the topics on the screens, every critical and major finding refuted, causes where several findings meet |
| Deep (`--deep`, "for sign-off") | before handover or release; payment, health, children, personal data, access, a law or public service; many screens, roles or markets; "why does it not work", "is this the right solution" | Every relevant chain step, several separate looks, evidence for and an attempt to refute every finding, causes, the solution itself, impact and effort: `references/deep-review.md` |

Screens of ordinary risk with one risky part (a payment step): that part deep, the rest standard. Say the depth in half a sentence when nobody picked it.

## Step 2 – Choose the skills
- **One aspect named:** straight to its skill, no chain.
- **Quick:** at most three skills, by the risk the request names: first the skill for the stated concern (`xnm-accessibility-review` for an accessibility worry, `xnm-translation-check` before a language release, the industry plugin's own skill where it covers the concern), then the channel audit, then `xnm-abnormal-case-finder` if a flow or use case is there. No concern stated: `xnm-design-system-lint` (ScreenID and StringID only), the channel audit, `xnm-abnormal-case-finder`. A tool people work in all day: `xnm-web-audit` with its `work-applications.md` first. `xnm-translation-check` not installed: look for cut and untranslated text yourself and say "translations not checked". Say what was left out and why.
- **Standard or deep:** `references/review-chains.md`: chains by stage, topics by what is seen on the screens.
- **Channel audit:** app `xnm-mobile-app-audit`; web and tools people work in `xnm-web-audit`; any other the audit the pack names.
- Drop a skill whose input is missing, and every aspect the user ruled out.

**Start once the intake is answered,** without a further confirmation: a review only reads and reports. Say in one or two lines what will be covered and begin. Ask first only when the material has to be split or something would be written outside the conversation.

## Step 3 – Run
- **The gate: no finding before its skill is loaded.** This skill and `xnm` do not count, nor does your own look. Keep the table *Aspect · Skill · Loaded · Ran on · Findings* from the start, tell the user in one line which skills run, again at each change, and hand the table over with the result. An aspect without a skill stands there as not checked.
- Do the Figma inventory **once** (get_metadata, get_variable_defs; get_screenshot only where a finding hangs on how something looks, and not when the user wants no pictures in the conversation) and save it as a JSON file in the working folder for the skills to share.
- Run each skill in order; independent ones in parallel where the environment allows it. Pass the industry to each.
- Bring every finding into the standard format of `xnm-review-publisher` (`id, rule_code, severity, screen_id, node_id, file_key, title, evidence, suggestion, confidence, verification, status`).
- Write nothing to Figma until the user approves.
- **No evidence, no finding.** Each has a place, what is seen there, its effect on somebody's task and what this rests on. Taste is no finding (`references/deep-review.md`, part 2).
- **Try to refute before you report.** Open the place again for every critical finding, in standard and deep every major one too: is it there, would somebody meet it, is it meant, is it taken care of elsewhere? For a critical one also: does the principle hold here, and is the repair better for the others who use it (part 3 of `references/deep-review.md`)? Drop, lower or narrow what does not stand. A risk to safety, money, data or access that cannot be proved becomes "to verify", never dropped.

## Level conversion
Skills write levels in three ways. They are one scale:

| Published level | Checklist skills and packs | Heuristic scale | Meaning |
|---|---|---|---|
| Critical | C | 4 | The user is harmed or misled, loses money, data or access, or cannot finish a main task |
| Major | M | 3 | A main task is slowed or often goes wrong, or a group of users is excluded |
| Minor | m | 2 and 1 | Friction or polish outside the main tasks |
| Not reported | – | 0 | Judged not to be a problem |

Convert every finding to the published level before merging or publishing. When two skills or a pack rate the same problem differently, keep the higher published level and cite every code. If they judged different conditions (another state, market or group of users), keep each level with its condition instead. "To verify" is a verification state of a finding, not a level.

## Step 4 – Merge and report
1. Convert every level, then de-duplicate across skills: same node and same nature is one finding with the highest published level and all related codes.
2. **Look for what lies behind them** (standard and deep) where several findings may have one cause, or one came back after a repair: `references/root-causes.md`. Two or three possible causes from different layers, what speaks for and against, how sure, the cheapest check, then the change at the cause. The findings keep their rows. No common cause: say nothing about it. Quick: one sentence, if a cause is plain to see.
3. Order: safety → legal and compliance → task blockers → quality → cosmetics.
4. Keep **Measured**, **Inferred** and **To verify** apart.
5. An earlier review in the project: give each of its findings a state (fixed, remains, moved, rejected, accepted for now, not seen). **What was rejected with a reason is not raised again** unless the reason no longer holds, there is new evidence or somebody can be harmed (`references/deep-review.md`, part 7).
6. The report is the page above; what belongs in stands in `references/report-template.md`, also for a run on a schedule. Shown in Figma, as slides or PDF: way C of `xnm-review-publisher`, screens before and after instead of tables.
   Asked to improve or build what was reviewed: that is new work with its own owner and a visual skill, not a last step of the review. Go by the table of `xnm`.
7. Save a run summary where the project already keeps such notes or the run is scheduled, otherwise offer it (for example `runs/<date>-<feature>.md`): scope, skills run, each finding with number, cause, state, decision and its reason.

---

## File: `references/compare-options.md`

# Choosing between designs

For two or more designs, flows or ways of the same thing: which one, and why. Not for a list of features (`xnm-prioritization`), a direction before anything is drawn (`choosing-direction.md` of `xnm-art-direction`), how two pictures look (`xnm-visual-design-review`), whether to pay for it at all (`business-case.md` of `xnm-requirements-analysis`) or a running experiment (`xnm-ab-test-plan`).

**Two options and one fact that decides: say it in three sentences and stop.** The steps are for options that each win somewhere, a dispute, or a choice costly to undo.

**Contents:** 1 same footing · 2 what must hold · 3 situations · 4 criteria · 5 judge · 6 given up · 7 turn it round · 8 recommend · weak and strong · sources

## 1. The same footing
- Write the question and the goal it serves. Goal missing: take the likeliest, call it assumed.
- Put beside the options what is there today, or the usual way. It is the **reference**.
- Same task, real content, window and state for all. One is drawn further than the others: say so; polish is no evidence, and a state nobody drew is "not shown", not "missing".
- Two that differ only in detail are one. If you made one of them, say so.

## 2. What must hold
A must is a line that no advantage makes up for: harm, access for everybody, law, a contract, a **confirmed** technical or business limit, the main task can be finished. Each has a source and a test with yes or no. Often there is none: then skip this part, invent none. "Should feel modern" and "the team prefers" are criteria at most; if somebody called one a must, answer that by name.

| Result | Then |
|---|---|
| holds | goes on |
| fails, can be repaired | compare the repaired version, with what the repair costs and takes away |
| fails, cannot be repaired | **out**, however good the rest is; stays in the report with the reason |
| not known | goes on, marked; nothing is recommended without this check as its condition |

All fail: say so, and do not crown the least bad. A business limit can be lifted by the person who owns it, by name; harm and law are not ours to weigh.

**Limits that are no must are costs.** Ask three ways: to **build** (parts, data, services, time), for the **business** (rules, contracts, money, brand), to **run** (who answers, checks, translates and keeps it up, on the first day and a year later). The last is forgotten most. Each is confirmed, said or assumed; effort comes from those who do the work, or is called a guess.

## 3. Situations
Three to five, taken from research, support or logs, else assumed and called so: the usual one · the first time · when it goes wrong · the largest real case · the people it serves worst. For each: who, how often, what a mistake costs. Walk every option through every situation, step by step, and note **where it breaks**.

Do not average. An option that is a little better every day and fails in the rare case that costs money or trust has that failure in the first lines of the answer. If the options win in different situations, look first whether both can be had: by role, by moment, by window.

## 4. Criteria
Three to six, fixed before judging:
- **From the goal, as a result for somebody:** "finds the free slot while on the phone", not "uses a calendar", "clean" or "intuitive".
- **Each once.** "Fast", "few steps" and "efficient" are one; split in three it counts three times.
- **It tells these options apart.** Where all are alike it decides nothing here, however important it is: name it and leave it out.
- **Importance:** decisive, important or minor, with the reason from the goal. Ask: "all options are at their worst everywhere; what would you lift to its best first?" That weighs the difference that is really there, not the word. Whoever owns the goal sets it; until then it is your proposal and called so.

## 5. Judge
One criterion through all options, then the next, so that a good impression does not spread. Against the reference: much better, better, same, worse, much worse. In every cell **what was seen and what it rests on**: measured · observed elsewhere · constraint · judgement (as in `xnm-design-decision-record`) · **not known**, which is a fair entry and never "same".

Judgement gives a range ("same to better"), not a point. What a study of another product showed is no measurement of this one, and a number proves only what was measured: that all finished does not show that they understood. Several judges: each alone first, then talk about the cells where they differ.

**Words first.** The table of words is the result; usually it is enough. Marks only for three options or more, four criteria or more, or people who weigh differently, and only to test the choice: by `scripts/compare_options.py`, which works out part 7 and prints no totals. No decimals, percentages or "8.4 against 7.9": the difference would come from the marks, not from the designs.

## 6. What is given up
- One that is nowhere better than another and somewhere worse falls out.
- For the rest, in pairs: **gets · gives up · who pays · how often · can it be softened**. Every option gives something up; one that does not has not been looked at.
- Name the exchange: "One tap less every day against twelve wrong orders a month: worth it?" Only the owner of the goal can answer, and this question is worth more than the table.
- Taking the best part of another option makes a **new option**: it gets a column of its own and goes through parts 2 and 3 as well. Often the two parts do not live together.

## 7. Turn it round
Does the choice still stand when
1. all criteria count the same, and each in turn counts more or less;
2. each uncertain cell comes out against the leader;
3. somebody else's order of importance is taken (support, business, the second group of users)?

**Firm:** nothing turns it; if it all hangs on one criterion, name it. **Depends:** name what turns it and to which option. If it is an importance, more study does not help: the owner decides. If it is a cell, that is the thing to find out, cheaply. **Close:** say so; take the one easier to undo, or try both with people (`xnm-usability-test-plan`; live and with enough visitors `xnm-ab-test-plan`). What could not turn the choice needs no further look.

The result goes against your own judgement: look for the criterion that is missing, add it openly and judge all options again. Never move importance until the favourite wins.

## 8. Recommend
One of: **choose** · choose **if** (condition, who checks) · **combine** · **both**, by situation · **try first** · **none**. Then, as much as the reader needs, each point in one place only:

```
Choose: <option>, because <the one or two differences that decide>
Gives up: <what, who pays, how it is softened>
Out: <option: the must it fails, source> 
| What decides (importance) | <reference> | A | B |      what was seen, what it rests on
Breaks: <situation: which option, where>
How sure: firm | depends on … | close · turns to <option> if …
To decide or check: <question, by whom, cheapest way>
```
It is an argument from the material and not a measurement; a person decides. Costly or disputed: `xnm-design-decision-record` keeps it, with what turns it round as "Reopen when".

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Must | "Must be simple" | "Works by keyboard: contract, annex 2. B cannot: dragging is the only way" |
| Criterion | "Usability 30 %" | "Sees a double booking before saving: decisive, each one cancels a class" |
| Cell | "B: 4 out of 5" | "B: worse. The clash shows only after saving (seen, screen 6)" |
| Given up | "A is slightly less flexible" | "A: the two planners lose moving by hand, about 30 times a day (said)" |
| Sure | "A wins with 7.9 to 7.4" | "A, unless speed for the planners counts more than clashes. That is the head of planning's decision" |
| Out | "C scored lowest" | "C was best for speed and is out: it shows patients' names in the corridor" |

## What this rests on
| Used for | Source | How far it goes |
|---|---|---|
| Options that fail a must go; closely ranked ones all go to the person who decides; doubt matters only if it could change the order | NASA, Systems Engineering Handbook, 6.8, https://www.nasa.gov/reference/6-8-decision-analysis | Practice of engineering, carried over to design by us |
| Importance from the difference that is there; change one input at a time | UK Government Analysis Function, "An Introductory Guide to MCDA", https://analysisfunction.civilservice.gov.uk/policy-store/an-introductory-guide-to-mcda | Guidance for public spending; its weighing in numbers is not taken over |
| Importance asked for by the bare word ignores that difference | Fischer 1995, https://doi.org/10.1006/obhd.1995.1048 | Research: two experiments, read in summary |
| What is split into parts gets more weight | Weber, Eisenführ, von Winterfeldt 1988, https://doi.org/10.1287/mnsc.34.4.431 | Research, read in summary |
| Each thing judged by itself, the whole last | Kahneman, Lovallo, Sibony, "A Structured Approach to Strategic Decisions", MIT Sloan Management Review 2019 | Judgement resting on research into interviews |
| Trading one thing against another; dropping what is nowhere better | Hammond, Keeney, Raiffa, "Even Swaps", Harvard Business Review 1998 | A method, read in summary |
| Trying a structure on situations, noting where qualities pull apart | Software Engineering Institute, Architecture Tradeoff Analysis Method | Practice for software, carried over by us |
| Comparing with a reference in words | Stuart Pugh, *Total Design* (1991) | A known method, not read again |

The number of criteria and situations, the ranges and the kinds of answer are our own judgement.

---

## File: `references/deep-review.md`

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

## File: `references/report-template.md`

# The written report, and reviews that run on a schedule

Read this when a report is asked for, when several people work from it, or when no person is there to answer.

## Report template
The order for the reader is that of `report.md` in the references of `xnm-presentation-website`: overview with key figures, charts, problems in short (the causes), one section for each larger problem, what next, and the list of all findings in the appendix. This is what goes in:
```
# Consolidated review – <feature> – <date>
Channel · Industry · Stage · Market · Skills run: <list> · Skills skipped and why
Summary: Critical <n> · Major <n> · Minor <n> · To verify <n>
## The solution: serves the goal? what can go? keep · change one part · think again, and why (deep, or when asked)
## What lies behind it (cause, layer, findings, for and against, how sure, cheapest check)
## Improvements in order (safety and legal first; at most 5; change at the cause, what it resolves, impact, effort as an estimate, quick repair)
## Findings by screen (standard table)
## What works well
## Against the previous run (if any)
## Not judged, and to verify with real people / legal
## Proposed file convention improvements so the next run is more automatic
```

## When run on a schedule
Standard mode, no questions; use the configuration saved in the project (file key, pages, channel, industry, market, guideline). Notify only when there is a new Critical or the defect count has risen since the last run.

---

## File: `references/review-chains.md`

# Which skills a review calls

Read this for a standard or deep review: the stage and the channel give the base, what is on the screens adds the rest. A quick look does not need it.

## By stage
| Stage | Default chain |
|---|---|
| Exploration | xnm-persona-jtbd → xnm-design-benchmark-research (Table depth) → xnm-design-critique-session |
| Fixing the flow | xnm-use-case-writer → xnm-abnormal-case-finder → xnm-cognitive-walkthrough-goms → xnm-heuristic-evaluation → xnm-spec-traceability |
| Finishing the UI | xnm-design-system-lint → xnm-ui-pixel-qa → with several languages xnm-translation-check (→ xnm-rtl-ltr-bidi-review) → xnm-accessibility-review → the channel audit |
| Before handover | the whole UI-finishing group + relevant topics + xnm-spec-traceability → xnm-review-publisher |
| After release | xnm-ux-metrics-heart → xnm-usability-test-plan for flags still open |

The chain is the full set of a deep review. In a standard one take the main audit of the channel and those steps and topics whose subject is really in the material, usually two to four skills.

## By channel (main audit)
App → `xnm-mobile-app-audit`; web → `xnm-web-audit`; any other channel → the audit the industry pack names. Pass the industry to every skill you run so it applies the pack.

## Topics triggered by what the inventory finds
Any industry:
| Seen in the design | Add skill |
|---|---|
| RTL languages | xnm-rtl-ltr-bidi-review |
| Multi-step flows | xnm-cognitive-walkthrough-goms |
| A lot of text / messages / errors | xnm-writing-review |
| A build already exists | xnm-design-build-parity |
| Accessibility is a stated goal, the product must meet an accessibility law, or the stage is finishing the UI or before handover | xnm-accessibility-review (the audits then skip their own accessibility checks: `A11Y` and WFM-02 in `xnm-web-audit`; PLAT-01, -02, -03, -05, -06 and FRM-01 in `xnm-mobile-app-audit`) |
| The screens are hard to scan, crowded or flat, or could belong to any product | xnm-visual-design-review |
| Sign-up, pricing, checkout, upsell, retention or cancellation | xnm-persuasive-design-review |
| The goal is more completed sign-ups or purchases on a landing page, pricing page or checkout | xnm-conversion-review |
| The product has a chatbot, assistant, generative feature or agent | xnm-ai-experience-review |
| A tool people work in: records, roles, lists, approvals, administration | xnm-web-audit with its `work-applications.md`, first in the chain also in Quick mode; its two matrices go on to the other skills |
| One list or form in an ordinary product | `questions.md` in the references of xnm-abnormal-case-finder, only the lines whose thing is on the screen |
| Search is a main route to content | xnm-search-ux-review |
| Menus and wayfinding | xnm-navigation-review |
| Emails are part of the journey | xnm-email-review |
| An intranet or employee portal | xnm-intranet-review |
| Social channels are part of the service | xnm-social-content-review |
| Users under 18 | xnm-young-users-review |
| Users cannot find things; a new or restructured navigation | xnm-information-architecture · xnm-tree-testing |

`xnm-translation-check` belongs to the plugin `xnm-globalization`, which can be added. When it is not installed, look for cut and untranslated text on the screens given, and list "translations not checked" under what was not looked at.

An industry pack adds the industry's own channel audit and topic skills; when a pack is loaded, read its file for this skill and add those to the chain.

---

## File: `references/review-intake.md`

# What is asked before a review

Read this before a review of more than one screen, when the aim, the material, the part, the depth or the place of the result is open. **The first form is the first thing the person sees:** no method, plan, schedule or advice before it, also when no file is there yet and a plan was asked for. The plan comes out of the findings.

**Contents:** 1. The rounds · 2. How to ask · 3. While the work runs · 4. The order · 5. A report in a design file

## 1. The rounds
One subject a round, in this order. What is known is left out.

| Round | Asked | Form |
|---|---|---|
| **1. Aim** | Faults in the design itself (values, words, states) · what is missing or different against another source (UX against UI, specification) · how it looks · ideas for improvement | Several may be picked |
| **2. Material** | All sources the aim needs, together in one form; "later" is an answer. Two sources that differ: which one leads? | A text field for each |
| **3. Part** | The page in the link, or all pages? Which are out (drafts, rejected)? | One answer |
| **4. Depth** | `depth.md` of `xnm` | One answer |
| **5. Place** | An HTML report or a design file? Material in a design file: advise the design file | One answer, a field for the link |

"Review" alone does not answer round 1. Safety, accessibility and law are aims only when the person names them; a risk met on the way is named and does not take over the review.

## 2. How to ask
- **Call the tool, do not write the questions as text:** `AskUserQuestion`, or the one the app has for it; if it has to be loaded first, load it. One to three questions, the advised choice first, in the person's words. Nothing beside the form but one line saying what it is for. Only when no such tool exists or the call fails: numbers and letters.
- **A field for a link:** a question of the kind `text` where the tool has it. Where it has only choices: "I paste the link in the field" · "Later" · "There is none"; the free answer of the form takes the link.
- Rounds 1 and 2 may stand in one form when no file is there yet: three questions at most, aim, then the two main sources.
- Wait. Nothing is read, drawn or planned on a guess. A round without an answer is asked again in its place, never dropped.
- Never ask how you do your work (whether you may look at screens, which skill), what was said already (a link given for the result settles round 5), or what the material answers.
- Then say back in three to five lines aim, sources, part, depth, place, and what comes later. Begin.

**Invented example,** a library app:
1. "What do you want to know?" ☐ faults in the UI ☐ what it lacks against the UX ☐ how it looks ☐ ideas
2. "Where is it?" UX [link] · UI [link] · Texts [link, or later]
3. "Your link opens Search. Only that, or all 24 pages?" ○ all, without 3 drafts ○ only Search
4. "How closely?" ○ quick ○ standard ○ deep
5. "Where shall the result go?" ○ a Figma file [link] ○ an HTML report

## 3. While the work runs
- **Say which skills run,** in one line, at the start and at each change.
- **Read in the source file.** Texts, sizes, colours, states and components come as data, returned as totals. Fetch a picture into the conversation only when a finding hangs on looks. The person wants none: fetch none, mark the point "needs a look" with its link, judge no looks.
- **Conventions are no faults:** look for a note of the team (placeholder text, wording kept in another file) first.
- **Missing is proved twice:** under its name, then under other words, in components and neighbouring pages. Else "to verify". In Figma a script leaves out what lies inside components unless it sets `figma.skipInvisibleInstanceChildren = false`; try the search first on a text you know is there.

## 4. The order
1. Look through the whole agreed part and only collect. Show nothing yet.
2. Prove, join and weigh the findings, then the ideas.
3. Present: only screens that show a finding.
4. Figures and dashboards, counted from the finished list.
5. The plan, if asked for, made from the findings.

## 5. A report in a design file
- Real screens, brought straight from the source file, not through the conversation. The place is marked, the wanted state stands beside it, a short caption says what and why. No page of text alone.
- Frames stand out from the canvas: a dark canvas with light frames, or the reverse.
- Frames about twice as wide and high as the screen shown, so that text stays small beside it.
- Make one frame, look at it, correct it, then the others.

---

## File: `references/root-causes.md`

# From what is seen to what causes it

A list of twenty faults leads to twenty repairs. Often three or four causes stand behind them, and a repair on the surface lets the fault come back somewhere else. This page leads from the faults to the causes, and from there to improvements.

**Use it** when several findings look related, a fault has come back after a repair, or somebody asks why something does not work or how to improve it. **Not** for a plain fault with a plain repair: a missing label needs a label. A finding without a common cause stays as it is; do not force it into a group.

## 1. Symptoms first
Take the findings that stood the second look (`deep-review.md`). Each is something seen at a place, with its effect on somebody. "The structure is confusing" is no symptom, it is already an explanation. Add what other sources show, if there are any: analytics, support tickets, tests, reviews.

## 2. Look from several sides
A symptom shows on the surface; its cause can lie on any layer. Go through the layers and note only those where something points to a cause.

| Layer | The cause may lie here when | Look at |
|---|---|---|
| **Purpose and people** | screens serve two aims at once; nobody can say what comes first; the wording speaks to somebody else | goal, main users and task in the brief; what the business wants from this screen |
| **Content and functions** | something people need to decide is missing; much is there that no task needs; one thing has two names | list of what the task needs against what is shown |
| **Structure and flow** | people come at the wrong moment, go back, enter things twice; the order follows the database or the departments | the order of steps against the order in which people think; ways in and out |
| **Arrangement and interaction** | the right things are there and in the right order, but are not found, not understood or pressed by mistake | position, grouping, signs that something can be operated, feedback, states |
| **Look and words** | the arrangement is right, but the eye goes elsewhere or the text is not understood | size, contrast, distances, wording |
| **System and technology** | the same fault on many screens; a state that the service does not report; a part that lacks a variant | components, tokens, data and answers of the service, limits on record |
| **Organisation** | breaks where one team's area ends; a step only a rule or a department needs; the fault comes back | who owns which part, rules, how changes get in |

The first five follow Garrett's five planes: what is decided on a lower one limits all above it. So a fault of the look can be made by the purpose, and no colour repairs it. But do not look for the deepest layer on principle: many causes do lie on the surface.

## 3. Rival causes
For each large problem write down **two or three possible causes from different layers** before choosing one. Then for each:
- **What speaks for it, what against it?** A sign that fits all of them decides nothing. Look for the sign that fits only one.
- **What else would have to be seen if it were true?** Look there. If the component is the cause, the fault shows wherever the component stands; if it does not, the component is not the cause.
- **If it were gone, would the symptom be gone?** If only partly, there is a second cause: name both.

Asking "why" again and again is a good way to get deeper, but it follows one line, ends where the person asking wants it to, and finds one cause where there are several. Use it inside a rival cause, not instead of rivals. Stop at the point where somebody in this project can change something. "The company does not care about users" is no cause to work with.

A principle can explain the step from cause to symptom (`principles.md` in the references of `xnm-heuristic-evaluation`). It does not prove that the cause is there.

## 4. How sure
| Word | Means |
|---|---|
| **confirmed** | seen directly: in the file, the component, the specification, the data, a test, or said by those who decided it |
| **likely** | explains the symptoms better than its rivals, and a sign that it predicts was found |
| **guess** | fits, but so do others, or nothing was looked up |

Pictures alone rarely give more than "likely", and for purpose, technology and organisation rarely more than "guess". That is no reason to be silent: name **the cheapest check** that would tell the rivals apart, such as one question to the developer, one look at the component, one number from analytics, five people with one task. If the project keeps research, look there first. A question the user can answer in one sentence is asked, not guessed at.

## 5. Improve at the cause
For each cause:
- **the change**, at the layer of the cause, concrete enough to begin with;
- **what it resolves**: the numbers of the findings, and those that remain;
- **what it costs and what it could break**, and for whom;
- **a quick repair**, if the cause cannot be changed now, called that, with what stays unresolved.

**What first:** harm, loss and blocked tasks at once, by a quick repair if need be. Then the cause that resolves most for people in the main task at a bearable cost. A large change that rests on a guess gets its check first. How impact and effort are set: `deep-review.md`, part 6.

## Example (invented)
A booking page for a hairdresser. Findings: #2 people choose a time and learn only then that their stylist is away; #5 "Any stylist" stands below the fold; #7 three different error texts for "not available"; #9 the back button loses the service chosen.

| Possible cause | Layer | For | Against | How sure |
|---|---|---|---|---|
| The order asks for the time before the stylist | Structure | #2, #9: people have to go back to change the stylist | does not explain #7 | likely |
| The service gives free times without the stylist | System | #2, #7: three places find out late and each says it its own way | – | guess. Ask the developer: does the answer hold the stylist? |
| The choice of stylist is easy to miss | Arrangement | #5 | those who found it also met #2 | explains #5 only |

**Improvement:** ask for service and stylist first, then show only times that are really free. Resolves #2 and #5; #9 is met less often but stays a fault of its own. Whether it also resolves #7 depends on the answer of the developer. **Quick repair for this week:** name the stylist who is away above the times.

## In the report
```
## What lies behind it
| Cause | Layer | Findings | For · against | Rival causes | How sure | Cheapest check |
## Improvements, in order
| # | Change at the cause | Resolves | Remains | Impact | Effort | Costs, could break | Quick repair |
```
Causes get letters (A, B, C); findings keep their numbers and their rows in the findings table. A short answer needs two or three sentences: this lies behind most of it, this shows it, this I would change first, this I would check before.

**Sources:** the five planes: Jesse James Garrett, *The Elements of User Experience* (2nd edition 2010); the layers "system" and "organisation" are added. Limits of asking "why" five times: Alan J. Card, "The problem with '5 whys'", BMJ Quality & Safety 26 (2017), written about health care. Rival explanations and looking for what speaks against them: Richards J. Heuer, *Psychology of Intelligence Analysis* (1999). In a test the full method showed mixed results against bias (Dhami, Belton and Mandel, Applied Cognitive Psychology, 2019), so only its questions are used here, without scores.

---

## File: `references/solution-critique.md`

# Critique of the solution

Not "is this screen well made?" but "is this the right thing to make, and is there too much of it?" Use it when somebody asks whether the approach is right, what could go, what would be simpler or what else one could do; before much money goes into a design; and as part 4 of `deep-review.md`. It works alone, from a flow, a prototype, a few screens or a description, without a full review.

**Order:** goal → what the design does for it → needless steps → simpler → alternatives → recommendation. Stop where the question is answered: "what can go?" needs no alternatives.

**Contents:** 1. What is it for? · 2. Is each step needed? · 3. What could be simpler? · 4. What else could one do? · 5. Recommendation · Weak and strong · Example (invented) · In the report

## 1. What is it for?
Write one line for each goal, in the words of the business:

**goal → who has to do what differently → what in this design brings that about → how one would see it**

Goals come from the brief, requirements or strategy. None there: ask one question. No answer: take the most likely goal, call it **assumed**, and say what would change with another. A sentence such as "we need a dashboard" is a solution: ask what somebody will decide with it.

Look for the place where the line breaks:

| Break | Sign | Say |
|---|---|---|
| **Another problem is solved** | the design is good at something the goal does not need | which part of the goal nothing on the screens touches |
| **Not to be solved here** | what holds people back is price, trust, delivery or a rule | what the design can still do, and who has to move first |
| **A stand-in for the goal** | it raises clicks, visits or entries, not what they stood for | the real result, and a second measure that would show harm |
| **Paid by somebody else** | support, the warehouse or the customer gets the work that is saved here | who, and how much, if known |
| **Goals against each other** | one screen is to sell, inform and collect data | which one goes first; what the others lose |
| **At the users' cost** | the goal is reached because people do not notice | `xnm-persuasive-design-review` |

Result for each goal: **serves it · in part · does not · cannot be told from this material**, with the place that shows it.

## 2. Is each step needed?
List the steps as they are, also the ones outside the screens (waiting, looking something up, asking a colleague, a mail). For each: **what would be missing, and for whom, if it were gone?**

| Answer | Then |
|---|---|
| nothing | **take out** |
| the same thing as at another step | **combine** |
| something, but not yet, or not for everybody | **move**: later, or only when it applies |
| something the system already knows or can work out | **let the system do it**, shown and easy to correct |
| a decision only this person can make | **keep**, make it easy |
| protection from loss, error or fraud, a proof, a duty by law or contract | **keep**, as light as it can be |

Go through them in this order: what is taken out needs no simplifying.

**Before a step is struck out:** ask why it is there. An approval, a second person, a reason, a summary, a confirmation or a record may protect somebody who is not in the picture. Reason found and still valid: keep it, or name what protects instead. Reason not known: "looks needless; ask [whom] what it guards against", never "remove". A step without a known reason is a question, not a fault. What each kind of control guards against, and when it may become lighter: "What a control protects" in `controls-and-data.md`, references of `xnm-web-audit`.

Fewer steps are no aim in themselves. Count what costs people something: decisions, typing, remembering, waiting, changing place. Kinds of friction and how to compare two ways: `effort.md` in the references of `xnm-interaction-flow-design`.

## 3. What could be simpler?
People who improve something tend to add and overlook what could be taken away. So look for it on purpose, from large to small:

1. **The whole:** could the need be met without this feature: by a default, a message, a rule, a part that exists?
2. **Cases:** are rare cases shown to everybody? Is one screen serving two kinds of people?
3. **Steps:** part 2.
4. **Choices and fields:** which answer does nobody use afterwards? Which choice is nearly always the same?
5. **On the screen:** what says the same thing twice?

For each chance: what goes, who gains what, **who loses something**, and where the work goes. Complexity that only moves to support, to a later step or to the rare case is not simpler; say so. Then walk through the new way once with the worst exception and once with somebody who does it every day. If it breaks there, it is not simpler either.

## 4. What else could one do?
Whoever sees one design judges it more kindly than beside others. So set at least **the design as it is** and **the smallest version that meets the goal** side by side, and one or two that really work differently. Three or four columns are enough.

Really different means that something else brings the result about. Ways to get there: another order · somebody else does it, or the system · earlier or later · decide first, correct afterwards · by exception instead of every time · another channel · remove the reason for the task. The same steps in another layout are no alternative.

Describe each as a line of steps, not as a drawing, unless drawings are asked for. Compare all on the same lines:

| | As it is | Smallest | Alternative |
|---|---|---|---|
| How it reaches the goal | | | |
| First time · every day | | | |
| When something goes wrong | | | |
| What it needs: service, data, people, rules | | | |
| Effort (estimate, or by the team) | | | |
| **What gets worse, for whom** | | | |
| What has to be true for it | | | |
| How hard to take back | | | |

Every column has something under "what gets worse". An alternative without a drawback has not been thought through. Limits of technology or law that are confirmed hold for all; one that breaks them is marked so, not hidden. If two or more stay in the race and the choice is disputed or costly: `compare-options.md`.

## 5. Recommendation
One sentence: **keep · take away · change one part · go another way**, and why it serves the goal best. Then: what is given up; **when the other choice would win**; the assumption on which most rests and the smallest way to check it before building. If two are close, say so, and name what decides.

"Keep it" is a full result. Do not make up an alternative to have one, and do not call the newest one best. None of this is measured: it is an argument from the material, and says so. The decision is a person's; if it is costly or disputed, `xnm-design-decision-record` holds it. To work out the chosen way: `xnm-ideation` or `xnm-interaction-flow-design`; to put it to people: `xnm-prototype-plan`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Goal | "It does not support business goals." | "The goal is fewer empty rooms. Nothing in the flow happens when nobody comes." |
| Step | "Too many steps, remove the approval." | "The approval stops no empty room. Ask the office manager what else it guards against; if only double use, the calendar already prevents that." |
| Simpler | "Simplify the form." | "Purpose and number of guests are asked and shown nowhere again. Take out both; the kitchen loses a hint it may use: ask." |
| Alternative | "Consider a modern wizard." | "No approval; whoever does not check in within ten minutes loses the room. Worse for people who come late." |
| Recommendation | "Option B is the best solution." | "B, if people can check in at the door. If not, the reminder with one press to cancel." |

## Example (invented)
Booking a meeting room. **Goal** (given): "Rooms are booked and stand empty; that has to stop." **Flow:** choose day → choose room → purpose, guests → send → office manager approves → mail → room is taken.

**Goal:** does not serve it. The design controls who books; the trouble is who does not come. **Steps:** purpose and guests: used nowhere, take out after asking the kitchen. Approval: costs half a day of waiting, and no reason is on record: ask. Mail: combine with the calendar entry.

| | As it is | Smallest | Release |
|---|---|---|---|
| Reaches the goal by | nothing | a reminder an hour before, "still needed?", one press to cancel | check-in at the door; free again after ten minutes |
| Every day | wait for approval | book at once | book at once, one press at the door |
| Goes wrong | manager is away | reminder is not read: room stays empty | somebody is late and loses the room |
| Needs | the manager's time | calendar, message | a sign or a code at each door |
| What gets worse | – as today – | relies on people's good will | strict to latecomers; cost per door |
| Has to be true | approval changes who comes | people know an hour before | people accept losing a room |

**Recommendation:** take the approval away if no other reason for it turns up, and begin with the reminder. It can be live soon and shows how many cancel. If rooms still stand empty, add the release. **Check first:** look at one week of bookings: how many of the empty ones were known to be off an hour before?

## In the report
```
## Does it serve the goal? (goal, given or assumed · serves, in part, does not, cannot tell · place)
## What can go (step · what it is for · take out, combine, move, system, keep · who loses something · to ask)
## Alternatives (the table) 
## Recommendation · given up · when the other wins · what to check first
```
Leave out what was not asked. A needless step that harms people now is also a finding with a level; the rest of this page has no levels.

**Sources:** overlooking what could be taken away: Gabrielle Adams, Benjamin Converse, Andrew Hales and Leidy Klotz, "People systematically overlook subtractive changes", Nature 592 (2021). Judging one design or several: Maryam Tohidi, William Buxton, Ronald Baecker and Abigail Sellen, "Getting the Right Design and the Design Right" (CHI 2006); there it was users who judged, carried over to reviewers by us. The order take out, combine, rearrange, simplify: common in work improvement, see Art Smalley, "The Art of Lean" (Lean Enterprise Institute). Excess friction against justified friction: Cass Sunstein, "Sludge Audits" (Behavioural Public Policy). Read as abstracts or pages. The breaks, the table and the rules are our own.

---

## File: `scripts/compare_options.py`

```python
#!/usr/bin/env python3
"""Turn a comparison of designs round: does the choice stand when importance or doubtful cells change? Standard library only.

  python compare_options.py options.json [--json result.json]      exit code 1 if something is missing, 2 if the file cannot be read

{"reference": "today", "options": ["today", "A", "B"],
 "musts": [{"name": "works by keyboard", "source": "contract, annex 2", "results": {"today": "holds", "A": "holds", "B": "fails"}}],
 "criteria": [{"name": "sees a clash before saving", "importance": "decisive | important | minor", "why": "each one cancels a class",
               "cells": {"A": {"is": "much better", "basis": "measured", "seen": "test of 3 May, 6 of 6"},
                         "B": {"is": ["same", "better"], "basis": "judgement", "seen": "the clash is a colour only"}}}],
 "views": {"support": {"sees a clash before saving": "minor"}}}
Results of a must: holds, fails, not known. "is", against the reference: much worse, worse, same, better, much better, or a range of two.
Basis: measured, observed elsewhere, constraint, judgement, not known (then "is" is left out: anything is possible).
The reference has no cells. "views": how somebody else sees the importance; what is not named stays.
The words are turned into marks only to find what turns the order. No totals are printed: they would look like a measurement.
"""
import json, pathlib, sys

WORDS = {"much worse": -2, "worse": -1, "same": 0, "better": 1, "much better": 2}
LEVELS, SPACINGS = ("minor", "important", "decisive"), ((1, 2, 4), (1, 2, 3), (1, 3, 9))
BASIS, RESULTS = ("measured", "observed elsewhere", "constraint", "judgement", "not known"), ("holds", "fails", "not known")


class Wrong(Exception):
    pass


def span(cell):
    """The lowest and highest mark a cell allows."""
    if cell.get("basis") == "not known":
        return (-2, 2)
    words = cell["is"] if isinstance(cell["is"], list) else [cell["is"]]
    marks = [WORDS[w] for w in words]
    return (min(marks), max(marks))


def faults(d):
    out, options = [], d["options"]
    if len(options) < 2 or len(set(options)) != len(options):
        out.append("two options or more, each with its own name")
    if d.get("reference") not in options:
        out.append("the reference is one of the options")
    for m in d.get("musts", []):
        if not str(m.get("source") or "").strip():
            out.append("must '%s': no source; without one it is a wish and belongs to the criteria" % m.get("name"))
        for o in options:
            if m.get("results", {}).get(o) not in RESULTS:
                out.append("must '%s', %s: holds, fails or not known" % (m.get("name"), o))
    names = [c.get("name") for c in d["criteria"]]
    if not names or None in names or len(set(names)) != len(names):
        out.append("one criterion or more, each with its own name")
    for c in d["criteria"]:
        if c.get("importance") not in LEVELS:
            out.append("criterion '%s': decisive, important or minor" % c.get("name"))
        if not str(c.get("why") or "").strip():
            out.append("criterion '%s': why it is that important" % c.get("name"))
        for o in options:
            if o == d.get("reference"):
                continue
            x, at = c.get("cells", {}).get(o), "'%s', %s" % (c.get("name"), o)
            if not isinstance(x, dict) or x.get("basis") not in BASIS:
                out.append("%s: a cell with its basis (%s)" % (at, ", ".join(BASIS)))
                continue
            words = x.get("is") if isinstance(x.get("is"), list) else [x.get("is")]
            if x["basis"] != "not known" and (len(words) not in (1, 2) or any(w not in WORDS for w in words)):
                out.append("%s: one of %s, or a range of two" % (at, ", ".join(WORDS)))
            if x["basis"] != "not known" and not str(x.get("seen") or "").strip():
                out.append("%s: what was seen" % at)
    for who, view in d.get("views", {}).items():
        out += ["view of %s: '%s' is no criterion with a level" % (who, k) for k, v in view.items() if k not in names or v not in LEVELS]
    return out


def leaders(options, spans, weights, push=None):
    """Who leads. push = (criterion or None for all, option): there the option gets its lowest mark, the others their highest."""
    total = {}
    for o in options:
        total[o] = 0
        for c, w in weights.items():
            low, high = spans[c][o]
            pushed = push and push[0] in (None, c)
            total[o] += w * (low + high if not pushed else 2 * low if o == push[1] else 2 * high)
    top = max(total.values())
    return [o for o in options if total[o] == top]


def study(d):
    ref = d["reference"]
    out = {o: [m["name"] for m in d.get("musts", []) if m["results"][o] == "fails"] for o in d["options"]}
    unknown = {o: [m["name"] for m in d.get("musts", []) if m["results"][o] == "not known"] for o in d["options"]}
    spans = {c["name"]: {o: (0, 0) if o == ref else span(c["cells"][o]) for o in d["options"]} for c in d["criteria"]}
    level = {c["name"]: LEVELS.index(c["importance"]) for c in d["criteria"]}
    live = [o for o in d["options"] if not out[o]]
    r = {"out": {o: m for o, m in out.items() if m}, "to check": {o: m for o, m in unknown.items() if m and o in live}, "live": live}
    if not live:
        return dict(r, verdict="none", leads=[], turns=[])
    alike = [c for c in spans if len({spans[c][o] for o in live}) == 1 and spans[c][live[0]][0] == spans[c][live[0]][1]]
    r["alike"] = alike if len(live) > 1 else []

    def weigh(levels, spacing=SPACINGS[0]):
        return {c: spacing[n] for c, n in levels.items()}
    base = leaders(live, spans, weigh(level))
    r["leads"], r["would lead"] = base, [o for o in leaders(d["options"], spans, weigh(level)) if o in r["out"]]
    r["beaten"] = {b: a for b in live for a in live if a != b and all(spans[c][a][0] >= spans[c][b][1] for c in spans)
                   and any(spans[c][a][0] > spans[c][b][1] for c in spans)}
    if len(live) == 1:
        return dict(r, verdict="only one left", turns=[], hangs={}, all_doubts=[])
    if len(base) > 1:
        return dict(r, verdict="close", turns=[], hangs={}, all_doubts=[])
    tries = [("all criteria count the same", "importance", {c: 1 for c in spans}, None)]
    tries += [("other distances between the levels", "importance", weigh(level, s), None) for s in SPACINGS[1:]]
    hangs = {}
    for c in spans:
        if c in alike:
            continue
        if level[c] < 2:
            tries.append(("'%s' counts more" % c, "importance", weigh(dict(level, **{c: level[c] + 1})), None))
        if level[c] > 0:
            tries.append(("'%s' counts less" % c, "importance", weigh(dict(level, **{c: level[c] - 1})), None))
        without = leaders(live, spans, dict(weigh(level), **{c: 0}))
        if without != base:
            hangs[c] = without
        if any(spans[c][o][0] != spans[c][o][1] for o in live):
            tries.append(("the doubt in '%s' goes against %s" % (c, base[0]), "cell", weigh(level), (c, base[0])))
    for who, view in d.get("views", {}).items():
        tries.append(("the importance as %s sees it" % who, "importance", weigh(dict(level, **{k: LEVELS.index(v) for k, v in view.items()})), None))
    turns = []
    for what, kind, weights, push in tries:
        now = leaders(live, spans, weights, push)
        if now != base and (what, kind, now) not in turns:
            turns.append((what, kind, now))
    every = leaders(live, spans, weigh(level), (None, base[0]))
    return dict(r, verdict="depends" if turns else "firm", turns=turns, hangs=hangs, tried=len(tries), all_doubts=every if every != base else [])


def show(d, r):
    names = lambda x: " and ".join(x)
    for o, m in r["out"].items():
        print("OUT       %s: fails %s%s" % (o, names(m), "; it would have led, so say this first" if o in r.get("would lead", []) else ""))
    for o, m in r["to check"].items():
        print("TO CHECK  %s: not known whether it holds: %s; only a condition can recommend it" % (o, names(m)))
    if r["verdict"] == "none":
        print("NONE      every option fails a must. Do not recommend the least bad one.")
        return
    for c in r["alike"]:
        print("ALIKE     '%s' does not tell the options apart: name it, decide nothing by it" % c)
    for b, a in r["beaten"].items():
        print("BEATEN    %s: nowhere better than %s, somewhere worse" % (b, a))
    if r["verdict"] == "only one left":
        print("LEFT      %s is the only one that holds every must. That does not make it good: look at it against %s." % (r["leads"][0], d["reference"]))
    elif r["verdict"] == "close":
        print("CLOSE     %s lead together. Take the one easier to undo, or try them." % names(r["leads"]))
    else:
        print("LEADS     %s" % r["leads"][0])
        for what, kind, now in r["turns"]:
            print("TURNS     %s -> %s (%s)" % (what, names(now), "ask who owns the goal" if kind == "importance" else "find this out"))
        for c, now in r["hangs"].items():
            print("HANGS ON  '%s': without it %s; so this criterion and its cells have to be right" % (c, names(now)))
        if r["all_doubts"]:
            print("DOUBTS    all of them against %s at once -> %s" % (r["leads"][0], names(r["all_doubts"])))
        print("%-9s %s" % (r["verdict"].upper(), "none of %d single changes turns it" % r["tried"] if r["verdict"] == "firm" else "on the lines marked TURNS"))
    cells = [c["cells"][o]["basis"] for c in d["criteria"] for o in r["live"] if o != d["reference"]]
    weak = sum(b in ("judgement", "not known") for b in cells)
    if cells:
        print("RESTS ON  %d of %d cells are judgement or not known%s" % (weak, len(cells), ": firm here means firm in opinion, not proven" if 2 * weak > len(cells) else ""))
    print("This works out what follows from the entries. Whether they are true was not checked.")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    try:
        d = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
        if not isinstance(d, dict) or not isinstance(d.get("options"), list) or not isinstance(d.get("criteria"), list):
            raise Wrong("it needs options and criteria")
        missing = faults(d)
    except (OSError, ValueError, TypeError, AttributeError, Wrong) as why:
        print("%s cannot be read as a comparison: %s" % (argv[0], why))
        return 2
    if missing:
        print("\n".join("MISSING   " + m for m in missing))
        return 1
    r = study(d)
    show(d, r)
    if "--json" in argv[1:-1]:
        pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(dict({"script": "compare_options.py", "input": argv[0]}, **r), indent=1, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

---

## File: `scripts/review_check.py`

```python
#!/usr/bin/env python3
"""Check the form of a deep design review before it goes out, and put its improvements in order. Standard library only.

  python review_check.py review.json [--json report.json]      exit code 1 if there is a FAULT, 2 if the file cannot be read

What it reads (parts a review does not have are left out; "findings" is always there, empty if nothing was found):
{"material": [{"id": "P1", "what": "Booking, screen 4, version of 12 May, 390 wide"}],
 "findings": [{"id": 1, "level": "critical | major | minor", "where": "summary, line 'Total'", "source": "P1",
               "seen": "the cleaning fee appears here for the first time", "effect": "whoever compared prices pays more than expected",
               "basis": "measured | data | rule | observed | inferred", "evidence": "4.1:1, #777 on #FFF; or test of 3 May, 8 people; or REQ-012",
               "risk": false,
               "refuted": {"looked": "P1", "against": "the fee could stand on the listing: it does not",
                           "result": "stands | narrower | lower | to verify | dropped"}}],
 "causes": [{"id": "A", "text": "the price is put together only at the end", "layer": "structure", "findings": [1, 4],
             "sure": "confirmed | likely | guess", "shown": "where it was seen, if confirmed", "rivals": ["the text is unclear"], "check": "ask who sends the price"}],
 "improvements": [{"id": "I1", "change": "show the full price from the listing on", "resolves": [1, 4], "cause": "A",
                   "impact": "high | medium | low", "impact_why": "all who compare", "effort": "small | medium | large",
                   "effort_by": "estimate | team", "order": 1, "quick": false, "order_why": ""}],
 "steps": [{"step": "manager approves", "for": "what would be missing without it; empty if not known",
            "do": "keep | take out | combine | move | system | ask", "protects": "", "instead": ""}],
 "alternatives": [{"name": "as it is", "goal": "how it reaches the goal", "worse": "what gets worse, for whom", "needs": "what has to be true"}]}
"evidence" is needed for measured, data and rule. FAULT: something that has to be there is missing or contradicts itself. LOOK: often wrong,
sometimes right; somebody decides. It reads English words only when it looks for taste. It does not see the design: a review
without a fault here is complete in form, not proven true.
"""
import json, pathlib, re, sys

LEVELS, BASIS = ("critical", "major", "minor"), ("measured", "data", "rule", "observed", "inferred")
RESULTS, SURE = ("stands", "narrower", "lower", "to verify", "dropped"), ("confirmed", "likely", "guess")
SIZES, EFFORTS = ("high", "medium", "low"), ("small", "medium", "large")
DO = ("keep", "take out", "combine", "move", "system", "ask")
TASTE = re.compile(r"\b(ugly|dated|old-fashioned|modern|boring|beautiful|prett(?:y|ier)|nicer|clean(?:er)?|sleek|elegant|premium|looks? (?:bad|good|off|wrong)|"
                   r"i (?:like|dislike|prefer|find)|i (?:don't|do not) like|feels? (?:off|wrong|heavy|cheap)|not intuitive|unintuitive|best practice)\b", re.I)


class Wrong(Exception):
    pass


def text(x):
    return x.strip() if isinstance(x, str) else ""


def rows(d, name):
    got = d.get(name, [])
    if not isinstance(got, list) or not all(isinstance(r, dict) for r in got):
        raise Wrong('"%s" has to be a list of objects' % name)
    return got


def listed(r, name):
    got = r.get(name, [])
    return [str(x) for x in got] if isinstance(got, list) else [str(got)]


def check(d):
    """[(kind, place, what)]"""
    if not isinstance(d, dict) or "findings" not in d:
        raise Wrong('no "findings"; write an empty list if nothing was found')
    out = []
    fault = lambda place, what: out.append(("FAULT", place, what))
    look = lambda place, what: out.append(("LOOK", place, what))
    material = {str(m.get("id")) for m in rows(d, "material")}
    findings, causes, better = rows(d, "findings"), rows(d, "causes"), rows(d, "improvements")
    for name, group in (("finding", findings), ("cause", causes), ("improvement", better)):
        ids = [str(r.get("id", "")) for r in group]
        for i in sorted({i for i in ids if ids.count(i) > 1 or not i}):
            fault("%s %s" % (name, i or "?"), "no number of its own")
    alive, dropped, to_verify = {}, set(), set()
    for f in findings:
        me, i = "finding %s" % f.get("id", "?"), str(f.get("id", ""))
        for key, say in (("where", "no place"), ("seen", "nothing seen is written"), ("effect", "no effect on anybody")):
            if not text(f.get(key)):
                fault(me, say)
        level, basis = f.get("level"), f.get("basis")
        if level not in LEVELS:
            fault(me, "level is none of: " + ", ".join(LEVELS))
        if basis not in BASIS:
            fault(me, "what it rests on is none of: " + ", ".join(BASIS))
        if str(f.get("source", "")) not in material:
            fault(me, "its source is not in the material")
        if basis in ("measured", "data", "rule") and not text(f.get("evidence")):
            fault(me, '"%s" without the value or the source' % basis)
        if basis == "measured" and text(f.get("evidence")) and not re.search(r"\d", f["evidence"]):
            fault(me, "measured, and no number")
        ref = f.get("refuted") if isinstance(f.get("refuted"), dict) else {}
        result = ref.get("result")
        if not text(ref.get("against")) or result not in RESULTS:
            fault(me, "nobody tried to refute it, or the result is missing")
        elif str(ref.get("looked", "")) not in material:
            fault(me, "refuted without going back to the material")
        if result == "dropped":
            dropped.add(i)
            if f.get("risk"):
                fault(me, 'a risk to safety, health, money, data or access is not dropped: "to verify"')
            continue
        alive[i] = f
        if result == "to verify":
            to_verify.add(i)
        elif basis == "inferred":
            fault(me, 'only inferred: "to verify" until somebody has looked')
        for key in ("seen", "effect"):
            word = TASTE.search(text(f.get(key)))
            if word:
                look(me, '"%s" may be taste: write what can be seen and whom it hinders' % word.group(0))
    if len(findings) >= 8 and all((f.get("refuted") or {}).get("result") == "stands" for f in findings if isinstance(f.get("refuted"), dict)):
        look("findings", "all %d stood: was refuting them meant seriously?" % len(findings))
    known = {str(c.get("id")) for c in causes}
    for c in causes:
        me = "cause %s" % c.get("id", "?")
        for i in listed(c, "findings"):
            if i not in alive:
                fault(me, "names finding %s, which is %s" % (i, "dropped" if i in dropped else "not there"))
        if len(set(listed(c, "findings"))) < 2:
            look(me, "stands behind fewer than two findings; is it needed?")
        sure = c.get("sure")
        if sure not in SURE:
            fault(me, "how sure is none of: " + ", ".join(SURE))
        elif sure == "confirmed" and not text(c.get("shown")):
            fault(me, "confirmed, and not said where it was seen")
        elif sure != "confirmed":
            if not [r for r in listed(c, "rivals") if r.strip()]:
                fault(me, "no rival cause was considered")
            if not text(c.get("check")):
                fault(me, "%s, and no way to check it" % sure)
    settled, first = set(), {}
    for b in better:
        me = "improvement %s" % b.get("id", "?")
        if not text(b.get("change")):
            fault(me, "no change is named")
        got = listed(b, "resolves")
        if not got:
            fault(me, "resolves no finding")
        for i in got:
            if i not in alive:
                fault(me, "names finding %s, which is %s" % (i, "dropped" if i in dropped else "not there"))
        if b.get("cause") and str(b["cause"]) not in known:
            fault(me, "names cause %s, which is not there" % b["cause"])
        if b.get("impact") not in SIZES or not text(b.get("impact_why")):
            fault(me, "impact without a value or a reason")
        if b.get("effort") not in EFFORTS or b.get("effort_by") not in ("estimate", "team"):
            fault(me, 'effort without a value, or not said whether it is an "estimate" or from the "team"')
        if not isinstance(b.get("order"), int) or isinstance(b.get("order"), bool):
            fault(me, "no place in the order")
        else:
            if b["order"] in first:
                fault(me, "has the same place as improvement %s" % first[b["order"]])
            first.setdefault(b["order"], b.get("id"))
        settled |= set(got)
    critical = {i for i, f in alive.items() if f.get("level") == "critical" and i not in to_verify}
    for i in sorted(critical - settled) if better or critical else []:
        fault("finding %s" % i, "critical, and no improvement takes it up")
    ordered = sorted((b for b in better if isinstance(b.get("order"), int)), key=lambda b: b["order"])
    waiting = False
    for b in ordered:
        serious = bool(set(listed(b, "resolves")) & critical)
        if serious and waiting:
            fault("improvement %s" % b.get("id"), "settles a critical finding and stands behind one that does not; put it first, or give the reason in order_why there")
        waiting = waiting or (not serious and not text(b.get("order_why")))
    for a, b in zip(ordered, ordered[1:]):
        if worth(b, critical) < worth(a, critical) and not text(a.get("order_why")) and not set(listed(b, "resolves")) & critical:
            look("improvement %s" % a.get("id"), "stands before %s, which brings more for less; is there a reason?" % b.get("id"))
    for s in rows(d, "steps"):
        me = "step '%s'" % (text(s.get("step")) or "?")
        if s.get("do") not in DO:
            fault(me, "what to do is none of: " + ", ".join(DO))
        if s.get("do") == "take out":
            if text(s.get("protects")) and not text(s.get("instead")):
                fault(me, "taken out although it protects something, and nothing is named instead")
            elif not text(s.get("for")):
                fault(me, 'taken out, and not said what it was for: "ask"')
    for a in rows(d, "alternatives"):
        me = "alternative '%s'" % (text(a.get("name")) or "?")
        for key, say in (("goal", "not said how it reaches the goal"), ("worse", "nothing gets worse: not thought through"), ("needs", "not said what has to be true")):
            if not text(a.get(key)):
                fault(me, say)
    if len(rows(d, "alternatives")) == 1:
        fault("alternatives", "one alone is no comparison")
    return out


def worth(b, critical):
    """Smaller comes first: critical, then more impact, then less effort."""
    size = SIZES.index(b["impact"]) if b.get("impact") in SIZES else 1
    work = EFFORTS.index(b["effort"]) if b.get("effort") in EFFORTS else 1
    return (0 if set(listed(b, "resolves")) & critical else 1, size + work, size)


def place(b, critical):
    if set(listed(b, "resolves")) & critical:
        return "now" if b.get("quick") or b.get("effort") != "large" else "now, with a quick repair first"
    return {("high", "small"): "now", ("high", "large"): "plan", ("low", "small"): "with other work", ("low", "large"): "leave"}.get(
        (b.get("impact"), b.get("effort")), "next")


def counts(d):
    got = [(f.get("refuted") or {}).get("result") if isinstance(f.get("refuted"), dict) else None for f in rows(d, "findings")]
    return {r: got.count(r) for r in RESULTS if got.count(r)}


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    try:
        d = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
        found = check(d)
    except (OSError, ValueError, Wrong) as why:
        print("%s cannot be read as a review: %s" % (argv[0], why))
        return 2
    for kind, where, what in sorted(found):
        print("%-6s %s: %s" % (kind, where, what))
    faults = sum(k == "FAULT" for k, _, _ in found)
    n = counts(d)
    print("Of %d points: %s." % (len(d["findings"]), ", ".join("%d %s" % (v, k) for k, v in n.items()) or "none judged"))
    alive = {str(f.get("id")): f for f in d["findings"] if isinstance(f.get("refuted"), dict) and f["refuted"].get("result") not in ("dropped", "to verify")}
    critical = {i for i, f in alive.items() if f.get("level") == "critical"}
    better = sorted(rows(d, "improvements"), key=lambda b: b["order"] if isinstance(b.get("order"), int) else 999)
    for b in better:
        print("  %s  %s: %s (impact %s, effort %s, %s)" % (b.get("order", "?"), b.get("id", "?"), place(b, critical), b.get("impact"), b.get("effort"), b.get("effort_by")))
    if any(b.get("effort_by") == "estimate" for b in better):
        print("Effort marked estimate comes from the design alone: ask the people who build it.")
    print("%d FAULT, %d LOOK. This is the form of the review; whether a finding is true was not checked." % (faults, len(found) - faults))
    if "--json" in argv[1:-1]:
        pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(
            {"script": "review_check.py", "input": argv[0], "results": n, "found": [dict(zip(("kind", "where", "what"), f)) for f in found]}, indent=1, ensure_ascii=False), encoding="utf-8")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
