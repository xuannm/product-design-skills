# xnm-design-system-governance

> Improve and run a design system already in use: doubles, missing variants, tokens in the wrong role, chances to reuse, and what each proposed change touches; also decision rights, contributions, exceptions, conflicts between consistency and other aims, versions, migration, drift between design and code, adoption, design debt. Use when a system has grown wild, teams avoid it or disagree, or a part is to be merged, replaced or removed. Not for starting or cutting a system (xnm-design-system-foundations), one Figma file against its system (xnm-design-system-lint) or notes for a release (xnm-design-release-notes).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design System Governance

Use when a design system has more than one team depending on it. Governance is how the system changes without breaking its users and how its users change the system without forking it.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-system-governance.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `analysis`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The system's current state: tokens, components, patterns, libraries in design and code.
- The teams that use it and how they are organised.
- Who maintains it, with how much time.
- Pain reported by users: slow answers, breaking changes, missing components, local copies.

## Which part of this skill
| Asked for | Read when it is asked |
|---|---|
| What to improve, doubles, missing variants, wrong roles, reuse, proposals with their effect | `references/analysis.md`, with `scripts/system_map.js` and `scripts/system_map.py` |
| How the system stands, design debt, health in numbers | `references/audit-and-health.md` |
| One change, a move from old to new, "may we delete this" | `references/change-and-migration.md` |
| Large replacements, versions, two majors at once, teams that do not move, two systems becoming one, retiring | `references/living-system.md` |
| Who decides, contributions of different size, two teams want opposite things, exceptions, escalation | `references/rights-and-exceptions.md` |
| Two good aims against each other; keep the rule, allow an exception or change the system | `references/trade-offs.md` |
| Design and code differ, which one leads | `references/design-and-code.md` |
| Teams do not use it, use without quality, is it worth it | `references/adoption.md` |
| How the system is run | the process below |

Open the page of the question, not all of them.

## Process
1. **Choose the operating model** and write down who decides:
   | Model | How it works | Fits |
   |---|---|---|
   | Central | A dedicated team builds and decides | Many products, strong need for consistency |
   | Federated | Members of product teams build; a small group curates | Mature teams, limited central budget |
   | Hybrid | A core team owns foundations and review; product teams contribute components | Most organisations |
   Name the roles: owner, maintainers for design and for code, reviewers for accessibility and content, contributors.
2. **Define the decision path for a need** raised by a product team:
   | Question | Outcome |
   |---|---|
   | Can an existing component do it as is? | Use it |
   | With a small extension that others would use? | Contribute the extension |
   | Is it new, and needed in three or more places, or hard to get right and harmful when wrong? | Propose a new component |
   | Is it specific to one product? | Build it locally from tokens; record it; review later |
   How to judge each, and yes, not yet or no to a proposal: `new-or-not.md` in the references of `xnm-component-spec`. The weight of the process follows the size of the change.
3. **Write the contribution process** with a time limit on each step: proposal (need, evidence, uses) → triage → design and specification with `xnm-component-spec` → review (design, code, accessibility, content) → build in both libraries → documentation → release. State the criteria for acceptance and who signs off.
4. **Set versioning.** Semantic versioning for the code and token packages: patch for fixes, minor for additions, major for breaking changes. The design library states which code version it matches. Define what counts as breaking: removing or renaming a component, property or token; changing default behaviour; a visual change that alters layout or the contrast of what others put on it.
5. **Set the deprecation steps:** announce with the reason and the replacement; mark as deprecated in design and code, with a warning; keep working for a stated time, set by the slowest user who counts; provide a migration guide or an automated change where possible; remove in a major version.
6. **Write release notes** for every release: added, changed, deprecated, removed, fixed; whether users must act; before and after pictures for visual changes.
7. **Set the documentation standard** for every component and pattern: purpose and usage, properties, states, accessibility, content rules, do and do not, code and design links, status (`experimental`, `stable`, `deprecated`), change log. Nothing is `stable` without it.
8. **Set up support:** one channel for questions, office hours, a public backlog and roadmap, a response-time target.
9. **Define quality gates** for anything released: accessibility checks, visual regression tests, all themes, responsive behaviour, documentation complete, design and code in parity.
10. **Measure and review:**
    | Measure | Shows |
    |---|---|
    | Adoption: uses of system parts out of the places where one would have fitted (`references/adoption.md`) | Reach |
    | Detach and override rates | Fit |
    | Time to build a standard screen | Efficiency |
    | Consistency and accessibility defects in products | Quality |
    | Contribution count and time from proposal to release | Health of the process |
    | User satisfaction of designers and developers | Trust |
    Review quarterly and change the roadmap from the results.

## Rules
| Code | Rule |
|---|---|
| DSG-01 | Decision rights and maintainers are named for design, code, accessibility and content |
| DSG-02 | There is one written path from a product need to use, extend, add or build locally |
| DSG-03 | Each contribution step has an owner and a time limit |
| DSG-04 | Packages follow semantic versioning, and breaking changes are defined in writing |
| DSG-05 | Nothing is removed without deprecation: notice, replacement or the reason why there is none, period, migration guide |
| DSG-06 | Every release has notes that say whether users must act |
| DSG-07 | A component is `stable` only with complete documentation and design and code in parity |
| DSG-08 | Local components are recorded and reviewed for promotion or convergence |
| DSG-09 | Adoption, fit and quality are measured and reviewed on a schedule |
| DSG-11 | A share names what was looked at, out of what, and what could not be opened; a part is never reported as the whole |
| DSG-12 | Nothing shared is published, replaced, renamed or deleted without its owner's yes |
| DSG-13 | A proposed change says what it solves, which places, parts and screens it touches, what could not be counted and who decides |
| DSG-14 | Safety, law, honest information and the agreed level of accessibility, and no loss of data or money without warning are floors: no exception and no trade-off goes below them |
| DSG-15 | A trade-off names what is given up, who bears it, and how and until when it can be undone |
| DSG-10 | Users have one support channel with a response-time target and a visible roadmap |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Decisions | "Ask around" | Named maintainers; a weekly triage of 30 minutes |
| Contribution | Requests vanish into a chat | A form, triage within 5 working days, status visible on a board |
| Local needs | Teams fork the button | "Build locally from tokens, register it; reviewed for promotion each quarter" |
| Breaking change | A property renamed in a minor release | Major version; the old name works until a stated major and day, with a warning and a migration guide |
| Release notes | "Various fixes" | "Changed (major): Select opens on Down arrow instead of changing the value. Action: update keyboard tests and help texts. Deprecated: `Dropdown`, use `Select` by v5" |
| Status | Everything looks equally finished | `experimental`, `stable`, `deprecated` on every component |
| Measure | "People seem to like it" | "In the 24 screens looked at, a system part stands in 142 of 200 places where one fits (71 %); mobile was not seen. Table detached in 19 of 50 uses: redesign planned" |

## Output
```
# Design system governance – <system> – <date>
## Operating model and roles
## Decision path for a product need
## Contribution process: step · owner · time limit · criteria
## Versioning and the definition of a breaking change
## Deprecation steps and periods
## Release notes template
## Documentation standard and status labels
## Support: channel, office hours, response target, roadmap
## Quality gates
## Measures, baselines and review cadence
```

---

## File: `references/adoption.md`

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

## File: `references/analysis.md`

# From use to proposals

Read when somebody asks for doubles, missing variants, wrong roles of tokens, chances to reuse, or what each proposed change would touch. The state of the whole system in numbers: `audit-and-health.md`. Carrying one change out: `change-and-migration.md`.

A list of parts shows what was meant; use shows what is needed. Read both, then judge.

## 1. Read
1. With Figma: run `scripts/system_map.js` page by page in the library file **and** in the files that use it; it changes nothing. Save each answer as a file.
2. `python scripts/system_map.py find map.json map-2.json --json findings.json`. The end of its answer names what was not read; that goes into the report.
3. Without a connection: ask for a list of parts with variants and for screens. From pictures come questions about look and purpose, never names of tokens, bindings, detached parts or counts.
4. Names, status, exceptions: the team's documentation first. What was agreed is no finding.

Beside it, when the files exist: `token_tool.py check` (`xnm-design-tokens`) for the token file itself; `component_tool.py similar` and `variants` (`xnm-component-spec`) for a list of parts; `compare` for design beside code.

## 2. Judge each candidate
The script finds, a person decides. Open one real place of each before it becomes a finding.

| Group | Is one when | Is none when | Answer |
|---|---|---|---|
| **DUP** doubles | a change to one would always be right for the other | they look alike and mean different things, or change for different reasons | keep the one with more states, better accessibility and wider use; carry over what only the other can; **or keep both and say in the documentation when which** |
| **GAP** hole in the grid | the neighbours have it and the case occurs | the combination makes no sense: write it down as not allowed | draw it, or `not_allowed` |
| **GAP** same change by hand, detached parts | several teams or screens need the same thing | one designer's habit; the part could do it and nobody knew | ask what they needed; then the order in `variants.md` of `xnm-component-spec`: mode, text, swap, on and off, slot, variant, own part. Or explain what exists |
| **ROL** wrong role | the token's purpose and its place differ, also when the colour is right today | the system allows it in writing | the role that fits; if none does, that is a missing role, not a wrong choice |
| **REU** built by hand like a part | same purpose as the part | purpose differs | use the part; first ask why it was not used |
| **REU** same build, no part | one purpose, several products or many screens | alike by chance; a list on one screen | see below |

**Right colour, wrong role** is the fault that hides best: it looks sound until a theme, a brand or one of the two roles changes. Say in which mode it shows; `impact` with `rebind` compares the values. Text roles on fills, border roles as backgrounds, a status colour as decoration, `on-` colours away from their background, the token of one part inside another.

