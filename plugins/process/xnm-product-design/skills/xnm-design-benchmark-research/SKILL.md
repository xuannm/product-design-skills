---
name: xnm-design-benchmark-research
description: "Benchmark how other products solve a feature, screen or flow: real screenshots side by side with notes on them, strengths, weaknesses and trade-offs, where our own design is behind or ahead, and opportunities to differ; as a visual board, a table or a slide deck. Use for a benchmark, competitor analysis, annotating screenshots or walkthrough videos of products, finding what people praise or complain about in competitors' products (store reviews, YouTube, social networks, forums), or a design direction or concepts based on competitors. Not for reviewing one design alone (use xnm-review-orchestrator), comparing only the wording brands use (use xnm-competitor-benchmark) or research with your own users (use xnm-user-interviews or xnm-usability-test-plan)."
user-invocable: false
---

# Design Benchmark Research

A designer gives you a brief ("research feature X for our app / web"). Run the desk-research process below at the depth the request calls for and return ONE result, good enough for the team to make design decisions from: a comparison table in the conversation when the user asks how others do something and names no deliverable, a visual board when pictures are wanted or given, or a slide deck built in Figma when the user asks for a deck, a report or a study. The depth is chosen once, at the start (see "Depth" in the brief); a small question stays small.

This skill is shared across a team and each person runs it alone. So:

- The user may never have used it. Do not assume they know the process, the step names or this skill's vocabulary.
- Every report must use the same structure, the same scoring scale and the same evidence labels, so reports can be compared side by side. When the result is a deck, do not change the deck structure in step 12; where a part does not apply, write "Not applicable" with a one-line reason. When the result is a table, use the fixed table columns of step 12; a board follows `references/visual-board.md`.
- Readers are designers and product owners. They need evidence, a clear comparison and a direction with a point of view, not a neutral list.

Write the report in the language of the brief. Keep established industry terms in English.

## Scope: design direction, with benchmarking as one input

The goal is the best design direction for the topic. Recommendations must stand on four kinds of evidence, not only on what other brands do:

1. Competitor benchmark with real screenshots (`references/screenshots.md`), as evidence with notes (`references/visual-board.md`)
2. Design dimensions: cognitive load, ergonomics, legibility, accessibility, error recovery and more (`references/design-dimensions.md`)
3. Technical constraints
4. Legal requirements and standards

## Platforms: one process, a module per platform

Platforms differ in where to look, what to analyse, the technical constraints and the law that applies. The process and the report structure are the same. The differences live in module files:

- `references/mobile-app.md` – mobile apps
- `references/web.md` – web (brand sites, account areas, web apps)
- other platforms come from an industry pack

Once the platform is known (step 1), read the file for each platform in scope BEFORE step 3. Each file adds to the steps on targets, evidence, profiling, technical constraints, legal requirements and UX strategy. For a multi-platform brief, read every relevant file and add a section on how the platforms work together.

## 0. No brief yet, or the user asks how to use this

If the user invokes the skill without a topic, or asks "how do I use this" or "what do you need": read `references/brief-template.md`, give them the template with one filled-in example, and say that only the Topic line is required. Do not explain the process.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-benchmark-research.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result. A pack can also add a platform.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
- Depth: Table, Board, Quick or Full. Choose it once, at the start: Table when the user asks how others do something and names no deliverable; Board when they want to see it, hand over screenshots or a video, ask for notes on pictures, strengths and weaknesses or chances; Full when the user asks for a deck, a report or a study; Quick when they want that short. The form follows the request; inside it go to the upper number of targets unless the user wants it quick
- Link to the team's Figma slide template, if any

Depth:

- **Full:** 6 to 10 targets, all applicable dimensions, full legal review, 25 to 40 slides.
- **Quick:** 4 targets, one platform, mandatory legal items only, 12 to 15 slides. Same structure, less depth.
- **Table:** a fast comparison with no deck. 4 to 8 targets, one specific task (for example "set up a recurring payment"), delivered as a compact report in the conversation or a document. Choose it when the user asks how other brands do something and names no deliverable, wants an answer quickly, or has no Figma connection. Its format is at the end of step 12.

