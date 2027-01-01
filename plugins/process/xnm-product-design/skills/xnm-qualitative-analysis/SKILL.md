---
name: xnm-qualitative-analysis
description: "Turn raw qualitative data (interview notes, transcripts, diary entries, observations, open answers, tickets) into themes and findings with their evidence. Use after data collection: to prepare a transcript, find patterns or pain points, code or group observations, make a code book, or find the evidence behind a statement. Not for collecting the data (xnm-user-interviews, xnm-diary-study), numbers (xnm-ux-statistics), joining several studies (xnm-research-synthesis), judging finished conclusions (xnm-research-review) or shaping findings for an audience (xnm-findings-presentation)."
user-invocable: false
---

# Qualitative Analysis

Any capable reader finds the big themes. This skill is for what gets lost on the way: who may be counted, what somebody took back, the condition only one person mentioned, and words that say less than the headline.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-qualitative-analysis.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The data, with a source ID on every item (participant, date, channel). Without IDs, number the items and say so; never make up a person, a date or a segment.
- The question or the decision. None given: work with "what stands in people's way" and say it in half a sentence.
- Whether the data holds personal data that must be removed first.

## Process
Do steps 1 to 4 for yourself. Show them only when somebody asked for a code book, a matrix or a report to work from.

Raw transcripts with names, or recordings: `references/transcripts.md` first, **before a raw file is opened**.

1. **Who and what is this?** For each source: who is speaking, do they belong to the group in question, do they tell their own experience or what they heard, when, which version, and how did they get in (friends of the team, volunteers, people who complained)? Set apart whoever is outside the group. One person in two sources is one person; the same complaint copied into three tickets is one piece of evidence.
2. **Read each source to the end** before grouping. People correct themselves late. Note for each:
   - what they **did** last time against what they say they do or would do;
   - a statement they **take back, soften or contradict**, in words or in their own numbers. Neither the later nor the more concrete one wins by itself. Report both, and look for what lies between them: a real case remembered, a question misunderstood, another situation meant, or pressure, a hint, tiredness or politeness towards the interviewer. Then weigh each against what the person did and what their records show. One reading is chosen only when the material shows why, and the reason is given; otherwise both stand and the point is open;
   - what the interviewer had **put into their mouth**. An answer to a leading question is marked as led and carries no theme alone;
   - what **weighs most for this person**, by what they say or what it cost them (nights, money, giving up), also if few share it;
   - **conditions**: place, device, network, money, body, language, other people. One mention is enough to break a solution.
3. **Code and group.** Short labels for what is said, then groups that belong together by meaning, not by shared words. Which kind of coding fits, the code book and how it is revised: `references/coding.md`. If a wrong reading would be costly or the result will be disputed, a second person reads part of it alone and the differences are talked through: `references/two-readers.md`. A theme is one idea that several passages share. It is a statement, not a topic and not one of the interview questions turned into a heading: "what people said about delivery" is a drawer, not a theme. Two ideas in one drawer are two themes.
4. **Turn against your own themes.** For each: who says the opposite, who is silent on it, what else would explain it, what does not fit anywhere. Look whether the first or the longest interviews carry most of them, and read the others once more for what does not fit. Recount every "n of N participants" code by code. Recalculate every number in the material that carries a claim.
5. **Write** the answer. For each theme: the statement, who supports it by ID, one or two quotations, what speaks against it, what it means for the design. Say beside the most frequent theme which one weighs most for those it hits, with their names. Then what one or two people said that matters all the same, then what the material cannot answer.
6. **Check before sending.** Each quotation stands word for word in the source; each person named behind a claim said exactly this and not something near it; nobody from step 1 slipped back into a count; the conditions of step 2 are in the answer where they touch a recommendation. Then back from the sources, person by person: what weighed most for them, what they took back, what their own record contradicts. It is in the answer, in half a line if need be, or left out on purpose because it changes nothing. For files, `python scripts/evidence_check.py answer.md --sources <folder>` finds quotations that stand nowhere and people that do not exist.

## Rules
| Code | Rule |
|---|---|
| QA-01 | Every theme is traceable to rows of data. A theme that one participant carries is labelled as a single observation, however many sessions or sources it appears in |
| QA-02 | Support is counted in **participants**: "5 of 8 participants", with their codes, never as a percentage of a small sample. Sources, sessions and events are other units with other questions; each figure names its unit, and passages are never counted as support. The four are defined in `references/evidence-record.md` |
| QA-03 | Quotations are verbatim and attributed to a source ID; none is composed or tidied into a different meaning. A paraphrase has no quotation marks |
| QA-04 | Contradicting evidence is reported with the theme, also when one person contradicts himself, or when what is said does not fit the figures, lists or records of the same person |
| QA-05 | What people said is kept apart from what they were seen doing |
| QA-06 | Nothing is generalised beyond those studied |
| QA-07 | Interpretation is marked as such |
| QA-08 | Frequency is not importance. A need of one person that concerns access, exclusion, privacy, safety, money or harm is reported in the main part |
| QA-09 | A quotation in another language stands in the original, with a translation marked as such |
| QA-10 | An ambiguous sentence, or a changed answer whose reason is not known, is reported with its readings, not with the one that suits. In a count, such a person stands apart as unclear |
| QA-11 | Saturation is claimed only when the sampling and the order of the sessions show it (`references/coding.md`) |
| QA-12 | A cause is stated only as what the person said it was, or as a possible explanation beside others |

## How much to show
| Asked | Give |
|---|---|
| "What are the main problems?", "group these" | Three to five themes with people and one quotation each, what speaks against them, what is open. No method, no code book |
| "Analyse these interviews" | The answer to the question first, then the themes, single voices that matter, how sure one can be |
| A report, a code book, a matrix, something others go on with | The template below, with the parts of `references/evidence-record.md` that are asked for |
| "What supports this statement?" | The passages for, the passages against, who is silent, and a verdict: supported, partly, not supported, cannot be told |

If the material does not carry the answer that was asked for, say so in the first line with every reason that counts (how few, how they were chosen, who does not belong, what was taken back), say what it does carry, and name the smallest thing that would close the gap.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Theme as a topic | "Notifications" | "People turn notifications off after a week because most are not about their own orders." (5 of 8 participants: P1, P2, P4, P6, P7; P3 said the opposite) |
| Claim spread too wide | "P1, P2 and P3 say it would not help" when only P1 said so | Each person with what this person said; the rest is your inference, and says so |
| Taken back | "P5 wants reminders." | "P5 asks for reminders first and withdraws it after telling how one went to the wrong family." |
| One voice | Left out because it is one | "Only P6 has no signal where she works. The proposed solution fails there." |

When the result carries a decision, say in one sentence that somebody who attended the sessions should check the themes: a transcript holds no voice, face or silence.

## Output
```
# Analysis – <study> – <date>
Data: <n> participants (who is counted, who is set apart and why), <n> sessions, <n> sources, <n> pieces of evidence · Question
## Answer
## Themes (statement, support n of N participants with IDs, quotations, what speaks against it, implication)
## Single voices that matter
## What did not fit
## How sure, and what the material cannot answer
## Code book and evidence register (when wanted)
```

**Sources:** steps from reading to themes: Maria Rosala, "Analyze Qualitative Data: Thematic Analysis", Nielsen Norman Group (2022); Virginia Braun and Victoria Clarke for reflexive analysis (`references/coding.md`). The four counting units are our own convention.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
