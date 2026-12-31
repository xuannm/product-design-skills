# xnm-social-content-review

> Review an organisation's social media presence and posts as part of the customer experience. Use on a set of posts, a profile or a content plan. Not for paid-media performance, and not for writing the posts (xnm-ux-writing).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Social Content Review

Use when social channels are where people meet the organisation, ask for help or start a task. The review treats posts and replies as interface: can people understand, act and get help.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-social-content-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The profiles and a sample of recent posts, replies and direct-message flows (screenshots or links), per platform.
- The purpose of each channel and who answers messages.
- Brand voice guide if any.

## Checks
| Code | Check | Level |
|---|---|---|
| SOC-01 | Each profile says who this is, what the channel is for, and when and how questions are answered | M |
| SOC-02 | The profile links to the right place for the top tasks, not only the home page | m |
| SOC-03 | A post makes one point; the message is in the first line or the first seconds | m |
| SOC-04 | Format fits the platform (ratio, length, text overlay within safe areas) and is not a crop of something made for another channel | m |
| SOC-05 | Images have alternative text; text in images is repeated in the post | M |
| SOC-06 | Videos have accurate captions and make sense without sound | M |
| SOC-07 | Hashtags use capital letters at word starts so screen readers can read them; emoji are few and not used as bullets | m |
| SOC-08 | Links lead to a page that continues the post's promise on a phone, without a sign-in wall first | M |
| SOC-09 | Questions and complaints get a human answer within the response time the channel promises (state the sample period, the service hours and the promised time; with no timestamps or no promise, report it as To verify); an acknowledgement is counted apart from a resolution; the person is not asked to repeat everything in another channel | M |
| SOC-10 | Personal or account details are never requested or answered in public replies | C |
| SOC-11 | The voice is consistent with the product and adapts in tone to complaints and bad news | m |
| SOC-12 | Advertising, sponsorship and endorsements are labelled as the platform and market require | M |
| SOC-13 | Claims in posts match the product and the terms | M |
| SOC-14 | Content does not rely on trends or humour that exclude or mock a group | M |
| SOC-15 | Important service information is also available outside social media | M |

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- Judge only the sample provided; say how it was chosen and what period it covers.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Accessibility | "Add alt text." | "Post of 3 May: opening hours exist only as text inside the image; no alternative text, not repeated in the caption (SOC-05)." |
| Service | "Slow replies." | "A customer is asked to post their order number and address in public (SOC-10)." |
| Link | "Bad landing page." | "The post promises the winter timetable; the link opens the home page (SOC-08)." |
| Sample | "Their social media is weak." | "Twelve posts from April on two platforms were reviewed; chosen by the client." |
| Disclosure | "Looks like an ad." | "A paid partnership is not labelled: risk under advertising rules, to confirm (SOC-12)." |

## Output
```
# Social content review – <scope> – <date>
Source · What was checked · What could not be judged
Summary: C · M · m
## Top issues
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works (keep)
## To verify
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
