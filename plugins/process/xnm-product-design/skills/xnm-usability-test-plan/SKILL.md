---
name: xnm-usability-test-plan
description: "Plan and analyse a usability test with real participants, either qualitative (find problems) or quantitative (measure against targets). Use when a design, prototype or product exists to test. Not for needs with no design (use xnm-user-interviews), live variants at scale (use xnm-ab-test-plan), a category structure (use xnm-tree-testing) expert inspection (use xnm-cognitive-walkthrough-goms or xnm-heuristic-evaluation) or checking that the prototype is ready (use xnm-prototype-test-readiness)."
---

# Usability Test Plan

Use when real people must show what an expert review can only estimate: plan a usability test, write its tasks and script, or analyse the data from one.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-usability-test-plan.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The goal of the test and the decision it must support.
- What will be tested: prototype, staging build or product, and which screens or tasks (start with items an audit rated Critical or Major).
- Means available: lab, remote tool, the place of use, recording.
- Time, and how many participants can be recruited from which user groups.

## Step 1: Choose the mode
The two modes answer different questions and cannot share a sample size, a protocol or a report. Decide first, and say which one the plan is.

| | Qualitative (find and fix) | Quantitative (measure) |
|---|---|---|
| Question | What goes wrong, where, and why? | How well does it perform, against a target or a previous version? |
| When | During design, as often as possible | Before release, for a benchmark, or to compare versions |
| Participants | A handful per distinct user group (often about 5; more when people or paths differ widely or a missed fault is costly), in rounds: test, fix, test again | Enough for the precision needed: roughly 20 for a coarse estimate, 40 or more for a benchmark. Work it out with `xnm-ux-statistics` |
| Protocol | Moderated, think-aloud, the moderator may probe | Identical for everyone, no think-aloud and no probing during tasks (both change time and success) |
| Tasks | May be adapted between sessions when a problem is already understood | Fixed wording, fixed order or counterbalanced, fixed success rule |
| Output | A list of problems with severity, evidence and counts such as "4 of 6" | Success rate, time, errors and ratings, each with a confidence interval |
| Not allowed | Percentages, averages, pass or fail verdicts, "users prefer" | Conclusions from a handful of people; reporting a point estimate without its interval |
| Pass criteria | None. Agree instead what counts as a blocking problem | Yes, written before the test, each with its source |

If the request mixes the two ("test with five users and tell me the success rate"), explain the conflict and offer the mode that fits the decision. Five people can show that a problem exists; they cannot show how common it is.

Whether an idea is understood and matters, and how to compare concepts fairly: `concept-test.md` in the references of `xnm-discovery-plan`. Getting through a prototype does not show that anybody wants it. Other methods for other questions: first-click test or `xnm-tree-testing` for findability before visual design is final; an unmoderated remote test for scale in real conditions (quantitative mode); `xnm-ab-test-plan` for live variants.

## Step 2: Replace the goal with research questions
A test cannot prove that a design is good; it can answer questions about it. A goal such as "prove that it is intuitive", "validate the design" or "show that users like it" is never carried into the plan, not even reworded as one general aim ("find where people struggle"). Do this before writing any task:

1. Quote the goal as it was given and say why a test cannot reach it.
2. Name the decision that depends on the result, and who takes it.
3. Write two to five research questions. Each one is a question, names the user group and the situation, and can be answered by watching what people do. Each can also turn out badly for the design.
4. Link every task to at least one question. A task without a question is dropped; a question without a task gets one or is moved to another method.

| Given goal | Research questions |
|---|---|
| "Prove that the new booking page is intuitive" | 1. Do first-time customers find a free slot without help, and where do they look first? 2. What do they expect to happen after choosing a slot? 3. At which step do they stop, and what stops them? |
| "Validate the redesign of the filter" | 1. Which filters do people try to use for the item they have in mind? 2. Do they notice that a filter is still active when the list is empty? |

## Step 3: Plan
```
# Test plan – <feature> – <date> – Mode: <qualitative | quantitative>
1. The goal as given, the decision it must support, and the research questions that replace it (Q1, Q2 …)
2. Scope: screens, version, what is real and what is faked in the prototype
3. Mode and method, with the reason; environment (lab / remote / place of use)
4. Participants: user groups, number per group, screening criteria, exclusions, incentive
5. Tasks: | ID | Scenario as read to the participant | Start point | Success means | Stop rule | Research question | Linked audit finding |
6. What is recorded
   Qualitative: observations, quotes, where each participant struggled, assists given
   Quantitative: success (binary, by the written rule), time on task, errors, a post-task rating, a post-test questionnaire
7. Qualitative: what counts as a blocking problem · Quantitative: pass criteria with the source of each threshold
8. Session procedure and moderator script
9. Pilot session: date, who, what will be checked
10. Safety and ethics: consent, the right to stop, care with vulnerable participants, no real money or real data at risk
11. Data and privacy: recording, storage, anonymisation, deletion date
12. Schedule, roles (moderator, note-taker, observers), equipment
```
Read `references/tasks-and-moderating.md` before writing the tasks and the script: it holds the rules for scenarios that do not lead, the think-aloud instructions, the neutral prompts, and the pilot checklist. Add a note-taking form (Excel) if the user needs one.

## Step 4: Pilot
Run one full session before the real ones, with someone outside the team. The pilot tests the test, not the design. Fix the tasks, the prototype and the timing, and leave the pilot's data out of the results. Never skip it: a task that leads, a broken prototype path or a session that overruns wastes every session after it.

## Step 5: Analyse
Check the data first (missing sessions, device faults, tasks the moderator helped with) and report it before any result.

**Qualitative**
1. List every observation per participant and task; merge observations that are the same problem.
2. For each problem: where it happens, what participants did and said, how many met it ("4 of 6"), and the likely cause.
3. Rate severity from three questions: how many met it, how badly it hurt (failed the task, lost time, mild irritation), and whether people recover once they have seen it. Use Critical / Major / Minor.
4. Report problems in order of severity, with a recommendation each, and what worked well. No percentages and no averages.

**Quantitative**
1. Compute each measure per task with `xnm-ux-statistics`: success rate and its confidence interval, time as a geometric mean or median with its interval, ratings as a mean with its interval.
2. Compare with the criteria written in the plan. A task passes only when the interval, not just the point estimate, clears the threshold; otherwise the result is "not shown".
3. Charts: success and time per task with the interval and the threshold line.
4. Explain numbers with observations where they exist, without mixing in the qualitative sample.

**Both**
- Tie the results back to the audit findings: confirmed, not confirmed, or new; update severity.
- State the limits: who was tested and who was not, the setting, what the prototype could not show.
- Never state that a design "meets" a standard when the method, the number of participants or the conditions do not follow that standard's procedure; write "indicative result".

## Report
```
# Usability test – <feature> – <date> – Mode: <qualitative | quantitative>
## Decision this supports · What was tested · Who took part (groups, n)
## Data quality
## Qualitative: Problems | # | Severity | Task and screen | What happened | Met by (n of N) | Quote | Recommendation |
## Quantitative: Results per task | Task | n | Success (rate, interval) | Time (estimate, interval) | Rating | Criterion | Verdict |
## What worked well
## Limits of this study
## Next step (fix and retest, or measure with a larger sample)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
