# xnm-pattern-library

> Document a recurring design solution as a pattern: the problem, when it applies, the solution built from components, variations, and what not to do. Use when teams solve the same task in different ways, or to decide what becomes standard and what may depart. Not for one component (xnm-component-spec) or for the content of a page (xnm-content-strategy).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Pattern Library

Use when the same user problem (searching and filtering, bulk actions, destructive actions, sign-in, empty states) is solved differently on every screen. A pattern records the solution once, as a combination of components with the reasoning that lets a designer adapt it.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-pattern-library.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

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
   When a solution becomes the standard, how binding it is, several patterns for one problem, exceptions, signs of falling apart: `references/one-or-several.md`.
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
| PAT-01 | A pattern exists for a problem found in at least three places, or for one whose wrong solution harms people |
| PAT-02 | The problem is stated from the user's side, not as a component name |
| PAT-03 | "Do not use when" names the alternative pattern |
| PAT-04 | The solution is built from existing components; a missing component is requested, not improvised |
| PAT-05 | Variations are defined by stated conditions, not left to taste |
| PAT-06 | Accessibility is specified for the whole interaction, including focus after each step |
| PAT-09 | Each rule says whether it must, should or may be followed; "must" names the harm it prevents |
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

## File: `references/one-or-several.md`

# One pattern or several: standard, exception, fragmentation

Read when a solution is to become *the* solution, when several exist for one problem, or when a team wants to depart. Writing one pattern: the process of the skill.

## 1. When does a solution become the standard?
| Needs | Because |
|---|---|
| one problem, said from the user's side, that comes back | without it a habit is written down |
| it works: tried or measured, with the limits of that | frequent is not good; the commonest solution may be the oldest mistake |
| its conditions are known: when not | a pattern without limits is used everywhere |
| difference costs something: people relearn, make errors, teams build twice | where difference costs nothing, leave it |
| somebody keeps it | nobody else will notice when it is no longer true |

Not enough evidence: publish as **proposed**, with the open question and what would settle it. Two good solutions and no evidence: choose the one that fails more gently and is easier to leave, and say that it is a choice.

## 2. How binding
Say it for each rule, not for the whole library.

| Level | Means | For |
|---|---|---|
| **Must** | departing needs a yes beforehand | harm to people, rights, money, data; accessibility; meaning people carry from one product to the next (what red means, how undo works) |
| **Should** | depart with a written reason | the usual way; most rules |
| **May** | an idea that worked | arrangement, tone, character |

Everything "must": people stop asking and go round it. Nothing "must": the one rule that protects somebody is lost among tastes.

## 3. Several for one problem
1. **Put them side by side with their conditions:** user, frequency, amount, risk, device, what comes before and after.
2. **Sort each difference:**

   | It is | Then |
   |---|---|
   | another problem that looks alike | two patterns, each names the other under "do not use when" |
   | same problem, other condition | one pattern, a variation **with its condition** |
   | history or taste | converge |
   | an experiment with an end | leave it, note the end |
3. **Choose** by what people manage to do, then by how it fails, then by the cost of moving. Not by who is louder or was first.
4. **Converge where people meet both:** the same person in one week, not the same shelf in the library. Two tools whose users never cross can wait.

**A variation or a new pattern?** Same goal, same order of steps, same words for the outcome: variation. If the step that carries the risk is another one, it is a pattern of its own. More than about four variations: the pattern is too wide, or conditions overlap; draw them as a decision and look for cases that fit two.

## 4. Exceptions
| Kind | Answer |
|---|---|
| **Valid:** the condition lies outside the pattern (law, platform, special users, evidence) | allow, record, say in the pattern where it ends |
| **For a time:** deadline, old technology | allow with a day and a name; without a day it is drift |
| **Drift:** nobody knew, or it was easier | repair, and ask why it was easier |
| **Signal:** the third with the same reason | change the pattern |

An entry: what departs · from which rule and level · why, with evidence · where · who agreed · what is lost for users who know the pattern · looked at again when, or on what sign. One line is enough for a "should".

**Never an exception,** whoever asks: less than the agreed accessibility, a deceptive step, a changed meaning of a sign for danger. What happens when somebody ships it all the same: `rights-and-exceptions.md` of `xnm-design-system-governance`, part 5.

## 5. Falling apart: early signs
The same task has other words in two products · support explains "in this part it is different" · new screens copy the last screen, not the pattern · patterns name parts that are deprecated · the question "which of the two" comes back · many exceptions with one reason.

**Look for the cause before converging:** not found → name and entry by the task · not fitting → a condition is missing · contradicts another → one owner decides · changed and nobody told → release notes, and who reads them · teams rewarded for being different → documentation does not repair that; it goes to whoever sets the goals.

## 6. Keep it alive
A pattern has an owner, a date of its last evidence, a status (proposed, standard, being replaced, retired). It is looked at when its evidence is no longer true (other users, platform, law), not each quarter for its own sake. Changing the steps of a known pattern is a breaking change for **people**, also when no component changes: say what they must relearn, change all products they meet within a short time, do not leave both side by side for long.

## Good when
For a given case two designers reach the same pattern and variation · each "must" names the harm it prevents · exceptions have an end or a place in the pattern · fewer questions "which one", not more pages.

Sources, read on 31 December 2026: tiers of freedom, and departures that come back into the system: [A List Apart, Design dialects](https://alistapart.com/article/design-dialects-breaking-the-rules-not-the-system/). Proof before publishing, limited testing stated: [GOV.UK](https://design-system.service.gov.uk/community/contribution-criteria). Levels, numbers and the order of choice: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
