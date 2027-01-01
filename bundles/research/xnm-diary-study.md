# xnm-diary-study

> Plan and analyse a diary study. Use when behaviour unfolds over time or in places a researcher cannot be: habits, long purchases, learning a product. Not for a single-session question (xnm-user-interviews or xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Diary Study

Use when the experience happens over time and in the person's own setting, so that one session would miss it and memory would distort it.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-diary-study.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `study`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The research goal and the activity or experience to follow.
- How long the experience takes and how often it occurs.
- Participants available, incentive budget, and the tool for logging (a form, a messaging app, a dedicated tool).

## Process
1. **Method check.** Confirm that the behaviour repeats or develops over the study period. If not, propose another method.
2. **Logging design.** Choose how entries are triggered: when the event happens, at fixed intervals (for example each evening), or when prompted by a signal. Keep each entry to the few questions that are essential, since every question lowers completion; allow a photo or screenshot in place of typing.
3. **Length.** Long enough to see the full cycle of the behaviour, short enough that people keep logging. State the choice and the trade-off.
4. **Recruit** for variety, as in interviews: about 5 to 12 people who are alike, more when groups differ. Take more than needed, since some drop out, and screen for people who will keep entries. Offer speaking, photographs or a call to those for whom writing is a hurdle: `including-people.md` in the references of `xnm-discovery-plan`. In a long study pay in parts, at agreed points.
5. **Pilot** two or three days with one or two people: do they understand the prompts, does the tool work, do the entries answer the question?
6. **Pre-study brief.** A short call or message: what to log, how, an example of a good entry, how to get help, how privacy is protected.
7. **Logging period.** Read entries as they arrive, thank people, ask for detail where an entry is thin, and remind those who go quiet. A period with no entry has three possible meanings: nothing happened, the participant forgot, or unknown. Ask at each check-in which it was and record it; never read the number of entries as the number of times the thing happened.
8. **Post-study interview.** Walk through each participant's entries to get the reasons and context behind them.
9. **Analysis** of entries and interview notes in `xnm-qualitative-analysis`; build a timeline per participant and compare. Count participants, not entries: ten entries of one person are one person.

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

**Sources:** ways to trigger an entry, 5 to 12 people who are alike, pilot, pay in parts, talk at the end: Kim Flaherty, "Diary Studies", Nielsen Norman Group (2024).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
