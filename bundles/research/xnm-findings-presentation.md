# xnm-findings-presentation

> Turn research or review results into a presentation or report that leads to a decision. Use after analysis, when results must persuade a team or stakeholders. Not for the analysis itself (use xnm-qualitative-analysis or xnm-ux-statistics), and not for pushing findings into Figma, Excel or Jira (use xnm-review-publisher).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Findings Presentation

Use when findings exist and must change what people do. A report that lists everything observed rarely does. This skill shapes the material around the audience's decision and keeps every claim tied to its evidence.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-findings-presentation.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The findings, with their evidence (quotes, clips, numbers, screenshots) and method.
- The audience: who they are, what they already believe, what they must decide, how much time they will give.
- The format wanted and where it will be shown.

## Process
1. **Audience and ask.** One sentence: "After this, <who> will <decide or do what>." If a finding looks weaker than the decision needs, check it first with `xnm-research-review`.
2. **Main message.** The answer in two sentences, stated first. If it cannot be written, the analysis is not finished.
3. **Select.** Three to five key findings that support the message; the rest go to an appendix. Order by importance to the decision, not by the order of the study.
4. **Build each point:** the claim as a full sentence (it becomes the headline), the evidence (a quote, a clip, a number with its base, a screenshot), what it means, and the recommendation.
5. **Storyline.** Context and question, what was done (short), the main message, the findings, recommendations, next steps. Use a real participant's journey to carry the findings where it helps, without altering what happened.
6. **Recommendations:** specific, ranked, each with an owner and a suggested next step; separate quick fixes from larger questions.
7. **Limits.** Who was studied and who was not, what the method cannot show, confidence per finding.
8. **Format:** a one-page summary for decision-makers; a deck for a meeting (one message per slide, headline states the point); a written report for the record; short clips where seeing is believing. Where a slide or document tool is connected and the user agrees, build it there; otherwise deliver the outline and content.
9. **Prepare the session:** the likely objections and the evidence that answers each; what to ask of the audience at the end.

## Rules
| Code | Rule |
|---|---|
| PRES-01 | Every claim on a slide can be traced to evidence in the source material |
| PRES-02 | Quotes are verbatim and anonymised; clips are used only as consented |
| PRES-03 | Numbers carry their base ("5 of 8 participants"); small samples are not shown as percentages |
| PRES-04 | Findings, interpretations and recommendations are visibly distinct |
| PRES-05 | Findings that go against the team's hopes are included |
| PRES-06 | Nothing is dramatised or invented to make the story stronger |
| PRES-08 | How sure a finding is, is said in words with the reason. It is kept apart from how serious or how frequent it is |
| PRES-07 | Charts follow the data honestly: axes from zero where bars are used, no decoration that distorts |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Slide title | "Onboarding findings" | "New users give up at the address step because they do not know why it is asked." |
| Opening | Method, timeline, participant table | The answer in two sentences, then the evidence |
| Evidence | "Users were confused." | A 20-second clip or a verbatim quote with its participant ID, and "5 of 8" |
| Volume | All 34 findings in order of discovery | The three to five that decide the question; the rest in an appendix |
| Recommendation | "Consider improving the form." | "Explain why the address is needed, on the field. Owner: onboarding squad. Check: drop-off at that step." |
| Limits | Left out | "Eight participants, all existing customers; this does not tell us about people who never signed up." |

## Output
```
# <Title that states the main message>
## Audience and ask
## Main message
## Outline: per section or slide: headline (the claim), evidence, so what, recommendation
## Recommendations (ranked, owner, next step)
## Method and limits
## Appendix: full findings list
## Session plan: objections and answers, the decision to request
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
