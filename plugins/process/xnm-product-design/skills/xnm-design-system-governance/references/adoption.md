# Used, used well, and worth it

Read for "teams do not use it", "how much is it used", "does the system pay", coverage, reuse, work with developers. Shares and how to count them honestly: `audit-and-health.md`.

## 1. Four questions that are often one number
| Question | Shows | Does not show |
|---|---|---|
| **Coverage:** could the system have built it? | gaps of the system | whether it was used |
| **Adoption:** uses of system parts out of the places where one would have fitted | reach, knowledge, trust | whether rightly |
| **Quality of use:** right part for the purpose, unchanged, right role, accessibility kept in the whole | understanding, fit | whether users gain |
| **Effect:** faults, time, people succeed | worth | which part did it |

Read them **in this order**. Low use at low coverage is no matter of discipline. High use at poor quality is worse than it looks: the wrong part a hundred times. 90 % of use may be buttons and icons, while the hard parts (table, date, form) are built by hand: count by kind and by difficulty, not all together.

**Quality of use needs eyes:** a small, honest sample of screens (main tasks, newest, one from each team), for each: fitting part? changed, why? right role? whole operable by keyboard, headings in order? A script sees that a part is there, not that it is the right one.

**Not faults:** detached for a try · own part, registered · a changed value the system offers for change. **Counts as a fault of the system:** the same change in many places.

## 2. Why do they not use it?
Watch somebody build one real screen, then ask. "We had no time" is the answer to every question.

| Cause | Seen as | Helps | Does not help |
|---|---|---|---|
| **Not known** | builds what exists; other word in the search | name by the task, synonyms, examples of whole screens | another announcement |
| **Not there** | asks, waits, builds | next part by need of the teams; way for own parts | rules |
| **Does not fit** | takes and changes it | look for the common need, slot or variant | forbidding changes |
| **Too dear to start** | old technology, large first step | one part or only the tokens; help with the first screen | "whole or not at all" |
| **No trust** | keeps a copy; burnt by an update | stable releases, answers in time, repair what hurt | a campaign |
| **No gain for them** | "good for the company" | do the work for them, or have their goals changed | arguments |
| **Too slow** | decides without you | answer in days, let them go ahead with a rule for coming back | more reviews |
| **Does not want to** | taste, former system | hear it: a part may be true; then whoever leads the product decides | persuading for ever |

Several causes: repair in the order fit, trust, start, knowledge. Making something known that does not fit costs trust. **An order from above** works for floors (accessibility, law, brand) and to end a double life; it brings use, not good use, and hides the causes you would have learned from.

**A team that is right not to use it:** another kind of product, near its end, or an experiment that shall be thrown away. Say so, and take it out of the count.

## 3. For those who build
Developers and designers are the users; their way counts like any other: from need to right part (minutes) · from part to first working use · from upgrade to "nothing broken" · from question to answer. Watch three people for each once a half-year. Usual obstacles: example does not run, error message without a way on, types or properties not explained where one types, design and code with two names, update without a list of what to do.

## 4. Is it worth it?
- **Compare like with like:** same kind of screen, same people or teams, before and after; say what else changed. Speed of the system's own fans is no proof.
- **Figures from elsewhere are no forecast.** Known ones come from small, favourable trials: one maker of a design tool found designers 34 % faster with a fitting system and called it the upper end; one agency's 8 developers built one form in 2 hours instead of 4.2 (median), and accessibility did **not** improve for all of them. Your own first screen teaches more.
- **Also count the cost:** keeping, moving, waiting, learning, parts nobody uses.
- **Look at people who use the products:** faults of the kind the system should prevent; do they fall where it is used, and not elsewhere? If not, it saves work, which is also worth something, but say only that.
- **What would show that it does not help?** Name it before counting.

**A figure that becomes a goal goes bad.** Pay for share, and people wrap old things in new names. Beside each figure stands the one that would suffer: share and quality of use; number of contributions and parts nobody keeps; speed and faults. No ranking of teams; it ends the honest answers.

**Asked for one share ("90 % by summer"):** accept the wish behind it, not the number. Offer three figures instead: *coverage* of the main tasks, owned by the system team, since teams cannot use what is not there · *use where it is covered*, from today's measured base and by area, with products near their end left out · *one effect in the products*, such as accessibility defects that come back. If one share must be reported all the same: with its base, the quality of use from the sample beside it, and no bonus on it.

## 5. What to do with it
| Coverage | Use | Quality | Means | Next |
|---|---|---|---|---|
| low | low | | too early to demand | build the two or three parts that open a whole task |
| high | low | | cause from part 2 | watch, then one team with help |
| high | high | low | not understood, or wrong defaults | examples, "when not", better defaults; compositions, not more parts |
| high | high | high, no effect | solves something nobody suffers from, or measured wrongly | ask what hurts |
| low | high | high | trusted, small | grow by need, protect it |

## Good when
Each figure says out of what, and what was not seen · one can name the cause for each team, not one for all · the next step differs by cause · somebody outside believes the case, since its limits stand in it.

Sources, read on 31 December 2026: [Figma, measuring the value](https://www.figma.com/blog/measuring-the-value-of-design-systems/) (own product, one scenario, number of people not given); [Sparkbox](https://sparkbox.com/foundry/design_system_roi_impact_of_design_systems_business_value_carbon_design_system) (8 developers, same order of tasks for all, ranked by colleagues). Good parts do not make a good whole: [Nathan Curtis](https://medium.com/eightshapes-llc/accessible-design-systems-dont-guarantee-accessible-products-3478e3a462ba), [GOV.UK](https://design-system.service.gov.uk/community/accessibility-strategy). A measure that becomes a target: Goodhart's law. Causes, order and the last table: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
