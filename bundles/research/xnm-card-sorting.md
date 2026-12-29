# xnm-card-sorting

> Plan and analyse a card sort, where users group items into categories. Use before a structure exists, to gather evidence for it. Not for checking whether a proposed structure works (use xnm-tree-testing) or designing the structure (use xnm-information-architecture).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Card Sorting

Use when the team must decide how to group and label content or features and does not know how users think about them.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-card-sorting.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The content inventory or feature list, and the user groups.
- The decision to make: a new structure, a restructure of part of it, or names for existing groups.
- The tool available (a xnm-card-sorting service, a spreadsheet, paper).

## Process
1. **Choose the type.**
   | Type | Participants… | Use for |
   |---|---|---|
   | Open | make their own groups and name them | Discovering mental models; the default choice |
   | Closed | sort cards into groups you give | Checking where items fit in fixed categories; a tree test usually answers the evaluation question better |
   | Hybrid | use your groups and may add their own | When some categories are fixed and others are open |
2. **Write the cards.** 30 to 60 items at the same level of detail, in users' words, each understandable alone. Avoid repeating a word across cards that would cause grouping by wording.
3. **Participants.** Plan for about 15 per user group; this is a planning default, not a guarantee. Judge stability from the data: report agreement per group of cards, list the cards people split on, and recruit more only where the groupings still change as participants are added. Run moderated sessions with a few of them to hear the reasoning.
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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
