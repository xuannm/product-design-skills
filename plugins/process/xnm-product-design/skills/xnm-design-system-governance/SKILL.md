---
name: xnm-design-system-governance
description: "Run a design system that has users and find what to improve in it: doubles, missing variants, tokens in the wrong role, chances to reuse, and what each proposed change touches; also decisions, contributions, versions, migration, design debt and health report. Use when a system has grown wild, or a part is to be merged, replaced, renamed or removed. Not for starting or cutting a system (use xnm-design-system-foundations), one Figma file against its system (use xnm-design-system-lint) or notes for a release (use xnm-design-release-notes)."
user-invocable: false
---

# Design System Governance

Use when a design system has more than one team depending on it. Governance is how the system changes without breaking its users and how its users change the system without forking it.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-system-governance.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
| How the system is run | the process below |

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
   | Is it new, and needed in three or more places? | Propose a new component |
   | Is it specific to one product? | Build it locally from tokens; record it; review later |
3. **Write the contribution process** with a time limit on each step: proposal (need, evidence, uses) → triage → design and specification with `xnm-component-spec` → review (design, code, accessibility, content) → build in both libraries → documentation → release. State the criteria for acceptance and who signs off.
4. **Set versioning.** Semantic versioning for the code and token packages: patch for fixes, minor for additions, major for breaking changes. The design library states which code version it matches. Define what counts as breaking: removing or renaming a component, property or token; changing default behaviour; a visual change that alters layout.
5. **Set the deprecation steps:** announce with the reason and the replacement; mark as deprecated in design and code, with a warning; keep working for a stated period or number of releases; provide a migration guide or an automated change where possible; remove in a major version.
6. **Write release notes** for every release: added, changed, deprecated, removed, fixed; whether users must act; before and after pictures for visual changes.
7. **Set the documentation standard** for every component and pattern: purpose and usage, properties, states, accessibility, content rules, do and do not, code and design links, status (`experimental`, `stable`, `deprecated`), change log. Nothing is `stable` without it.
8. **Set up support:** one channel for questions, office hours, a public backlog and roadmap, a response-time target.
9. **Define quality gates** for anything released: accessibility checks, visual regression tests, all themes, responsive behaviour, documentation complete, design and code in parity.
10. **Measure and review:**
    | Measure | Shows |
    |---|---|
    | Adoption: share of product screens or code using system components and tokens | Reach |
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
| DSG-05 | Nothing is removed without deprecation: notice, replacement, period, migration guide |
| DSG-06 | Every release has notes that say whether users must act |
| DSG-07 | A component is `stable` only with complete documentation and design and code in parity |
| DSG-08 | Local components are recorded and reviewed for promotion or convergence |
| DSG-09 | Adoption, fit and quality are measured and reviewed on a schedule |
| DSG-11 | A share names what was looked at, out of what, and what could not be opened; a part is never reported as the whole |
| DSG-12 | Nothing shared is published, replaced, renamed or deleted without its owner's yes |
| DSG-13 | A proposed change says what it solves, which places, parts and screens it touches, what could not be counted and who decides |
| DSG-10 | Users have one support channel with a response-time target and a visible roadmap |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Decisions | "Ask around" | Named maintainers; a weekly triage of 30 minutes |
| Contribution | Requests vanish into a chat | A form, triage within 5 working days, status visible on a board |
| Local needs | Teams fork the button | "Build locally from tokens, register it; reviewed for promotion each quarter" |
| Breaking change | A property renamed in a minor release | Major version; the old name works for two releases with a warning and a migration guide |
| Release notes | "Various fixes" | "Changed: Select now opens on Down arrow. Action: none. Deprecated: `Dropdown`, use `Select` by v5" |
| Status | Everything looks equally finished | `experimental`, `stable`, `deprecated` on every component |
| Measure | "People seem to like it" | "71 % of screens use system components; Table detached in 38 % of uses: redesign planned" |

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
