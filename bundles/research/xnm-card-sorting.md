# xnm-card-sorting

> Plan and analyse a card sort, where users group items into categories. Use before a structure exists, to gather evidence for it. Not for checking whether a proposed structure works (xnm-tree-testing) or designing the structure (xnm-information-architecture).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Card Sorting

Use when the team must decide how to group and label content or features and does not know how users think about them.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-card-sorting.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `study`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The content inventory or feature list, and the user groups.
- The decision to make: a new structure, a restructure of part of it, or names for existing groups.
- The tool available (a card-sorting service, a spreadsheet, paper).

## Process
1. **Choose the type.**
   | Type | Participants… | Use for |
   |---|---|---|
   | Open | make their own groups and name them | Discovering mental models; the default choice |
   | Closed | sort cards into groups you give | Checking where items fit in fixed categories; a tree test usually answers the evaluation question better |
   | Hybrid | use your groups and may add their own | When some categories are fixed and others are open |
2. **Write the cards.** 30 to 60 items at the same level of detail, in users' words, each understandable alone. Avoid repeating a word across cards that would cause grouping by wording.
3. **Participants.** Plan for about 15 per user group to see how people think, 30 to 50 when figures of agreement are to be compared or generalised; these are planning defaults, not guarantees. Judge stability from the data: report agreement per group of cards, list the cards people split on, and recruit more only where the groupings still change as participants are added. Run moderated sessions with a few of them to hear the reasoning.
4. **Run.** Ask participants to group what belongs together and to name each group; ask them to think aloud in moderated sessions; allow an "unsure" pile.
5. **Analyse.** Which cards are grouped together most often (similarity matrix, dendrogram), which cards split opinion, the names participants gave and how often, cards that many could not place.
   - **Look at each participant group first,** then at the total: a card that one group puts here and the other there is no 60 % agreement. Groups that also differed in method or recruiting: the cause stays open.
   - **Agreement** is the share who put two cards together, averaged over the pairs of a group. Names that mean the same are merged openly, with the original counts.
   - **How firm:** draw the participants again many times by script and report which cards keep their company; those that move are open, whatever the average. This skill brings no script: write the calculation and show it, or say "firmness not checked".
   - Everybody made the same number of groups, or nobody left a card out: ask whether the tool or the instruction forced it.
6. **Conclude** with candidate groupings and labels, the items that need a second home or cross-links, and what to verify with `xnm-tree-testing`.

## Rules
| Code | Rule |
|---|---|
| CS-01 | Cards describe content, not the current menu names |
| CS-02 | The analysis reports agreement levels, not one "winning" structure presented as fact |
| CS-03 | Participant labels are quoted as given |
| CS-04 | A card sort informs the structure; it does not design it. Business rules and content strategy also apply |
| CS-06 | Participant groups are compared before they are pooled; how firm each grouping is comes from a calculation with its method named (linkage; whether a p value is corrected), not from the look of the diagram |
| CS-05 | Results from fewer than 15 participants per group are labelled as indicative |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Card | "Miscellaneous" · "FAQ" | A single concrete item in plain words: "Change my delivery address" |
| Card wording | Three cards starting with "Account…" | Different first words, so that people sort by meaning, not by matching words |
| Choice of type | Closed sort to "see what users think" | Open sort to learn their groups and labels; closed only to check where items go in fixed groups |
| Number of cards | 120 cards in one session | About 30 to 60; split the content or sort a representative sample |
| Reading results | "Users want a Payments section." (from one participant) | "11 of 16 grouped the four refund items together; labels used: Refunds (6), Money back (3), Returns (2)." |
| Next step | Ship the most common grouping as the menu | Draft a structure from the groupings, then test it with `xnm-tree-testing` |

## Output
```
# Card sort – <scope> – <date>
## Goal, type and why
## Cards (list) and participants
## Results: strong groups, split cards, participant labels, unplaced cards
## Candidate structure and labels, with agreement levels
## Open questions and the tree test to run next
```

**Sources:** about 15 people, and what 30 add: Jakob Nielsen, "Card Sorting: How Many Users to Test", Nielsen Norman Group (2004), after a study by Tullis and Wood. The number of cards and the rules are common practice.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
