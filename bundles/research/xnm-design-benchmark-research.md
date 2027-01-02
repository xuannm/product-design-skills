# xnm-design-benchmark-research

> Benchmark how other products solve a feature, screen or flow: real screenshots side by side with notes, strengths, weaknesses, where ours is behind or ahead, and chances to differ; as a table, a visual board or a slide deck. Use for a benchmark, competitor analysis, notes on screenshots or walkthrough videos, what people praise or complain about in competitors' products (store reviews, YouTube, forums), or concepts based on competitors. Not for reviewing one design alone (xnm), only the wording brands use (xnm-competitor-benchmark) or research with your own users (xnm-user-interviews, xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/brief-template.md`

# Brief template

Only the Topic line is required. For any line left empty, the skill chooses an assumption and states it in the report. The brief can be written in any language; the report follows the language of the brief.

```
Benchmark this for me:
- Topic: [feature name + one sentence on what it does]
- Platform: [mobile app / web / several, or a platform your industry pack adds]
- Industry: [fintech, health, SaaS… or `--fintech`]
- Markets: [default: US/Canada, EU, Middle East, China, India]
- Product context: [segment, screen size, project stage…]
- Brands to include: [if any]
- Depth: [Full / Quick / Table]
- Figma slide template: [link, if any]
- Author: [name]
```

## Filled-in example

```
Benchmark this for me:
- Topic: Recurring payments – lets a user schedule a bill to be paid automatically
- Platform: mobile app first, with web
- Industry: fintech
- Markets: EU, India
- Product context: retail banking app, concept stage
- Brands to include: Revolut, Monzo, Wise
- Depth: Full
- Author: Alex
```

## Shortest brief that still works

```
Benchmark recurring payments for our mobile app.
```

---

## File: `references/collection.md`

# A collection of pictures and documents

Read this when somebody wants everything there is on how others do one thing: "do we have a benchmark of …?", "collect all screens of …". The result is a library to look things up in, not a judgement. Ways and limits of collecting: `screenshots.md`; networks and owner groups: `public-feedback.md`.

**Contents:** Before · The grid · Going round · Each entry · What is handed over · Adding to it later

## Before
One form, with what is not yet known: the subject and where it ends (what counts, what is only next to it) · which kinds of product and which makers, markets, years · for what, and by when · where it goes. A default for each, the first row advised.

**First what is there.** Where the team keeps its benchmarks, if the session reaches it: an older collection is carried on, with the age of each entry looked at. Not reached: say so, and ask for it once.

## The grid
Before the search: the makers down, and across **the states the subject can be in** (empty, in use, at its limit, on a fault, set up, shown small elsewhere). People collect the main picture eight times and the other states never. The grid is the plan of the search, and later the list of what was found.

Names first: what each maker calls it, in the languages of its markets. One search with our own word finds our own word.

## Going round
1. **Documents:** manuals, help pages, press kits, guidelines, patents, standards; the pages that hold the subject, with their numbers.
2. **Pictures:** from those documents and from official pages, then tests by the press, then public libraries.
3. **Films and networks that forbid programs:** a capture list for the user, with link, what to look for and time; what comes back goes into the grid.
4. **Second round,** only for the empty cells, with other names and markets. Two searches without a find: "not found", with where one looked.

Stop when a round brings nothing new, or at the limit that was agreed. **"All" is never promised:** say how many makers, which sources, which day.

## Each entry
ID · maker, product, version or year, market · state in the grid · picture, as it is, uncut, or the reason why only a link · what one sees, in one line, without praise · official, press, user · link, page or time, day it was opened. Unknown stays "unknown". A drawing, a concept and a real product are told apart. The same picture from three sites is one entry, with the best source.

Pictures and documents of others stay inside the project, with their source; documents are linked and not copied whole. What goes outside is asked first of the people who look after rights.

## What is handed over
1. **Answer first, three lines:** is there something, how much, what stands out.
2. **The grid,** with a count in each cell and the gaps to be seen.
3. **The pictures,** by state, so that the same moment stands side by side; a second way through them by maker.
4. **The documents,** a list: title, maker, pages that matter, link.
5. **Not found, and the capture list.**

At the place the user named: a page in the design file, a board or an HTML page; the register as a table, so that it can be sorted and carried on. Ten pictures or more are first shown as the grid with a few of them, then completed.

Patterns that catch the eye may stand in two or three lines, called a first impression. Strengths, weaknesses and what to learn are the next step: a board (`visual-board.md`) from the same entries, nothing collected twice.

## Adding to it later
Same IDs, same grid, a date for each round. An entry that is replaced stays, marked with the newer one: how a maker changed its mind is often the most useful thing in it.

---

## File: `references/competitive-analysis.md`

# From what others do to what we could do better

Read with `xnm-design-benchmark-research` when strengths and weaknesses, gaps, opportunities, a way to be different or concepts are wanted. Take what the question needs; three findings that decide something beat a full list.

## Whom to compare with
| Group | Is | Good for |
|---|---|---|
| Direct | same people, same task, same market | what people already expect |
| Indirect | same task, other people or market | other ways to solve it |
| Substitute | what people use instead: a spreadsheet, a phone call, paper | the real rival of a new product |
| Leader for this function | best at this one thing, wherever | how good it can be |
| Newcomer | small, recent, different | where it may be going |
| From another field | same difficulty, other world | an idea nobody here has |

The user's list goes first; add at most two and say why. Leave out a famous product that serves other people under other conditions, and say so in half a sentence. For each: why it is in.

## Strengths and weaknesses
One finding, in this order: **what is seen** (place, picture) → **what it gives** people → **what it costs** them → **when it works, when it fails** → **another way** that keeps most of the gain → **what it means for us**.

- Choose the few dimensions that the task turns on (found, learned, quick, understood, trusted, recovered from, usable by all, look and brand, same across devices, ready for other languages). Do not walk through a list.
- **Seen, likely, unknown.** "The button is below the fold at 390 × 844" is seen. "People will miss it" is likely. "They wanted to raise sales" is unknown: nobody outside knows their goals, tests or limits. A cause is quoted from the maker with its source, or written as one of several possible reasons.
- **Taste is not a fault.** "Old-fashioned" is an opinion and is called one, with what it might do to this brand.
- **A strength for whom?** The same dense table is a strength for somebody who works in it all day and a weakness for a first visit. Write both.
- Nothing wrong found: say that it is good. A benchmark is not asked for a fault per product.
- User reviews show what annoyed those who wrote, not how many are annoyed. Reading them: `public-feedback.md`.

Common trade-offs, to look for the other half: simple – able to do much; quiet – found at once; fast – safe from mistakes; dense – readable; adaptable – the same everywhere; automatic – in one's own hands; expressive – clear; sells more – trusted; familiar – new; quick for experts – easy to learn; one for all – fitting each market.

## Patterns
Name · difficulty it solves · who uses it (pictures) · how it goes · gives and costs · where it fits · who is shut out · variants · what else would do. Say how it stands: common, spreading, rare, only one, or one to avoid. **Common is not good:** many use it because many use it. Two of four products are "two of four", not "the industry".

## Gaps against our own product
Look at our own design with the same eyes, tasks and pictures. Without it, say: "These are chances in the market. Whether you have them already cannot be told without your screens."

| Kind | Means | Then |
|---|---|---|
| Others have it, we do not | a missing function | add it only if our users have the task |
| We have it, others do it better | quality | improve; name the one thing that makes the difference |
| Ours is better | an advantage | **keep it**, and protect it in the next redesign |
| Weak everywhere | nobody seen here solves it | a chance, if people really suffer from it |
| A way to be different | a sensible other road | a concept and a test |
| Need shown by research | our own study says so | the strongest reason |
| Worth an experiment | new, nobody knows | small and reversible first |
| A fault not to repeat | somebody else's mistake | a rule for our design |

A gap in the market is not yet a need: that nobody offers something may mean that nobody wants it. "Need" is used only with research with people (`xnm-research-synthesis`, `xnm-user-interviews`). Position, value proposition, what to take away or keep: `market-and-position.md` in the references of `xnm-ux-strategy`. If our design is already the better one for this purpose, the result is: change nothing here.

## An opportunity somebody can act on
"For **members on a phone** who **come to reserve**, the page of a tool can offer **one clear next step**, because **three equal buttons leave the choice to them** (VE-04, VE-01); this may bring **more finished reservations**." Then: what it costs, another way, what must be true, how to find out, how to measure, how sure and why.

If the sentence would fit any product ("improve the experience", "modern look"), it is not one yet. Two opportunities with the same difficulty and the same people become one; same screen but other people stay two. Each keeps the IDs of its findings.

## Order
Must / Should / Could with a reason is enough in most cases. Numbers only when there are many and somebody can answer for them:

| Factor | Start weight | 1 | 5 |
|---|---|---|---|
| Effect on people | 25 | nobody would notice | they finish what they could not finish |
| Strength of the evidence | 20 | an idea | seen, and confirmed by another source |
| Sets us apart | 20 | everybody has it | nobody seen here does it |
| Fits the strategy | 15 | against it | at its centre |
| How often used | 10 | once | every visit |
| Feasible | 10 | long and uncertain | days |

The weights are a judgement to begin with; those of the project replace them. Strategy and feasibility come from the people who know: unknown stays empty, is left out of the mean, and the share that is known is shown. Access, law, privacy, safety and loss of money stand **outside** the ranking and before it. Keep apart: how sure, how much effect, how important for the business, how much work, how urgent to find out.

Great effect with weak evidence: find out first. Great effect, strong evidence, little work as told by the team: at once. Never give a place in a chart that no evidence supports.

## Concepts of our own, only when asked
Two or three, different in **how one gets there** (other steps, other order, other thing first, other place), not in colour. Each: for whom, which opportunity (ID), hypothesis and what would show it wrong, way through it, what is seen first, look, what makes it ours, what it gives up, first test. Keep the limits and the design system that exist; without one, `xnm-concept-to-system` can follow. The look: `xnm-art-direction`; ideas: `xnm-ideation`; something to click: `xnm-figma-to-prototype`.

Take the principle, not the layout: no brand, picture, icon or arrangement of others. Concepts stand apart from the evidence and are labelled as ours.

## Files of the project
Lists of competitors, criteria, weights or opportunities that the team keeps in Excel or CSV are read with `xnm-research-repository` under their own headings (kind `items` for opportunities) and changed only after a yes. What they say about products, markets, weights and form goes before what stands here.

---

## File: `references/design-dimensions.md`

# Design dimensions to review

A good design direction has to hold on every relevant dimension, not only on "what other brands do". Use these lists as a checklist: select the dimensions that apply to the topic, and list the ones you skip with a reason.

Standards named here are starting points for searching. Look up every numeric threshold (seconds, millimetres, degrees, contrast ratios…) in the current source before writing it in a report.

Platforms that an industry pack adds bring their own list in that pack.

## Mobile app

| # | Dimension | Questions to answer | Starting points |
| --- | --- | --- | --- |
| 1 | Hand ergonomics | Thumb zone, one-handed use, touch target size | Apple HIG, Material Design |
| 2 | Legibility | Dynamic type, contrast, dark mode | HIG, Material, WCAG 2.2 |
| 3 | Cognitive load | Decisions per screen, number of steps, information to remember | Hick, Miller, Nielsen principles |
| 4 | Errors and recovery | Error prevention, confirmation of sensitive actions, undo, feedback for actions with a delayed or remote result | Nielsen principles |
| 5 | Accessibility | VoiceOver / TalkBack, focus order, not relying on colour alone | WCAG 2.2, EAA |
| 6 | Context of use | On the move, weak network, interruptions, outdoors | — |
| 7 | Permissions and privacy | Which permissions, when, with what explanation | Store policies, data law |
| 8 | Platform conventions | iOS / Android differences, notifications, widgets | HIG, Material |
| 9 | Security | Authentication for sensitive actions, sessions | OWASP MASVS |
| 10 | Performance | Response time, battery, mobile data | — |
| 11 | Localisation | String length, RTL, formats | — |
| 12 | Life cycle of use | Onboarding, first use, return after a long gap | — |
| 13 | Brand and business | Positioning, revenue model | — |

## Web

| # | Dimension | Questions to answer | Starting points |
| --- | --- | --- | --- |
| 1 | Responsive behaviour and input | Behaviour on desktop / tablet / mobile; mouse, keyboard, touch | — |
| 2 | Legibility | Type size, line length, contrast | WCAG 2.2 |
| 3 | Structure and findability | Where the feature lives, navigation, search | Published usability research |
| 4 | Forms, errors and recovery | Number of fields, validation, saved progress | Baymard, Nielsen principles |
| 5 | Accessibility | Keyboard, focus, screen reader | WCAG 2.2, EAA, EN 301 549 |
| 6 | Performance | Load speed, layout stability | Core Web Vitals |
| 7 | Privacy and consent | Cookies, tracking, data collected | GDPR, ePrivacy, data law |
| 8 | Transparency and trust | Price, fees, conditions, no dark patterns | Consumer protection law |
| 9 | Discoverability from outside | SEO, link sharing | — |
| 10 | Localisation | Language, country version, formats | — |
| 11 | Brand and business | Positioning, conversion goal | — |

