---
name: xnm-design-benchmark-research
description: "Benchmark how other products solve a feature, screen or flow: real screenshots side by side with notes, strengths, weaknesses, where ours is behind or ahead, and chances to differ; as a table, a visual board or a slide deck. Use for a benchmark, competitor analysis, notes on screenshots or walkthrough videos, what people praise or complain about in competitors' products (store reviews, YouTube, forums), or concepts based on competitors. Not for reviewing one design alone (xnm), only the wording brands use (xnm-competitor-benchmark) or research with your own users (xnm-user-interviews, xnm-usability-test-plan)."
user-invocable: false
---

# Design Benchmark Research

A designer gives you a brief ("research feature X for our app / web"). Run the desk-research process below at the depth the request calls for and return ONE result, good enough for the team to make design decisions from: a comparison table in the conversation when the user asks how others do something and names no deliverable, a visual board when pictures are wanted or given, or a slide deck built in Figma when the user asks for a deck, a report or a study. The depth is chosen once, at the start; a small question stays small.

The user may never have used this skill: do not assume its process, step names or vocabulary. Every report uses the same structure, scoring scale and evidence labels, so that reports can be compared: a table the fixed columns of step 12, a board `references/visual-board.md`, a deck its 15 parts; where a part does not apply write "Not applicable" with a one-line reason. Readers are designers and product owners who need evidence, a clear comparison and a direction with a point of view, not a neutral list.

Write the report in English, unless the project is set up in another language or the user names one; then keep established industry terms in English.

## Scope
The goal is the best design direction for the topic, not a list of what others do. Recommendations stand on competitors' real screens (`references/screenshots.md`), design dimensions (`references/design-dimensions.md`), technical constraints, and law and standards, as far as the depth covers them.

**A module per platform:** `references/mobile-app.md` for mobile apps, `references/web.md` for brand sites, account areas and web apps, others from an industry pack. Once the platform is known (step 1), read the file of each platform in scope before step 3; it adds to targets, evidence, profile, constraints, law and strategy. Several platforms: add a section on how they work together.

## 0. No brief yet, or the user asks how to use this

If the user invokes the skill without a topic, or asks "how do I use this" or "what do you need": read `references/brief-template.md`, give them the template with one filled-in example, and say that only the Topic line is required. Do not explain the process.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-benchmark-research.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result. A pack can also add a platform.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `benchmark`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## 1. Take the brief

Extract:

- Topic or feature to research (required)
- Platform: mobile app, web, a platform an industry pack adds, or several
- Industry (decides the industry pack)
- Target markets (these decide the legal part)
- Product context: segment, hardware, design system, project stage
- Brands that must be included
- What it is for: catch up, improve our design, find a way to be different, choose a direction, learn from another field. It decides whom to compare with and what to leave out
- Our own design: a link or pictures. Without it gaps are gaps in the market, not ours
- Depth, chosen once by the table below. The form follows the request; inside it take the upper number of targets when makers differ much, the market is new to the user or a costly decision rests on it, the lower for a narrow question
- Link to the team's Figma slide template, if any

| Depth | When | Extent | Steps | Reads |
|---|---|---|---|---|
| **Table** | How others do something, no deliverable named; an answer soon; no Figma; the research for a thin brief | 4 to 8 targets, one task | 1 to 5 in short form (for a thin brief in full, with `references/public-feedback.md` and the laws and platform rules that apply), 9, 10, the table format of step 12 | The platform module only |
| **Board** | They want to see it, hand over screenshots or a video, ask for notes on pictures, strengths and weaknesses, chances | 2 to 6 products, one task or screen; an HTML page, Figma or FigJam. Pictures given and only notes wanted: that is all, no search, no matrix | 1 to 5, 9 to 11 as far as asked | `references/visual-board.md`, `references/screenshots.md`, `references/competitive-analysis.md`, the platform module |
| **Collection** | Everything there is on one subject, to look things up in: "collect all pictures and documents on …", "do we have a benchmark of …?" | As many makers and states as agreed; pictures, documents and a register, no judgement | 1 to 4, in the order of its page | `references/collection.md`, `references/screenshots.md`, the platform module |
| **Quick** | A report or deck, wanted short | 4 targets, one platform, mandatory legal items only, 12 to 15 slides | All, same structure as Full | `references/full-study.md`, then every file its steps name |
| **Full** | A deck, a report or a study | 6 to 10 targets, all applicable dimensions, full legal review, 25 to 40 slides | All | The same |