**Where a repeated build belongs**
| Seen | Becomes |
|---|---|
| in one place, nothing like it planned | stays local, built from tokens |
| again and again in one product, with its content | a recipe of that product, made of the system's parts |
| in several products, free of their content | a part of the system: `xnm-component-spec` |

A part that needs a new property for each user was the wrong one: take it apart again, let each case keep what it needs, then look for what is really common. Two copies cost less than one wrong part.

**Certain** is only what was read (a raw value, a variable that is gone). **Likely** needs one look, **ask** needs a person who knows the purpose. Do not raise a level because the number is large.

## 3. Weigh each proposal
Several findings with one cause become one proposal: a missing `danger` tone explains the changed fills, the detached copies and the second button. For each choice of weight also name the smaller answer and "leave it".

Write them as `proposals.json` (form at the top of the script) and run `python scripts/system_map.py impact proposals.json map.json ...`. It counts places, parts that contain it, screens, changes by hand that may be lost, detached copies that stay behind, and modes in which the look changes.

| Then add by hand | |
|---|---|
| What gets better, for whom | people who use the product first, then teams |
| What it hits | behaviour, keyboard, contrast, longest text, code, documentation; "not known" where nobody looked |
| If nothing is done | does it grow with each new screen |
| Way back | the old one beside the new, until when |
| Who decides | owner, by name or role; effort only from those who do the work |

| Way | Do |
|---|---|
| single places | repair now, with a look at each mode |
| adds | specify, check that the finding goes away, publish as an addition |
| changes the look | pictures before and after of every screen reached; its owner says yes |
| breaks | own plan after `change-and-migration.md`, never beside other changes |

Order: people shut out or misled, then what grows, then what others wait for, then cost. **Additions come before removals:** the missing variant first, then the copies move over, then the double goes. No total score: a number made of guesses looks surer than it is.

A designer's action after an update, lost changes by hand and other outer sizes count as breaking, also when the name stays.

## 4. Answer
First three lines: what costs most, what to do first, what needs a decision. Then:

| Proposal | Solves | Evidence (places, sure) | Touches | Way | If left | Who decides |
|---|---|---|---|---|---|---|

Below it, only if there is something: candidates looked at and dropped, with the reason, so that nobody finds them again; what was not read. Nothing is merged, bound, renamed or published without a yes to exactly that.