## How to use this in the report

Build one table: Dimension | Requirement or reference threshold (with source) | How the competitors handle it | What it means for our design.

A dimension that needs real measurement which desk research cannot give (for example the glance time of a specific flow, or reach in the real cabin) goes under open questions, with a proposed way to verify it (occlusion test, measurement on a buck, usability test…).

---

## File: `references/full-study.md`

# The parts only a study needs

Read this for a Quick or Full study, between step 5 and step 9, and for a Table or Board when the user asks for one of these parts or a rule of law decides the design. The step numbers are those of the skill.

## 6. Design dimensions

Read `references/design-dimensions.md`. Select the dimensions that apply to the topic and platform; list the ones you skip with a one-line reason.

For each selected dimension, one row: requirement or reference threshold (with source) | how the competitors handle it | what it means for our design. Look up every numeric threshold in the current source. Never write one from memory.

Where a dimension needs real measurement that desk research cannot give, put it under open questions with a proposed way to verify it.

## 7. Technical constraints

Follow the list in the module file. For each constraint, state its effect on the design. Separate what is verified at other brands from what the user's engineering team must answer.

## 8. Legal requirements and standards

Follow the list in the module file, filtered by target market. That list is a starting point for searching, not the answer: always search for the current version, because regulations change.

For each item: document name, specific clause, what it requires, design consequence, force (Law / Standard / Recommendation), source link. End this part with the sentence: this is a research summary and needs confirmation from legal before decisions are final.

## The deck
**Slides or Figma named: a slide deck built directly in Figma.** Nothing named: the report website of step 12, with the same parts. For the deck read `references/report-deck.md` and follow it: how the deck is built natively in Figma from the user's template, the fixed structure of 15 parts, the slide writing rules, and the check before delivery. Read `references/slide-style.md` as that file says.

When the user asked for a deck (Quick or Full) and the session has no Figma connection: still do all the research, deliver the content slide by slide (title + content) in the conversation, and say clearly that a Figma connection is needed to build the deck; once connected, the user only has to say "build the slides in Figma". Do not switch to another file format unless the user asks.

---

## File: `references/mobile-app.md`

# Module: mobile app

Applies to iOS and Android apps in any industry. An industry pack, when one is loaded, adds the sector's targets, criteria, constraints and law.

## Choosing targets

- Apps of direct competitors in the target market
- Apps that lead on this exact feature, including outside the industry (banking, delivery, smart home, travel). For mobile, outside references are often valuable because users bring habits from the apps they use every day.

## Sources

- App Store / Google Play page: description, screenshots, version history, rating and reviews
- The brand's help centre, release notes and product blog
- A pattern library (e.g. Mobbin) if the session has a connection: search by flow and screen
- Walkthrough videos and store reviews: how to reach and read them in `public-feedback.md`; record the count and the period

Always record the app version, operating system and store market.

## Extra profiling criteria

- Onboarding, sign-in, pairing of account / device
- Navigation: tab bar, home structure, where the feature lives
- Permission requests (location, notifications, Bluetooth…): timing and explanation
- Push notifications, widgets, Live Activities / ongoing notifications, Siri / Assistant shortcuts, watch
- Feedback for actions with a delayed or remote result: sending, success, failure, timeout
- Offline and weak network
- Authentication for sensitive actions (biometrics, PIN)
- Differences between the iOS and Android versions
- Accessibility: dynamic type, VoiceOver / TalkBack, contrast

## Technical constraints

- Platform conventions: Apple Human Interface Guidelines, Material Design
- Minimum OS version, background execution limits, push notification limits
- Connectivity: BLE, UWB, NFC, mobile network; latency of commands through the cloud to a device
- Security: key storage, authentication, sessions

## Legal requirements and standards – starting points for searching

- App Store Review Guidelines, Google Play Developer Policy
- Personal data and consent: GDPR and ePrivacy (EU), CCPA and other US state laws, PIPEDA and Quebec Law 25 (Canada), PIPL (China), DPDP Act (India), the Gulf states' data protection laws (Middle East)
- Store availability: Google Play is not available in China; benchmark the local Android stores there
- Accessibility: European Accessibility Act, WCAG 2.2 (as applied to mobile), ADA
- Payments and subscriptions: store in-app purchase rules, PSD2/SCA, consumer law on cancelling subscriptions
- Children, location, tracking (App Tracking Transparency) where the topic touches them

## UX strategy

The proposal must state: where the feature sits in the app structure, which permissions it needs and when it asks, whether it has surfaces outside the app (notifications, widgets), and how iOS and Android are handled differently.

---

## File: `references/public-feedback.md`

# Social networks, stores, forums: pictures and what people say

Read with `xnm-design-benchmark-research` when a video, post, comment, review or thread is a source: to see screens that are hard to reach, or to learn what people like and dislike in a competitor's product.

