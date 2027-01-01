# xnm-young-users-review

> Review a design used by children or teenagers. Use for products aimed at young people or likely to be used by them. Not for the law on children's data and age assurance (add the privacy and legal packs) or for planning research with minors (xnm-usability-test-plan; guardian consent is needed).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Young Users Review

Use when the audience includes people under 18. Children are not small adults: abilities change fast with age, so the review is always done for a stated age band. Their best interests come before engagement.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-young-users-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- Designs, prototype or product; the intended age band, and who else will realistically use it.
- Where it is used (home, school), on whose device, with what adult involvement.
- The business model: ads, purchases, subscriptions.

## Age bands (guides, not rules)
| Band | Typical points for design |
|---|---|
| About 3 to 5 | Cannot read: icons, voice and sound carry the meaning; large targets, simple taps, no precise gestures; an adult sets things up |
| About 6 to 8 | Beginning readers: short words, read-aloud support; take things literally; easily lost in deep structures |
| About 9 to 12 | Read and type, want to feel capable and not babyish; explore by trial and error; poor at telling ads from content |
| Teenagers | Skilled but impatient; dislike being talked down to; social features matter and carry the main risks |

## Checks
| Code | Check | Level |
|---|---|---|
| YU-01 | The design is specified for an age band and tested with that band; one design is not stretched from 5 to 15 | M |
| YU-02 | Reading level, vocabulary and amount of text suit the band; instructions are short and shown at the moment of need | M |
| YU-03 | Targets and gestures suit developing motor skills; no drag, double-tap or tiny controls for the youngest | M |
| YU-04 | Navigation is shallow and forgiving: a clear way home, undo, no penalty for exploring | M |
| YU-05 | Feedback is immediate and encouraging; errors are explained without blame | m |
| YU-06 | Sound, animation and characters support the task and can be turned off | m |
| YU-07 | Advertising is clearly separated and labelled, or absent; nothing styled as content or as part of a game | C |
| YU-08 | Purchases need an adult's confirmation; no pressure, no countdowns, no loot-box mechanics, no virtual currency that hides real cost | C |
| YU-09 | No design that extends use against the child's interest: endless feeds, autoplay, streak pressure, notifications at night | C |
| YU-10 | Privacy settings are the most protective by default; location, contacts, camera and public profiles are off unless needed and explained | C |
| YU-11 | Contact with strangers is off by default; reporting and blocking are easy to find and written for a child | C |
| YU-12 | Age is asked in a neutral way that does not invite a false answer; what happens for under-age users is designed | M |
| YU-13 | Parents or teachers have a clear, respectful role: setup, consent, oversight the child knows about | M |
| YU-14 | Explanations of rules, privacy and data are written for the child's age as well as for the adult | M |
| YU-15 | Content and community are moderated to suit the band | C |
| YU-16 | Accessible to children with disabilities | M |

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- State the age band for every finding.
- Research and testing with minors require a guardian's consent, the child's own agreement, and a setting where the child can stop at any time.
- Legal points (children's data, age assurance, advertising to children) are risks for counsel and the privacy owner to confirm, by market.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Age | "Kids will find this hard." | "For ages 6 to 8: four paragraphs of instructions before the first action; this band reads a few words at a time (YU-02)." |
| Purchases | "Monetisation is aggressive." | "A two-minute countdown offer with no adult confirmation (YU-08)." |
| Defaults | "Privacy concerns." | "Profiles are public and chat with any user is on by default (YU-10, YU-11)." |
| Motor skills | "Buttons too small." | "Drag-and-drop is required to answer; 24 pt targets for children under 6 (YU-03)." |
| Law | "Violates children's privacy law." | "Risk under children's data rules in the US and EU markets: for counsel and the privacy owner." |

## Output
```
# Young users review – <scope> – <date>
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
