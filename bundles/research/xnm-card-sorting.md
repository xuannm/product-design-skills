# xnm-card-sorting

> Plan and analyse a card sort, where users group items into categories. Use before a structure exists, to gather evidence for it. Not for checking whether a proposed structure works (xnm-tree-testing) or designing the structure (xnm-information-architecture).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Card Sorting

Use when the team must decide how to group and label content or features and does not know how users think about them.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-card-sorting.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `study`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
6. **Conclude** with candidate groupings and labels, the items that need a second home or cross-links, and what to verify with `xnm-tree-testing`.

## Rules
| Code | Rule |
|---|---|
| CS-01 | Cards describe content, not the current menu names |
| CS-02 | The analysis reports agreement levels, not one "winning" structure presented as fact |
| CS-03 | Participant labels are quoted as given |
| CS-04 | A card sort informs the structure; it does not design it. Business rules and content strategy also apply |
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