## Public pages first
Work with what is public, in this order: open pages whose terms allow it (many forums, review sites, the press, the maker's help pages), then public pages of networks and stores. Closed groups and signed-in pages are not looked for.

## Who opens the page
Being visible without an account does not mean that a program may collect it. Most of these networks forbid access by automated means, some of them expressly "logged in or not". A browser driven by the assistant can count as that, so on the networks marked **person** below:

- The assistant finds candidates with web search and gives a **capture list**: link, what to look for, time in the video if known, what to write down.
- The person opens them, takes the picture or a screen recording, or copies the passages that matter, and hands them over.
- The assistant does the rest: frames from the recording (`scripts/visual_board.py frames`), register, grouping, comparison.

An official interface is the other way, with a key of the user's own and inside its rules.

## Source by source
State of December 2026. Terms and login walls change: open the current terms before relying on a row, and write the date. "Seen without an account" comes from third-party tests, not from the networks.

| Source | Good for | Seen without an account | Terms on automated access | Way |
|---|---|---|---|---|
| YouTube | walkthroughs, screens behind a login, comments | videos, comments, search | forbidden without permission or a legal ground; no download [1] | **person**; YouTube Data API for comments: most data may be kept 30 days at most, then refreshed or deleted [2] |
| Facebook | user groups, Pages | some Pages; often a login | forbidden without permission, logged in or not [3] | **person** |
| Instagram, Threads | short clips, reactions | little on Instagram, more on Threads; changes often | forbidden without permission; Threads also names manual collecting [3] | **person**, single posts |
| TikTok | short clips, first impressions | public videos, partly comments | forbidden without written approval (US terms) [4] | **person** |
| X | reactions to a release, outages | single posts, few replies, no search | crawling and scraping forbidden without written consent [5] | **person**, or its paid interface |
| LinkedIn | business software, maker's posts | little | scraping and bots forbidden [6] | **person** |
| Reddit | long, reasoned threads | threads and search | forbidden without written consent [7]; public API reported to end in March 2027 [8] | **person** |
| App Store | complaints by version and country | a selection of reviews | scraping, copying and analysing by automated or similar manual means forbidden [9] | **person**, a few reviews. Own app: App Store Connect |
| Google Play | the same, with the maker's replies | a selection of reviews | not against the site's robots.txt [10] | look at robots.txt; else **person**. Own app: Play Console |
| Zalo, Telegram, Discord, closed groups | local user communities | almost nothing | differs. Zalo's terms name no scraping, but forbid third-party programs that were not approved [11] | **person** who is a member; gist only |
| Forums, review sites, trade press | long-term use, comparisons | mostly open | differs per site | read terms and robots.txt; if they allow it, page by page. Otherwise **person** |

A source that is not listed: look up its terms and robots.txt first. Not found or not clear: **person**.

**Exception: signed in, only when the user asks for it.** Not on the networks marked person, neither in the user's browser nor with an account made for this: the ban does not depend on the login, the account can be closed, and Facebook allows one account per person [3]. Elsewhere (a trial of a product, a forum) if the terms allow automated access and comparing with a competitor; unclear: the user decides. The user signs in themselves, no password in the chat; only pages named beforehand, read only; stop at a CAPTCHA or warning.

## What people say
1. **Question first:** which product, which task, which period and market. Look for praise as well as complaints.
2. **Choose openly:** write down where one looked, the search words, the sorting ("newest", not only "most helpful"), the period and the number read. The same number per product, as far as it can be had.
3. **One line per remark:** source and link · date · product, version, market · task · what happened, in short · praise, complaint or wish · own experience or hearsay. The author's name, picture, handle and profile are not recorded; number the remarks (F-01).
4. **Set apart:** paid or sponsored reviews, the maker's own people, copies, campaigns, remarks about price, delivery or service instead of the design, and versions that no longer exist.
5. **Group** by task and cause. For more than a handful use `xnm-qualitative-analysis`: remarks are its data, and one author counts once.
6. **Check in the product** or in a second kind of source before a remark becomes a weakness.

**Opinions online are a hint, not a picture of all users.** Those who write have often chosen the product, and the very pleased and very angry write more than the rest [12]. So:

- "11 of 60 reviews read (App Store, UK, Oct to Dec 2026) mention lost bookings", never "18 % of users lose bookings".
- No ranking of products by stars or by number of complaints: age, market and number of users differ.
- Label **[Secondary]**, "user opinion". What it gives is a question for a test or an interview, not a proven need.

## Evidence and people
- Video or post in the register: `source_type` `review`, or `marketing` if the maker published or paid for it; address with the time in the video, date published, version and market, or "unknown". Another person's version may be old or from another market.
- Crop to the product. No faces, names, addresses, comments with names, or children.
- Quote sparingly, a short passage with link and date. A quotation can be found again by search: for anything sensitive, and always for closed groups, only the gist, without link to the person or the group's name.
- Never join a group under a false reason. Ask its administrators before studying it.
- Keep the remarks only as long as the benchmark needs them. Collecting personal data can fall under privacy law even when it is public: a point for the user's legal team.

## In the result
Say in one line what was read, by whom it was opened, and what could not be reached. "Not reached" is not "nobody complains".

## Sources
Read in December 2026, some as stored copies: this is a summary and no legal advice.
1. YouTube Terms of Service, 17 March 2025: https://www.youtube.com/t/terms
2. YouTube API Services Developer Policies, III.E: https://developers.google.com/youtube/terms/developer-policies
3. Facebook Terms 3.1 and 3.2 (1 January 2025), Instagram Terms of Use, Threads Terms of Use, as filed by Meta for the third quarter of 2025: https://ag.ny.gov/sites/default/files/social-media-policy-report/2025-q3-meta-platforms-inc-policy.pdf. Newer versions not read.
4. TikTok US Terms 3.4, 15 July 2026, as filed: https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-tiktok-inc-policy-1.pdf
5. X Terms of Service, 10 April 2026, as filed: https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-x-corp-policy-1.pdf. The version of 9 October 2026 not read.
6. LinkedIn User Agreement 8.2, 3 November 2025, read only as quoted by others: https://www.linkedin.com/legal/user-agreement
7. Reddit User Agreement, section 7, 1 July 2026, as filed: https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-reddit-inc-policy-1.pdf
8. CPO Magazine on Reddit's API in 2026 (press): https://www.cpomagazine.com/digital/reddits-2026-api-changes-what-enterprise-data-and-privacy-teams-need-to-know/
9. Apple Media Services Terms, 14 September 2026: https://www.apple.com/legal/internet-services/itunes/us/terms.html
10. Google Terms of Service, version of 22 May 2024: https://policies.google.com/terms/archive/20240522
11. Zalo terms, article 4, in force since 5 September 2026: https://zalo.vn/dieukhoan/
12. Nan Hu, Jie Zhang, Paul Pavlou, "Overcoming the J-shaped distribution of product reviews", Communications of the ACM 52(10), 2009.

Seen without an account: https://maketecheasier.com/view-instagram-twitter-facebook-without-an-account/ and https://socialparse.dev/blog/what-social-media-shows-logged-out (a seller of such data), both December 2026.

---

## File: `references/report-deck.md`

# The slide deck (Quick and Full depth)

Read this file only when the depth is Quick or Full. Table depth has no deck.

The result is a new Figma Slides file, created and built through the session's Figma connection. Build natively in Figma: do not produce PowerPoint, PDF, HTML or images to import, because the team needs the slides as editable Figma objects.

How:

- Before calling Figma tools, load the guidance skills that the Figma connection provides for creating a file and working with Slides, and follow them.
- Read `references/slide-style.md` before building and follow it: how to take the visual identity from the user's template, layout, table style and word limits. This is a formal deliverable and must look professional.
- Brand identity (logo, colour, font) is not part of this skill. It comes from the Figma slide template the user links in the brief or has stored in their own instructions. Without a template, use the neutral style in `references/slide-style.md`, apply no brand, and say so on delivery.
- A logo comes only from the template. Never redraw one or take one from the web. No logo in the template means no logo.
- After building, capture each slide and check it: no overflowing text, no overlaps, readable tables. Fix, then deliver.
- Give the user the link to the Figma file.

File name: `Benchmark - [Topic] - [Platform] - [YYYY-MM]`.

Deck structure (fixed):

1. Cover: Topic, Platform, Markets, Brands benchmarked, Author (leave blank if unknown), Date, Version (start at v1), three to five keywords
2. Executive summary: three to five key findings, main recommendation
3. Brief, scope, assumptions, method
4. Topic definition and name table
5. Benchmark targets and why they were chosen
6. Competitor profiles: real screenshots with source captions, beside the observation table
7. Visual comparison: the brands side by side at the same step
8. Design dimensions: dimension | requirement | competitors | consequence
9. Technical constraints
10. Legal requirements and standards
11. Comparison matrix and patterns
12. Best practice, anti-patterns, gaps
13. UX strategy: positioning, principles, proposal by platform, priorities
14. Risks, open questions, next steps
15. Appendix: sources with access dates.

Slide writing rules:

- The slide title is the slide's conclusion, not its subject ("Two of the five apps allow activation from the lock screen; the other three do not", not "Entry point comparison").
- One idea per slide. Split any table beyond 6 rows or 6 columns.
- Pictures first: screens side by side, a chart, a map of positions. A table where values are looked up, one slide in five. What fits a picture or a table is not written as sentences. No paragraphs on a slide; word limits are in `references/slide-style.md`. Longer reasoning goes in the slide notes.
- The evidence label and source sit at the foot of the slide that makes the claim; the full source list is in the appendix.

## Check before delivery

- Every claim about a brand has a source and an evidence label
- Every legal clause was looked up at the source, not written from memory
- No unexplained empty cell in the matrix
- Every recommendation traces back to evidence
- The executive summary matches the detail
- Assumptions and limits of the study are stated (desk research does not replace user testing or legal review)
- Each brand has at least one real screenshot with a source caption, or a stated reason why not
- Applicable dimensions are covered; skipped ones have a reason
- Every slide was looked at in Figma

---

## File: `references/screenshots.md`

# Collecting competitor screenshots

A benchmark must let the reader SEE the competitors' real screens. A description does not replace an image.

## Tools needed

| Tool | What it gives | If missing |
| --- | --- | --- |
| A browser you can drive (any browser tool available in the session) | Captures of web pages, app store pages, online owner's manuals, brand press pages, video frames | No web captures; only Mobbin images remain |
| Mobbin connection | Real screens and flows of mobile apps and web, in high resolution | App images only from store pages and help pages |
| Figma connection | Placing images on slides | The deck cannot be built |
| Network permission for the session to send files to Figma | Getting captured image files into Figma | Browser captures cannot reach the slides; see "When an image cannot be placed" |

In the opening message, say which tools are missing and which kind of image the report will lack because of it. Do not stop and wait; work with what is there.

## How to collect, by platform

**Web**

- Open the real page and capture at two widths: desktop (about 1440) and mobile (about 390).
- Walk the feature's flow and capture each main step: entry point, main screen, and error or empty state where reachable.
- Cookie banner: reject non-essential cookies, then capture.
- Capture public pages only. Do not create accounts or get past CAPTCHAs or paywalls. Signed-in pages only when the user signs in themselves and the terms allow it: conditions in `public-feedback.md`.

**Mobile app**

- Mobbin first: search by app name plus screen or flow; download the high-resolution image, not the preview.
- Add images from the App Store / Google Play page (who opens it: `public-feedback.md`) and the brand's help pages.
- Apps cannot be installed and run, so deep states (errors, signed-in screens) are usually available only where Mobbin or a help page already shows them.

**Video and social networks** (YouTube, Facebook, TikTok and others)

- These networks forbid automated access: give the user a list of links and times, and work from the pictures or the screen recording they hand over. Source by source: `public-feedback.md`.

A platform that an industry pack adds has its own collection notes in that pack.

## Placing images on slides

- Images with a public address (Mobbin images, images on a brand page): first try placing them in Figma directly from that address.
- Image files captured by the browser: upload through the Figma connection's asset upload.
- Put each image in a frame with slightly rounded corners and a thin border; crop to the relevant area; do not alter the content.
- Mark points of interest with numbered circles over the image and explain them in the table beside it.
- Images of different brands on one comparison slide must share the same scale and the same step of the flow.

## From picture to evidence

Register, kinds of source, notes on the picture, sequences from a video: `visual-board.md`. Capture the same state for every product, in the same window. Beside the main way, look for empty, loading, error, confirmation and undo, as far as they can be reached without an account or an order.

## Required caption for every image

`[Brand] – [screen / step] – [model year or version] – Source: [link] – [capture date or video timestamp]`

## How many

- Full depth: 3 to 6 images per brand. Quick depth: 1 to 2 per brand.
- At least one slide that puts the brands side by side at the same step.

## Limits

- Images are used only to analyse and compare inside the report, always with their source.
- Do not capture pages with personal data or account details. Do not download portraits of people.
- Never copy a competitor's screen into your own design. Describe the pattern in words or draw a neutral wireframe.
- Never generate a mock screen and present it as a real one. A redrawn figure must be labelled "Redrawn for illustration".
- A report containing competitor screenshots is an internal document. If the user says the report will be published, remind them to check the rights to the images first.

## When an image cannot be placed

Keep its place: put an empty frame of the right size on the slide, with the screen name and the source link inside. On delivery, give an "Images to paste by hand" list (which slide, which link) and state the cause (which tool is missing, or which site blocked access).

---

## File: `references/slide-style.md`

# Slide style

The deck is a formal deliverable and is stored in the team's research library. It must be clean, professional and consistent.

This skill contains no company's brand identity. Identity comes from the user's template.

## Where identity comes from (in order of preference)

1. The Figma slide template the user links (in the brief, or in their own instructions)
2. A library or design system already enabled in the user's Figma, if they say to use it
3. The neutral style at the end of this file, which is the one look of every deck of this library

When there is a template, the template decides: logo, colours, fonts, cover layout, table style. Read the template before building (colour styles, text styles, layouts, components), then build the new slides from exactly those. The "Pictures first" and "Concise wording" rules below still apply on any template.

Never write the user's template link, colour values or brand name into any file of this skill.

## Logo

- Use only a logo that exists in the template. Do not redraw it, rebuild it from shapes or text, or take an image from the web.
- No logo in the template, or no template: a dashed box "LOGO" on the cover marks the place; the team fills it in or takes it away.

## Layout

- 1920×1080 frame. 12-column grid, 72 px margins. The title sits in the same position on every content slide.
- Slide foot: name and department of the author, "`<Company>` Confidential" or the company's mark, source, page number. The name of the report stands on the cover.
- Generous white space. One main idea per slide.
- Left-aligned. No justified text. No all-caps except short labels.

## Pictures first, then tables

Show the screen, the flow or the chart, and say in one line what it shows. Tables are for values that are looked up or compared cell by cell: one page in five at most, the full ones in the appendix. Next to a statement about a screen stands that screen, not its number.

- Competitor profile: the flow as real screens joined by arrows, with three or four observations beside the place they are about.
- Technical and legal constraints: table (constraint | requirement | design consequence | force | source).
- Comparison: brands × criteria matrix, cells coloured by score and carrying the number.
- Patterns: cards side by side (name | brands | strengths | weaknesses).
- Recommendations: one card each, with the screen it is taken from or a sketch; the table (recommendation | grounds | priority Must/Should/Could) in the appendix.
- Risks and open questions: table (item | impact | who answers).

Table style: dark header row with white letters; body rows alternating white and light grey, unless a colour in them already means something; thin light lines between rows, between columns and around the table; at most 6 rows × 6 columns per slide, split beyond that.

Semantic colours are used only in the score matrix and labels: good (green), medium (amber), poor (red). Always pair them with a number or word; never convey meaning by colour alone.

## Concise wording

- Slide title: one conclusion sentence, at most 12 words.
- Each table cell: at most 12 words. Each bullet: at most 12 words, at most 5 bullets per slide.
- Outside tables, at most about 40 words per slide. No paragraphs.
- Drop filler and lead-in sentences. Write figures, brand names, conclusions.
- Long detail and full reasoning go in the slide notes or the appendix, not on the face of the slide.

## Research library

Each report is a record in the team's research library. The cover always carries: Topic, Platform, Markets, Brands benchmarked, Author, Date, Version, and three to five keywords. The file name follows the convention so it can be found again.

## Neutral style (when there is no template)

- No brand: a dashed box "LOGO" marks the place.
- The values, faces and sizes of "One look for every deck" in `document-pages.md` of `xnm-figma-production`: cover filled with the main colour, serif titles, grey charts with the one thing that counts in the main colour. On a slide shown to a room: title 52, body 28 to 32, table text 24, captions and sources 20; what does not fit is divided, not made smaller. Good, medium, poor: green, amber, red, with a word.
- Section slides: light background, large number in the main colour, and what the section holds. Content slides: white.

---

## File: `references/visual-board.md`

# Pictures, notes on pictures, and the board

Read with `xnm-design-benchmark-research` when pictures are collected, annotated or shown together. Collecting is in `screenshots.md`; this page says how a picture becomes evidence and a board.

The page is held to `html-page.md` in the references of `xnm-presentation-website`: purpose first, main text 14 to 16, author, version and date in the footer.

## What can be done here
Look which tools really exist before promising anything, and say in one line what is missing.

| There is | So |
|---|---|
| a browser that can be driven | capture public pages, the same task and window for each product |
| image or web search only | find pages and official pictures; a hit is a pointer, it proves nothing until the page was opened |
| neither | work with pictures the user gives; list what to capture: product, screen, state, window |
| a video and `ffmpeg` | `python scripts/visual_board.py frames video.mp4 --at 0:03,0:07.5 --out frames/`, or `--changes` |
| Python | the board as one HTML file, checks, a plan for Figma |

No sign-in (the one exception: `public-feedback.md`), no way round a wall, no order, message or booking. A page that refuses is written down as not reached.

## The register
Each picture: `id` (VE-01) · product · feature · **state shown** · platform · version · market · language · window or device · captured · published · address · `source_type` · time in the video · how taken · limits · what it may be used for. Empty means not known; never guess a version.

| `source_type` | Carries |
|---|---|
| direct | what was on the screen that day |
| user | the same, on the user's word |
| documentation | what the maker says it does |
| marketing | what the maker wants to show. May be drawn, retouched, not yet built |
| review | what others saw, their version |
| secondary, unverified | a pointer, no judgement on it alone |

Concept studies are named as such in `state` and are not compared with products in use. A picture made or redrawn by a model is never evidence. The same picture twice counts once.

## Notes on a picture
- The place is `region`: left, top, width, height as shares of the picture (0 to 1). Measure on the picture itself; after building, open it and look whether each box sits on its thing.
- `kind`: works ✓, problem !, risk ?, interaction →, opportunity +, unclear …. Colour, sign, number and word say the same.
- `basis`: seen, estimated, inferred, hypothesis. Anything but "seen" gets a dashed box.
- One picture shows no behaviour. "A menu opens" needs two pictures or a video. Sizes, contrast, fonts and times are given only with `measured_by`, otherwise in words ("small beside the title").
- Three to six notes for a picture. Each belongs to a finding or an opportunity (`for`). What hangs together but not on a spot stands in the text.

## A sequence
Start · what is done · what appears · end; for each step its picture and time. A step that was not seen is a gap in the row, with its reason. Steps are counted (`count`) only if everything was seen from start to end (`complete`). A film that was cut or sped up gives order, not duration.

## The same conditions
Same task, state, window, language, signed in or not, a comparable plan or price. What cannot be made equal is written over the pictures (`note`). Not found is written as not found: where one looked, and never "does not have it".

## board.json
`python scripts/visual_board.py example demo/` writes a complete invented one; copy its form.

```
{"title","objective","date","language","scope",
 "products":[{"id","name","own":true for ours}],
 "evidence":[{"id","product","file","feature","state","platform","version","market","captured","published","url","source_type","timestamp","method","limits","restrictions","alt","facts":{any further condition, such as "plan":"free"}}],
 "same":["names of facts that have to be equal inside a comparison"],
 "annotations":[{"id","evidence","region":[x,y,w,h],"to":[x,y] for an arrow,"kind","basis","observation","impact","recommendation","confidence","for","measured_by"}],
 "comparisons":[{"title","evidence":[],"note"}],
 "sequences":[{"title","product","steps":[{"evidence","action","response","basis","timestamp"}],"complete","count"}],
 "criteria":[{"id","name","weight","anchors":{"1":"","5":""}}], "scores":[{"product","criterion","score" or null,"evidence":[],"why","confidence"}],
 "findings":[{"id","kind":"summary|strength|weakness|pattern|principle|avoid","text","evidence":[],"gives","costs","works_when","fails_when","alternative","cause","cause_basis":"stated|hypothesis"}],
 "opportunities":[{"id","title","gap","problem","who","improvement","benefit","downside","alternative","validate","metric","evidence":[],"findings":[],"research","scores":{"impact","evidence","difference","strategy","frequency","feasibility"},"feasibility_from","priority","must"}],
 "factors":{} to replace the weights, "concepts":[{"title","idea","file","differs"}], "missing":[{"product","what","why"}], "words":{} for headings in another language}
```
`gap`: parity, quality, shared, differentiation, need, innovation, avoid, advantage. `check` names what must be put right (stop) and what is to be said (look); `build` stops at the first kind. It cannot see whether a picture shows what its caption says: look at each one.

The page holds every picture in it, works without a network, shows notes on and off, products on and off, each picture in full size, and its sources. Open it with `xnm-browser-check` before it is handed over, wide and narrow, and look at the pictures of the run. For print or PDF: print it from the browser.

## Where it goes
| Wanted | Do | If that cannot be done here |
|---|---|---|
| Figma | `plan board.json --out plan.json`, then `xnm-figma-production`: a section for each comparison, picture as a locked layer in its proportions, each note an instance of one component, texts as text, names that say what it is. Give the link after reading the file back | say so, hand over plan, pictures and register; do not switch silently |
| A deck in Figma | `report-deck.md`, as before; pictures and notes from the same register | as said there |
| FigJam | findings, pictures and opportunities as groups with lines between them, room for remarks | the same content as a table to paste |
| A design canvas or report tool of the assistant | the same content in it, with sources, if such a tool is there | the HTML page |
| PowerPoint | one message a slide, picture large, notes as shapes of their own, source at the foot | the HTML page, and the slides as text |
| Nothing said | the HTML page if Python and pictures are there; otherwise the table with links | |

"Created" is said of something that was opened again and looked at. Pictures of others stay in the project and in the deliverable, with their source; they never go into a library, an example or a public page without the right to do so.

Order on the page: result, chances, what each way gives and costs, side by side, screen by screen, steps, matrix, our proposals (apart), what could not be shown, sources. Leave out what is empty. Pictures large, few words.

---

## File: `references/web.md`

# Module: web

Applies to brand websites (product pages, commerce, booking), signed-in account areas and web apps in any industry. An industry pack, when one is loaded, adds the sector's targets, criteria, constraints and law.

## Choosing targets

- Websites of direct competitors in the target market (use the correct country version)
- Websites that lead on this exact feature, including outside the industry (e-commerce, airlines, banking, SaaS)

## Sources

- The live site itself: open it and walk the flow where no sign-in is needed
- Help centre, product blog, press releases
- A web pattern library (e.g. Mobbin) if the session has a connection; public UX research (e.g. Baymard)
- Public performance data (PageSpeed Insights / CrUX)

Always record the access date, the country / language version, and desktop or mobile web.

## Extra profiling criteria

- Information architecture, navigation, search, where the feature lives
- Responsive behaviour: differences between desktop, tablet and mobile web
- Forms: number of fields, validation, saved progress, guest vs signed-in
- Conversion flow: steps to completion, transparency of price and fees
- Perceived performance: load speed, waiting states
- Cookie banner and consent flow
- Accessibility: keyboard, focus, screen reader, contrast
- Links to the app and other channels (shared sign-in, continue on another device)

## Technical constraints

- Browsers and devices to support; breakpoints
- Core Web Vitals, SEO, CMS and multiple languages
- Authentication, SSO, sessions
- Integrations: payments, maps, CRM, partner systems

## Legal requirements and standards – starting points for searching

- Accessibility: WCAG 2.2, European Accessibility Act, EN 301 549, ADA
- Personal data and cookies: GDPR and ePrivacy (EU), CCPA and other US state laws, PIPEDA and Quebec Law 25 (Canada), PIPL (China), DPDP Act (India), the Gulf states' data protection laws (Middle East)
- Language and direction: Arabic right-to-left versions for the Middle East, French for Canada
- Consumer protection: price transparency, right of withdrawal, dark patterns (EU Digital Services Act, Omnibus Directive), the e-commerce law of the target market
- Payments: PSD2/SCA, PCI DSS

## UX strategy

The proposal must state: where the feature sits in the page structure, behaviour on mobile web versus desktop, how far sign-in is required, and the performance target.

---

## File: `scripts/visual_board.py`

```python
#!/usr/bin/env python3
"""Turn collected pictures of products, notes on them and scores into one board: a self-contained HTML page with sources. Standard library only, no network.

  python visual_board.py check board.json                          what is missing, doubled, not comparable or not backed
  python visual_board.py build board.json --out board.html         the page: clean and annotated views, side by side, sequences, matrix, sources
  python visual_board.py plan board.json --out plan.json           frames, pictures and notes in pixels, for building editable layers in a design tool
  python visual_board.py frames video.mp4 --at 0:03.5,0:07 --out frames/     single frames at given times (needs ffmpeg)
  python visual_board.py frames video.mp4 --changes --out frames/            frames where the picture changes, doubles left out (needs ffmpeg)
  python visual_board.py example <new folder>                      an invented board with drawn screens, to see the form

The form of board.json stands in references/visual-board.md. Pictures are never changed: notes are a layer of their own, placed by shares of the
picture (0 to 1), so they stay in place at any size. What the script cannot know: whether a picture shows what its caption says.
Exit code: 0 good, 1 check found something that must be put right (build stops), 2 wrong call or unreadable file, 3 a needed program is missing.
"""
import argparse, base64, collections, hashlib, html, json, pathlib, re, shutil, struct, subprocess, sys

SOURCES = {"direct": "Direct observation", "user": "Given by the user", "documentation": "Official documentation", "marketing": "Official marketing", "review": "Third-party review", "secondary": "Secondary visual reference", "unverified": "Unverified"}
KINDS = {"works": ("Works well", "✓", "#1a7f37"), "problem": ("Problem", "!", "#c4281c"), "risk": ("Possible risk", "?", "#8a5a00"), "interaction": ("Interaction", "→", "#0b5cad"), "opportunity": ("Opportunity", "+", "#7a3db8"), "unclear": ("Not enough evidence", "…", "#57606a")}
BASIS = {"seen": "seen", "estimated": "estimated by eye", "inferred": "inferred", "hypothesis": "hypothesis"}
MEASURED = re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:px|pt|dp|rem|mm|ms|:1)\b|\b\d+(?:[.,]\d+)?\s?(?:seconds?|sec)\b", re.I)
GAPS = {"parity": "Others have it, we do not", "quality": "We have it, others do it better", "shared": "Weak everywhere", "differentiation": "A way to be different", "need": "Need shown by research", "innovation": "Worth an experiment", "avoid": "A fault not to repeat", "advantage": "Ours is better: keep it"}
FACTORS = {"impact": 25, "evidence": 20, "difference": 20, "strategy": 15, "frequency": 10, "feasibility": 10}      # a start, not a rule: "factors" on the board replaces it
FACTOR_NAMES = {"impact": "Effect on people", "evidence": "Strength of the evidence", "difference": "Sets us apart", "strategy": "Fits the strategy", "frequency": "How often used", "feasibility": "Feasible"}
EMPTY_WORDS = re.compile(r"^\W*(improve|enhance|optimi[sz]e|better|simplify|modernise|modernize|make)\b(?:\W+(?:the|our|its|a|more))*\W+(ux|ui|user experience|experience|design|interface|usability|app|product|look)\b[^,;:]{0,14}$", re.I)
TYPES = {"image/png": b"\x89PNG", "image/jpeg": b"\xff\xd8", "image/gif": b"GIF8", "image/webp": b"RIFF"}


class Wrong(Exception):
    pass
MARK = 'body::after{content:"xnm";content:"xnm" / "";position:fixed;right:6px;bottom:2px;z-index:40;font:9px/1 system-ui,sans-serif;letter-spacing:.1em;color:#6b7280;opacity:.45;pointer-events:none}'     # small mark of the library in the corner; "watermark": false in the file leaves it out


def picture(path):
    """(kind, width, height, bytes)"""
    raw = path.read_bytes()
    kind = next((k for k, m in TYPES.items() if raw.startswith(m)), None)
    if kind == "image/png":
        w, h = struct.unpack(">II", raw[16:24])
    elif kind == "image/gif":
        w, h = struct.unpack("<HH", raw[6:10])
    elif kind == "image/webp" and raw[8:12] == b"WEBP":
        form = raw[12:16]
        if form == b"VP8X":
            w, h = 1 + int.from_bytes(raw[24:27], "little"), 1 + int.from_bytes(raw[27:30], "little")
        elif form == b"VP8L":
            b = int.from_bytes(raw[21:25], "little")
            w, h = (b & 0x3FFF) + 1, (b >> 14 & 0x3FFF) + 1
        else:
            w, h = (x & 0x3FFF for x in struct.unpack("<HH", raw[26:30]))
    elif kind == "image/jpeg":
        i, w = 2, 0
        turned = False
        while i + 9 < len(raw):
            if raw[i] != 0xFF:
                i += 1
                continue
            m, n = raw[i + 1], struct.unpack(">H", raw[i + 2:i + 4])[0]
            if m == 0xE1 and raw[i + 4:i + 10] == b"Exif\0\0":
                turned = exif_turned(raw[i + 10:i + 2 + n])
            if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", raw[i + 5:i + 9])
                break
            i += 2 + n
        if not w:
            raise Wrong("%s: the size of the picture cannot be read" % path)
        if turned:
            w, h = h, w
    else:
        raise Wrong("%s is no PNG, JPEG, GIF or WebP picture" % path)
    return kind, w, h, raw


def exif_turned(t):
    """True when the browser will turn the picture by 90 degrees."""
    try:
        e = "<" if t[:2] == b"II" else ">"
        at = struct.unpack(e + "I", t[4:8])[0]
        for k in range(struct.unpack(e + "H", t[at:at + 2])[0]):
            tag, _, _, v = struct.unpack(e + "HHIH", t[at + 2 + 12 * k:at + 12 + 12 * k])
            if tag == 0x0112:
                return v >= 5
    except struct.error:
        pass
    return False


def load(path):
    path = pathlib.Path(path)
    b = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(b, dict):
        raise Wrong("%s is no board" % path)
    b["_root"] = path.resolve().parent
    for k in ("products", "evidence", "annotations", "comparisons", "sequences", "criteria", "scores", "findings", "opportunities", "concepts", "missing"):
        b.setdefault(k, [])
        if not isinstance(b[k], list) or not all(isinstance(x, dict) for x in b[k]):
            raise Wrong("%s: \"%s\" is a list of records" % (path, k))
    return b


def file_of(b, e):
    p = (b["_root"] / e["file"]).resolve()
    if b["_root"] not in p.parents:
        raise Wrong("%s: the picture %s lies outside of the folder of the board" % (e.get("id"), e["file"]))
    return p


def check(b):
    """[(level, text)]: "stop" must be put right before a board is built, "look" is said on the board or in the answer."""
    out = []
    stop, look = lambda t: out.append(("stop", t)), lambda t: out.append(("look", t))
    products = {p.get("id"): p for p in b["products"]}
    if not b.get("title") or not b.get("objective"):
        stop("the board has no title or no objective")
    evidence, sums = {}, collections.defaultdict(list)
    for name in ("products", "evidence", "annotations", "comparisons", "sequences", "criteria", "findings", "opportunities"):
        ids = collections.Counter(x.get("id") for x in b[name] if x.get("id") or name in ("products", "evidence", "annotations", "criteria", "opportunities"))
        for i, n in ids.items():
            if not i or n > 1:
                stop("%s: %s" % (name, "an entry has no id" if not i else "id %s is used twice" % i))
    for e in b["evidence"]:
        i = e.get("id")
        evidence[i] = e
        if e.get("product") not in products:
            stop("%s: product %r is not in the list of products" % (i, e.get("product")))
        if str(e.get("source_type", "")).lower() in ("ai", "generated", "ai-generated", "mockup", "redrawn"):
            stop("%s: a made picture is no evidence of a product. Put it under \"concepts\"" % i)
        elif e.get("source_type") not in SOURCES:
            stop("%s: source_type %r is none of %s" % (i, e.get("source_type"), ", ".join(SOURCES)))
        if e.get("source_type") != "user" and not re.match(r"https?://[^\s/]+\.[^\s]+", str(e.get("url", ""))):
            stop("%s: no address of the source" % i)
        if not e.get("state"):
            look("%s: no word on which screen or state it shows" % i)
        if not e.get("captured") and not e.get("published"):
            look("%s: neither the day of capture nor of publication is known" % i)
        if not isinstance(e.get("facts", {}), dict):
            stop("%s: \"facts\" is a list of names with values" % i)
            e["facts"] = {}
        if not e.get("version"):
            look("%s: version not known" % i)
        if e.get("file"):
            try:
                p = file_of(b, e)
                e["_pic"] = picture(p)
                sums[hashlib.sha256(e["_pic"][3]).hexdigest()].append(i)
            except (OSError, Wrong, struct.error) as err:
                stop("%s: %s" % (i, err))
        else:
            look("%s: no picture, only a reference" % i)
    for same in sums.values():
        if len(same) > 1:
            (stop if len({evidence[i].get("product") for i in same}) > 1 else look)("%s are the same picture%s" % (", ".join(same), " under different products" if len({evidence[i].get("product") for i in same}) > 1 else ": it counts once"))
    for pid in products:
        held = {e["version"] for e in b["evidence"] if e.get("product") == pid and e.get("version")}
        if len(held) > 1:
            look("%s: pictures from different versions (%s)" % (products[pid].get("name", pid), ", ".join(sorted(map(str, held)))))
        if not any(e.get("product") == pid and e.get("_pic") for e in b["evidence"]):
            look("%s: no picture at all" % products[pid].get("name", pid))
    in_sequence = {s.get("evidence") for q in b["sequences"] for s in q.get("steps", [])}
    for a in b["annotations"]:
        i, e, r = a.get("id"), evidence.get(a.get("evidence")), a.get("region")
        if not e or not e.get("_pic"):
            stop("%s: there is no picture %r" % (i, a.get("evidence")))
            continue
        if not (isinstance(r, list) and len(r) == 4 and all(type(x) in (int, float) and x == x for x in r) and 0 <= r[0] and 0 <= r[1] and r[2] > 0 and r[3] > 0 and r[0] + r[2] <= 1.0001 and r[1] + r[3] <= 1.0001):
            stop("%s: region is [left, top, width, height] as shares of the picture, 0 to 1; it holds %r" % (i, r))
        to = a.get("to")
        if to is not None and not (isinstance(to, list) and len(to) == 2 and all(type(x) in (int, float) and 0 <= x <= 1 for x in to)):
            stop("%s: \"to\" is [left, top], 0 to 1" % i)
        if a.get("kind") not in KINDS:
            stop("%s: kind %r is none of %s" % (i, a.get("kind"), ", ".join(KINDS)))
        if a.get("basis") not in BASIS:
            stop("%s: basis %r is none of %s" % (i, a.get("basis"), ", ".join(BASIS)))
        if not a.get("observation"):
            stop("%s: no observation" % i)
        if a.get("basis") == "seen" and a.get("kind") == "interaction" and a.get("evidence") not in in_sequence:
            stop("%s: what happens after a touch cannot be seen in one picture. Make it a sequence, or call it inferred" % i)
        if a.get("basis") in ("seen", None) and e.get("source_type") == "marketing" and a.get("kind") in ("works", "problem", "interaction"):
            look("%s: judged on a marketing picture, which may not be the product as it is" % i)
        if MEASURED.search(" ".join(str(a.get(k, "")) for k in ("observation", "impact"))) and not a.get("measured_by"):
            stop("%s: names a measured value without \"measured_by\"" % i)
    named = {x.get("id") for x in b["findings"] + b["opportunities"] if x.get("id")}
    for a in b["annotations"]:
        if a.get("for") and a["for"] not in named:
            stop("%s belongs to %s, which does not exist" % (a.get("id"), a["for"]))
        elif not a.get("for") and named:
            look("%s belongs to no finding and no opportunity" % a.get("id"))
    for c in b["comparisons"]:
        held = [evidence.get(i) for i in c.get("evidence", [])]
        if None in held or not held:
            stop("comparison \"%s\" names evidence that does not exist" % c.get("title"))
            continue
        for k, word in [("platform", "platforms"), ("state", "states"), ("market", "markets")] + [(k, "values of " + k) for k in b.get("same", [])]:
            values = {str(e.get(k) or (e.get("facts") or {}).get(k)) for e in held if e.get(k) or (e.get("facts") or {}).get(k)}
            if k in b.get("same", []) and any(not (e.get("facts") or {}).get(k) for e in held):
                look("comparison \"%s\": %s is not known for %s" % (c.get("title"), k, ", ".join(e["id"] for e in held if not (e.get("facts") or {}).get(k))))
            if len(values) > 1 and not c.get("note"):
                look("comparison \"%s\" puts different %s side by side (%s) without a note" % (c.get("title"), word, ", ".join(sorted(values))))
    for q in b["sequences"]:
        if q.get("product") not in products:
            stop("sequence \"%s\": product %r is not in the list" % (q.get("title"), q.get("product")))
        for n, s in enumerate(q.get("steps", []), 1):
            if s.get("evidence") and not evidence.get(s["evidence"], {}).get("_pic"):
                stop("sequence \"%s\", step %d: there is no picture %s" % (q.get("title"), n, s["evidence"]))
            if s.get("basis") == "seen" and not s.get("evidence"):
                stop("sequence \"%s\", step %d: seen, but without a picture" % (q.get("title"), n))
        if q.get("count") is not None and (q.get("complete") is not True or any(s.get("basis") != "seen" for s in q.get("steps", []))):
            stop("sequence \"%s\": steps are counted only when all of them were seen from start to end" % q.get("title"))
    criteria = {c.get("id"): c for c in b["criteria"]}
    for c in b["criteria"]:
        if type(c.get("weight", 1)) not in (int, float) or c.get("weight", 1) <= 0:
            stop("criterion %s: the weight is a number above 0" % c.get("id"))
        if not c.get("anchors"):
            look("criterion %s: nothing says what a low and a high score means" % c.get("id"))
    for s in b["scores"]:
        where = "score %s / %s" % (s.get("product"), s.get("criterion"))
        if s.get("product") not in products or s.get("criterion") not in criteria:
            stop("%s: no such product or criterion" % where)
        v = s.get("score")
        if v is None:
            continue
        if type(v) not in (int, float) or not 1 <= v <= 5:
            stop("%s: a score is 1 to 5, or null when it is not known" % where)
        names = s.get("evidence") or []
        if not names or any(i not in evidence for i in names):
            stop("%s: a score needs evidence that is on the board" % where)
        elif any(evidence[i].get("product") != s.get("product") for i in names):
            stop("%s: rests on a picture of another product" % where)
        elif all(evidence[i].get("source_type") in ("marketing", "unverified") for i in names):
            look("%s: rests only on marketing or unverified material" % where)
    for f in b["findings"]:
        if f.get("kind") not in ("strength", "weakness", "pattern", "opportunity", "principle", "avoid", "summary"):
            stop("finding %r: kind is strength, weakness, pattern, opportunity, principle, avoid or summary" % f.get("text", "")[:40])
        if any(i not in evidence for i in f.get("evidence", [])):
            stop("finding %r names evidence that does not exist" % f.get("text", "")[:40])
        if not f.get("evidence") and f.get("kind") != "summary":
            look("finding %r names no evidence: it is shown as a hypothesis" % f.get("text", "")[:40])
        if f.get("cause") and f.get("cause_basis") not in ("stated", "hypothesis"):
            stop("finding %r: a cause is \"stated\" by the maker, with its source, or a \"hypothesis\"" % f.get("text", "")[:40])
        if re.search(r"\b(no|none|not|never|lacks?|missing|without)\b", f.get("text", ""), re.I) and f.get("kind") in ("weakness", "opportunity") and not f.get("looked"):
            look("finding %r says that something is not there: \"looked\" says where one looked" % f.get("text", "")[:40])
    own = {p.get("id") for p in b["products"] if p.get("own")}
    has_own = any(e.get("product") in own for e in b["evidence"])
    factors = b.get("factors") or FACTORS
    if not isinstance(factors, dict) or not factors or any(type(v) not in (int, float) or v <= 0 for v in factors.values()):
        stop("factors: a name and a weight above 0 for each")
    for o in b["opportunities"]:
        i = o.get("id")
        if not o.get("title") or EMPTY_WORDS.search(o.get("title", "")):
            stop("%s: %r would fit any product. Say what is improved, for whom, where" % (i, o.get("title")))
        for k in ("problem", "who", "improvement", "downside", "validate"):
            if not o.get(k):
                look("%s: nothing on \"%s\"" % (i, k))
        if o.get("gap") not in GAPS:
            stop("%s: gap %r is none of %s" % (i, o.get("gap"), ", ".join(GAPS)))
        if o.get("gap") in ("parity", "quality", "advantage") and not has_own:
            stop("%s: a comparison with our own product needs evidence of our own product (\"own\": true)" % i)
        if o.get("gap") == "need" and not o.get("research"):
            stop("%s: a need is shown by research with people, not by what others built. Name it under \"research\", or take another kind" % i)
        refs = o.get("evidence", []) + o.get("findings", [])
        if any(x not in evidence and x not in named for x in refs):
            stop("%s names evidence or findings that do not exist" % i)
        if not refs:
            look("%s names no evidence: it is shown as a hypothesis" % i)
        for k, v in (o.get("scores") or {}).items():
            if k not in factors:
                stop("%s: %r is none of the factors" % (i, k))
            elif v is not None and (type(v) not in (int, float) or not 1 <= v <= 5):
                stop("%s: %s is 1 to 5, or null when it is not known" % (i, k))
        if (o.get("scores") or {}).get("feasibility") is not None and not o.get("feasibility_from"):
            stop("%s: who said how feasible it is? Give \"feasibility_from\", or null" % i)
    return out


def ranked(b):
    """[(opportunity, weighted mean or None, share covered)]: what must be dealt with whatever its score first, then by mean; the unknown last."""
    factors = b.get("factors") or FACTORS
    whole, out = sum(factors.values()), []
    for o in b["opportunities"]:
        held = {k: v for k, v in (o.get("scores") or {}).items() if v is not None}
        got = sum(factors[k] for k in held)
        out.append((o, sum(factors[k] * v for k, v in held.items()) / got if got and got / whole >= b.get("least_coverage", 0.6) else None, got / whole))
    return sorted(out, key=lambda x: (not x[0].get("must"), -(x[1] or 0)))


def totals(b):
    """{product: (weighted mean or None, share of the weights that is covered)}"""
    whole, out = sum(c.get("weight", 1) for c in b["criteria"]), {}
    weight = {c["id"]: c.get("weight", 1) for c in b["criteria"]}
    for p in b["products"]:
        held = {s["criterion"]: s["score"] for s in b["scores"] if s.get("product") == p["id"] and s.get("score") is not None}
        got = sum(weight[c] for c in held)
        cover = got / whole if whole else 0
        out[p["id"]] = (sum(weight[c] * v for c, v in held.items()) / got if got and cover >= b.get("least_coverage", 0.6) else None, cover)
    return out


# ---------------------------------------------------------------- the page
CSS = """
:root{--ink:#1c1f23;--soft:#57606a;--line:#d0d7de;--paper:#fff;--ground:#f6f7f8;font-synthesis:none}
*{box-sizing:border-box}body{margin:0;background:var(--ground);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
main,.top>div{max-width:1480px;margin:0 auto;padding:0 32px}header.page{background:var(--paper);padding:56px 0 32px;border-bottom:1px solid var(--line)}header.page>div{max-width:1480px;margin:0 auto;padding:0 32px}
h1{font-size:38px;line-height:1.15;letter-spacing:-.015em;margin:0 0 12px;max-width:24em;text-wrap:balance}h2{font-size:26px;line-height:1.25;margin:0 0 6px;letter-spacing:-.01em;text-wrap:balance}h3{font-size:18px;line-height:1.35;margin:0 0 6px}p{margin:0 0 12px;max-width:72ch}
.lead{font-size:19px;max-width:62ch}.soft{color:var(--soft)}section{padding:48px 0 8px}section>p{margin-bottom:20px}.small,figcaption,td .soft{font-size:14px;line-height:1.45}
.top{position:sticky;top:0;z-index:3;background:var(--paper);border-bottom:1px solid var(--line)}.top>div{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;padding-top:10px;padding-bottom:10px}
.top fieldset{display:flex;flex-wrap:wrap;gap:4px 14px;border:0;margin:0;padding:0}.top legend{float:left;line-height:32px;padding:0;margin-right:10px;font-weight:600}label{display:inline-flex;gap:7px;align-items:center;min-height:32px;cursor:pointer}input{width:18px;height:18px;margin:0;accent-color:#1c1f23}
:focus-visible{outline:3px solid #0b5cad;outline-offset:2px}
.row{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start;margin-bottom:28px}figure{margin:0;min-width:0}.row>figure{flex:var(--r) 1 calc(var(--r)*300px);max-width:calc(var(--r)*640px)}
.shot{position:relative;display:block;width:100%;padding:0;border:1px solid var(--line);background:#fff;cursor:zoom-in;font:inherit;color:inherit;text-align:left}.shot img{display:block;width:100%;height:auto}.shot svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
figcaption{padding-top:8px}figcaption strong{font-size:16px}
.study{display:grid;grid-template-columns:minmax(0,var(--w)) minmax(280px,1fr);gap:32px;margin-bottom:48px;align-items:start}.notes{list-style:none;margin:0;padding:0}.notes li{display:grid;grid-template-columns:30px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--line)}.notes li:first-child{border-top:0;padding-top:0}
.mark{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--c);color:#fff;font-weight:700;font-size:14px}.kind{color:var(--c);font-weight:600}.notes p{margin:2px 0 4px}
.film{display:flex;gap:12px;overflow-x:auto;padding-bottom:12px;margin-bottom:28px;align-items:flex-start}.film figure{flex:0 0 auto;width:calc(var(--r)*340px);max-width:78vw;min-width:150px}.film .gap{width:190px;border:2px dashed var(--soft);padding:16px;min-height:150px;background:var(--paper)}
.table{overflow-x:auto;margin-bottom:24px;background:var(--paper);border:1px solid var(--line)}table{border-collapse:collapse;width:100%;font-size:15px}th,td{padding:10px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}thead th{background:var(--ground);font-size:14px}tr:last-child>*{border-bottom:0}td b{font-variant-numeric:tabular-nums;font-size:18px}
ul.plain{margin:0 0 20px;padding-left:20px;max-width:80ch}ul.plain li{margin-bottom:8px}.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px 48px}
.ours{border:2px solid var(--ink);padding:24px;background:var(--paper);margin-bottom:24px}.empty{border:2px dashed var(--soft);padding:16px;background:var(--paper);margin-bottom:12px}
.chance{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:12px 40px;padding:24px 0;border-top:1px solid var(--line)}.chance h3{font-size:20px}.chance dl{display:grid;grid-template-columns:130px 1fr;gap:6px 16px;margin:0}dt{font-weight:600}dd{margin:0}.must{color:#a3180d}.map td{height:76px;width:28%}section>h2+.row,section>h2+.study,section>h2+div,section>h2+h3{margin-top:18px}
@media(max-width:860px){.chance{grid-template-columns:minmax(0,1fr)}.chance dl{grid-template-columns:1fr}dd{margin-bottom:6px}}
body.clean .shot svg{display:none}[hidden]{display:none!important}
dialog{border:0;padding:0;width:100vw;height:100vh;max-width:none;max-height:none;background:#22262b;color:#fff}dialog .bar{display:flex;gap:16px;align-items:center;justify-content:space-between;padding:10px 20px;position:sticky;top:0;left:0;background:#22262b;z-index:1}dialog button{font:inherit;padding:8px 16px;min-height:44px;background:#fff;color:#1c1f23;border:0;cursor:pointer}dialog .big{position:relative;width:max-content;margin:0 auto}dialog .big img{display:block}dialog .big svg{position:absolute;inset:0;width:100%;height:100%}
@media(max-width:860px){main,.top>div,header.page>div{padding-left:16px;padding-right:16px}h1{font-size:28px}.study{grid-template-columns:minmax(0,1fr)}.top{position:static}.row>figure{flex-basis:min(100%,calc(var(--r)*300px))}}
@media print{.top,dialog{display:none}body{background:#fff}section{break-before:page;padding-top:0}figure,.notes li,tr{break-inside:avoid}.film{flex-wrap:wrap}.shot{cursor:auto}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""
JS = """
const $=(s,r=document)=>[...r.querySelectorAll(s)];
document.getElementById('notes').addEventListener('change',e=>document.body.classList.toggle('clean',!e.target.checked));
$('input[name=product]').forEach(i=>i.addEventListener('change',()=>{const on=new Set($('input[name=product]:checked').map(x=>x.value));$('[data-product]').forEach(x=>x.hidden=!on.has(x.dataset.product))}));
const box=document.querySelector('dialog'),big=box.querySelector('.big'),name=box.querySelector('.name');
$('.shot').forEach(b=>b.addEventListener('click',()=>{big.replaceChildren(...[...b.children].map(c=>c.cloneNode(true)));name.textContent=b.getAttribute('aria-label');const i=big.querySelector('img');i.style.width=Math.max(i.naturalWidth/(window.devicePixelRatio||1),Math.min(i.naturalWidth,innerWidth-48))+'px';box.showModal()}));
box.querySelector('button').addEventListener('click',()=>box.close());
"""
esc = lambda t: html.escape(str(t if t is not None else ""), quote=True)


def places(notes, w, h):
    """[(note, number, box in pixels, centre of the marker)]. A marker stands at a corner of its box, beside the content, inside the picture and apart from the others."""
    r = max(14.0, min(w, h) * 0.03, w * 0.016)
    out, taken = [], []
    for n, a in enumerate(notes, 1):
        x, y, bw, bh = a["region"][0] * w, a["region"][1] * h, a["region"][2] * w, a["region"][3] * h
        spots = [(x - r * .4, y - r * .4), (x + bw + r * .4, y - r * .4), (x - r * .4, y + bh + r * .4), (x + bw + r * .4, y + bh + r * .4), (x + bw / 2, y - r * 1.2), (x + bw / 2, y + bh + r * 1.2), (x - r * 1.3, y + bh / 2), (x + bw + r * 1.3, y + bh / 2)]
        keep = lambda v, top: min(max(v, r + 2), top - r - 2)
        spots = [(keep(a_, w), keep(b_, h)) for a_, b_ in spots]
        apart = lambda s: all((s[0] - t[0]) ** 2 + (s[1] - t[1]) ** 2 >= (2.15 * r) ** 2 for t in taken)
        free = [s for s in spots if apart(s)]
        if not free:             # many notes on one spot: the nearest free place around the box
            step = r * 1.1
            free = sorted((s for i in range(int(w / step) + 1) for j in range(int(h / step) + 1) for s in [(keep(i * step, w), keep(j * step, h))] if apart(s)), key=lambda s: (s[0] - spots[0][0]) ** 2 + (s[1] - spots[0][1]) ** 2)
        spot = (free or spots)[0]
        taken.append(spot)
        out.append((a, n, (x, y, bw, bh), spot))
    return out, r


def layer(notes, w, h):
    if not notes:
        return ""
    placed, r = places(notes, w, h)
    line = max(2.0, r * .16)
    out = ['<svg viewBox="0 0 %d %d" aria-hidden="true" font-family="system-ui,sans-serif">' % (w, h)]
    for a, n, (x, y, bw, bh), (cx, cy) in placed:
        colour = KINDS[a["kind"]][2]
        dash = "" if a["basis"] == "seen" else ' stroke-dasharray="%.1f %.1f"' % (line * 4, line * 2.5)
        shape = 'x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="none"' % (x, y, bw, bh, line * 1.5)
        out.append('<g data-note="%s"><rect %s stroke="#fff" stroke-width="%.1f"/><rect class="box" %s stroke="%s" stroke-width="%.1f"%s/>' % (esc(a["id"]), shape, line * 2.2, shape, colour, line, dash))
        if a.get("to"):
            tx, ty, sx, sy = a["to"][0] * w, a["to"][1] * h, x + bw / 2, y + bh / 2
            d = max(((tx - sx) ** 2 + (ty - sy) ** 2) ** .5, 1)
            ux, uy = (tx - sx) / d, (ty - sy) / d
            head = "M%.1f %.1fL%.1f %.1fL%.1f %.1fZ" % (tx, ty, tx - ux * r - uy * r * .6, ty - uy * r + ux * r * .6, tx - ux * r + uy * r * .6, ty - uy * r - ux * r * .6)
            for col, wide in (("#fff", line * 2.4), (colour, line * 1.2)):
                out.append('<path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-width="%.1f"/><path d="%s" fill="%s"/>' % (sx, sy, tx - ux * r * .8, ty - uy * r * .8, col, wide, head, col))
        out.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#fff" stroke-width="%.1f"/><text x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="central" fill="#fff" font-weight="700" font-size="%.1f">%d</text></g>' % (cx, cy, r, colour, line, cx, cy, r * 1.15, n))
    return "".join(out) + "</svg>"


def shot(b, e, notes, products):
    kind, w, h, raw = e["_pic"]
    what = "%s: %s" % (products[e["product"]]["name"], e.get("state") or e.get("feature") or e["id"])
    if e["id"] not in b["_shown"]:
        b["_shown"][e["id"]] = "data:%s;base64,%s" % (kind, base64.b64encode(raw).decode())
    return '<button type="button" class="shot" aria-label="%s. Show in full size"><img src="%s" width="%d" height="%d" alt="%s">%s</button>' % (esc(what), b["_shown"][e["id"]], w, h, esc(e.get("alt") or what), layer(notes, w, h))


def caption(e, products, more=""):
    facts = [e.get("version") and "version %s" % e["version"] or "version not known", e.get("platform"), e.get("market"), *("%s %s" % x for x in (e.get("facts") or {}).items()), e.get("captured") and "captured %s" % e["captured"] or e.get("published") and "published %s" % e["published"] or "date not known", e.get("timestamp") and "at %s" % e["timestamp"]]
    warn = "" if e["source_type"] in ("direct", "user", "documentation") else " <strong class=\"small\">%s</strong>." % {"marketing": "Marketing picture, may differ from the product", "review": "From a review by others", "secondary": "Second-hand picture", "unverified": "Not verified"}[e["source_type"]]
    return "<figcaption><strong>%s</strong><br>%s%s<br><span class=\"soft\">%s · <a href=\"#%s\">%s</a></span>%s</figcaption>" % (esc(products[e["product"]]["name"]), esc(e.get("state") or ""), more, esc(", ".join(x for x in facts if x)), esc(e["id"]), esc(e["id"]), warn)


def rests(f):
    return " <span class=\"soft small\">%s</span>" % (", ".join('<a href="#%s">%s</a>' % (esc(i), esc(i)) for i in f["evidence"]) if f.get("evidence") else "Hypothesis: no picture shows it")


def build(b):
    products, ev = {p["id"]: p for p in b["products"]}, {e["id"]: e for e in b["evidence"]}
    b["_shown"] = {}
    of = collections.defaultdict(list)
    for a in b["annotations"]:
        of[a["evidence"]].append(a)
    say = lambda k: b.get("words", {}).get(k, k)
    parts = []

    def section(title, body, intro=""):
        parts.append("<section><h2>%s</h2>%s%s</section>" % (esc(say(title)), "<p class=\"soft\">%s</p>" % esc(intro) if intro else "", body))
    found = lambda *k: [f for f in b["findings"] if f["kind"] in k]
    lines = lambda fs: "<ul class=\"plain\">%s</ul>" % "".join("<li>%s%s</li>" % (esc(f["text"]), rests(f) if f["kind"] != "summary" or f.get("evidence") else "") for f in fs)
    if found("summary"):
        section("What we found", lines(found("summary")))
    if b["opportunities"]:
        order, factors, body = ranked(b), b.get("factors") or FACTORS, ""
        for o, mean, cover in order:
            facts = "".join("<dt>%s</dt><dd>%s</dd>" % (esc(say(t)), esc(o[k])) for k, t in (("problem", "Problem"), ("who", "For whom, when"), ("benefit", "What it may bring"), ("downside", "What it may cost"), ("alternative", "Another way"), ("constraints", "Limits"), ("validate", "How to find out"), ("metric", "How to measure")) if o.get(k))
            score = "%.1f, %s %d%%" % (mean, say("known:"), round(100 * cover)) if mean is not None else "%s %d%%" % (say("not ranked, known:"), round(100 * cover))
            body += '<article id="%s" class="chance"><div><h3>%s</h3><p class="small"><strong>%s</strong> · %s%s</p>%s<p>%s</p></div><dl class="small">%s</dl></article>' % (
                esc(o["id"]), esc(o["title"]), esc(say(GAPS[o["gap"]])), esc(score if not o.get("must") else say("outside the ranking")), " · " + esc(o["priority"]) if o.get("priority") else "",
                "<p class=\"must\"><strong>! %s</strong></p>" % esc(o["must"]) if o.get("must") else "", esc(o.get("improvement", "")) + rests({"evidence": o.get("evidence", []) + o.get("findings", [])}), facts)
        level = lambda v: 0 if v >= 3.67 else 1 if v >= 2.34 else 2
        grid, loose = [[[] for _ in range(3)] for _ in range(3)], []
        for o, _, _ in order:
            s = o.get("scores") or {}
            (grid[level(s["impact"])][2 - level(s["evidence"])] if s.get("impact") and s.get("evidence") else loose).append(o)
        link = lambda o: '<a href="#%s">%s</a>' % (esc(o["id"]), esc(o["title"]))
        if any(c for row in grid for c in row):
            body += '<h3>%s</h3><div class="table" tabindex="0" role="region" aria-label="%s"><table class="map"><thead><tr><th></th>%s</tr></thead><tbody>%s</tbody></table></div>%s' % (
                esc(say("Effect against evidence")), esc(say("Effect against evidence")), "".join('<th scope="col">%s</th>' % esc(say(x)) for x in ("Weak evidence", "Some evidence", "Strong evidence")),
                "".join('<tr><th scope="row">%s</th>%s</tr>' % (esc(say(t)), "".join("<td>%s%s</td>" % ("<br>".join(map(link, c)), "<br><span class=\"soft\">%s</span>" % esc(say(hint)) if c and hint else "") for c, hint in zip(row, hints))) for t, row, hints in zip(("Great effect", "Some effect", "Little effect"), grid, (("Find out first", "", "Do it"), ("", "", ""), ("Leave it", "", "")))),
                "<p class=\"small\">%s: %s</p>" % (esc(say("Not placed, because effect or evidence is not known")), ", ".join(map(link, loose))) if loose else "")
        body += "<p class=\"small soft\">%s: %s. %s</p>" % (esc(say("Weights")), esc(", ".join("%s %g" % (say(FACTOR_NAMES.get(k, k)), v) for k, v in factors.items())), esc(say("Unknown factors are left out and lower what is known. What concerns access, law, privacy or safety stands outside the ranking.")))
        section("Where we can do better", body)
    if any(f.get("gives") or f.get("costs") for f in b["findings"]):
        rows = "".join('<tr id="%s"><th scope="row">%s</th><td>%s%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (esc(f.get("id", "")), esc({"strength": "✓ ", "weakness": "! "}.get(f["kind"], "") + f["text"]), esc(f.get("gives", "")), rests(f), esc(f.get("costs", "")),
                       esc(" ".join(x for x in (f.get("works_when") and say("Works when") + " " + f["works_when"] + ".", f.get("fails_when") and say("Fails when") + " " + f["fails_when"] + ".") if x)), esc(" ".join(x for x in (f.get("alternative"), f.get("cause") and "%s: %s" % (say("Possible reason, not confirmed") if f["cause_basis"] == "hypothesis" else say("Reason given by the maker"), f["cause"])) if x))) for f in b["findings"] if f.get("gives") or f.get("costs"))
        section("What each way gives and costs", '<div class="table" tabindex="0" role="region" aria-label="%s"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (esc(say("What each way gives and costs")), "".join('<th scope="col">%s</th>' % esc(say(x)) for x in ("Finding", "Gives", "Costs", "When", "Another way, and why it may be so")), rows))
    for c in b["comparisons"]:
        figures = "".join('<figure data-product="%s" style="--r:%.4f">%s%s</figure>' % (esc(e["product"]), e["_pic"][1] / e["_pic"][2], shot(b, e, of[e["id"]], products), caption(e, products)) if e.get("_pic") else
                          '<figure class="empty" data-product="%s" style="--r:.6"><strong>%s</strong><p>%s</p>%s</figure>' % (esc(e["product"]), esc(products[e["product"]]["name"]), esc(say("No picture could be obtained")), caption(e, products)) for e in (ev[i] for i in c["evidence"]))
        section(c.get("title", ""), '<div class="row">%s</div>' % figures, c.get("note", ""))
    study = "".join('<div class="study" data-product="%s" style="--w:%dpx"><figure>%s%s</figure><ol class="notes">%s</ol></div>' % (
        esc(e["product"]), min(900, max(360, round(640 * e["_pic"][1] / e["_pic"][2]))), shot(b, e, of[i], products), caption(e, products),
        "".join('<li style="--c:%s"><span class="mark">%d</span><div><span class="kind">%s %s</span> <span class="soft small">%s · %s</span><p>%s</p>%s%s%s</div></li>' % (
            KINDS[a["kind"]][2], n, KINDS[a["kind"]][1], esc(say(KINDS[a["kind"]][0])), esc(a["id"]), esc(say(BASIS[a["basis"]]) + (", measured with " + a["measured_by"] if a.get("measured_by") else "") + (", " + a["confidence"] if a.get("confidence") else "")), esc(a["observation"]),
            '<p class="small">%s</p>' % esc(a["impact"]) if a.get("impact") else "", '<p class="small"><strong>%s</strong> %s</p>' % (esc(say("For us:")), esc(a["recommendation"])) if a.get("recommendation") else "",
            '<p class="small"><a href="#%s">%s</a></p>' % (esc(a["for"]), esc(a["for"])) if a.get("for") else "") for n, a in enumerate(of[i], 1))) for i, e in ev.items() if of[i])
    if study:
        section("Screen by screen", study)
    if b["sequences"]:
        rows = ""
        for q in b["sequences"]:
            steps = ""
            for n, s in enumerate(q["steps"], 1):
                e = ev.get(s.get("evidence"))
                text = "%d. %s" % (n, esc(s.get("action", "")))
                if e:
                    steps += '<figure style="--r:%.4f">%s<figcaption><strong>%s</strong><br>%s<br><span class="soft">%s · <a href="#%s">%s</a></span></figcaption></figure>' % (e["_pic"][1] / e["_pic"][2], shot(b, e, [], products), text, esc(s.get("response", "")), esc(say(BASIS.get(s.get("basis"), "inferred")) + (", at " + s["timestamp"] if s.get("timestamp") else "")), esc(e["id"]), esc(e["id"]))
                else:
                    steps += '<figure class="gap"><strong>%s</strong><p class="small">%s</p></figure>' % (text, esc(s.get("response") or say("Not seen: this step is not in the material")))
            rows += '<div data-product="%s"><h3>%s: %s</h3><p class="small soft">%s</p><div class="film" tabindex="0" role="group" aria-label="%s">%s</div></div>' % (esc(q["product"]), esc(products[q["product"]]["name"]), esc(q.get("title", "")), esc("%d steps, seen from start to end" % q["count"] if q.get("count") is not None else q.get("note") or say("Not seen from start to end, so the steps are not counted")), esc(q.get("title", "")), steps)
        section("Step by step", rows)
    if b["criteria"]:
        score = {(s["product"], s["criterion"]): s for s in b["scores"]}
        sums = totals(b)
        head = "<tr><th scope=\"col\">%s</th><th scope=\"col\">%s</th>%s</tr>" % (esc(say("Criterion")), esc(say("Weight")), "".join('<th scope="col" data-product="%s">%s</th>' % (esc(p["id"]), esc(p["name"])) for p in b["products"]))
        body = ""
        for c in b["criteria"]:
            cells = ""
            for p in b["products"]:
                s = score.get((p["id"], c["id"]))
                cells += '<td data-product="%s">%s</td>' % (esc(p["id"]), "<b>%s</b> %s%s%s" % (esc(s["score"]), esc(s.get("why", "")), rests(s), "<br><span class=\"soft\">%s</span>" % esc(s["confidence"]) if s.get("confidence") else "") if s and s.get("score") is not None else "<span class=\"soft\">%s</span>" % esc(s.get("why") if s and s.get("why") else say("Not known")))
            body += "<tr><th scope=\"row\">%s<br><span class=\"soft small\">%s</span></th><td>%s</td>%s</tr>" % (esc(c.get("name", c["id"])), esc(" · ".join("%s = %s" % x for x in sorted(c["anchors"].items())) if isinstance(c.get("anchors"), dict) else c.get("anchors", "")), esc(c.get("weight", 1)), cells)
        body += "<tr><th scope=\"row\">%s</th><td></td>%s</tr>" % (esc(say("Weighted mean of what is known")), "".join('<td data-product="%s">%s<br><span class="soft">%s %d%%</span></td>' % (esc(p["id"]), "<b>%.1f</b>" % sums[p["id"]][0] if sums[p["id"]][0] is not None else esc(say("Too little evidence for a mean")), esc(say("evidence covers")), round(100 * sums[p["id"]][1])) for p in b["products"]))
        uneven = len({round(v[1], 2) for v in sums.values()}) > 1
        section("Comparison", '<div class="table" tabindex="0" role="region" aria-label="%s"><table><thead>%s</thead><tbody>%s</tbody></table></div>' % (esc(say("Comparison")), head, body), "1 to 5. Unknown criteria are left out of the mean, not counted as weak." + (" The means rest on different criteria, so do not read them as a ranking." if uneven else ""))
    groups = [("Strengths", ("strength",)), ("Weaknesses", ("weakness",)), ("Patterns", ("pattern",)), ("Opportunities", ("opportunity",)), ("Principles for our design", ("principle",)), ("Better not", ("avoid",))]
    held = [(t, [f for f in found(*k) if not (f.get("gives") or f.get("costs"))]) for t, k in groups]
    held = [(t, fs) for t, fs in held if fs]
    if held:
        section("What follows", '<div class="cols">%s</div>' % "".join("<div><h3>%s</h3>%s</div>" % (esc(say(t)), lines(fs)) for t, fs in held))
    if b["concepts"]:
        body = ""
        for c in b["concepts"]:
            pic = ""
            if c.get("file"):
                kind, w, h, raw = picture(file_of(b, dict(c, id=c.get("title"))))
                pic = '<img style="max-width:100%%;height:auto" src="data:%s;base64,%s" width="%d" height="%d" alt="%s">' % (kind, base64.b64encode(raw).decode(), w, h, esc(c.get("alt") or c.get("title")))
            body += '<div class="ours"><h3>%s</h3><p>%s</p>%s%s</div>' % (esc(c.get("title", "")), esc(c.get("idea", "")), pic, "<p class=\"small\">%s</p>" % esc(c["differs"]) if c.get("differs") else "")
        section("Our own proposals", body, "Made for this project. Nothing here shows a product of others.")
    if b["missing"]:
        section("What could not be shown", "".join('<div class="empty"><strong>%s</strong>: %s</div>' % (esc(products.get(m.get("product"), {}).get("name", m.get("product", ""))), esc("%s. %s" % (m.get("what", ""), m.get("why", "")))) for m in b["missing"]), "Not found does not mean that a product does not have it.")
    rows = "".join('<tr id="%s" data-product="%s"><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        esc(i), esc(e["product"]), esc(i), esc(products[e["product"]]["name"]), esc("; ".join(str(x) for x in (e.get("feature"), e.get("state"), e.get("timestamp") and "at " + e["timestamp"]) if x)),
        esc(", ".join(str(x) for x in ("version " + str(e["version"]) if e.get("version") else "version not known", e.get("platform"), e.get("market"), e.get("language"), e.get("viewport"), *("%s %s" % x for x in (e.get("facts") or {}).items())) if x)),
        esc(SOURCES[e["source_type"]]) + ("<br><a href=\"%s\" rel=\"noreferrer\">%s</a>" % (esc(e["url"]), esc(re.sub(r"^https?://", "", e["url"])[:60])) if re.match(r"https?://", str(e.get("url", ""))) else "") + "<br><span class=\"soft\">%s</span>" % esc(", ".join(x for x in ("captured " + e["captured"] if e.get("captured") else "", "published " + e["published"] if e.get("published") else "", e.get("method", "")) if x)),
        esc("; ".join(str(x) for x in (e.get("limits"), e.get("restrictions")) if x))) for i, e in ev.items())
    section("Sources", '<div class="table" tabindex="0" role="region" aria-label="%s"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (esc(say("Sources")), "".join("<th scope=\"col\">%s</th>" % esc(say(t)) for t in ("ID", "Product", "Shows", "Version and place", "Source", "Limits and use")), rows))
    legend = " ".join('<span class="small" style="--c:%s;white-space:nowrap"><span class="kind">%s</span> %s</span>' % (c, s, esc(say(t))) for k, (t, s, c) in KINDS.items() if any(a["kind"] == k for a in b["annotations"]))
    bar = '<div class="top"><div><label><input type="checkbox" id="notes" checked> %s</label><fieldset><legend>%s</legend>%s</fieldset>%s</div></div>' % (esc(say("Notes on the pictures")), esc(say("Products")), "".join('<label><input type="checkbox" name="product" value="%s" checked> %s</label>' % (esc(p["id"]), esc(p["name"])) for p in b["products"]), legend)
    return "<!DOCTYPE html><html lang=\"%s\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>%s</title><style>%s</style></head><body><header class=\"page\"><div><h1>%s</h1><p class=\"lead\">%s</p><p class=\"soft\">%s</p></div></header>%s<main>%s<p class=\"small soft\" style=\"padding:24px 0 48px\">%s</p></main><dialog aria-label=\"Picture\"><div class=\"bar\"><span class=\"name\"></span><button type=\"button\">%s</button></div><div class=\"big\"></div></dialog><script>%s</script></body></html>" % (
        esc(b.get("language", "en")), esc(b["title"]), CSS + (MARK if b.get("watermark", True) else ""), esc(b["title"]), esc(b["objective"]), esc(" · ".join(x for x in (b.get("date"), ", ".join(p["name"] for p in b["products"]), b.get("scope")) if x)), bar, "".join(parts),
        esc(b.get("use") or say("Pictures of products of others are shown for comparison, with their source. For internal use; check the rights before it is published.")), esc(say("Close")), JS)


def plan(b):
    """Frames in pixels for a design tool. The picture stays one layer, every note its own group."""
    ev, of, frames, x = {e["id"]: e for e in b["evidence"]}, collections.defaultdict(list), [], 0
    for a in b["annotations"]:
        of[a["evidence"]].append(a)
    for i, e in ev.items():
        if not e.get("_pic"):
            continue
        _, w, h, _ = e["_pic"]
        placed, r = places(of[i], w, h)
        frames.append({"name": "%s / %s / %s" % (e["product"], e.get("state") or "screen", i), "x": x, "y": 0, "width": w, "height": h, "picture": {"file": e["file"], "keep_proportions": True, "locked": True}, "caption": re.sub(r"<[^>]+>", " ", caption(e, {p["id"]: p for p in b["products"]})).strip(),
                       "source": e.get("url", ""), "notes": [{"name": "Note / %s" % a["id"], "number": n, "kind": KINDS[a["kind"]][0], "symbol": KINDS[a["kind"]][1], "colour": KINDS[a["kind"]][2], "dashed": a["basis"] != "seen", "box": [round(v, 1) for v in box], "marker": {"x": round(c[0], 1), "y": round(c[1], 1), "radius": round(r, 1)}, "arrow_to": [round(a["to"][0] * w, 1), round(a["to"][1] * h, 1)] if a.get("to") else None, "text": a["observation"], "impact": a.get("impact", ""), "recommendation": a.get("recommendation", "")} for a, n, box, c in placed]})
        x += w + 160
    return {"about": "Build each frame with the picture as a locked layer and every note as a component instance of its own; captions and texts stay text.", "title": b["title"], "frames": frames}


def seconds(t):
    try:
        v = 0.0
        for x in t.strip().split(":"):
            v = v * 60 + float(x)
        return v
    except ValueError:
        raise Wrong("%r is no time; write 0:07.5" % t)


def frames(video, out, at, changes, most):
    if not shutil.which("ffmpeg"):
        print("ffmpeg is not there: no frame was taken. Take screenshots of the video by hand and note the time of each")
        return 3
    if not video.is_file():
        raise Wrong("%s is not there" % video)
    if out.exists() and any(out.iterdir()):
        raise Wrong("%s is not empty" % out)
    out.mkdir(parents=True, exist_ok=True)
    made, seen = [], {}
    if changes:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(video), "-vf", "select='eq(n,0)+gt(scene,0.02)',showinfo", "-fps_mode", "vfr", "-frames:v", str(most * 4), str(out / "raw-%04d.png")], capture_output=True, text=True)
        times = [float(x) for x in re.findall(r"pts_time:\s*([\d.]+)", r.stderr)]
        shots = list(zip(times, sorted(out.glob("raw-*.png"))))
    else:
        shots = []
        for n, t in enumerate(at):
            p = out / ("raw-%04d.png" % n)
            r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-ss", "%.3f" % t, "-i", str(video), "-frames:v", "1", str(p)], capture_output=True, text=True)
            if p.exists():
                shots.append((t, p))
            else:
                print("nothing at %.1f s: is the video that long?" % t)
    if not shots:
        raise Wrong("no frame could be taken from %s: %s" % (video, r.stderr.strip().split("\n")[-1]))
    for t, p in shots:
        sign = hashlib.sha256(p.read_bytes()).hexdigest()
        if sign in seen or len(made) >= most:
            p.unlink()
            continue
        name = out / ("frame-%02d-%06.2fs.png" % (len(made) + 1, t))
        p.rename(name)
        seen[sign] = name
        made.append({"file": name.name, "timestamp": "%d:%05.2f" % (t // 60, t % 60)})
    (out / "frames.json").write_text(json.dumps({"video": video.name, "frames": made}, indent=1) + "\n", encoding="utf-8")
    for m in made:
        print("%-10s %s" % (m["timestamp"], m["file"]))
    print("%d frames. A cut or a changed speed in the video cannot be seen from this: take no durations from it" % len(made))
    return 0


# ---------------------------------------------------------------- an invented example: screens drawn here, pixel by pixel
def draw(w, h, boxes, ground=(255, 255, 255)):
    import zlib
    rows = [bytearray(bytes(ground) * w) for _ in range(h)]
    for x, y, bw, bh, c in boxes:
        for yy in range(max(0, y), min(h, y + bh)):
            rows[yy][3 * x:3 * min(w, x + bw)] = bytes(c) * (min(w, x + bw) - x)
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(b"".join(b"\0" + bytes(r) for r in rows))) + chunk(b"IEND", b"")


def example(folder):
    folder.mkdir(parents=True)
    ink, soft, blue, green, sand = (40, 44, 52), (205, 210, 216), (36, 92, 160), (52, 122, 86), (240, 232, 218)
    lines = lambda x, y, w, n: [(x, y + 26 * i, w - 40 * (i % 2), 12, soft) for i in range(n)]
    a = [(0, 0, 390, 64, ink), (24, 96, 240, 26, ink)] + lines(24, 144, 340, 4) + [(24, 280, 342, 120, sand), (24, 740, 342, 60, blue)]
    a2 = [(0, 0, 390, 64, ink), (24, 96, 200, 26, ink), (24, 160, 342, 56, soft), (24, 236, 342, 56, soft), (24, 740, 342, 60, blue)]
    b_ = [(0, 0, 820, 72, green), (32, 110, 320, 30, ink)] + lines(32, 170, 480, 6) + [(560, 110, 228, 200, sand), (560, 330, 228, 44, soft), (560, 384, 228, 44, green)]
    a0 = [(0, 0, 390, 64, (92, 60, 110)), (24, 96, 300, 26, ink), (24, 140, 342, 40, sand)] + lines(24, 206, 340, 9) + [(24, 470, 150, 40, soft), (190, 470, 150, 40, soft), (24, 530, 316, 40, soft)]
    for n, d in (("our-tool.png", draw(390, 844, a0)), ("tern-tool.png", draw(390, 844, a)), ("tern-form.png", draw(390, 844, a2)), ("moss-tool.png", draw(820, 600, b_))):
        (folder / n).write_bytes(d)
    board = {"title": "How two invented tool libraries let people reserve", "objective": "Decide where our own reserve button goes, and what has to stand beside it.", "date": "2026-01-15", "language": "en", "scope": "Everything here is invented",
             "products": [{"id": "ours", "name": "Our tool library", "own": True}, {"id": "tern", "name": "Tern Tools"}, {"id": "moss", "name": "Moss Shed"}],
             "evidence": [{"id": "VE-01", "product": "tern", "file": "tern-tool.png", "feature": "Reserve", "state": "Page of one tool", "platform": "phone", "version": "3.2", "captured": "2026-01-10", "source_type": "direct", "url": "https://tern.example/tools/12", "method": "screenshot in a browser"},
                          {"id": "VE-02", "product": "tern", "file": "tern-form.png", "feature": "Reserve", "state": "Choose a day", "platform": "phone", "version": "3.2", "captured": "2026-01-10", "source_type": "direct", "url": "https://tern.example/tools/12/reserve", "method": "screenshot in a browser"},
                          {"id": "VE-03", "product": "moss", "file": "moss-tool.png", "feature": "Reserve", "state": "Page of one tool", "platform": "tablet", "version": "1.0", "captured": "2026-01-11", "source_type": "marketing", "url": "https://moss.example/press", "limits": "A picture from the press page"},
                          {"id": "VE-04", "product": "ours", "file": "our-tool.png", "feature": "Reserve", "state": "Page of one tool", "platform": "phone", "version": "1.4", "captured": "2026-01-12", "source_type": "user"}],
             "annotations": [{"id": "AN-01", "evidence": "VE-01", "region": [0.06, 0.877, 0.877, 0.071], "kind": "works", "basis": "seen", "observation": "One large button at the lower edge, the only filled area in that colour.", "impact": "The next step is found without reading the page.", "recommendation": "Keep one filled button for each page.", "confidence": "high", "for": "FI-01"},
                             {"id": "AN-02", "evidence": "VE-01", "region": [0.06, 0.332, 0.877, 0.142], "kind": "risk", "basis": "hypothesis", "observation": "The box with the rules of the loan stands above the button but looks like an advertisement.", "impact": "People may pass over it.", "for": "OP-02"},
                             {"id": "AN-03", "evidence": "VE-03", "region": [0.683, 0.64, 0.278, 0.073], "kind": "problem", "basis": "seen", "observation": "The button is as wide as the field above it and has the colour of the header.", "impact": "It does not stand out as the next step.", "confidence": "medium", "for": "FI-02"},
                             {"id": "AN-04", "evidence": "VE-04", "region": [0.061, 0.557, 0.811, 0.118], "kind": "problem", "basis": "seen", "observation": "Three grey buttons of the same weight; none is the next step.", "for": "OP-01"},
                             {"id": "AN-05", "evidence": "VE-04", "region": [0.061, 0.166, 0.877, 0.047], "kind": "works", "basis": "seen", "observation": "The rule of the loan stands directly under the name.", "for": "OP-03"}],
             "comparisons": [{"title": "The page of one tool", "evidence": ["VE-04", "VE-01", "VE-03"], "note": "A phone beside a tablet: compare what stands together, not how much fits."}],
             "sequences": [{"title": "Reserve a tool", "product": "tern", "steps": [{"evidence": "VE-01", "action": "Opens the tool", "basis": "seen"}, {"evidence": "VE-02", "action": "Touches the button", "response": "A form with two fields opens", "basis": "seen"}, {"action": "Confirmation", "response": "Not seen: it needs an account", "basis": "inferred"}]}],
             "criteria": [{"id": "find", "name": "The way to reserve is found at once", "weight": 2, "anchors": {"1": "below several screens", "5": "seen first"}}, {"id": "rules", "name": "The rules are clear before reserving", "weight": 1, "anchors": {"1": "nowhere", "5": "beside the button, in one sentence"}}],
             "scores": [{"product": "tern", "criterion": "find", "score": 5, "evidence": ["VE-01"], "why": "Only filled button.", "confidence": "high"}, {"product": "tern", "criterion": "rules", "score": 3, "evidence": ["VE-01"], "why": "There, but looks like an advertisement.", "confidence": "medium"}, {"product": "moss", "criterion": "find", "score": 3, "evidence": ["VE-03"], "why": "Visible, not prominent.", "confidence": "low, marketing picture"}, {"product": "moss", "criterion": "rules", "score": None}, {"product": "ours", "criterion": "find", "score": 2, "evidence": ["VE-04"], "why": "Three equal buttons."}, {"product": "ours", "criterion": "rules", "score": 5, "evidence": ["VE-04"], "why": "Under the name, one line."}],
             "findings": [{"kind": "summary", "text": "Put reserving at the lower edge on the phone and say the rule in one sentence beside it."}, {"id": "FI-01", "kind": "strength", "text": "Tern Tools shows one next step for each page", "evidence": ["VE-01", "VE-02"], "gives": "Nobody has to choose.", "costs": "Other actions, such as asking about the tool, need a second place.", "works_when": "most visitors come to reserve", "fails_when": "people want to compare first", "alternative": "One filled button and a quiet link beside it."},
                          {"id": "FI-02", "kind": "weakness", "text": "At Moss Shed the button looks like the header", "evidence": ["VE-03"], "gives": "One colour, a calm page.", "costs": "The next step has to be looked for.", "fails_when": "somebody is there for the first time", "cause": "One brand colour for everything", "cause_basis": "hypothesis"},
                          {"kind": "principle", "text": "What binds people stands where they decide.", "evidence": ["VE-01"]}],
             "opportunities": [{"id": "OP-01", "title": "One clear next step on the page of a tool", "gap": "quality", "problem": "Three equal buttons leave the choice to the visitor.", "who": "Members who come to reserve, on a phone", "improvement": "Fill the button for reserving, at the lower edge; make the two others links.", "benefit": "Fewer visits that end without a reservation, if this is the reason.", "downside": "Asking about a tool is noticed less.", "alternative": "Keep all three and order them by use.", "validate": "Five people reserve on both versions; then compare the share that finishes.", "metric": "Reservations begun of visits to a tool", "evidence": ["VE-04", "VE-01"], "findings": ["FI-01"], "scores": {"impact": 4, "evidence": 3, "difference": 2, "strategy": None, "frequency": 5, "feasibility": None}, "priority": "Should"},
                               {"id": "OP-02", "title": "Say until when the tool is kept, beside the button", "gap": "shared", "problem": "In what we saw, the rule of the loan stands apart from the decision.", "who": "First-time borrowers", "improvement": "One sentence with the date under the button.", "downside": "One more line on a small screen.", "validate": "Ask five people after reserving when they have to bring it back.", "evidence": ["VE-01"], "scores": {"impact": 4, "evidence": 2, "difference": 4, "strategy": None, "frequency": 5, "feasibility": None}, "priority": "Should"},
                               {"id": "OP-03", "title": "Keep the rule under the name", "gap": "advantage", "problem": "It would be lost if the page followed the others.", "who": "Everybody who borrows", "improvement": "Leave it where it is.", "downside": "None seen.", "validate": "Nothing to do.", "evidence": ["VE-04"], "scores": {}, "priority": "Keep"}],
             "missing": [{"product": "moss", "what": "The steps after the button", "why": "Only a press picture was public"}]}
    (folder / "board.json").write_text(json.dumps(board, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="job", required=True)
    for name in ("check", "build", "plan"):
        a = sub.add_parser(name); a.add_argument("board"); a.add_argument("--out", type=pathlib.Path)
    a = sub.add_parser("frames"); a.add_argument("video", type=pathlib.Path); a.add_argument("--at", default=""); a.add_argument("--changes", action="store_true"); a.add_argument("--out", type=pathlib.Path, required=True); a.add_argument("--most", type=int, default=12)
    a = sub.add_parser("example"); a.add_argument("folder", type=pathlib.Path)
    try:
        o = ap.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "example":
            example(o.folder)
            print("%s written: an invented board" % (o.folder / "board.json"))
            return 0
        if o.job == "frames":
            if bool(o.at) == o.changes:
                raise Wrong("give either --at with times or --changes")
            return frames(o.video, o.out, [seconds(t) for t in o.at.split(",") if t.strip()], o.changes, o.most)
        b = load(o.board)
        found = check(b)
        for level, text in found:
            print("%-5s %s" % (level, text))
        stops = sum(l == "stop" for l, _ in found)
        print("%d pictures, %d notes, %d to put right, %d to look at" % (sum(bool(e.get("_pic")) for e in b["evidence"]), len(b["annotations"]), stops, len(found) - stops))
        if o.job == "check" or stops:
            if o.job != "check":
                print("nothing was written")
            return 1 if stops else 0
        if not o.out:
            raise Wrong("--out is missing")
        o.out.write_text(build(b) if o.job == "build" else json.dumps(plan(b), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("%s written, %d KB" % (o.out, o.out.stat().st_size // 1024))
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError, Wrong) as err:
        print("cannot do this: %s" % (err if not isinstance(err, KeyError) else "field %s is missing" % err))
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
