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
