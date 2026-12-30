# xnm-email-review

> Review product and marketing emails as part of the experience. Use on designs, HTML or received emails. Not for interface copy in the product (use xnm-writing-review); for consent and unsubscribe law add the privacy and legal packs.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Email Review

Use when emails carry part of a journey. An email is read in a crowded inbox, on a phone, in seconds, and often with images off: it must work under those conditions.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-email-review.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- The emails: design, HTML or forwarded samples; for a series, the trigger and timing of each.
- The purpose of each email and the single action it should lead to.
- Rendering test results if a tool is available; otherwise say rendering was not tested.

## Checks
| Code | Check | Level |
|---|---|---|
| EML-01 | Sender name is recognisable and the reply address is monitored, or the email says where to reply | M |
| EML-02 | Subject line states the content in the first words; the preview text adds to it and is not left to chance | M |
| EML-03 | The email has one main purpose. First class it: to act (one primary action, visible without scrolling on a phone), to confirm, or to inform. A receipt or a status notice may need no button: check instead that the facts a person will look up later are there (what, amount, date, reference) and that there is a way to get help if something is wrong | M |
| EML-04 | Transactional emails carry the facts the person needs in the body (what, when, amount, reference) and do not force a sign-in to see them | M |
| EML-05 | Transactional content is not buried under promotion | M |
| EML-06 | The message makes sense with images blocked; no text is locked inside images; images have text alternatives | M |
| EML-07 | Readable on a narrow screen: one column, text of body size without zooming, tap targets large enough and apart | M |
| EML-08 | Works in dark mode: logos, icons and text remain legible | m |
| EML-09 | Links say where they lead; the destination continues the task and does not drop the person on a generic page | M |
| EML-10 | Accessible: real headings, reading order, contrast, language set, layout tables marked as presentation | M |
| EML-11 | Timing and frequency fit the event; no duplicate or contradictory emails from separate systems | m |
| EML-12 | A series stops when its goal is met (the person did the thing) | m |
| EML-13 | Marketing emails have a visible unsubscribe that works in one or two steps without sign-in, and a preferences route | C |
| EML-14 | Nothing sensitive in the subject line or preview | M |
| EML-15 | Security emails avoid patterns that train people to click: they say what happened and how to check it from the product itself | M |
| EML-16 | Personalisation has a fallback; no empty or wrong names | m |
| EML-17 | A plain-text version exists and carries the same information | m |

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- Rendering findings name the client and device tested; untested clients are listed.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Subject | "Bad subject line." | "'Important information' says nothing; the refund amount and date could be in the subject (EML-02)." |
| Content | "Too many images." | "All text is inside one image: nothing is readable with images blocked or by a screen reader (EML-06)." |
| Action | "CTA unclear." | "The facts are behind 'Sign in to see details'; the email could state them (EML-04)." |
| Unsubscribe | "Hard to unsubscribe." | "Unsubscribing needs a sign-in and four steps (EML-13)." |
| Rendering | "Broken in Outlook." (not tested) | "Not tested in any client: design only." or the client and version actually tested |

## Output
```
# Email review – <scope> – <date>
Source · What was checked · What could not be judged
Summary: C · M · m
## Top issues
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works (keep)
## To verify
```
For a series, add a timeline: trigger, delay, purpose and stop condition of each email.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