- **Board:** 2 to 6 products, one task or screen, pictures with notes, trade-offs, gaps and opportunities. An HTML page, Figma or FigJam, as asked and as the tools allow. If the user only gives pictures and wants notes on them, that is all: no search, no matrix.

If pictures can be had, a Table answer brings the two or three that show the difference; it does not describe what could be shown.

What each depth runs, so that a small question stays small:

| Depth | Steps | Reads |
|---|---|---|
| Table | 1 to 5 in short form, 9, 10, then the table format of step 12 | The platform module only |
| Board | 1 to 5, 9 to 11 as far as asked | `references/visual-board.md`, `references/screenshots.md`, `references/competitive-analysis.md`, the platform module |
| Any depth with videos, posts, comments or reviews as a source | As above | `references/public-feedback.md` too |
| Quick | All steps, mandatory legal items only | Everything, including `references/report-deck.md` |
| Full | All steps | Everything, including `references/report-deck.md` |

Missing information:

- Anything other than Topic: choose a reasonable assumption and continue. Default markets: US/Canada, EU, Middle East, China and India. Research each market on its own; do not assume one market's product, wording or law applies to another. Platform: infer from the brief and the industry; if you cannot, mobile app is primary and web is secondary.
- Stop to ask (once, all questions together, with suggested options) when the topic or the kind of product is not clear, when its name fits several businesses, or when nothing says what the study is to decide: a wrong guess would spoil the whole study. Wait for the answer.
- Before searching, send the user three to five lines: how you read the brief, the platform and assumptions you chose, and the format of the result: a comparison table in the conversation (Table), or a slide deck (Quick, Full). With the points above settled, start; these lines need no approval. If the user corrects you midway, adjust.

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

## 6. Design dimensions

Read `references/design-dimensions.md`. Select the dimensions that apply to the topic and platform; list the ones you skip with a one-line reason.

For each selected dimension, one row: requirement or reference threshold (with source) | how the competitors handle it | what it means for our design. Look up every numeric threshold in the current source. Never write one from memory.

Where a dimension needs real measurement that desk research cannot give, put it under open questions with a proposed way to verify it.

## 7. Technical constraints

Follow the list in the module file. For each constraint, state its effect on the design. Separate what is verified at other brands from what the user's engineering team must answer.

## 8. Legal requirements and standards

Follow the list in the module file, filtered by target market. That list is a starting point for searching, not the answer: always search for the current version, because regulations change.

For each item: document name, specific clause, what it requires, design consequence, force (Law / Standard / Recommendation), source link. End this part with the sentence: this is a research summary and needs confirmation from legal before decisions are final.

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

**Quick or Full: a slide deck built directly in Figma.** Read `references/report-deck.md` and follow it: how the deck is built natively in Figma from the user's template, the fixed structure of 15 parts, the slide writing rules, and the check before delivery. Read `references/slide-style.md` as that file says.

**Table: a compact report in the conversation or a document.** It uses this format and skips steps 6 to 8 unless the user asks for them:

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

When the user asked for a deck (Quick or Full) and the session has no Figma connection: still do all the research, deliver the content slide by slide (title + content) in the conversation, and say clearly that a Figma connection is needed to build the deck; once connected, the user only has to say "build the slides in Figma". Do not switch to another file format unless the user asks.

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

In the chat reply write only: the Figma link (Quick and Full; for Table depth the table itself is the reply; for a board the file or link that was opened again), three to five key findings, the main recommendation, the assumptions you chose, and the list of images to paste by hand if any. End with one line of things the user can ask for next, such as going deeper on one brand, adding a market, or adding a brand to the matrix. When revising, edit that same Figma file, raise the version on the cover and add a one-line change note.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
