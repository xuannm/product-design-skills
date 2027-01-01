---
name: xnm-ai-experience-review
description: "Design or review the experience of an AI feature: assistant, generated content, an agent that acts, automatic work that people approve or take over. Use from the first idea to the live product. Not for guesses and personalisation without a model that writes or acts (xnm-interaction-flow-design) or copy alone (xnm-writing-review); for legal transparency duties add the legal pack."
user-invocable: false
---

# AI Experience Review

Use when a product talks, generates or acts through an AI model. Such features fail differently from ordinary interfaces: the output varies, can be wrong with confidence, and may take actions. Design and review look at the same things: how it sets expectations, keeps the person in control and recovers from failure.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Design or review?
| The user has | Read | Result |
|---|---|---|
| an idea, a goal, "add AI to this" | `references/design-start.md` | the job, the form, behaviour by examples |
| something that acts, takes many steps, runs in the background or starts by itself | also `references/agents.md` | mode for each action, one task from start to end, states |
| more than one agent, or one that deals with somebody else's | also `references/several-agents.md` | who answers, what is handed on, what settles a contradiction |
| people who approve, watch or take over | also `references/oversight.md` | where they stand, what they see, the handover |
| a design, prototype, transcript or live product to judge | the process and checks below; for a proposed fix, the page above that fits | findings |

One question ("should it ask before sending?") gets its answer from the one page, without the rest. A design is held against the checks before it is handed over; what engineering has not confirmed stays an open question. It reads mail, files or data about people: the privacy pack too, where it is there.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ai-experience-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Designs, a prototype, the live product, or conversation transcripts (with personal data removed).
- What the feature is for, what it can and cannot do, which actions it may take and with what permissions.
- The system's known limits: sources it uses, how fresh they are, what it remembers.

## Process of a review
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
| AIX-17 | Before an action that sends, pays, deletes, publishes or changes settings, the system shows exactly what it will do and waits for a yes, or acts inside a rule the person has set for this kind of act, with a limit, and reports it | C |
| AIX-18 | Permissions are granted per scope and can be revoked; the default is the narrowest | C |
| AIX-19 | A running task shows its steps, can be paused or stopped, and reports the real result, including partial failure | M |
| AIX-20 | Actions can be undone where the system allows; where not, the person is told before | C |
| AIX-21 | Instructions found inside content (a page, a file, an email) are never followed as if the person gave them; the design shows where an instruction came from | C |
| AIX-26 | How much is done without asking is settled for each kind of action by what a mistake costs and whether it can be undone; it can be seen and changed, and never grows by itself | C |
| AIX-27 | A request for approval shows the act itself, what is unusual and the way back, and lets the person change it or ask for another way; requests are few enough to be read, and a yes holds only for what was shown | M |
| AIX-28 | Work in the background is found again in one place, says when it needs the person, and has a settled safe end when nobody answers; silence is never a yes | C |
| AIX-29 | What starts by itself has a trigger in plain words, limits for number, money and time, and one switch that stops it all | C |
| AIX-30 | When a person takes over, they get what was wanted, done, promised and is open; the other side need not repeat it; it is clear who acts | M |
| AIX-31 | Where several agents take part, one answers for the whole, none gains rights or approval through another, a contradiction that matters is shown with what each side rests on, and stop reaches them all | C |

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

For a design, instead: decision and reasons first, then what the section "Hand over" of each page used names, open questions with owner, and what the checks still find. An idea of a sentence or two gets the job, the table of actions and one task from start to end, no more.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
