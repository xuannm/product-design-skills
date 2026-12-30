# xnm-social-content-review

> Review an organisation's social media presence and posts as part of the customer experience. Use on a set of posts, a profile or a content plan. Not for paid-media performance, and not for writing the posts (use xnm-ux-writing).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Social Content Review

Use when social channels are where people meet the organisation, ask for help or start a task. The review treats posts and replies as interface: can people understand, act and get help.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-social-content-review.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
