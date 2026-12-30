# xnm-social-content-review

> Review an organisation's social media presence and posts as part of the customer experience. Use on a set of posts, a profile or a content plan. Not for paid-media performance, and not for writing the posts (use xnm-ux-writing).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Social Content Review

Use when social channels are where people meet the organisation, ask for help or start a task. The review treats posts and replies as interface: can people understand, act and get help.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-social-content-review.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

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
