---
name: xnm-use-case-model
description: "Build the use-case model of a system. Use at the start of analysis to agree what the system does, for whom, and what is out of scope. Not for writing the steps of each use case with its flows and acceptance criteria (xnm-use-case-writer), and not for the order of work across roles (xnm-business-process-model)."
user-invocable: false
---

# Use-Case Model

Use to agree, on one page, who uses the system and what each of them comes to do. The model is the map; `xnm-use-case-writer` then writes each use case in full.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-use-case-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- A description of the system or feature and its users, a process model from `xnm-business-process-model`, or requirements from `xnm-requirements-analysis`.
- What is being built and what already exists around it.

## Method
1. **Draw the boundary.** Name the system under discussion. Everything inside is what the team builds; everything outside acts on it or is used by it.
2. **Find the actors.** An actor is a role played by a person, another system, a device or time (a schedule) that exchanges something with the system. List:
   - primary actors, who come to the system with a goal;
   - supporting actors, which the system calls to reach that goal (a payment provider, a mail service);
   - one actor per role, not per person or job title: one person can play several roles.
   Use generalisation only when one actor really does everything another does and more ("Premium customer" is a "Customer").
3. **Find the goals.** For each primary actor ask: what do they come to the system to get done? Each answer is a candidate use case, named verb + object from the actor's point of view ("Ask for a refund", not "Refund processing").
4. **Test each use case.** It is a use case if it gives the actor a result of value, can be done in one sitting, and can be named without "and". "Log in" and "Search" are steps of use cases, not goals. Create / read / update / delete of one object is usually one use case, "Manage …".
5. **Add relations, sparingly.**
   - «include»: a part that several use cases always share ("Check the order"). The base use case is not complete without it.
   - «extend»: optional or conditional behaviour added at a named point ("Pay by instalments" extends "Place an order"). The base is complete without it.
   - Do not use them to break a use case into steps: steps belong in the text.
6. **Record the scope.** List what was considered and left out, with the reason.
7. **Draw** (below), look at the result, and correct it.

## Drawing the diagram
Read `references/diagram-style.md` first.

**Where code can run**, write the model as JSON and draw it with `scripts/usecase_diagram.py`:
```json
{
  "title": "Shop: orders and refunds",
  "subtitle": "System use cases · v0.3",
  "system": "Online shop",
  "actors": [
    {"id": "cust", "name": "Customer"},
    {"id": "agent", "name": "Support agent"},
    {"id": "pay", "name": "Payment provider", "side": "right", "kind": "system"}
  ],
  "usecases": [
    {"id": "u1", "name": "Place an order"}, {"id": "u2", "name": "Track an order"},
    {"id": "u3", "name": "Ask for a refund"}, {"id": "u4", "name": "Decide a refund"},
    {"id": "u5", "name": "Check the order"}
  ],
  "links": [["cust", "u1"], ["cust", "u2"], ["cust", "u3"], ["agent", "u4"], ["pay", "u1"], ["pay", "u4"]],
  "relations": [{"from": "u3", "to": "u5", "type": "include"}, {"from": "u4", "to": "u5", "type": "include"}]
}
```
`python scripts/usecase_diagram.py model.json model.svg`. Primary actors go on the left, supporting actors and systems on the right (`"side": "right"`); an actor that is a system has `"kind": "system"`. List the use cases of one actor together, in the order the actor would meet them, so that lines do not cross. A line that would pass behind a use case is routed round it, and a name too long for its shape stops the script with a message: shorten it. Look at the SVG before delivering.

**Where no code can run**, give the actor-goal list as a table and, if a picture is asked for, a Mermaid flowchart (actors as rounded nodes outside a subgraph named after the system, use cases as stadium-shaped nodes inside it, dashed arrows labelled «include» or «extend»), with the theme in `references/diagram-style.md`.

The diagram is portrait by default: use cases are stacked in one column and actors stand at the sides (`"orientation": "landscape"` gives two columns). **Limits per diagram**: about 12 use cases and 6 actors. A larger system gets one overview diagram of packages (areas of the system) and one diagram per package.

## Checks
| Code | Check | Level |
|---|---|---|
| UCM-01 | Every actor is a role outside the system; no actor is a part of the system itself (a database, a screen) | M |
| UCM-02 | Every use case is a goal of an actor, named verb + object, and gives a result of value | M |
| UCM-03 | Every use case has at least one actor, and every actor has at least one use case. A use case reached only through «include» or «extend» needs no actor of its own: it is reached through the use case that refers to it | M |
| UCM-04 | Steps are not drawn as use cases ("Log in", "Enter the address", "Click save") | M |
| UCM-05 | «include» is used only for behaviour shared by two or more use cases; «extend» only for optional behaviour with a stated condition | m |
| UCM-06 | The system boundary is drawn and named; what is out of scope is listed | M |
| UCM-07 | Supporting systems the solution depends on are shown as actors | M |
| UCM-08 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Use case | "Refund processing" | "Ask for a refund" (Customer), "Decide a refund" (Support agent) |
| Steps as use cases | "Log in" → "Open the order" → "Click Refund" joined by arrows | One use case "Ask for a refund"; the steps are written in `xnm-use-case-writer` |
| Actor | "Database", "Admin screen" | "Support agent", "Payment provider" |
| Relations | Ten «include» arrows that cut every use case into its steps | One «include» to "Check the order", shared by two use cases |
| Scope | No boundary | Box "Online shop"; out of scope: "Changing the delivery address after dispatch (handled by the carrier)" |

## Output
```
# Use-case model – <system> – v<n> – <date>
## Diagram
<the SVG or PNG file, or the Mermaid source>

## Actors
| Actor | Kind (primary / supporting) | Person, system, device or time | What they are responsible for |

## Use cases
| ID | Use case | Primary actor | Goal in one sentence | Supporting actors | Priority (Must / Should / Could / Won't this time) | Related process step or requirement |

## Out of scope
## Open questions
```
Use IDs in the form `UC-<FEAT>-<nn>` so that `xnm-use-case-writer` and `xnm-spec-traceability` can refer to them.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
