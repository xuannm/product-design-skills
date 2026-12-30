# xnm-pattern-library

> Document a recurring design solution as a pattern: the problem, when it applies, the solution built from components, variations, and what not to do. Use when teams solve the same task in different ways. Not for one component (use xnm-component-spec) or for the content of a page (use xnm-content-strategy).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Pattern Library

Use when the same user problem (searching and filtering, bulk actions, destructive actions, sign-in, empty states) is solved differently on every screen. A pattern records the solution once, as a combination of components with the reasoning that lets a designer adapt it.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-pattern-library.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- The recurring problem, and every place in the products where it is solved today.
- What is known about how well each solution works: research, support contacts, analytics.
- The components available.

## Process
1. **Find the candidates.** A pattern is worth writing when the problem occurs in three or more places, the solutions differ, and the difference costs users or teams. Typical areas:
   | Area | Patterns |
   |---|---|
   | Input | Forms, validation, search, filtering, sorting, date ranges, file upload |
   | Navigation | Global navigation, wayfinding, pagination, back |
   | Actions | Create, edit, bulk actions, destructive actions, undo |
   | Feedback | Loading, empty, error, success, notifications |
   | Data | Lists, tables, detail views, dashboards |
   | Account | Sign-in, permissions, settings |
   | Help | Onboarding, hints, contact |
2. **Compare the existing solutions** side by side and choose or compose the one to keep, with evidence where there is any.
3. **Write the pattern:**
   - **Problem**: what the user is trying to do, in one or two sentences.
   - **Use when / do not use when**, naming the neighbouring pattern for the second.
   - **Solution**: the arrangement of components, the steps, the default behaviour; one annotated example.
   - **Variations**: by amount of data, by screen size, by risk of the action, by user expertise.
   - **Rules**: the few things that must always be true.
   - **Content**: standard wording for labels, messages and confirmations.
   - **Accessibility**: focus movement and announcements across the whole interaction.
   - **Evidence**: why this solution; what is still unknown.
4. **Keep patterns at the right level.** Parts that work together over time for a task are a pattern, one thing with one purpose is a component; where the line runs: `architecture.md` in the references of `xnm-design-system-foundations`. First look whether a pattern for this problem exists: extend it by a variation instead of writing a second. A pattern says how components work together for a task; it does not restate component specifications and does not prescribe a full page.
5. **Link** each pattern to the components it uses and to the screens that follow it; list known exceptions with their reasons.
6. **Plan convergence:** which existing screens move to the pattern, in what order, with which team.

## Rules
| Code | Rule |
|---|---|
| PAT-01 | A pattern exists for a problem found in at least three places |
| PAT-02 | The problem is stated from the user's side, not as a component name |
| PAT-03 | "Do not use when" names the alternative pattern |
| PAT-04 | The solution is built from existing components; a missing component is requested, not improvised |
| PAT-05 | Variations are defined by stated conditions, not left to taste |
| PAT-06 | Accessibility is specified for the whole interaction, including focus after each step |
| PAT-07 | Each pattern records its evidence and its open questions |
| PAT-08 | Exceptions in the products are listed with a reason or a date to converge |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Title | "Modal with red button" | "Deleting something that cannot be restored" |
| When | "Use for deletions" | "Use when the item cannot be restored. If it can, use Undo instead: see Reversible actions" |
| Solution | A screenshot | Annotated example: dialog names the item and the consequence; the confirm button repeats the verb; focus starts on Cancel |
| Variation | "Adapt as needed" | "More than 20 items selected: show the count and ask the user to type it" |
| Content | Each team writes its own | "Delete invoice INV-204? This cannot be undone." · "Delete invoice" · "Cancel" |
| Evidence | None | "Support contacts about accidental deletion fell after the billing team adopted it; not yet tested on mobile" |

## Output
```
# Pattern – <name> – v<version> – <date>
## Problem
## Use when · Do not use when (and what instead)
## Solution, with an annotated example
## Variations and their conditions
## Rules
## Content
## Accessibility across the interaction
## Components used
## Evidence and open questions
## Where it is used · known exceptions · convergence plan
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