## Sources
Ideas in own words; looked up on 30 December 2026.
- Roles by meaning, not by equal colour: [Atlassian, design tokens](https://atlassian.design/foundations/tokens/design-tokens/). `on` colours and containers: [Android, colour roles](https://developer.android.com/design/ui/wear/guides/styles/color/roles-tokens).
- Part, recipe, one-off: [Brad Frost](https://bradfrost.com/blog/post/design-system-components-recipes-and-snowflakes/). Copies and wrong parts: [Sandi Metz](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction).
- What breaks for designers: [GitLab, Pajamas](https://design.gitlab.com/get-started/uik-breaking-changes).
- Inserted, detached and used across files, where the plan allows it: [Figma, library analytics](https://developers.figma.com/docs/rest-api/library-analytics-endpoints). It answers "who else uses it" better than any map of single files.

---

## File: `references/audit-and-health.md`

# Looking through a whole system: debt and health

For "find our design debt", "audit the system", "health report". One Figma file against its system: `xnm-design-system-lint`.

## First: what can be seen
Write down before the first finding: which files, pages, products, code; which not, and why. Each statement has one of four grounds:

| Ground | Means | May say |
|---|---|---|
| read | from the file, variables, code | is, has, count |
| seen | from a picture | looks like; no names, bindings, detached parts |
| not reached | could not be opened, or was not given | not checked. Never "missing", never "fine" |
| not known | who else uses it, why it is so | a question with a name |

Part of a library read is part of an audit, and is called that in the first line.

## The inventory
Only as wide as the question. For each thing: ID that stays · name · kind (token, component, pattern) · where from · status · what it hangs on · platforms, themes · where used (seen) · documentation · ground of the row. In a table of the team, or CSV.

## Where debt sits
| Kind | Look for | Tool | Easily wrong |
|---|---|---|---|
| Tokens | doubles, broken or circular references, missing themes, typed values, skipped layers, old ones still in use | `token_tool.py check`, `inventory` | two roles with one value are two decisions |
| Use | the same change by hand, detached parts, roles used against their purpose, frames built like a part; on running pages colours, sizes, distances outside the scale | `system_map.py find`: `analysis.md`; on a running page `xnm-browser-check`, as far as it has checks for the project's scales | a repetition is a question, not a fault |
| Components | two for one purpose, variants nobody needs, missing states, own copies | `component_tool.py variants`, `similar` in `xnm-component-spec` | alike in look is not alike in purpose |
| Look | nearly equal sizes, distances, colours, icons | counting, then eyes | an exception with a reason |
| Behaviour | the same act behaves in two ways; focus, errors, undo | walk the main tasks | platforms may differ |
| Accessibility, languages | contrast, keyboard, names, enlarged and long text, right to left, letters of the script | measured where possible | contrast on pictures |
| Documentation | older than the part, dead links, nobody named | dates | |
| Code | design only, code only, other names, values, defaults | `token_bridge.py compare`, `component_tool.py compare` | same thing with two names |

**No fault:** values of logos, pictures, maps, content that is itself a colour; something agreed with a reason and an end (note it, with the end); a platform's own way; few uses. Nothing found is a result.

## What kind of fault, and where it began
A symptom on a screen is repaired on the screen for one user, at its source for all. Ask upwards until the answer no longer changes:

| Pattern of the places | Usually began in | Repair there |
|---|---|---|
| all uses of one role, in one theme | value or pair of a token | token |
| all uses of one part, in every product | the part | part, then its users take the version |
| same change by hand, several teams | a need the part does not meet | `analysis.md`, group GAP |
| one product only | how it was built, an old version, an own copy | product |
| one screen | slip | screen |
| parts are right, the whole is wrong | composition: no pattern, or not known | pattern, example |
| same fault comes back after repair | process: nothing stops it | see below |

**System, build, or allowed?**
| | Shown by | Goes to |
|---|---|---|
| Fault of the system | rightly used, still wrong | keeper of the system |
| Fault of the use | the system can do it, documentation says so, it was not done | product. **Many teams make it: treat it as a fault of the system** |
| Allowed exception | recorded, reason still holds, no floor broken | listed apart, with its day |
| Expired exception | recorded, reason or day is gone | back to who agreed |
| Not decidable | reason unknown | a question with a name, no finding |

**Severity = harm × reach × growth,** in words, not multiplied: who is stopped or misled (C, M, m) · how many places and products hang on it · does it spread with each new screen. A small fault in a much used token goes before a large one on a page nobody opens; a fault that shuts people out of a main task goes before both, also at one place.

## Accessibility that got worse
Look after each release, theme and large repair; parts that were right stay unlooked at.

1. **What changed, and what hangs on it:** a role → all its pairs in all modes; a part → keys, focus, name, announcement in each state; a shell (dialog, menu) → everything opened in it.
2. **Against the last good state,** not only against the standard: something still passing may have lost a name or a way.
3. **Three levels:** the part alone · the part in its usual neighbourhood (order of headings, two of them on a page, focus on closing) · one main task by keyboard and with a screen reader. Good parts make bad wholes.
4. **What a script finds is a part of it.** "No faults found" names what was looked at by hand.
5. A new barrier in something released: C or M by who is stopped, to its keeper the same day; the former version is offered until it is mended.

## So that it does not come back
For each cause the cheapest step that would have caught it: the right way is the easiest (default, example) → cannot be written wrongly (types, required name) → found while building (`token_tool.py check`, a check for raw values) → seen at review → counted in the next audit. One repair, one step. A rule in a document is the weakest: it only helps people who read it at that moment.

## A finding
`ID | level | certain or likely | what, where, evidence | hits which parts and whom | repair | hangs on | what has to move | how to see that it is right`

Order: people shut out or misled → grows with each new screen → blocks planned work → costs work again and again → looks untidy. Paying debt while its source still runs, and debt from moving: `living-system.md`. How often it occurs is counted or "not counted". Fit it to the time the team has; the rest is a list, not a plan.

## Health in numbers
Only what somebody will act on; three to five questions. For each: why, what counts, out of what, what is left out, date.

| Question | Yes means | Out of |
|---|---|---|
| Fully built from the system (stricter than adoption in `adoption.md`) | every part of the screen comes from it, or is listed as an exception | screens in use |
| Bound to values | colour, distance, type hang on tokens | places looked at |
| States complete | the states this part needs exist | parts |
| Documented | purpose, properties, accessibility, newer than the last change | parts |
| Design equals code | compared, no open difference | parts that have both |
| Off the old one | no longer uses it | places that used it at the start |

`python scripts/system_health.py table.csv` counts a table with yes, no, unknown, not applicable: the share of what was looked at, and the range in which the true one lies while something is unknown. **The share of the part you could open is not the share of the whole.** Two shares over different things are no trend.

**Targets** come from the project: where we are, what hurts, what a quarter can change. There is no number that holds for all, and none is quoted without its source. A share can rise while people are worse off (all bound to the wrong token): put a question about the products beside it.

For managers: three lines. How it stands with its ground, what it costs, what we ask for.

---

## File: `references/change-and-migration.md`

# Changing a system that others use

Read for "what does this change touch", "how do we move from old to new", "may I rename, delete, publish this".

## Before
| Field | |
|---|---|
| Now → then | value, name, property, look, **behaviour** |
| Why | need, fault, wish |
| Who uses it | counted where one can look; **"not known"** where not: other files, apps, mails, partners |
| Breaks | whom, how one notices |
| Way over, way back | |
| Who decides | owner, by name or role |

**What reaches what.** Follow the references upwards from the thing that changes: raw value → roles → parts → screens. Ask at which level the change is meant: a raw value moves everything on it, a role only its purpose. "Changing the main colour" is often meant for the role. `token_tool.py diff old new --pages …` finds what hangs on it in the files given; say which products were not among them. For parts, and for tokens in Figma, `system_map.py impact` counts places, parts around it and screens (`analysis.md`).

| Change | Is |
|---|---|
| a new token, part, property with a default as before | addition |
| corrected value, same purpose | small; look at contrast and layout |
| name, property, value of a property taken away or renamed | **breaks** |
| other default, other behaviour, other height | **breaks**, also when the name stays and the picture is alike. A repair of what contradicted the written contract: `living-system.md`, part 1 |

A change of behaviour that looks the same is the most dangerous: no tool shows it and people stumble over it.

## The way over
1. New beside old. The old name leads to the new thing where that is possible; marked deprecated, with what to take instead and until when.
2. First a team that wants it and where a fault costs little; what is heavy (payment, sign-in) not first and not last-minute.
3. For each team: what a script can do (names), what a hand must (behaviour), how long about, only if they said so.
4. Checked: pictures before and after, keyboard, the main task, the longest text, each theme.
5. Counted: places that used the old one at the start, still using it now.
6. Old one off, in a version that says so, when those who could not be seen have been asked **and** every use that is left has moved or has a written decision: stays on the last supported version, until when, who keeps it.

**Way back:** the former version stays available; who decides to go back, by what sign.

## What is not done without the owner's yes
Publishing or replacing a shared library, deleting or renaming what is published, changing values in a file others draw from, detaching to get a change through. "Looks good" from a user of the library is no approval by its owner. What is made ready: the change as a proposal beside the original, list of who has to act, text for the release (`xnm-design-release-notes`). Never say published, merged or deleted unless it was done here and read back.

"No hits" means: not used where we looked. Such things are candidates; mark, wait, ask, then remove.

Exceptions, and who may grant them: `rights-and-exceptions.md`. Versions, large replacements, moves that got stuck: `living-system.md`.

---

## File: `references/design-and-code.md`

# Design and code: one system in two forms

Read when both sides exist and part from each other, or before saying which one leads. Comparing files: `token_bridge.py compare` (`xnm-design-tokens`), `component_tool.py compare` (`xnm-component-spec`). Comparing pictures of a build: `xnm-design-build-parity`.

## 1. Who leads is decided for each kind of fact
"Figma is the source of truth" or "code is" are both wrong as a whole. Lead belongs where the fact is decided **and** can be checked.

| Fact | Usually leads | Not when |
|---|---|---|
| Values of tokens | one neutral file; both sides are written from it | a single team: the side that changes them daily, with an automatic way to the other |
| Names of parts, properties, values | the written contract (`component-contract.md` of `xnm-component-spec`) | the part already ships: code, since others build on its names |
| Look of each state | design | rendered text, native parts: the platform |
| Behaviour, keys, focus, timing | the contract, proved in code | |
| Role and name for assistive technology | the contract; design writes what is not visible | |
| What is in the product today | code that is released | |
| What is agreed for tomorrow | design marked with its version | |

One fact, one lead, one direction. **Both directions** only with a rule for the case that both changed. A lead nobody can check is a wish.

## 2. The table of names
One row for each part: name in design, name in code, lead, version on each side, properties (same word or "only here, because"), slots, status, last compared on. It holds the differences that are *intended*. Everything not in it that differs is drift. A link from a design part to its code shows people and tools the right part; **it does not check that both agree**.

## 3. They differ: which side is right?
Do not ask "design or code", ask what was decided last and why.

| Seen | Likely | Do |
|---|---|---|
| code differs, design newer | not built yet | plan with a version; until then design shows both |
| code differs, code newer | repaired in code: real text, accessibility, platform | look for the reason; often design has to follow |
| both changed since the last comparison | two decisions | bring both reasons to the owner; no mean value |
| only one value of a series differs | slip | repair |
| the same difference in all products | the contract is not buildable, or not known | change the contract |
| nobody knows | | decide anew by the need, and write it down |

**Never repaired silently towards design:** a difference in code that serves contrast, focus, larger text, a name for screen readers, or the platform's own behaviour.

**Severity by consequence,** not by distance in pixels: misleads or shuts out > other behaviour under the same name > breaks in a theme or language > visible beside its neighbour > only measurable.

## 4. What one side cannot say
| Design tools show badly | Say it as |
|---|---|
| behaviour over time, focus, keys | table in the contract |
| content that grows | shortest and longest case, rule for wrapping |
| values between two windows | least, greatest, what grows |
| order for reading | numbers |
| platform's own control | a stand-in, marked as such; never judged by its pixels |

| Code hides | Say it as |
|---|---|
| why a value is so | description of the token |
| which combinations are meant | list of those allowed |
| which old forms still work | status |

Do not force likeness where the tool cannot do it: a library in Figma with 300 variants, so that it "has everything the code has", is worse for its users.

## 5. Keep it from happening again
In rising cost; stop at the first that is enough:
1. **One source, written out** to both sides: values cannot part.
2. **Names compared by a script** before a release: only missing, extra, renamed.
3. **Pictures compared** for the parts in all states and themes, with the approved ones.
4. **"Done" includes both:** a change is finished when design, code, words and table of names agree, or the open side has a day.
5. **A look at the products** now and then: parts can agree and still be used wrongly.

A gate stops only for what is certain (name gone, role missing, contrast under the limit). What needs eyes is shown, not stopped, or people learn to switch the gate off.

**Tracing back:** from a released part one can reach its contract, its design with version and the decision behind it; from a decision one can reach where it is built. More links than somebody keeps up are worse than few.

## 6. Tools that build from the system
Assistants and generators take what is written, not what everybody knows. For them the gaps count double: names that agree, "when not to use" in words, a list of allowed values, examples of whole compositions, deprecated parts marked as such. Check what comes out like the work of a new colleague: parts invented, raw values, right part for the wrong purpose.

## Good when
For any fact somebody can say who leads · intended differences are written down, others are found before users find them · two people sort the same difference into the same row of part 3 · nobody edits a written-out file by hand.

**Example (invented).** The field has a grey border in design, a darker one in code. History: darkened in June, because the design had 1.9 : 1 against white. So: design follows, the role gets the darker value in the source, both are written anew, the table shows "compared", and the check of pairs gets this pair, so that it cannot come back.

Sources, read on 31 December 2026: what the link between part and code does: [Figma, Code Connect](https://developers.figma.com/docs/code-connect). Ready only when design, code, documentation and kit are complete: [Carbon, component checklist](https://carbondesignsystem.com/contributing/component-checklist). What design files leave out: [GitHub](https://github.blog/engineering/user-experience/design-system-annotations-part-1-how-accessibility-gets-left-out-of-components/). Leads, reading of differences and order of means: our judgement.

---

## File: `references/living-system.md`

# Changing a system that is running

Read for versions, compatibility, two majors at once, large replacements, teams that do not move, two systems becoming one, debt from moving, retiring. One single change, its reach and the way over: `change-and-migration.md`; read that first.

## 1. What a version promises
| Has its own number | Promise |
|---|---|
| tokens, icons | names stay; same purpose for the same name |
| parts in code | the public list of `component-contract.md` (`xnm-component-spec`) |
| design library | names, properties, what stays of changes by hand; **states which code version it shows**; an update can be put off, but new inserts come from the published version (below) |
| patterns, documentation | date and status |

**One number for all parts, or one each?** One for all: tested together, easy to say, one break concerns everybody. One each only with many unlike products that move at their own speed: then name sets that were tried together, and expect two versions of one part in one page. Tokens and icons can go alone.

**Is it breaking?** Ask what a careful user of the public contract would have to do, or would see fail.

| Change | Breaks when |
|---|---|
| background of a part | text or picture of others lies on it, or it lies on theirs |
| text colour | it stands on a background the system does not own |
| type, weight, letter spacing | labels wrap or are cut in tight places |
| outer size, distance, display | neighbours move. Inside a closed part: no |
| default, keys, focus, event | nearly always |
| role, accessible name | tests and reading aloud rely on it; still do it when it was wrong |
| meaning of a sign | always, for people |

**A repair that breaks.** A fault in accessibility, security or meaning is not kept for the sake of compatibility. Repair it, in the smallest visible form, say it loudly, also for the version still supported; where a team has worked round the fault, tell them what to take out. A number does not replace that message.

**Which number for it?** The old behaviour contradicted the written contract: a patch, with the message on top. The contract itself changes: a major; where the harm cannot wait, the supported version gets it too, listed as an exception to the promise.

**Two majors in the design tool.** A designer may put off an update of a library, but what is newly inserted comes from the version that is published now. Teams on the old major then draw parts they cannot build. So, while two majors are supported: two published libraries, each with its major in the name. Copy the old one **before** the new one goes out; it gets repairs only. Each product file switches on the library its code uses. Already published over it: bring the old state back from the version history as a library of its own, and expect to swap files by hand; try it on one file first, since what survives a swap depends on equal names. It goes with the last supported day of the code.

## 2. How to replace something large
| Way | Right when | Danger |
|---|---|---|
| **Same name, inside renewed** | contract can stay | hidden dependence on the inside: compare pictures of all known uses |
| **New beside old** | contract changes; many teams | both for ever: needs end and count |
| **Feature flag, off at first; on with the next major** | teams want to try early, in parts | combinations of flags: few, each with an end |
| **Layer that speaks the old language to the new part** | uses are many and alike | the layer becomes a product: it takes nothing new |
| **Area by area** | users see one area as a whole | people meet both: choose areas by their way, not by the plan |
| **All at once** | few uses, one team, or a mixture would mislead or shut out | no way back: rehearse, choose the hour |

**Do not redesign and move at once.** First to the new part with the old look, then the look. Otherwise nobody can tell a fault from an intention. Exception: the old look is itself the harm.

**No interruption for the products:** old works until the last supported day · the first use of the new one costs a team less than an hour to try · nobody moves during their own peak or launch · way back tried, not only planned · faults of the new go before wishes for it.

## 3. How long does the old one live?
Not by habit ("two releases") but by the slowest user who counts: how often do they release, can installed versions be reached at all, who pays for an outside partner. Short when the old one harms, long when it only costs. **Each supported version costs every repair again:** say how many there are at most (often the present and the one before), what the old one still gets (security and accessibility, no additions), and the day.

Apps on devices, mails, printed or embedded things cannot be recalled: for them "removed" means "no longer made".

## 4. Teams that do not move
Whether four in ten are stuck or the last one. Many at once is seldom their fault: look first at what the new one cannot do, and at the price of the first step. Then name the cause for each: no owner any more · blocked by something else · it does what the new one cannot · not worth it to them · unknown.

| Cause | Do |
|---|---|
| new one cannot do it | the need was missed: repair, or a valid exception |
| no owner | whoever answers for the product decides: move, freeze, or switch off |
| not worth it to them | true for them, dear for all: the system moves it, or pays by keeping it. Say which |
| frozen product near its end | leave it on the old one, cut off from new versions, with a day |
| unknown | mark in the product, count again |

**Half moved is the dearest state:** two to learn, two to keep, users meet both. Do not start a new large move before the last has an end, unless the new one makes it pointless. **Stopping a move is a decision as well:** say what stays for ever and who keeps it.

## 5. Two systems become one
After a merger, or when two grew side by side.
1. **Should they?** Same people using both, or shared teams and plans: yes. Users and plans never meet: leave them apart, share at most floors and tokens.
2. **No winner as a whole.** For each layer choose the better *contract*: names of roles from one, table from the other. One named person decides; otherwise it is decided by who is larger.
3. **Roles before parts.** Map both sets to shared roles and give both libraries the shared values: they look related before one part has moved. Here the look goes first, by values only and as a release of its own; the parts follow without a second change of look. The rule of part 2 stands: never both in one step. What has no partner is a gap or a purpose the other lacks.
4. **Then parts, by task,** those people meet in both products first; by the ways in part 2.
5. From the day of the decision new needs go into the joined system; the old ones get repairs only. Each keeps an end and a keeper until then.

## 6. Three debts, kept apart
| | Is | Interest |
|---|---|---|
| Design debt | users meet doubles, contradictions, gaps | errors, support, relearning |
| Technical debt | inside is hard to change | each change slower |
| Migration debt | old and new both live | every repair twice; grows with each new use of the old |

**Pay first what charges interest now:** grows with each new screen, or is in the way of planned work. Debt in a place nobody touches can wait, and that is written down. **Stop the growth before clearing up:** old parts no longer offered, a warning at new use. A part cleaned while the source still runs is cleaned again next year. Repairs that ride along with planned work are cheap; a "clean-up quarter" without a goal for users is the first thing to be cut.

## 7. Retiring
Reason · replacement, or "none, and why" · no longer offered · warning with replacement and day · help for those who are left · off, in a version that says so · name never used for something else · the decision stays findable. Retire the documentation too: an old page found by search brings the old part back.

## Good when
A team can tell from the note in two minutes whether it must act · nobody was surprised by a repair · the number of old uses falls and is not refilled · every coexistence has a day · the way back was used once, if only as a rehearsal.

**Example (invented).** Dialog from own code to the platform's element. Contract stays but for the event on closing. Way: same name, inside renewed, behind a feature flag; three teams try. Found: two products had placed a menu by reaching for an inner class. Not our promise, but known: both get a slot before the flag is on for all. After the next major the old inside goes. The outside partner releases twice a year: gets repairs for the old one until its second release.

Sources, read on 31 December 2026: when look, type and distance break others: Nathan Curtis, [Visual breaking change](https://medium.com/p/1e9109fac9c4). One number or many: [Brad Frost](https://bradfrost.com/blog/post/design-system-versioning-single-library-or-individual-components/). Flags off at first, on with the next major: [Carbon](https://carbondesignsystem.com/components/overview/feature-flags/). Staying on the last version when an old platform is needed, list of what to do: [GOV.UK Frontend 5](https://frontend.design-system.service.gov.uk/v5/changes-to-govuk-frontend-v5). [Semantic Versioning](https://semver.org/). Choice of the way, the two libraries, joining two systems, order of debts: our judgement.

---

## File: `references/rights-and-exceptions.md`

# Who decides, and what happens when people disagree

Read for decision rights, contributions of different size, contradicting needs, exceptions, escalation. The model and the process for contributions stand in the skill; weighing the matter itself: `trade-offs.md`.

## 1. Which model
Choose by three facts, not by fashion: **how much a difference harms** (rights, safety, brand under contract → more central), **where the knowledge is** (special users, many domains → more shared), **who has time that somebody pays for**. Contributions "beside the job" are no model.

| Model | Fails by | Early sign | Then |
|---|---|---|---|
| Central | queue, far from the products | teams build round it; requests older than two releases | give single areas to teams, with the right to decide |
| Federated | nobody is free, parts drift | reviews wait, three styles inside the core | named keepers with paid time; one person with the last word |
| Hybrid | unclear who decides what | the same question twice, two answers | the table below |

Structure follows the organisation: a system shared by teams that never talk will show their borders. Change the model when the sign lasts, not after one quarrel.

## 2. Rights by kind of change
One name for each cell; a group is heard, a person decides.

| Change | Decides | Must be heard | May stop it |
|---|---|---|---|
| repair, contract kept | keeper of the part | | |
| addition, default as before | keeper of the part | design, code, accessibility | whoever answers for accessibility |
| new part or role | keeper of the system | teams who need it, teams who will get it | whoever answers for accessibility or has to keep it |
| breaking | keeper of the system, with a plan for moving | all who use it, as far as known | a team that is harmed and has no way over: until there is one |
| meaning of a sign, core pattern | keeper of the system with product leads | support, research | |
| brand | owner of the brand | keeper of the system | whoever answers for accessibility |
| departing locally from a "must" that is no floor | keeper of the rule | the team | whoever answers for accessibility |
| departing locally from a "should" | **the team**, in writing | | |

**A stop carries its reason and the condition under which it ends.** Whoever decides is the one who answers for what follows; a right without the duty to keep it going is only a veto.

Decide as low as the effect reaches: hits one product → there; several → the system; can hardly be undone → higher and slower. Easy to undo → decide today, look again.

## 3. As much process as weight
| Contribution | Way | Not needed |
|---|---|---|
| repair, text, missing state | change, one look, out with the next release | proposal, meeting |
| small addition | short need, talk before building, look at design, code, accessibility | full research |
| large addition, new part | need agreed first, then concept, then build; keeper named; starts `experimental` | |
| a finished part, unasked | welcome as evidence of the need; **not** as something that must be taken | |

Talk before anybody builds: a no after three weeks of work costs the next contribution. Say who finishes: the giver, the system, or both. Often the need is the contribution and the core builds it; count that as one.

## 4. Two products want opposite things
1. Say each as **who, task, condition, what goes wrong**, without a solution.
2. Look for the condition that differs. Found: a property, a variation, or two parts, each with "when". Only the default is in dispute: `new-or-not.md` of `xnm-component-spec`, part 4.
3. Not found: one is taste, habit or an old promise. Evidence decides: tasks done, errors, reach. No evidence: the way that is easier to leave.
4. The one who does not get it hears what they do now, and what would open the question again.
5. Write it down (`xnm-design-decision-record`).

The largest product is not right by size: its case is often the best known and least typical. Nor is the mean of both wishes a solution; it fits nobody.

## 5. An exception asked for
| Ask | Leads to |
|---|---|
| Does the system fail this user, or this plan? | user: likely valid. Plan: for a time |
| What is lost by keeping the rule, what by breaking it, for whom? | the weighing in `trade-offs.md` |
| Could the next team say the same? | then it is a change of the system, not an exception |
| Can it be taken back, by whom, when? | day, name, sign |

**Asked to go below a floor** (`trade-offs.md`, part 2): the system does not grant it, whatever the date. Measure first: text needs 4.5 : 1, large text, controls and icons that carry meaning 3 : 1 (WCAG 2.2, level AA). Then say what *can* ship by then: a brand colour that is too pale stays on the logo, decoration and large areas, and a darker relative carries text, controls and icons with a meaning; a part that is not accessible waits, or the older one stays. If somebody ships it anyway, that is a **known defect** accepted by the person who answers for law and risk, by name, with a day for the repair. It is not an exception and never stands in that register.

Answer in days, not weeks: whoever waits builds anyway. A register with what, where, why, until when; look through it on a set day. **Expired and still there** is a decision nobody took: renew with a reason, repair, or make it the rule.

Kinds of exception, and what is not open to one: `one-or-several.md` of `xnm-pattern-library`. 

## 6. Disagreement goes up, once
Keeper of the part → keeper of the system → **one named person above both**, with a time at each step. What goes up: the question in one sentence, both options at their best, what is agreed, what each costs, what happens if nothing is decided. The one above chooses between them or says what is missing; no third design from above. After that both carry it. Risks to people do not wait for the order of steps.

## Good when
Any team can say who decides on its wish and by when · refusals have a way on · small repairs are out in days · "must" is rarely departed from and "should" often enough to learn from · the keeper can be away for a month.

**Too stiff:** requests fall, own parts rise, exceptions asked for after release. **Too loose:** every wish is taken, properties grow, nobody can say what the system would refuse. Both look like peace.

Sources, read on 31 December 2026: steps with product teams, one-offs that stay with the product: [Brad Frost](https://bradfrost.com/blog/post/a-design-system-governance-process/). Concerns with and without evidence, disagreement in levels: [GOV.UK, accessibility strategy](https://design-system.service.gov.uk/community/accessibility-strategy). Tiers instead of single permissions: [A List Apart](https://alistapart.com/article/design-dialects-breaking-the-rules-not-the-system/). Table of rights, signs and questions: our judgement.

---

## File: `references/trade-offs.md`

# When good aims contradict each other

Read when two sound arguments stand against each other: consistent or usable here, flexible or maintainable, beautiful or fast, brand or contrast, one part for all or two. Rights and who decides: `rights-and-exceptions.md`. A choice between finished designs of a screen: `xnm-review-summary`.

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

## File: `scripts/system_health.py`

```python
#!/usr/bin/env python3
"""Shares for the health of a design system from a table that somebody has filled in by looking.

  python system_health.py table.csv [--before older.csv] [--json r.json]

One row for each thing that was to be looked at (a component, a screen, a value), first column its name. Each further column is one question with the answers
yes, no, unknown, not applicable; an empty cell is unknown. "good" is always yes: ask "Uses a token", not "Is hard-coded". A column whose name begins with
"(" holds notes and is not counted. Vietnamese words are read too: có, không, không rõ, không áp dụng.

For each question: share = yes / (yes + no), and beside it how much of what applies was looked at. While something is unknown the true share lies between
yes / applies and (yes + unknown) / applies; both ends are given. No target is built in. Exit code: 0 all looked at, 1 something unknown, 2 cannot be read.
"""
import argparse, csv, json, pathlib, sys

SAY = {"yes": "yes", "y": "yes", "có": "yes", "x": "yes", "true": "yes", "no": "no", "n": "no", "không": "no", "false": "no", "unknown": "unknown", "?": "unknown", "": "unknown", "không rõ": "unknown", "not checked": "unknown", "no access": "unknown",
       "not applicable": "na", "n/a": "na", "na": "na", "-": "na", "không áp dụng": "na"}


def measure(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    rows = [r for r in csv.reader(text.splitlines(), delimiter=";" if text.split("\n")[0].count(";") > text.split("\n")[0].count(",") else ",") if any(x.strip() for x in r)]
    if len(rows) < 2:
        raise ValueError("no rows below the headings")
    names = [r[0].strip() for r in rows[1:]]
    twice = sorted({n for n in names if names.count(n) > 1})
    if twice:
        raise ValueError("counted twice: " + ", ".join(twice[:5]))
    out = {}
    for i, h in enumerate(rows[0][1:], 1):
        if not h.strip() or h.strip().startswith("("):
            continue
        n = {"yes": 0, "no": 0, "unknown": 0, "na": 0}
        bad = []
        for r in rows[1:]:
            w = (r[i] if i < len(r) else "").strip().lower()
            if w not in SAY:
                raise ValueError("%s, %s: \"%s\" is none of yes, no, unknown, not applicable" % (r[0], h, w))
            n[SAY[w]] += 1
            if SAY[w] == "no":
                bad.append(r[0].strip())
        seen, applies = n["yes"] + n["no"], len(names) - n["na"]
        out[h.strip()] = dict(n, share=round(n["yes"] / seen, 3) if seen else None, looked_at=round(seen / applies, 3) if applies else None, least=round(n["yes"] / applies, 3) if applies else None, most=round((n["yes"] + n["unknown"]) / applies, 3) if applies else None, no_at=bad)
    return {"listed": len(names), "measures": out}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("table"); p.add_argument("--before"); p.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        now, old = measure(o.table), measure(o.before) if o.before else None
        pc = lambda x: "-" if x is None else "%.0f %%" % (100 * x)
        for h, m in now["measures"].items():
            applies = m["yes"] + m["no"] + m["unknown"]
            line = "%s: %s" % (h, "nothing was looked at" if m["share"] is None else "%d of %d looked at, %s" % (m["yes"], m["yes"] + m["no"], pc(m["share"])))
            if m["unknown"] and m["share"] is not None:
                line += "; %d of %d unknown, so between %s and %s" % (m["unknown"], applies, pc(m["least"]), pc(m["most"]))
            if m["na"]:
                line += "; %d not applicable" % m["na"]
            b = old["measures"].get(h) if old else None
            if b:
                line += ". Before: %s%s" % (pc(b["share"]), "" if m["looked_at"] == b["looked_at"] == 1 and now["listed"] == old["listed"] else ", with other things looked at: no trend can be read from the two shares alone")
            print(line)
        print("%d things listed. What is not in the list was not measured" % now["listed"])
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps(now, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 1 if any(m["unknown"] for m in now["measures"].values()) else 0
    except (OSError, ValueError, UnicodeDecodeError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/system_map.js`

// Reads how the parts and variables of a system are used in a Figma file, and changes nothing. Run it with the tool that runs plugin code in a
// file (such as use_figma), one page at a time: the ID of the page, or of frames of one page, goes into ROOTS. Save what comes back as JSON for
// system_map.py. One answer of such a tool holds about 64 000 bytes. If `next` is not empty, run it again with ROOTS = next, save the answer in
// another file and give all files to system_map.py together. What lies inside an instance belongs to its component; only what was changed there is told.
const ROOTS = ["0:1"];
const BYTES = 45000;
const uses = {}, hand = {}, binds = {}, shapes = {}, tokens = {}, parts = {}, detached = [], next = [], label = {};
let used = 0;
const has = (n, k) => k in n;
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
const hex = c => "#" + ["r", "g", "b"].map(k => Math.round(c[k] * 255).toString(16).padStart(2, "0")).join("");
function count(store, row, id) {
  const key = JSON.stringify(row);
  if (!store[key]) { store[key] = Object.assign({}, row, { n: 0, at: [] }); used += size(store[key]) + 30; }
  store[key].n++;
  if (store[key].at.length < 5) { store[key].at.push(id); used += id.length + 3; }
}
async function token(id, depth) {
  const v = await figma.variables.getVariableByIdAsync(id);
  if (!v) return "gone";
  if (label[id]) return label[id];
  const c = await figma.variables.getVariableCollectionByIdAsync(v.variableCollectionId), values = {};
  // Two variables of different collections can have one name: the second one carries its collection.
  const name = label[id] = tokens[v.name] ? v.name + " (" + (c ? c.name : id) + ")" : v.name;
  const t = tokens[name] = { collection: c ? c.name : "", values };
  if (v.description) t.description = v.description.slice(0, 100);
  for (const [m, x] of Object.entries(v.valuesByMode)) {
    const mode = c && c.modes.find(k => k.modeId === m), mine = mode ? mode.name : m;
    if (x && x.type === "VARIABLE_ALIAS") values[mine] = "{" + (depth < 6 ? await token(x.id, depth + 1) : "deeper") + "}";
    else values[mine] = x && typeof x === "object" ? hex(x) + (x.a < 1 ? Math.round(x.a * 255).toString(16).padStart(2, "0") : "") : x;
  }
  used += size(t) + name.length + 4;
  return name;
}
const DRAWN = ["VECTOR", "BOOLEAN_OPERATION", "STAR", "POLYGON"];
async function paints(n, key) {
  if (!has(n, key) || !Array.isArray(n[key])) return [];
  const out = [];
  for (const p of n[key]) {
    if (p.visible === false || p.type !== "SOLID") continue;
    const b = p.boundVariables && p.boundVariables.color;
    out.push(b ? { token: await token(b.id, 0) } : { raw: hex(p.color) });
  }
  return out;
}
const thin = n => has(n, "width") && Math.min(n.width, n.height) <= 2;
const place = (n, key) => n.type === "TEXT" ? "text" : DRAWN.includes(n.type) ? "icon" : key === "strokes" || n.type === "LINE" || thin(n) ? "border" : "ground";
// How a frame is built: T text, P picture, G drawing, <Name> an instance, H row, V column, F free. Equal neighbours count once.
async function build(n, deep) {
  if (n.type === "TEXT") return "T";
  if (n.type === "INSTANCE") return "<" + (await nameOf(n)).part + ">";
  if (DRAWN.includes(n.type) || n.type === "LINE") return "G";
  if (Array.isArray(n.fills) && n.fills.some(p => p.type === "IMAGE" && p.visible !== false)) return "P";
  if (!has(n, "children")) return "B";
  if (deep > 4) return "...";
  const list = [];
  for (const c of n.children) if (c.visible) { const s = await build(c, deep + 1); if (list[list.length - 1] !== s) list.push(s); }
  return (n.layoutMode === "HORIZONTAL" ? "H" : n.layoutMode === "VERTICAL" ? "V" : "F") + "(" + list.join(" ") + ")";
}
const telling = s => s.length < 300 && (s.match(/T|P|G|<[^>]*>/g) || []).length >= 3 && /T|</.test(s);
const known = {};
async function nameOf(n) {
  if (known[n.id]) return known[n.id];
  const m = await n.getMainComponentAsync(), set = m && m.parent && m.parent.type === "COMPONENT_SET";
  return known[n.id] = m ? { part: set ? m.parent.name : m.name, variant: set ? m.name : "", library: !!m.remote } : { part: "gone", variant: "", library: false };
}
const FIELDS = ["fills", "strokes", "effects", "opacity", "cornerRadius", "strokeWeight", "itemSpacing", "paddingLeft", "paddingTop", "paddingRight", "paddingBottom", "fontSize", "fontName", "textStyleId", "fillStyleId", "strokeStyleId", "effectStyleId", "width", "height", "minWidth", "maxWidth", "visible"];
async function changed(n, me, owner) {
  const seen = new Set();
  for (const o of n.overrides || []) {
    const c = o.id === n.id ? n : await figma.getNodeByIdAsync(o.id);
    if (!c) continue;
    for (const f of o.overriddenFields) {
      // The size of the instance itself is how it is placed, not a change of the part.
      if (!FIELDS.includes(f) || (c === n && (f === "width" || f === "height"))) continue;
      const p = f === "fills" || f === "strokes" ? (await paints(c, f))[0] : null;
      const to = p ? p.token || p.raw : typeof c[f] === "number" || typeof c[f] === "boolean" ? String(c[f]) : "";
      const layer = c === n ? "" : c.type === "TEXT" ? "text" : c.name, key = [layer, f, to].join("|");
      if (seen.has(key)) continue;
      seen.add(key);
      count(hand, { part: me.part, layer, field: f, to, owner }, n.id);
    }
  }
}
async function define(n) {
  const set = n.type === "COMPONENT_SET", first = set ? n.defaultVariant || n.children[0] : n;
  const p = { id: n.id, build: first ? await build(first, 0) : "", variants: set ? n.children.map(c => c.name) : [], description: (n.description || "").slice(0, 120) };
  p.properties = Object.entries(n.componentPropertyDefinitions || {}).map(([k, v]) => k.split("#")[0] + ":" + v.type);
  used += size(p) + n.name.length + 4;
  (parts[n.name] = parts[n.name] || []).push(p);
}
const stack = [];
for (const r of [...ROOTS].reverse()) {
  const [id, owner, variant, ground, inside] = Array.isArray(r) ? r : [r, "", "", "", ""], n = await figma.getNodeByIdAsync(id);
  if (!n) return { error: "no node " + id };
  stack.push([n, owner, variant, ground, inside]);
}
let page = stack[0][0];
while (page.type !== "PAGE") page = page.parent;
await figma.setCurrentPageAsync(page);
while (stack.length) {
  const [n, from, was, under, inside] = stack.pop();
  if (used > BYTES) { next.push([n.id, from, was, under, inside], ...stack.reverse().map(([m, ...rest]) => [m.id, ...rest])); break; }
  let owner = from, variant = was, ground = under, shape = inside;
  if (has(n, "visible") && !n.visible) continue;
  if (n.type === "COMPONENT_SET") { await define(n); owner = "part:" + n.name; }
  else if (n.type === "COMPONENT") { if (n.parent.type === "COMPONENT_SET") { variant = n.name; owner = "part:" + n.parent.name; } else { await define(n); owner = "part:" + n.name; variant = ""; } }
  else if (!owner && n.type !== "PAGE" && n.type !== "SECTION") owner = "screen:" + n.name + "#" + n.id;
  if (n.type === "INSTANCE") {
    const me = await nameOf(n);
    count(uses, { part: me.part, variant: me.variant, library: me.library, owner }, n.id);
    await changed(n, me, owner);
    continue;
  }
  if (n.detachedInfo) { const d = { id: n.id, name: n.name, owner, from: n.detachedInfo.componentKey || n.detachedInfo.componentId || "" }; detached.push(d); used += size(d); }
  if (owner && n.type !== "COMPONENT_SET") {
    for (const key of ["fills", "strokes"]) for (const p of await paints(n, key)) {
      const on = place(n, key);
      if (p.token) count(binds, on === "text" || on === "icon" ? { token: p.token, on, ground, owner, variant } : { token: p.token, on, owner, variant }, n.id);
      if (key === "fills" && on === "ground") ground = p.token || p.raw;
    }
    for (const [f, b] of Object.entries(n.boundVariables || {})) {
      const on = /Radius/.test(f) ? "radius" : /padding|Spacing/.test(f) ? "space" : /[wW]idth|[hH]eight/.test(f) && f !== "lineHeight" ? "size" : "";
      if (on && b && b.id) count(binds, { token: await token(b.id, 0), on, owner, variant }, n.id);
    }
  }
  if (n.type === "FRAME" && n.parent.type !== "PAGE" && n.parent.type !== "SECTION" && owner.startsWith("screen:")) {
    const s = await build(n, 0);
    if (telling(s)) { count(shapes, { build: s, owner, inside: shape }, n.id); shape = s; }
  }
  if (has(n, "children")) for (const c of [...n.children].reverse()) stack.push([c, owner, variant, ground, shape]);
}
return { reader: "system-map-1", roots: ROOTS.map(r => Array.isArray(r) ? r[0] : r), file: figma.root.name, page: page.name, pages: figma.root.children.map(p => p.name), next, parts, uses: Object.values(uses), hand: Object.values(hand), binds: Object.values(binds), shapes: Object.values(shapes), detached, tokens };

---

## File: `scripts/system_map.py`

```python
#!/usr/bin/env python3
"""Find what a design system could do better from how it is really used, and say what each proposed change touches.

  python system_map.py find map.json [map-2.json ...] [--least 3] [--json findings.json]
  python system_map.py impact proposals.json map.json [map-2.json ...] [--json impact.json]

The maps are the answers of system_map.js, read in the library file and in the files that use it. Give all of one question together. Somebody who has no Figma
can write the same form by hand or from code: parts, uses, hand, binds, shapes, detached, tokens.

find gives candidates in four groups, each with its places and with "certain", "likely" or "ask":
  DUP  two parts for one thing        GAP  a variant, state or property that is missing
  ROL  a token used against its role  REU  something built by hand that is, or could be, a part
--least is how many places make a repetition worth a look (3). It is a reason to look, not a rule.

proposals.json: [{"id": "P1", "change": "merge", "part": "Tag", "into": "Badge", "solves": ["DUP-1"]}, {"id": "P2", "change": "rebind", "token": "color/status/danger",
"to": "color/action/primary", "owners": ["Banner"]}]. change is one of: add-part, add-variant, add-property, add-token, use-part, rebind, change-value, change-look, change-default, change-behaviour,
rename, merge, split, remove. A variant alone: "variant": "Size=L". For add-part and use-part: "build" or "places" (ids) of the finding.
impact counts what the maps show and names what they cannot show. It gives no score: which proposal is worth it is decided by a person.
Exit code: 0 nothing found, or nothing breaks; 1 something found, or something breaks; 2 wrong call or file.
"""
import argparse, collections, itertools, json, pathlib, re, sys

KINDS = {"text": {"text", "foreground", "fg", "content", "on", "ink"}, "icon": {"icon", "icons", "glyph"}, "border": {"border", "outline", "stroke", "divider", "separator"},
         "ground": {"surface", "background", "bg", "container", "fill", "canvas", "page", "overlay", "scrim", "blanket", "backdrop"}}
FITS = {"text": {"text"}, "icon": {"icon", "text"}, "border": {"border"}, "ground": {"ground"}}
RAW = {"primitive", "primitives", "reference", "ref", "core", "global", "palette"}
STATUS = {"danger", "error", "critical", "destructive", "negative", "success", "positive", "warning", "caution"}
SAYS_STATUS = STATUS | {"alert", "invalid", "delete", "remove", "failed", "failure", "toast", "banner", "status", "badge", "validation", "message", "notice", "feedback", "danger", "info"}
STATES = {"disabled", "hover", "hovered", "pressed", "focus", "focused", "selected"}
STEM = {"hovered": "hover", "focused": "focus"}
BREAKS = {"rename", "merge", "split", "remove", "change-default", "change-behaviour"}
ADDS = {"add-part", "add-variant", "add-property", "add-token"}
LOCAL = {"use-part", "rebind"}
LOOKS = {"change-value", "change-look"}
DEMAND = {"fills", "strokes", "effects", "opacity", "cornerRadius", "strokeWeight", "itemSpacing", "paddingLeft", "paddingTop", "paddingRight", "paddingBottom", "fontSize", "fontName", "textStyleId", "fillStyleId", "strokeStyleId", "effectStyleId", "height"}


def words(name):
    return [w for w in re.split(r"[^a-z0-9]+", re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name).lower()) if w]


def bare(name):
    return re.sub(r"(copy|old|new|legacy|deprecated|final|v?\d+)+$", "", "".join(words(name))) or "".join(words(name))


def props(variant):
    return dict([x.strip() for x in p.split("=", 1)] for p in variant.split(",") if "=" in p)


def screen(owner):
    return owner.split("#")[0].split(":", 1)[1] if owner.startswith("screen:") else ""


class Map:
    """Several readings as one. The same page twice would count twice, so that is refused."""
    def __init__(self, paths):
        self.uses, self.hand, self.binds, self.shapes, self.detached, self.parts, self.tokens, self.files, self.open, self.where = [], [], [], [], [], collections.defaultdict(list), {}, collections.defaultdict(set), [], {}
        seen, clash, roots = set(), set(), set()
        for path in paths:
            d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
            d = d.get("result", d) if isinstance(d, dict) else d
            if not isinstance(d, dict) or d.get("reader") != "system-map-1":
                raise ValueError("%s is no answer of system_map.js" % path)
            file = d.get("file", "")
            for kind in ("uses", "hand", "binds", "shapes"):
                for r in d.get(kind, []):
                    ids = {(file, kind, i, json.dumps({k: v for k, v in r.items() if k not in ("n", "at")}, sort_keys=True)) for i in r["at"]}
                    if ids & seen:
                        raise ValueError("%s: node %s was read in another file given here; it would count twice" % (path, r["at"][0]))
                    seen |= ids
                    getattr(self, kind).append(dict(r, file=file))
            self.detached += [dict(r, file=file) for r in d.get("detached", [])]
            for name, list_ in d.get("parts", {}).items():
                self.parts[name] += [dict(p, file=file, page=d.get("page", "")) for p in list_ if p["id"] not in {q["id"] for q in self.parts[name] if q["file"] == file}]
            for name, t in d.get("tokens", {}).items():
                if name in self.tokens and self.tokens[name]["values"] != t["values"]:
                    clash.add(name)
                self.tokens.setdefault(name, t)
            self.files[file].add(d.get("page", ""))
            self.where.setdefault(file, d.get("pages", []))
            self.open += [(file, d.get("page", ""), x[0] if isinstance(x, list) else x) for x in d.get("next", [])]
            roots |= {(file, x) for x in d.get("roots", [])}
        self.open = [(f, p) for f, p, x in self.open if (f, x) not in roots]
        self.clash = sorted(clash)

    def count(self, part):
        return sum(u["n"] for u in self.uses if u["part"] == part)

    def screens(self, rows):
        return sorted({(r["file"], r["owner"]) for r in rows if r["owner"].startswith("screen:")})

    def holders(self, part):
        """Parts that contain this part, also through others."""
        out, todo = set(), {part}
        while todo:
            now = {u["owner"][5:] for u in self.uses if u["part"] in todo and u["owner"].startswith("part:")}
            todo = now - out - {part}
            out |= todo
        return out

    def raw(self, token):
        t = self.tokens.get(token, {})
        return bool(RAW & set(words(t.get("collection", ""))) or words(token)[:1] and words(token)[0] in RAW)

    def value(self, token, mode, deep=0):
        v = self.tokens.get(token, {}).get("values", {})
        x = v.get(mode, next(iter(v.values()), None))
        return self.value(x[1:-1], mode, deep + 1) if isinstance(x, str) and x.startswith("{") and deep < 9 else x

    def modes(self, *tokens):
        out = []
        for t in tokens:
            for m, x in self.tokens.get(t, {}).get("values", {}).items():
                out += [m] if m not in out else []
                if isinstance(x, str) and x.startswith("{") and x[1:-1] in self.tokens and x[1:-1] != t:
                    out += [k for k in self.tokens[x[1:-1]]["values"] if k not in out and len(self.tokens[x[1:-1]]["values"]) > 1]
        return out

    def differ(self, a, b):
        modes = self.modes(a, b)
        return [m for m in modes if self.value(a, m) != self.value(b, m)], modes

    def unseen(self):
        out = ["%s: pages not read: %s" % (f, ", ".join(p for p in self.where[f] if p not in pages)) for f, pages in self.files.items() if set(self.where[f]) - pages]
        out += ["%s, %s: reading stopped before the end; run it again with next" % x for x in sorted(set(self.open))]
        out += ["%s: %d tokens have other values in another file given here (%s); the first was taken" % ("tokens", len(self.clash), ", ".join(self.clash[:4]))] if self.clash else []
        return out


def find(m, least=3):
    out, nr = [], collections.Counter()

    def say(group, sure, what, why, rows=(), ask=""):
        nr[group] += 1
        out.append({"id": "%s-%d" % (group, nr[group]), "sure": sure, "what": what, "evidence": why, "places": sum(r.get("n", 1) for r in rows), "screens": len(m.screens(rows)), "at": [i for r in rows for i in r.get("at", [r.get("id")])][:8], "ask": ask})
    used = lambda p: [u for u in m.uses if u["part"] == p]
    told = lambda p: "%s (%d used)" % (p, m.count(p))

    # Two parts for one thing
    names = sorted(set(m.parts) | {u["part"] for u in m.uses} - {"gone"})
    same = lambda a, b: "would a change to one always be right for the other? Then one part"
    for a, b in itertools.combinations(names, 2):
        built = [m.parts[x][0]["build"] if x in m.parts else "" for x in (a, b)]
        rows = used(a) + used(b)
        if bare(a) == bare(b):
            say("DUP", "likely", "%s and %s" % (told(a), told(b)), "same name apart from its ending or spelling" + (", built alike" if built[0] and built[0] == built[1] else ""), rows, same(a, b))
        elif built[0] and built[0] == built[1] and len(re.findall(r"T|P|G|<[^>]*>", built[0])) >= 2:
            say("DUP", "ask", "%s and %s" % (told(a), told(b)), "built alike: %s. Alike in build is not alike in purpose" % built[0], rows, same(a, b))
    for name, list_ in sorted(m.parts.items()):
        if len(list_) > 1:
            say("DUP", "likely", "%s stands %d times" % (name, len(list_)), "defined in " + "; ".join("%s, %s" % (p["file"], p["page"]) for p in list_), [dict(p, owner="") for p in list_], "which one is the source; which copies are used")
        elif any(u["library"] for u in used(name)) and any(not u["library"] and u["file"] == list_[0]["file"] for u in used(name)):
            say("DUP", "likely", "%s comes from a library and from this file" % name, "both are used under one name", used(name), "why the local one exists: what could the shared one not do")

    # Missing
    for name, list_ in sorted(m.parts.items()):
        drawn = [props(v) for v in list_[0]["variants"]]
        if len(drawn) < 2 or any(set(d) != set(drawn[0]) for d in drawn):
            continue
        axes = {p: list(dict.fromkeys(d[p] for d in drawn)) for p in drawn[0]}
        full = [dict(zip(axes, x)) for x in itertools.product(*axes.values())] if _size(axes) <= 5000 else []
        holes = [f for f in full if f not in drawn]
        if holes and len(drawn) >= len(full) / 2:
            tell = "; ".join(", ".join("%s=%s" % x for x in h.items()) for h in holes[:6]) + (" ..." if len(holes) > 6 else "")
            say("GAP", "likely", "%s: %d of %d combinations are not drawn" % (name, len(holes), len(full)), tell, [{"owner": "", "id": list_[0]["id"]}], "left out on purpose? Then write it down as not allowed; otherwise draw it")
        all_ = {STEM.get(w, w) for p, vs in axes.items() for v in vs for w in words(p) + words(v)} | {STEM.get(w, w) for x in list_[0].get("properties", []) for w in words(x)}
        if all_ & {"hover", "pressed"} and "focus" not in all_:
            say("GAP", "likely", "%s has no focus state" % name, "it can be pressed (%s) and no variant or property shows focus" % ", ".join(sorted(all_ & {"hover", "pressed"})), [{"owner": "", "id": list_[0]["id"]}], "is focus drawn in another way, for example a ring from outside")
    group = collections.defaultdict(list)
    for h in m.hand:
        if h["field"] in DEMAND and not h["owner"].startswith("part:"):
            group[h["part"], h["layer"], h["field"], h["to"]].append(h)
    for (part, layer, field, to), rows in sorted(group.items(), key=lambda x: -sum(r["n"] for r in x[1])):
        n = sum(r["n"] for r in rows)
        if n >= least and len(m.screens(rows)) > 1:
            say("GAP", "likely", "%s: %s%s changed by hand%s" % (part, layer + ", " if layer else "", field, " to " + to if to else ""), "the same change in %d of %d uses" % (n, max(n, m.count(part))), rows, "a need the part does not meet (variant, property, token), or a habit to correct")
    gone = collections.defaultdict(list)
    ids = {p["id"]: name for name, l in m.parts.items() for p in l}
    for d in m.detached:
        gone[ids.get(d["from"], d["name"])].append(d)
    for name, rows in sorted(gone.items(), key=lambda x: -len(x[1])):
        if len(rows) >= least:
            say("GAP", "likely", "%s: %d detached beside %d in use" % (name, len(rows), m.count(name)), "a part people take apart does not fit their case", rows, "what did they change after detaching")

    # Against its role
    raws = {t for t in m.tokens if m.raw(t)}
    layered = raws and len(raws) < len(m.tokens)
    grounds = {w for b in m.binds for w in words(b["token"] if b["on"] == "ground" else b.get("ground", ""))} - {"color", "colour", "container"}
    first = {"".join(words(p)) for p in m.parts} - {w for k in KINDS.values() for w in k} - STATUS
    group = collections.defaultdict(list)
    for b in m.binds:
        token, on, w = b["token"], b["on"], words(b["token"])
        owner = b["owner"].split("#")[0].split(":", 1)[1]
        kinds = {"text"} if "on" in w[:-1] else {k for k, v in KINDS.items() if v & set(w)}
        if token == "gone":
            group["certain", "a variable that no longer exists", "on " + on, "", ""].append(b)
            continue
        if token in raws:
            if layered:
                group["certain", token, "raw value used directly on " + {"ground": "a fill"}.get(on, on), "", "which role is meant here"].append(b)
            continue
        if on in FITS and kinds and not kinds & FITS[on]:
            group["likely", token, "a token for %s used on %s" % (" and ".join(sorted(kinds)), {"ground": "a fill"}.get(on, on)), "", "which role fits; is one missing"].append(b)
        ground = words(b.get("ground", ""))
        if on in ("text", "icon") and "on" in w[:-1] and ground and b["ground"] in m.tokens:
            pair, under = {x for x in w[w.index("on") + 1:] if x in grounds}, set(ground) | ({"surface"} if "background" in ground else set())
            if pair and (not pair <= under or "container" in under and "container" not in w and "surface" not in under):
                group["likely", token, "made to stand on %s, stands on %s" % (" ".join(w[w.index("on") + 1:]), b["ground"]), "", "contrast in every mode is only planned for the pair"].append(b)
        state = {STEM.get(x, x) for k, v in props(b.get("variant", "")).items() for x in words(k) + words(v)}
        mine = {STEM.get(x, x) for x in w} & {STEM.get(x, x) for x in STATES}
        has_state = any(x in ("state", "status", "interaction") for k in props(b.get("variant", "")) for x in words(k))
        if mine and has_state and not mine & state:
            group["likely", token, "a token for %s in %s" % ("/".join(sorted(mine)), b["variant"]), owner, "the token of this state, or one is missing"].append(b)
        context = set(words(owner + " " + b.get("variant", "")))
        if b["owner"].startswith("part:") and STATUS & set(w) and not context & SAYS_STATUS and on != "border":
            group["ask", token, "a status colour in %s, whose name and variants speak of no status" % owner, owner, "does it say something is wrong or right, or is it decoration"].append(b)
        if w and w[0] in first and w[0] not in "".join(words(owner)):
            group["likely", token, "a token of %s used in %s" % (w[0], owner), owner, "a shared role below both"].append(b)
    for (sure, token, what, _, ask), rows in sorted(group.items(), key=lambda x: (["certain", "likely", "ask"].index(x[0][0]), -sum(r["n"] for r in x[1]))):
        owners = sorted({r["owner"].split("#")[0].split(":", 1)[1] for r in rows})
        say("ROL", sure, "%s: %s" % (token, what), "in " + ", ".join(owners[:6]) + (" and %d more" % (len(owners) - 6) if len(owners) > 6 else ""), rows, ask)

    # Built by hand
    made, group = collections.defaultdict(list), collections.defaultdict(list)
    for name, list_ in m.parts.items():
        for p in list_:
            made[p["build"]].append(name)
    for s in m.shapes:
        group[s["build"]].append(s)
    told_ = set()
    for build, rows in sorted(group.items(), key=lambda x: (-len(x[0]), x[0])):
        n, loose = sum(r["n"] for r in rows), [r for r in rows if r["inside"] not in told_]
        if build in made:
            told_.add(build)
            say("REU", "likely", "%d frames built like %s without being it" % (n, " or ".join(sorted(set(made[build])))), build, rows, "same purpose? Then use the part; if it could not be used, why")
        elif sum(r["n"] for r in loose) >= least and len(m.screens(loose)) > 1:
            told_.add(build)
            say("REU", "ask", "the same build %d times and no part for it" % sum(r["n"] for r in loose), build, loose, "one purpose, or alike by chance; for one product a recipe, for several a part")
    return out


def _size(axes):
    n = 1
    for v in axes.values():
        n *= len(v)
    return n


def impact(m, proposals):
    out = []
    for p in proposals:
        kind = p.get("change")
        if kind not in BREAKS | ADDS | LOCAL | LOOKS:
            raise ValueError("%s: change is \"%s\", not one of %s" % (p.get("id"), kind, ", ".join(sorted(BREAKS | ADDS | LOCAL | LOOKS))))
        r = {"id": p["id"], "change": kind, "of": p.get("part") or p.get("token") or p.get("build", ""), "solves": p.get("solves", []), "notes": []}
        if not r["of"] and not p.get("places"):
            raise ValueError("%s names no part, token, build or places" % p["id"])
        limit = set(p.get("owners", []))
        mine = lambda row: not limit or row["owner"].split("#")[0].split(":", 1)[-1] in limit
        holders, rows = set(), []
        if p.get("token"):
            hang = {p["token"]}
            while kind != "rebind":
                more = {t for t, v in m.tokens.items() if any(x == "{%s}" % h for h in hang for x in v["values"].values())} - hang
                if not more:
                    break
                hang |= more
            if len(hang) > 1:
                r["notes"].append("tokens that point to it: " + ", ".join(sorted(hang - {p["token"]})))
            if p["token"] not in m.tokens and kind != "add-token":
                r["notes"].append("this token is in no map given: nothing was counted, which is not the same as unused")
            rows = [b for b in m.binds if b["token"] in hang and mine(b)] + [h for h in m.hand if h["to"] in hang and mine(h)]
            direct = {b["owner"][5:] for b in rows if b["owner"].startswith("part:")}
            holders = direct | {h for d in direct for h in m.holders(d)}
            if p.get("to") and p["token"] in m.tokens:
                if p["to"] not in m.tokens:
                    r["notes"].append("%s is in no map given: values not compared" % p["to"])
                else:
                    other, modes = m.differ(p["token"], p["to"])
                    r["notes"].append("looks the same in every mode read (%s)" % ", ".join(modes) if not other else "looks different in " + ", ".join(other) + (", the same in " + ", ".join(x for x in modes if x not in other) if len(other) < len(modes) else "") + ": look at contrast there")
        elif p.get("part"):
            name = p["part"]
            if name not in m.parts and not m.count(name):
                r["notes"].append("this part is in no map given: nothing was counted, which is not the same as unused")
            rows = [u for u in m.uses if u["part"] == name and mine(u) and (not p.get("variant") or props(p["variant"]).items() <= props(u["variant"]).items())]
            if kind != "use-part":
                holders = m.holders(name) if rows else set()
            lost = sum(h["n"] for h in m.hand if h["part"] == name and mine(h))
            if lost and kind in BREAKS:
                r["notes"].append("%d changes made by hand on it can be lost: try it on a copy" % lost)
            ids = {x["id"] for x in m.parts.get(name, [])}
            loose = [d for d in m.detached if d["from"] in ids or d["name"] == name]
            if loose and kind not in LOCAL:
                r["notes"].append("%d detached copies are not reached and stay as they are" % len(loose))
            if kind == "merge":
                if not p.get("into"):
                    raise ValueError("%s: merge needs \"into\"" % p["id"])
                a, b = [{(k, v) for x in m.parts.get(n, [{}])[0].get("variants", []) for k, v in props(x).items()} for n in (name, p["into"])]
                if name in m.parts and p["into"] in m.parts:
                    r["notes"].append("%s has no counterpart for: %s" % (p["into"], ", ".join("%s=%s" % x for x in sorted(a - b))) if a - b else "every value of its variants exists in " + p["into"] if a else "%s has no variants to carry over; compare parts and purpose by eye" % name)
                else:
                    r["notes"].append("variants not compared: both parts have to be in the maps")
        if p.get("build"):
            rows = [s for s in m.shapes if s["build"] == p["build"] and mine(s)]
        elif p.get("places") and not p.get("token") and kind in LOCAL | ADDS:
            rows = [{"n": 1, "owner": s["owner"], "file": s["file"]} for i in p["places"] for s in m.shapes + m.detached if i in s.get("at", [s.get("id")])][:len(p["places"])]
        # Screens that hold a part which holds it are reached as well, unless only single places are repaired there.
        through = [u for u in m.uses if u["part"] in holders and u["owner"].startswith("screen:")]
        r["places"] = sum(x["n"] for x in rows)
        r["parts"] = sorted(holders)
        r["screens"] = len(set(m.screens(rows)) | set(m.screens(through)))
        r["files"] = len({x["file"] for x in rows + through})
        r["way"] = "breaks" if kind in BREAKS else "adds" if kind in ADDS else "changes the look" if kind in LOOKS or holders or any("looks different" in x for x in r["notes"]) else "single places"
        if kind in ADDS:
            r["notes"].append("nothing that exists changes; the places counted are those that could move over")
        out.append(r)
    order = {"single places": 0, "adds": 1, "changes the look": 2, "breaks": 3}
    return sorted(out, key=lambda r: (order[r["way"]], r["screens"], r["places"]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("find"); a.add_argument("maps", nargs="+"); a.add_argument("--least", type=int, default=3); a.add_argument("--json")
    a = sub.add_parser("impact"); a.add_argument("proposals"); a.add_argument("maps", nargs="+"); a.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        m = Map(o.maps)
        if o.job == "find":
            rows = find(m, o.least)
            for r in rows:
                print("%-7s %-7s %s\n        %s. %s: %s%s" % (r["id"], r["sure"], r["what"], r["evidence"], "%d places on %d screens" % (r["places"], r["screens"]) if r["screens"] else "In the part itself", ", ".join(map(str, r["at"][:5])), "\n        Ask: " + r["ask"] if r["ask"] else ""))
            print("%d candidates from %d uses of %d parts. A person decides each by its purpose" % (len(rows), sum(u["n"] for u in m.uses), len({u["part"] for u in m.uses})))
            code = 1 if rows else 0
        else:
            rows = impact(m, json.loads(pathlib.Path(o.proposals).read_text(encoding="utf-8")))
            for r in rows:
                print("%-5s %s %s: %s. %d places, %d screens, %d files%s%s" % (r["id"], r["change"], r["of"], r["way"], r["places"], r["screens"], r["files"], "; inside " + ", ".join(r["parts"][:6]) if r["parts"] else "", "".join("\n      " + n for n in r["notes"])))
            print("Counted in the maps given. Code, other files and other products are not in these numbers. The order is by how much can go wrong, not by worth")
            code = 1 if any(r["way"] == "breaks" for r in rows) else 0
        for u in m.unseen():
            print("NOT SEEN  " + u)
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps({"rows": rows, "not_seen": m.unseen()}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return code
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print("cannot do this: %s" % (err if isinstance(err, ValueError) else repr(err)))
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
