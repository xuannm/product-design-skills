# xnm-ai-experience-review

> Review the experience of an AI feature in an app or web product. Use on designs, prototypes, transcripts or a live product. Not for copy alone (use xnm-writing-review); for legal transparency duties add the legal pack.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# AI Experience Review

Use when a product talks, generates or acts through an AI model. Such features fail differently from ordinary interfaces: the output varies, can be wrong with confidence, and may take actions. The review looks at how the design sets expectations, keeps the person in control and recovers from failure.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-ai-experience-review.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- Designs, a prototype, the live product, or conversation transcripts (with personal data removed).
- What the feature is for, what it can and cannot do, which actions it may take and with what permissions.
- The system's known limits: sources it uses, how fresh they are, what it remembers.

## Process
1. State the feature's job and its limits in two sentences. If the team cannot, that is the first finding.
2. Walk the main tasks, then the awkward ones: an out-of-scope request, an ambiguous one, a wrong answer, a refusal, a slow or failed response, an action the person did not intend.
3. Apply the checks; quote the screen or the transcript turn as evidence.
4. For agents, list every action the system can take, its reach, and whether it can be undone.

## Checks
### Expectations and entry
| Code | Check | Level |
|---|---|---|
| AIX-01 | The feature says what it is for and gives example requests; the person knows they are dealing with an AI | M |
| AIX-02 | Limits are stated where they matter: scope, freshness of knowledge, what it cannot do | M |
| AIX-03 | The empty state invites a first request; a blank box alone is not enough | m |
| AIX-04 | AI is used where it helps the task, not as a detour around a simpler control | m |

### Input
| Code | Check | Level |
|---|---|---|
| AIX-05 | Long or structured input is supported: editing, attachments, re-use of a previous prompt | m |
| AIX-06 | An ambiguous request leads to a clarifying question or stated assumptions, not a silent guess | M |
| AIX-07 | Context the system uses (page, selection, files, history) is visible and can be removed | M |

### Output
| Code | Check | Level |
|---|---|---|
| AIX-08 | Progress is shown while generating; the person can stop it | M |
| AIX-09 | Output is easy to scan, copy, edit, regenerate and compare with the previous version | m |
| AIX-10 | Sources are shown for factual claims where the system has them, and lead to the passage | M |
| AIX-11 | Uncertainty is expressed in words the person can act on; no false precision, no human-like claims of feeling or certainty | M |
| AIX-12 | Generated content is marked as such where it will be shared or published | M |

### Errors and limits
| Code | Check | Level |
|---|---|---|
| AIX-13 | A wrong answer can be reported and corrected in place; the correction is used | M |
| AIX-14 | A refusal says what it cannot do and offers a route; it does not lecture | m |
| AIX-15 | Failure, timeout and rate limits have their own states and keep the person's input | M |
| AIX-16 | For high-stakes topics the design points to a qualified human or source and does not present output as advice | C |

### Actions (agents)
| Code | Check | Level |
|---|---|---|
| AIX-17 | Before an action that sends, pays, deletes, publishes or changes settings, the system shows exactly what it will do and waits for a yes | C |
| AIX-18 | Permissions are granted per scope and can be revoked; the default is the narrowest | C |
| AIX-19 | A running task shows its steps, can be paused or stopped, and reports the real result, including partial failure | M |
| AIX-20 | Actions can be undone where the system allows; where not, the person is told before | C |
| AIX-21 | Instructions found inside content (a page, a file, an email) are never followed as if the person gave them; the design shows where an instruction came from | C |

### Memory, privacy and trust
| Code | Check | Level |
|---|---|---|
| AIX-22 | What is remembered is visible, editable and can be switched off | M |
| AIX-23 | The person is told whether their content is used to improve the system and can choose | M |
| AIX-24 | A route to a human exists where the product offers support | M |
| AIX-25 | The persona does not encourage dependence, flattery or emotional pressure; extra care where users may be young or vulnerable | M |

Guesses that show, suggest or act without writing text ("for you", next action, automatic): `adaptive.md` in the references of `xnm-interaction-flow-design`. Judge the rate of wrong guesses together with what one wrong guess does.

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- Judge the design, not the model: an occasional wrong answer is expected; having no way to notice and recover is the finding.
- Do not run tests that put real data or real actions at risk; use test accounts.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Blaming the model | "The assistant gave a wrong answer." | "A wrong answer cannot be reported or corrected, and no source is shown to check it (AIX-10, AIX-13)." |
| Action | "It does things by itself." | "'Cancel my order' is executed with no summary of which order and no confirmation (AIX-17)." |
| Expectation | "Users don't know what to ask." | "The entry is an empty box labelled 'Ask anything'; no scope, no examples (AIX-01, AIX-03)." |
| Injected instruction | "Security issue." | "A line inside an attached file was carried out as if the user had asked (AIX-21)." |
| Fix | "Make it smarter." | "Before sending, show the recipients and the text, and wait for a yes." |

## Output
```
# AI experience review – <scope> – <date>
Source · What was checked · What could not be judged
Summary: C · M · m
## Top issues
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works (keep)
## To verify
```
Add for agents: a table of actions (action, reach, confirmation, undo).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
