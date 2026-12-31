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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