Videos, posts, comments or reviews as a source, at any depth: `references/public-feedback.md` too. If pictures can be had, a Table brings the two or three that show the difference instead of describing them.

Missing information:

- Anything other than Topic: choose a reasonable assumption and continue. Default markets: US/Canada, EU, Middle East, China and India. Research each market on its own; do not assume one market's product, wording or law applies to another. Platform: infer from the brief and the industry; if you cannot, mobile app is primary and web is secondary.
- Stop to ask (once, all questions together, with suggested options) when the topic or the kind of product is not clear, when its name fits several businesses, or when nothing says what the study is to decide: a wrong guess would spoil the whole study. Wait for the answer.
- Before searching, send the user three to five lines: how you read the brief, the platform and assumptions you chose, and the format of the result: a comparison table in the conversation (Table), or a report website (Quick, Full). With the points above settled, start; these lines need no approval. If the user corrects you midway, adjust.

Check at the start which tools this session has: a Figma connection (to build the deck), a browser you can drive and a Mobbin connection (to collect screenshots). Name whatever is missing in the opening message, with what it means for the report (table in `references/screenshots.md`), then carry on with what is available.

Internal sources: if the session can reach where the team keeps its documents (Notion, Figma, attached files) and a spec or current design for the topic exists there, read it first so the direction fits the real product. If not, proceed and note under Assumptions that internal documents were not checked.

## 2. Define the topic

- What the feature is and what job it does for the user (job to be done)
- What each brand calls it: the same feature often has different trade names. Build the name table before searching, and search with each brand's own name.
- Scope: what belongs to the topic and what does not
- Variants and levels of the feature on the market

## 3. Choose benchmark targets

The user's list goes first. Choose the number of targets set by the depth, with a reason for each; more groups, such as what people use instead, in `references/competitive-analysis.md`:

- Direct competitors in the same segment and market
- Leaders for this feature, even from another segment
- References from outside the industry where a pattern is worth learning

Platform-specific suggestions are in the module file.

## 4. Collect evidence

Platform-specific sources are in the module file. General order of preference:

1. The brand's official sources
2. Direct observation of the product (video, screenshots, pattern libraries, the product itself where reachable)
3. Trade press and independent assessments
4. Social networks, store reviews and forums: what people praise and complain about, labelled as user opinion, and videos that show screens which are hard to reach. Read `references/public-feedback.md` before opening any of them: many forbid automated access, so the user opens the page and hands over the picture or passage

Evidence rules (identical for every report):

- Every claim about a brand needs a source and a link. No source, no claim.
- Record the software version and the date of the source. Mark anything older than about 18 months as "may have changed".
- Put one of three labels on each claim: **[Verified]** (official source or seen directly), **[Secondary]** (press, reviews), **[Inferred]** (your own inference).
- When you cannot find information on a brand for a criterion, write "Not found". Do not guess, and never turn it into "does not have it".
- A marketing picture shows what the maker wants to show; a search hit proves nothing until the page was opened; one still picture shows no behaviour. What a maker intended is not known unless it said so.
- The benchmark must show competitors' real screens, not only text. Read `references/screenshots.md` and follow it: how to collect by platform, the required caption, the limits, and what to do when an image cannot be obtained.
- Cap the search effort: if several searches on one criterion for one brand find nothing, record "Not found" and move on.

## 5. Profile each competitor

One short profile per brand, all on the same frame:

- Entry point: where the feature lives and how many ways lead to it
- Main flow: steps, number of actions, number of screens
- Visual treatment: layout, information hierarchy, UI components, icons, colour, motion
- States: on/off, in progress, error, unavailable, first use
- Terminology and UX copy
- Strengths and weaknesses with what each gives, costs, and when it works (`references/competitive-analysis.md`); user feedback

Add the platform-specific criteria from the module file.

## 6 to 8. Dimensions, technical constraints, law
A Quick or Full study reads `references/full-study.md` and does all three. A Table or Board leaves them out unless the user asks, with one exception: where safety, a law or a platform rule decides what may be proposed, that point is looked up and named. At every depth a threshold or a rule comes from its current source, with document, clause and link, never from memory; what a law asks is a research summary that legal has to confirm.

## 9. Compare

