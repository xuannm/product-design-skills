# xnm-diary-study

> Plan and analyse a diary study. Use when behaviour unfolds over time or in places a researcher cannot be: habits, long purchases, learning a product. Not for a single-session question (use xnm-user-interviews or xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Diary Study

Use when the experience happens over time and in the person's own setting, so that one session would miss it and memory would distort it.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-diary-study.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The research goal and the activity or experience to follow.
- How long the experience takes and how often it occurs.
- Participants available, incentive budget, and the tool for logging (a form, a messaging app, a dedicated tool).

## Process
1. **Method check.** Confirm that the behaviour repeats or develops over the study period. If not, propose another method.
2. **Logging design.** Choose how entries are triggered: when the event happens, at fixed intervals (for example each evening), or when prompted by a signal. Keep each entry to the few questions that are essential, since every question lowers completion; allow a photo or screenshot in place of typing.
3. **Length.** Long enough to see the full cycle of the behaviour, short enough that people keep logging. State the choice and the trade-off.
4. **Recruit** more participants than needed, expecting some to drop out, and screen for people who will write.
5. **Pre-study brief.** A short call or message: what to log, how, an example of a good entry, how to get help, how privacy is protected.
6. **Logging period.** Read entries as they arrive, thank people, ask for detail where an entry is thin, and remind those who go quiet. A period with no entry has three possible meanings: nothing happened, the participant forgot, or unknown. Ask at each check-in which it was and record it; never read the number of entries as the number of times the thing happened.
7. **Post-study interview.** Walk through each participant's entries to get the reasons and context behind them.
8. **Analysis** of entries and interview notes in `xnm-qualitative-analysis`; build a timeline per participant and compare. Count participants, not entries: ten entries of one person are one person.

## Watch for
- Logging changes behaviour: people do more, or differently, because they are being studied. Say so in the findings.
- Incentives tied to the number of entries invite invented entries; tie them to taking part.
- Entries that expose other people's personal data; tell participants what not to capture.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Prompt | "How was your day with the app?" | "Each time you sort your recycling this week, note what you were unsure about and what you did. A photo helps." |
| Trigger | Log "whenever you remember" | Log right after the event, plus one fixed evening reminder for days with nothing to report |
| Entry form | Ten open questions per entry | Three fields that take under two minutes: what happened, what you did, how it went (one scale) |
| Length | Four weeks for a weekly habit, with no check-ins | Long enough to see the behaviour several times; a mid-point call to keep people going |
| Analysis claim | "Users cook more at weekends." | "7 of 9 participants logged more entries on Saturday and Sunday; entries are self-reported and two people stopped after day 5." |

## Output
```
# Diary study – <topic> – <date>
## Goal and why a diary study
## Participants, screener, incentives, expected drop-out
## Logging design: trigger, entry form, duration
## Briefing script and example entry
## Monitoring plan and reminder messages
## Post-study interview guide
## Analysis plan
## Findings (only when entries are provided): timelines, themes, limits
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
