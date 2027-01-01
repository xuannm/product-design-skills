---
name: xnm-review-orchestrator
description: "Review a design, or choose between several designs of one thing: picks the review skills that fit, runs them, merges the findings into one report with causes and improvements; judges the solution itself. Use when asked to review a design and no single review skill is named, which option to take and what it gives up, why a design does not work, whether it serves the business goal, which steps are needless, or what a simpler way would be. Not for work outside review (xnm), research conclusions (xnm-research-review) or for sending approved findings to the team (xnm-review-publisher)."
user-invocable: false
---

# Review Orchestrator

For requests in general terms: "review this design", "check before handover", or a Figma link with no word about what is needed. This skill checks nothing itself: it chooses and runs the specialist skills, merges the results, leads them back to their causes and says what to improve. A step whose skill is not installed is skipped and reported as skipped. Work outside review goes to `xnm`; a request that came from there is not sent back.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-review-orchestrator.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result. The pack's file for this skill lists the industry's channels and its own audit and topic skills; pass the industry to every skill you run.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Step 1 – Diagnosis
Work these out from the material and the request; state in one line what you assumed. More than one screen and the aim, the material, the part, the depth or the place of the result is open: ask in short rounds by `references/review-intake.md`, the aim first, and wait. One screen: ask once and briefly, only for what would change which skills run.
1. **Channel and industry:** mobile app, web, or a channel an industry pack adds. The industry decides the pack each skill applies.
2. **Stage:** exploration (flow not fixed) · fixing the flow · finishing the UI · before dev handover · after release.
3. **Inputs:** Figma links with node-ids (UX, UI), translation Excel, specs, use cases, test or analytics data, brand or client guideline.
4. **Goal:** release blockers · full review · which of several designs to take (`references/compare-options.md`, no chain of skills needed) · is this the right solution, what can go, what else could one do (`references/solution-critique.md`, no chain of skills needed) · prepare a critique · one specific area.
5. **Markets and languages** (right to left, the law that applies).
6. **Depth:** the user's word, or what was picked already. Neither, and it is a screen or more: the depth picker (`depth.md` of `xnm`), then wait. The column "It holds for" says which one to advise.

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