- Matrix of brands × criteria. Criteria come from the profile frame and the module, plus criteria specific to the topic.
- Score each cell on the fixed scale, with a one-line reason:
  - 5 = leading, a reference to follow
  - 4 = good, minor weaknesses
  - 3 = adequate, unremarkable
  - 2 = a clear usability or safety problem
  - 1 = poor or risky
  - "–" = no information found (not scored)
- Group the approaches into two to four patterns, say which brand follows which, and state the trade-off of each.

## 10. Best practice

- The best approach for each aspect, who does it, and why it is good (from evidence and UX or safety principles, not from brand reputation)
- Anti-patterns to avoid, with real examples
- Gaps: where we are behind, where we are ahead and should stay as we are, and what nobody seen here does well, as an opportunity to differentiate. Kinds of gap, opportunities and their order: `references/competitive-analysis.md`
- If our design is already the better answer, say so and recommend no change

## 11. UX strategy for the product

This is the most important part and it must take a position:

- Positioning: which pattern the product should follow, where it differs, and why that fits the team's context
- Three to five design principles for the topic, each traceable to a finding above
- Proposal for each platform in scope: entry point, recommended flow, information structure, required states, and the platform-specific points from the module file
- Priority: Must / Should / Could, with reasons
- Risks and mitigations
- Open questions for engineering, legal or user testing
- Success metrics
- Next steps

Each recommendation must point to its evidence (which brand, which dimension, which constraint) and say which design dimension from step 6 it satisfies. A recommendation without grounds is labelled a hypothesis to verify.

## 12. Report

The format was chosen once, in step 1. A destination the user names is kept; if it cannot be reached, say so and hand over what is ready for it, instead of quietly using another.

**Board:** follow `references/visual-board.md`. `scripts/visual_board.py` checks the register and builds the page.

**Quick or Full: a report website,** unless the user named slides or Figma: logo, menu on the left, the reader's language and English, fixed top bar and footer, main text of 16. By `report.md` in the references of `xnm-presentation-website`, with `report_site.py`; content and order from `references/report-deck.md`. The products are shown at the same moment side by side; matrix, scores and sources stand in the appendix.

**Slides or Figma named: a deck built directly in Figma,** by "The deck" in `references/full-study.md`.

**Table: a compact report in the conversation or a document.** It uses this format and skips steps 6 to 8 as said there:

```
# Benchmark – <feature> – <date>
Scope: <brands> · Platform · Task compared
## Five key points
## Comparison table (with the source for each important cell)
## Patterns to learn / to avoid
## Against the current design: gaps and recommendations (safety and compliance first)
## Unverified information
## Sources
```

Comparison table columns: `Brand / product / version | Method (touch, voice, gesture, hardware control) | Steps from the start screen | State feedback | Customisation | Integration with other channels | Strengths | Weaknesses / user complaints | Source`. An industry pack may add columns. If the user shares their own design, assess it on the same columns. Offer the Quick or Full deck as the next step.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Claim | "Most apps do it this way." | "4 of 6 apps reviewed put the action on the item screen [Verified: screenshots, links]; 2 use a separate flow." |
| Source | "According to industry standards…" | The document, the clause, the date read and the link, or the claim is marked unverified |
| Screenshot | A marketing image | The real screen at the step compared, with the app version and date captured |
| Comparison | Features listed per brand | The same task walked on each, with steps counted and feedback noted in one table |
| Recommendation | "Follow best practice." | "Put the action on the item screen: fewer steps in 4 of 6 products, and our users start from the item (interviews, P2, P5)." |

## 13. Check before delivery

Board: `visual_board.py check` has nothing left to put right, the page was opened and each note sits on its place; every picture has its source; no invented picture or address. Table depth: every claim about a brand has a source and an evidence label; no unexplained empty cell; every recommendation traces back to evidence; assumptions and limits are stated. Quick and Full depth: the full list at the end of `references/report-deck.md`.

## 14. Delivery

In the chat reply write only: the report or the Figma link (Quick and Full; for Table depth the table itself is the reply; for a board the file or link that was opened again), three to five key findings, the main recommendation, the assumptions you chose, and the list of images to paste by hand if any. End with one line of things the user can ask for next, such as going deeper on one brand, adding a market, or adding a brand to the matrix. When revising, edit that same Figma file, raise the version on the cover and add a one-line change note.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
