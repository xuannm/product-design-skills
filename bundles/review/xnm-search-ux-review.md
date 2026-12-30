# xnm-search-ux-review

> Design or review the search of an app or site: field, suggestions, Enter and Escape, scope, filters, names without accents, codes, results, nothing found, recent and saved searches. Use when people cannot find things by searching, or when search is being designed or replaced. Not for the category structure (use xnm-information-architecture), filters of a work table (use xnm-data-visualization-design) or menus and wayfinding (use xnm-navigation-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Search UX Review

Use when search is how many users find content and it is failing or about to change. The review covers the interface and, with a query set, the quality of what comes back.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-search-ux-review.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- Designs or the live product; device types.
- Search logs if available: top queries, queries with no result, queries followed by another query or an exit.
- What is searchable (content types, fields) and what is not.

## Process
1. Build a test query set of 20 to 40 queries from the logs, or from top tasks if there are no logs: exact names, topics, misspellings, synonyms, plurals, codes or numbers, natural-language questions, a query with no answer. Before running them, fix for each query what counts as an acceptable result and how it is scored: for a query with one right answer (an exact name, a code), the position of that result; for an exploratory query with no single answer, whether the first screen of results is relevant and varied. Two reviewers should reach the same score.
2. Run each on the live product where possible; record the first relevant result's position, or the failure type.
3. Review the interface against the checks.
4. Summarise failure types and their share of the query set.

When a search is designed, or how it behaves is the question (which kind of search, what the service must be asked, typing, results), read `references/search-behaviour.md`.

## Checks
| Code | Check | Level |
|---|---|---|
| SRX-01 | Search is visible where people expect it and is a field, not only an icon, where search is a main route | M |
| SRX-02 | The field is wide enough for typical queries and keeps the query after searching | m |
| SRX-03 | Suggestions, where they help, distinguish queries from direct results and work with keyboard and touch; what was typed comes back, and Enter searches it unless one was chosen | m |
| SRX-04 | The results page states the query and the number of results | m |
| SRX-05 | Each result shows enough to choose: title, type, a snippet or key attributes, with the matched terms evident | M |
| SRX-06 | The most relevant result for a known-item query is in the first few positions | M |
| SRX-07 | Misspellings, plurals, synonyms and partial words are handled; a correction is offered, not forced | M |
| SRX-08 | No results: says so, keeps the query, suggests a fix (spelling, fewer words), and offers routes onward; never a dead end | M |
| SRX-09 | Filters match the content, show counts, can be combined and cleared, and do not reset the query | M |
| SRX-10 | Sorting options are labelled in plain words and the default is relevance | m |
| SRX-11 | Applying a filter or sort keeps position and does not reload the whole page without need | m |
| SRX-12 | Scope is clear: what is being searched, and how to widen or narrow it | M |
| SRX-13 | Search results are reachable and operable with keyboard and screen reader; updates are announced | M |
| SRX-14 | Recent searches are offered where useful and can be cleared; nothing private is exposed on a shared device | m |
| SRX-15 | Promoted or sponsored results are labelled | M |
| SRX-16 | Query logs are reviewed on a schedule and feed synonyms, content gaps and labels | m |

## Rules
- Every finding has a code, a location, evidence and a level (C blocks or harms, M makes it hard, m is minor).
- Nothing is invented: every finding rests on something observed in the material.
- Nothing is changed in a file without approval.
- Quality claims rest on the recorded query set; say how many queries were run and where they came from.
- Where the live search cannot be run, review the design only and say that quality was not tested.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Quality claim | "Search is bad." | "Of 30 test queries, 6 returned nothing: 4 synonyms, 2 misspellings (SRX-07)." |
| No results | "The empty page is unhelpful." | "'jaket' returns a blank page: no message, the query is not kept, no suggestion (SRX-08)." |
| Result item | "Results are hard to read." | "Each result shows a title only; items of three types cannot be told apart (SRX-05)." |
| Filters | "Filters are confusing." | "Choosing a filter clears the query, so the two cannot be combined (SRX-09)." |
| Without a live search | "Relevance is poor." | "Quality was not tested: design only. Interface findings follow." |

## Output
```
# Search UX review – <scope> – <date>
Source · What was checked · What could not be judged
Summary: C · M · m
## Top issues
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works (keep)
## To verify
```
Add: the query set with result per query (position of first relevant result, or failure type) and the share of each failure type.

---

## File: `references/search-behaviour.md`

# How a search behaves

Read when a search is designed, or its behaviour is the question. A review uses the checks SRX of the skill.

## Does it need one, and which?
| Situation | Fits |
|---|---|
| some dozens of things, all loaded | a field that narrows the list while typing. Nothing else |
| people know name or number | one field, exact first, straight to the thing |
| people look for something of a kind | field with filters on the results |
| several kinds of things | one field, results in groups, or a choice of kind |
| few experts with many conditions | filters first; the large form behind a link, for them |

Logs decide how much is built. A wish for "advanced search" is often a wish for one filter.

## What the service must be asked
| Behaviour | Needs |
|---|---|
| part of a word, beginning only | how it matches |
| typing mistakes, "did you mean" | tolerant matching or a list of corrections |
| words with the same meaning, short forms | a list somebody looks after |
| **without accents** (`jose munoz` finds "José Muñoz") | comparing both without marks; letters that are not a base letter with a mark (the Vietnamese d with a stroke, the Polish l) need a rule of their own; found with the same marks stands first; people of like names are told apart by a second fact |
| numbers and codes (`b12007` finds "B-12 007") | comparing without hyphen, space, case |
| other scripts, two scripts in one line | language and splitting of words |
| "31 without this filter" | counts |
| by meaning | a service made for it |

Not confirmed: design what works with plain matching, and write the rest as a question or wish. Never as if it were there.

## While typing
| Decide | Usually, adjust to the case |
|---|---|
| when suggestions begin | when they are useful and fast enough: with the first letter in a short list of names, later where one letter gives nothing. No fixed number |
| how many | as many as are seen without scrolling, on the phone above the keyboard |
| what is in it | own recent ones before typing · queries · things. Told apart, with their kind |
| what is marked | the part that was matched, or the part that is added; the same everywhere |
| choosing one | a query: searches at once. A thing: opens it. Wants to be changed first: a separate "take over" |
| **Enter** | searches **what was typed**, unless one was chosen with the arrows. Nothing chosen beforehand, except where choosing is the only purpose |
| **arrows** | go through the list; the field may show the choice, **what was typed comes back** when one goes up again or presses Escape |
| **Escape** | closes the list and keeps what was typed; only a second press may clear the field |
| pressing outside | closes, keeps the text |
| slow, late | what is there stays; the answer to an older text is thrown away; no answer: Enter works all the same |
| input method, accents being composed | wait for the finished word; the Enter that ends it does not search |

Pattern for keyboard and screen reader: combobox of the ARIA Authoring Practices, https://www.w3.org/WAI/ARIA/apg/patterns/combobox/ (*Judgement* of a working group, no requirement; there clearing by Escape is optional). Number of suggestions is announced, not each one by itself. Test with a real screen reader.

## Results
- What was searched stays in the field, with where: "in this project · everywhere". Default is what people expect at that place; the wider search takes the words along.
- Each result: what it is, where it lies, why it was found. Codes, dates and names are whole.
- Filters work on the results and keep the words. Their numbers are true or are left out.
- Opening one and coming back: same place.
- Address holds words and filter: can be shared, kept, reloaded. A **kept search** has a name, and says whether new things are reported.

## Nothing found
First: is it really nothing, or could it not be loaded? Then the reason that is known, with a way that works:
1. filters are on: "31 without ‘near me’", take away one or all
2. search is narrow (this project): search everywhere
3. a close word **that the service knows**
4. nothing: say so, and one other way: browse, ask, create

Words stay in the field. No list of advice.

## Recent searches
Help where people repeat. Delete one, delete all. Not on shared devices, not for sensitive subjects without a word about it.

**Spoken search:** only where hands or typing are the trouble; show what was understood, let it be corrected.

## Looks good already
A small, tolerant, quick field is finished. Meaning-based search, suggestions and a filter panel are answers to troubles that the logs show, not signs of quality.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
