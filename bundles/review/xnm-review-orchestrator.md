# xnm-review-orchestrator

> Route and run a design review: choose the review skills that fit, run them, merge the findings into one report, find what causes them and what to improve. Use when asked to review a design and no single review skill is named, or why a design does not work. Not for work outside review (use xnm), research conclusions (use xnm-research-review) or for sending approved findings to the team (use xnm-review-publisher).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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
4. **Goal**: find release blockers · full review · compare options · prepare a critique · check one specific area.
5. **Markets and languages** (affects RTL and the law that applies).
6. **Depth**: quick (one pass, at most three skills) · standard · deep (every relevant chain step, several separate looks, causes and the direction itself: `references/deep-review.md`). Taken from `--quick`, `--deep` or the user's words, such as "thorough", "what is really wrong here"; standard when nothing is said.

## Step 2 – Choose the chain of skills
### By stage
| Stage | Default chain |
|---|---|
| Exploration | xnm-persona-jtbd → xnm-design-benchmark-research (Table depth) → xnm-design-critique-session |
| Fixing the flow | xnm-use-case-writer → xnm-abnormal-case-finder → xnm-cognitive-walkthrough-goms → xnm-heuristic-evaluation → xnm-spec-traceability |
| Finishing the UI | xnm-design-system-lint → xnm-ui-pixel-qa → with several languages xnm-translation-check (→ xnm-rtl-ltr-bidi-review) → the channel audit |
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
| Accessibility is a stated goal, or the product must meet an accessibility law | xnm-accessibility-review (the audits then skip their own accessibility checks: `A11Y` and WFM-02 in `xnm-web-audit`; PLAT-01, -02, -03, -05, -06 and FRM-01 in `xnm-mobile-app-audit`) |
| The screens are hard to scan, crowded or flat, or could belong to any product | xnm-visual-design-review |
| Sign-up, pricing, checkout, upsell, retention or cancellation | xnm-persuasive-design-review |
| The goal is more completed sign-ups or purchases on a landing page, pricing page or checkout | xnm-conversion-review |
| The product has a chatbot, assistant, generative feature or agent | xnm-ai-experience-review |
| A tool people work in: lists, forms, administration | `questions.md` in the references of xnm-abnormal-case-finder, only the lines whose thing is on the screen |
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
5. A one-page report for managers + an appendix per skill. If an earlier review is in the project, give each of its findings a state: fixed, remains, moved, rejected, accepted for now, not seen. **What was rejected with a reason is not raised again** unless the reason no longer holds, there is new evidence or somebody can be harmed. Details: `references/deep-review.md`, part 5.
6. Save a run summary where the project already keeps such notes or the run is scheduled, otherwise offer it (for example `runs/<date>-<feature>.md`): scope, skills run, each finding with number, cause, state, decision and its reason.

## Overall report template
```
# Consolidated review – <feature> – <date>
Channel · Industry · Stage · Market · Skills run: <list> · Skills skipped and why
Summary: Critical <n> · Major <n> · Minor <n> · To verify <n>
## The direction: keep · change one part · think again, and why (deep only)
## What lies behind it (cause, layer, findings, for and against, how sure, cheapest check)
## Improvements in order (safety and legal first; at most 5; change at the cause, what it resolves, quick repair)
## Findings by screen (standard table)
## What works well
## Against the previous run (if any)
## Not judged, and to verify with real people / legal
## Proposed file convention improvements so the next run is more automatic
```

## When run on a schedule
Standard mode, no questions; use the configuration saved in the project (file key, pages, channel, industry, market, guideline). Notify only when there is a new Critical or the defect count has risen since the last run.

---

## File: `references/deep-review.md`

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

**What first:** harm, loss and blocked tasks at once, by a quick repair if need be. Then the cause that resolves most for people in the main task at a bearable cost. A large change that rests on a guess gets its check first. For a long list: `xnm-prioritization`.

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
| # | Change at the cause | Resolves | Remains | Costs, could break | Quick repair |
```
Causes get letters (A, B, C); findings keep their numbers and their rows in the findings table. A short answer needs two or three sentences: this lies behind most of it, this shows it, this I would change first, this I would check before.

**Sources:** the five planes: Jesse James Garrett, *The Elements of User Experience* (2nd edition 2010); the layers "system" and "organisation" are added. Limits of asking "why" five times: Alan J. Card, "The problem with '5 whys'", BMJ Quality & Safety 26 (2017), written about health care. Rival explanations and looking for what speaks against them: Richards J. Heuer, *Psychology of Intelligence Analysis* (1999). In a test the full method showed mixed results against bias (Dhami, Belton and Mandel, Applied Cognitive Psychology, 2019), so only its questions are used here, without scores.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
