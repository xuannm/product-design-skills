# xnm-findings-presentation

> Present research or review results, as slides or a report that leads to a decision. Use after analysis, when results must persuade a team or stakeholders. Not for the analysis itself (xnm-qualitative-analysis or xnm-ux-statistics), a strategy shown as a website with prototypes (xnm-presentation-website), and not for pushing findings into Figma, Excel or Jira (xnm-review-publisher).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Findings Presentation

Use when findings exist and must change what people do. A report that lists everything observed rarely does. This skill shapes the material around the audience's decision and keeps every claim tied to its evidence.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-findings-presentation.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The findings, with their evidence (quotes, clips, numbers, screenshots) and method.
- The audience: who they are, what they already believe, what they must decide, how much time they will give.
- The format wanted and where it will be shown.

## Process
1. **Audience and ask.** One sentence: "After this, <who> will <decide or do what>." If a finding looks weaker than the decision needs, check it first with `xnm-research-review`.
2. **Main message.** The answer in two sentences, stated first. If it cannot be written, the analysis is not finished.
3. **Select by the decision, not by the message.** Ask of each finding: if it were different, would the decision change, or how it is carried out? Yes: it belongs in the main part, **also when it speaks against the message**. No: appendix, however well it fits. Usually three to five, more if that many decide. For every option on the table show the strongest evidence for it and against it; if nothing speaks against the recommended one, say where you looked. Order by weight for the decision, not by the order of the study.
   Then read the message again. If a selected finding does not agree with it, the message is changed or limited ("for returning customers"), not the selection.
4. **Build each point:** the claim as a full sentence (it becomes the headline), the evidence (a quote, a clip, a number with its base, a screenshot), what it means, and the recommendation.
5. **Storyline.** Context and question, what was done (short), the main message, the findings that decide with what speaks against them, recommendations, next steps. Use a real participant's journey to carry the findings where it helps, without altering what happened.
6. **Recommendations:** specific, ranked, each with an owner and a suggested next step; separate quick fixes from larger questions.
7. **Limits.** Who was studied and who was not, what the method cannot show, and for each finding how sure it is, with the levels of `xnm-research-review`.
8. **Format:** the HTML report above, which people read by themselves and which can be shown in a meeting; short clips where seeing is believing. A deck (one message per slide, headline states the point), Word or Figma when the user asks for it, built where such a tool is connected (in Figma as pages, in the one look of `document-pages.md` of `xnm-figma-production`, main text about 20 for a report and 32 for a projected deck, a chart or picture before a table: `document-pages.md` in the references of `xnm-figma-production`, opened before the first page; otherwise deliver the outline and content.
9. **Prepare the session:** the likely objections and the evidence that answers each; what to ask of the audience at the end.
10. **Afterwards:** write down what was decided, by whom and on which findings (`xnm-design-decision-record`), and what was put off. If an insight others will use again carries it, add what you expect to see after the release.

## Rules
| Code | Rule |
|---|---|
| PRES-01 | Every claim on a slide can be traced to evidence in the source material |
| PRES-02 | Quotes are verbatim and anonymised; clips are used only as consented |
| PRES-03 | Numbers carry their base ("5 of 8 participants"); small samples are not shown as percentages |
| PRES-04 | Findings, interpretations and recommendations are visibly distinct |
| PRES-05 | Findings are chosen by their bearing on the decision. Counter-evidence that could change it stands in the main part, beside the claim it limits, and not only in the appendix or under limits |
| PRES-06 | Nothing is dramatised or invented to make the story stronger |
| PRES-07 | Charts follow the data honestly: axes from zero where bars are used, no decoration that distorts |
| PRES-08 | How sure a finding is, is said in words with the reason. It is kept apart from how serious or how frequent it is |
| PRES-09 | A finding about a screen shows the screen, before and after where both exist, with the place marked. Captions and titles name the thing, never only a code or the number of a finding |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Slide title | "Onboarding findings" | "New users give up at the address step because they do not know why it is asked." |
| Opening | Method, timeline, participant table | The answer in two sentences, then the evidence |
| Evidence | "Users were confused." | A 20-second clip or a verbatim quote with its participant ID, and "5 of 8" |
| Selection | The four findings that fit "launch it"; the two that do not are on page 31 | The five that could change the decision: three for launching, two against, and what would have to be true for each side |
| Volume | All 34 findings in order of discovery | The few that decide; the rest in an appendix, named in one line |
| Recommendation | "Consider improving the form." | "Explain why the address is needed, on the field. Owner: onboarding squad. Check: drop-off at that step." |
| Limits | Left out | "Eight participants, all existing customers; this does not tell us about people who never signed up." |

## Output
```
# <Title that states the main message>
## Audience and ask
## Main message
## Outline: per section or slide: headline (the claim), evidence, what speaks against it, so what, recommendation
## What would change the decision (evidence for and against each option)
## Recommendations (ranked, owner, next step)
## Method and limits
## Appendix: full findings list
## Session plan: objections and answers, the decision to request
```

**Sources:** answer first, then what carries it, follows Barbara Minto, *The Pyramid Principle*. Choosing findings by the decision, with what speaks against it beside them, is our own rule.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
