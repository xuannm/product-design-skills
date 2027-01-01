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

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
