# Finding what is missing, in proportion

## How far
| Asked | Do |
|---|---|
| a design, a page, an idea (cases not mentioned) | in your head: the three to seven states that matter here, drawn or named with the result. No matrix, no report |
| "what did I forget?" | the ten that hurt most, the rest in one line per group |
| before handover, "all states", a workbook | matrix, record, open questions |

A state that differs in one part is a variant or a note, not a new screen. Say how many drawings are really needed.

## Ways to find them
Take the one that fits; two are usually enough.

| The material has | Look |
|---|---|
| limits, numbers, lengths | at the edge: just below, on it, just above; none; one |
| kinds of input or people | one of each kind that is treated differently, one that belongs to none |
| rules with several conditions | decision table; every combination that decides differently, contradictions, "none applies" |
| a thing with states | each state × each event: allowed, refused, forgotten? (`xnm-state-machine-model` when it grows) |
| steps in time | what if it comes too early, too late, twice, not at all, in another order; what was true before and has to be true after |
| services, devices, other people | each one away, slow, wrong, changed |
| several settings that go together | pairs instead of all combinations |
| "must not" | try exactly that |

Also: another role, another language, another platform, somebody who does not see or use a pointer. For platforms: `platforms.md`. For answers of a service: `responses.md` of `xnm-technical-input-to-design`.

## Which count
Order by: harm, loss of money or data · cannot be undone · nobody finds out · blocks the main task · hits a group that has no other way · hard to get out of · how often, **only if somebody knows**. Never a made-up likelihood; "frequency not known" is an answer. Drop what cannot happen, changes nothing for the person, or is the same as another.

## The record
Only for lists that people work with: ID · screen, component · role · before · trigger · what the system does · what is seen · the way on · needs from the technology · severity · evidence · platform · requirement · Figma · status. What the system does is a **proposal** until somebody who can has said yes; a proposal is not a requirement.

| Status | Only when |
|---|---|
| Present | seen, and it says what happened and what to do |
| Partial | seen, a part is lacking: name both |
| Missing | the place where it would be **was read**, and it is not there |
| Not applicable | cannot occur here; reason |
| Not checked | nobody has looked, or only a picture was there and the question is about behaviour |
| Blocked by missing information | cannot be judged until somebody answers; who |

From single pictures: "not among the four pictures I have", never "missing in the file". From pictures nothing is said about how a prototype behaves.

## In a Figma file
With a connection that can read, and for the file that was named:
1. Pages, then frames; note what could not be opened.
2. Component sets: which properties and values; which states of `xnm-component-spec` lack a value.
3. Per screen: which states exist as frame, variant, section or note. Search by content too, not only by names; states often lie on a page called something else.
4. Prototype links, if they can be read: ways without an end, buttons without a link, no way back.
5. The same situation shown differently in two places.
6. Each finding with the link to its node. Read nothing: status Not checked.

Give back: what is there · what is lacking, in order · which variants to add to which component · for each missing one a line that can be drawn from: based on frame, what changes, words, way on. Drawing them in the file is `xnm-figma-production`, after a yes for this file, beside the original.

## The chain
requirement → task → screen → component → what it needs → state or case → way on → drawing → test. Look for breaks: requirement without a state · error in the documents without handling · state without a way on · case without a test · behaviour the documents do not support. In a design with a specification: `xnm-spec-traceability`.

## The workbook
When cases are followed over weeks, or somebody asks for it: `assets/Design-State-Coverage.xlsx`, example with an invented project beside it. Not reachable: `python scripts/state_book.py template Design-State-Coverage.xlsx`; no Python: the user takes it from `templates/design-qa/` of the repository, or a table with the columns above.

| Call | Gives |
|---|---|
| `state_book.py summary file` | counts, two kinds of completeness, verdict, breaks in the chain; works with a workbook of your own |
| `state_book.py look / check file` | how columns were understood; gaps, doubles, broken links |
| `state_book.py apply changes.json` | shows; writes with `--mode`, `--copy` leaves the file alone |

Own sheets, columns and formulas stay. Changes: list, yes, write, read again.

**How it counts.** *Looked at* = Present, Partial, Missing, Not applicable, of all listed. *Designed* = Present, of all that apply, **with those not looked at in the denominator**. Partial does not count as Present. A critical state that is missing or not looked at decides the verdict, whatever the percentage. The list itself may be incomplete: 100 % of what was thought of.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
