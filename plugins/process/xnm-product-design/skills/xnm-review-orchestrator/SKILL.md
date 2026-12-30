---
name: xnm-review-orchestrator
description: "Route and run a design review: choose the review skills that fit, run them, merge the findings into one report, find what causes them and what to improve; judge the solution itself. Use when asked to review a design and no single review skill is named, why a design does not work, whether it serves the business goal, which steps are needless, or what a simpler way would be. Not for work outside review (use xnm), research conclusions (use xnm-research-review) or for sending approved findings to the team (use xnm-review-publisher)."
user-invocable: false
---

# Review Orchestrator

Use when the user speaks in general terms: "review this design", "run an audit", "check before handover", "run the process", or sends a Figma link without saying what is needed. This skill checks nothing itself; it chooses and calls the specialist skills, then merges the results, leads them back to their causes and says what to improve. Choose among the installed skills by their descriptions; a chain step whose skill is not installed is skipped and reported as skipped. A request that names one aspect goes straight to the skill for that aspect. Work outside review goes to `xnm`; a request that came from there is not sent back.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-review-orchestrator.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result. The pack's file for this skill lists the industry's channels and its own audit and topic skills; pass the industry to every skill you run.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Project research
Look whether the project keeps research: in this conversation, its instructions, its files or their configuration. None: go on, without a question and without a word about it. Some: look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. How to look it up, word it and where it stands: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Step 1 – Diagnosis
Work these out from the material and the request, and state in one line what you assumed. Ask, once and briefly, only for something that is missing and would change which skills run:
1. **Channel and industry**: mobile app · web · a channel an industry pack adds. The industry (a flag such as `--fintech`, or `Industry: health`) decides the industry pack each skill applies.
2. **Stage**: exploration (flow not fixed) · fixing the flow · finishing the UI · before dev handover · after release.
3. **Inputs available**: Figma links with node-ids (UX / UI), translation Excel, Word specs, use cases, test/analytics data, brand or client guideline.
4. **Goal**: find release blockers · full review · compare options · is this the right solution, what can go, what else could one do (`references/solution-critique.md`; no chain of skills needed) · prepare a critique · check one specific area.
5. **Markets and languages** (affects RTL and the law that applies).
6. **Depth**: quick (one pass, at most three skills) · standard · deep (every relevant chain step, several separate looks, evidence for and an attempt to refute every finding, causes, the solution itself, impact and effort: `references/deep-review.md`). Taken from `--quick`, `--deep` or the user's words, such as "thorough", "expert review", "what is really wrong here"; standard when nothing is said.

## Step 2 – Choose the chain of skills
### By stage
| Stage | Default chain |
|---|---|
| Exploration | xnm-persona-jtbd → xnm-design-benchmark-research (Table depth) → xnm-design-critique-session |
| Fixing the flow | xnm-use-case-writer → xnm-abnormal-case-finder → xnm-cognitive-walkthrough-goms → xnm-heuristic-evaluation → xnm-spec-traceability |
| Finishing the UI | xnm-design-system-lint → xnm-ui-pixel-qa → with several languages xnm-translation-check (→ xnm-rtl-ltr-bidi-review) → xnm-accessibility-review → the channel audit |
| Before handover | the whole UI-finishing group + relevant topics + xnm-spec-traceability → xnm-review-publisher |
| After release | xnm-ux-metrics-heart → xnm-usability-test-plan for flags still open |

### By channel (main audit)
App → `xnm-mobile-app-audit`; web → `xnm-web-audit`; any other channel → the audit the industry pack names. Pass the industry to every skill you run so it applies the pack.

### Topics triggered by what the inventory finds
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

**Quick** mode: at most three skills, chosen by the risk the request names, not by a fixed list. Take first the skill that answers the stated concern (for example `xnm-accessibility-review` for an accessibility worry, `xnm-translation-check` before a language release, the industry plugin's own skill where the concern is one it covers); then the channel audit; then `xnm-abnormal-case-finder` if a flow or use case is in the input. With no stated concern: xnm-design-system-lint (ScreenID/StringID only) → the channel audit → xnm-abnormal-case-finder. Drop any skill whose input is missing, and list in the report what Quick mode left out and why. 

**Start without a confirmation.** A review only reads and reports, so say in one or two lines what will be covered and begin. Ask first only when the material is so large that the review has to be split, or when something would be written outside the conversation. Leave out every aspect the user ruled out.

## Step 3 – Run
- Do the Figma inventory **once** (get_metadata, get_screenshot, get_variable_defs) and save it as a JSON file in the working folder for the skills to share, so nothing is fetched twice.
- Run each skill in order; independent skills may run in parallel where the environment supports it (for example xnm-design-system-lint and xnm-ui-pixel-qa).
- Bring every finding into the standard format of `xnm-review-publisher` (`id, rule_code, severity, screen_id, node_id, file_key, title, evidence, suggestion, confidence, verification, status`).
- Write nothing to Figma until the user approves.
- **No evidence, no finding.** Each has a place, what is seen there, its effect on somebody's task and what this rests on. Taste is no finding (`references/deep-review.md`, part 2).
- **Try to refute before you report.** Open the place again for every critical finding (standard and deep: every major one too) and ask: is it there, would somebody meet it, is it meant, is it taken care of elsewhere? Drop, lower or narrow what does not stand. A risk to safety, money, data or access that cannot be proved becomes "to verify", never dropped. Deep: all of `references/deep-review.md`.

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
1. Convert every level with the table under "Level conversion", then de-duplicate across skills (same node + same nature → keep the highest published level, list the related codes).
2. **Look for what lies behind them** (standard and deep). Where several findings may have one cause, or one came back after a repair: `references/root-causes.md`. Two or three possible causes from different layers, what speaks for and against, how sure, the cheapest check, then the change at the cause. The findings keep their rows. No common cause: say nothing about it. Quick: one sentence, if a cause is plain to see.
3. Order: safety → legal/compliance → task blockers → quality → cosmetics.
4. Clearly separate **Measured** / **Inferred** / **To verify**.
5. A one-page report for managers + an appendix per skill. If an earlier review is in the project, give each of its findings a state: fixed, remains, moved, rejected, accepted for now, not seen. **What was rejected with a reason is not raised again** unless the reason no longer holds, there is new evidence or somebody can be harmed. Details: `references/deep-review.md`, part 7.
6. Save a run summary where the project already keeps such notes or the run is scheduled, otherwise offer it (for example `runs/<date>-<feature>.md`): scope, skills run, each finding with number, cause, state, decision and its reason.

## Overall report template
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
