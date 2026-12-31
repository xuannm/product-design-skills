# When good aims contradict each other

Read when two sound arguments stand against each other: consistent or usable here, flexible or maintainable, beautiful or fast, brand or contrast, one part for all or two. Rights and who decides: `rights-and-exceptions.md`. A choice between finished designs of a screen: `xnm-review-orchestrator`.

## 1. First: is there a conflict?
Many end here. Ask:
- **Are both talking about the same people, task and condition?** If not: two cases, two answers.
- **Is one a limit and one a wish?** A limit is kept; the search goes on within it.
- **Is it the rule that disturbs, or its only form so far?** The purpose may be kept in another form.
- **Is "consistency" the word for "we have always done it so"?** Ask what a user would do wrong if it differed.

## 2. What is not weighed
These are floors. No gain elsewhere pays for going below:
1. safety, law, rights, honest information;
2. accessibility: people can perceive, operate and understand it, by the level that was agreed;
3. no loss of data or money without warning; a way back or a clear last step.

Two floors against each other (a time limit for security against people who need longer): never "one wins", but another design, with those who answer for both. Asked to go below one by a date: `rights-and-exceptions.md`, part 5.

Above the floors **there is no fixed order.** It depends on what the thing is for.

## 3. Weigh
For each option, one line each:

| | Ask |
|---|---|
| Who gains, who pays | users of the product, of others, teams, keepers; **the one who pays is seldom in the room** |
| How often, how bad | a small nuisance daily for many can weigh more than a large one that is rare; an irreversible one is looked at by itself |
| How far | this screen, product, all; new users or those with a habit |
| How long | cost of building once, of keeping always; what every later change has to respect |
| **Way back** | can we undo it, until when, what has been built on it by then |
| How sure | seen, measured, assumed |

**Easy to undo and small:** try it, with a day to look. **Hard to undo and unsure:** first buy knowledge or a way back (behind a feature flag, one product, `experimental`). **Hard to undo and sure:** decide, slowly, once. No total of points: say what turned it.

## 4. The usual pairs
| Pair | Leans to the first when | Leans to the second when | Often both |
|---|---|---|---|
| **Consistency ↔ usability here** | people move between the places; the sign carries meaning; errors are costly | the task differs in kind (watching many, one in a hurry); evidence shows the usual part fails | same meaning, words and behaviour; other density or arrangement |
| **Consistency ↔ character** | working screens, controls, states | arrival, telling, brand; content is the subject | controls from the system, stage free |
| **Accessibility ↔ look** | always, up to the floor; beyond it by who uses it | the finding is about taste, not a barrier | nearly always: another relative of the colour, another means |
| **Flexible ↔ easy to keep** | uses are truly unlike and hard to foresee | many teams, strict limits, few keepers | common by properties, uncommon by parts beneath |
| **One part for all ↔ fitting each** | they change for the same reasons | a property for each user | shared abilities, separate parts |
| **Fast now ↔ sound later** | learning, can be taken back, few build on it | others will build on it; data, names, meaning | small and sound, not wide and provisional |
| **Beautiful ↔ quick to load and respond** | the picture is the content and the place in the page is held | the task waits; weak devices, poor connection | cheaper form first, richer when there; without a jump |
| **Stable ↔ better** | many have a habit; the gain is small or unproved | the fault shuts out, misleads, or grows with each screen | new beside old, for a stated time |
| **Dense ↔ calm** | comparing, all day, experts | rare, first time, a single decision | density as a choice |

## 5. Keep the rule, allow an exception, or change the system?
| | Keep | Exception | Change |
|---|---|---|---|
| The need is met by a rightly used system | ✓ | | |
| Rule fits in general, this case lies outside its reason | | ✓, recorded | |
| Deadline or old technology, **no floor touched** | | ✓, with a day | |
| Third case with the same reason; or one case that shows the reason itself to be wrong | | | ✓ |
| The rule harms people | | at once, here | ✓, everywhere |
| Nobody knows the reason of the rule any more | keep, until it is found or asked for | | then change or strike |

**Do not strike a rule because nobody has needed it lately:** those for rare, serious cases are quiet by nature.

**Two rules contradict each other:** the narrower one, made for this case, goes before the general one; a floor before both; the reason before the wording. Then repair the text, or the next team meets it too.

## 6. Stiff and loose
| Too stiff | Too loose |
|---|---|
| the right result needs a permission | the wrong result needs none |
| screens fit the system, not the task | screens fit the task, and no two fit each other |
| **Loosen** at the level that hurts: a "must" becomes a "should", an inside becomes a slot | **Tighten** where difference harms people, not where it is only visible |

Move one thing at a time, or nobody learns what helped.

## The decision, written
What is asked · for whom, when · floors kept · options at their best, with "leave it" · what turned it, and how sure · **what is given up and who bears it** · how far, how to undo · what would open it again · who decided.

## Good when
The other side recognises its argument in your text · the loss is named · another person with the same facts would reach it, or see at which point they differ · nothing is called a principle that is a preference.

**Example (invented).** A control room wants rows of 24 with small buttons; the system says 32 and targets of 24 by 24. *Conflict?* Different condition: eight hours, mouse, 60 rows compared. *Floor:* the target. *Options:* (a) keep 32: 40 rows, scrolling breaks the comparison, seen in four sessions; (b) exception with 18-high buttons: under *the floor this team agreed*, out (WCAG itself would allow them with enough space around; eight hours of mouse work make misses costly); (c) a density mode "compact" with rows of 28 and targets of 24, **and** a property of the table that shows actions on the row in use, also by keyboard and menu. *Turned it:* watching came first, and a second product has the same task. *Given up:* one more density and one more property to try; actions are found less easily by newcomers. *Undo:* both start in one part, the table. *Opened again if:* touch screens arrive.

Sources: the floors rest on law and standards that hold for the product; targets of 24 by 24 CSS px: [WCAG 2.2, 2.5.8, level AA](https://www.w3.org/TR/WCAG22/), with its exceptions. Departing where it helps people succeed, and learning from it: [A List Apart](https://alistapart.com/article/design-dialects-breaking-the-rules-not-the-system/), read on 31 December 2026. Pairs, questions and the table keep, exception, change: our judgement, to be argued with.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
