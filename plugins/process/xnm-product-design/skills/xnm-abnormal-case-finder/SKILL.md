---
name: xnm-abnormal-case-finder
description: "Find what a design forgot: states, screens, edge, error and abnormal cases, and the small practical details of daily use, from a brief, use case, screenshots, a Figma file or an API: what is there, partial, missing or not checked, most harmful first, and an Excel file that follows the coverage of states. Use for what did I forget, which interaction details are missing, which screens are missing, edge cases, before handover. Not for writing the use cases (use xnm-use-case-writer) the spec (use xnm-spec-writer), deciding how one flow behaves (use xnm-interaction-flow-design) or designing the empty, loading and error states (use xnm-states-and-feedback-design)."
user-invocable: false
---

# Abnormal Case Finder

Use when the user asks "which cases are missing", "abnormal case", "edge case", "error case", or before freezing a design / handing over to dev. The input can be use cases (from `xnm-use-case-writer`), a spec, or only a Figma file.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-abnormal-case-finder.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Principles
- How far to go, ways to find cases, the statuses, reading a Figma file, the workbook: `references/finding-cases.md`. What only happens on phones or in browsers: `references/platforms.md`.
- A complete design gets a yes. Three cases that matter are better than thirty that could be thought of.
- Generate cases from the **situation dimension matrix** below, not by free listing.
- Keep only cases that **can happen for this feature** and **change what the user sees or does**. Drop pure backend cases that do not affect the UI.
- Each case states: the situation, at which step it occurs, the proposed expected behaviour, and whether the design already covers it (node-id if so).
- Expected behaviour is a **proposal**; mark `[PO/DEV TO CONFIRM]` when it depends on system logic.

**Ordinary software** (lists, forms, search, administration): begin with `references/questions.md`. Most of what is forgotten there is not an error but daily work: the new entry that the filter hides, "all" that means one page, the place lost on the way back.

## Situation dimensions (choose the relevant ones)
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product / device state | App in the background / killed / restored; device locked; first launch vs returning; orientation or window size change; a restricted mode |
| V2 Power | Low battery; power-saving mode; device switching off during an operation; device asleep |
| V3 Connectivity | No network; intermittent network; roaming; captive portal; server error / maintenance; location lost |
| V4 Connected devices & OS | Bluetooth drops; a second device; an accessory connecting midway; OS permission denied or revoked |
| V5 User / profile | Profile change; guest; not signed in; plan expired; shared user with limited rights; owner change |
| V6 Data | Empty; 1 item; very many items; very long name; special characters / emoji / RTL; stale data; malformed data; missing image |
| V7 Time | Timeout; fast repeated action (double tap); long wait; clock not synced; time zone / daylight saving change; schedule clash |
| V8 Concurrency | Incoming call; system alert; another notification; voice and touch at once; one account acting on two devices; two people editing one setting |
| V9 System | App crash / restart; update pending / installing; feature disabled remotely; old app version; storage full |
| V10 Language & region | Language change mid-flow; longest string; units and formats (km/mi, °C/°F, 12/24h, currency); feature not offered in the market |
| V11 Display environment | Light↔dark auto switch; direct sun; lowest brightness; large text setting; smallest and largest screen |
| V12 Input | Keyboard only; screen reader; touch fault; gloves or wet hands; voice in noise |
| V13 Safety & security | Repeated authentication failure; session expired; a risky command from an untrusted device; lost or stolen device |

An industry pack gives the sector's own abnormal values for each dimension.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Case | "What if there's an error?" | "The connection drops after Pay is tapped and before the result arrives: the user does not know whether they were charged." |
| Coverage | Cases the reviewer happened to think of | Each step crossed with each relevant dimension; empty cells shown as not applicable or missing |
| Design status | "Not handled." | "No frame shows this state in the file provided; to confirm with the designer whether it exists elsewhere." |
| Priority | Every case marked high | Ranked by likelihood and by what the user loses; the top ten first |
| Proposal | "Handle it." | "Show 'We are checking your payment', poll for the result, and never offer Pay again until it is known." |

## Process
1. Identify the feature, the channel and the steps of the main flow (from the UC or Figma: `get_metadata`, `get_screenshot`).
2. Choose the relevant dimensions and generate cases for each step × dimension. Merge similar cases.
3. Score priority by **Consequence** first, then by likelihood where somebody knows it; "frequency not known" is an answer, an invented one is not. Consequence: Safety / Data or money loss / Flow blocked / Annoyance. Safety or money → Critical.
4. Check against Figma: find the frame/variant showing the case (by name, component state, screenshot). Mark: Present / Partial / Missing / Not checked / Not applicable / Blocked by missing information. Partial means part of the handling is drawn and part is not (an error message with no way to recover, a loading state with no timeout): say which part exists and which is missing. Not checked means the file, page or variant could not be read; it is not counted as Missing.
5. For missing cases: propose the behaviour + the kind of UI to draw (toast, dialog, empty state, banner, disabled + reason) + a suggested display string (short, giving the cause and the remedy).

## Output
```
# Abnormal Cases – <feature> – <date>
Dimensions reviewed: V1, V3, V4, … · Total cases: <n> · Present: <n> · Partial: <n> · Missing: <n> (Critical <n>) · Not checked: <n>
## High-priority missing and partial cases
| ID | Dimension | Step | Situation | Proposed behaviour | UI to draw | Suggested string | Level | Design status |
(Partial or Missing only where the place was read; from single pictures: "not among the pictures I have")
## Step × dimension matrix (cell: Present / Partial / Missing / Not checked / N/A)
## Questions for PO/Dev
```
When cases are followed over time, or somebody asks for a file: the workbook `assets/Design-State-Coverage.xlsx` and `scripts/state_book.py`. Missing cases can become E flows in `xnm-use-case-writer` or tickets through `xnm-review-publisher`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
