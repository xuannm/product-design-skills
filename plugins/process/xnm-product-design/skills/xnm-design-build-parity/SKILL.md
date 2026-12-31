---
name: xnm-design-build-parity
description: "Compare the real build (captures from a device, staging site or test bench) with the approved design: differences marked on the picture, defect list or workbook, retest of a new build, states nobody checked, recommendation for UI acceptance. Also UAT, user acceptance testing of a build by designers and users: scenarios, notes, report (di UAT, lai thu ban build). Use when a build exists. Not for a usability test of a prototype (xnm-usability-test-plan), defects inside the design file itself (xnm-ui-pixel-qa or xnm-design-system-lint) or what changed between two design versions (xnm-design-change-log)."
user-invocable: false
---

# Design–Build Parity

Use when dev has finished screens and the designer needs to check "does it match the design" (design QA / visual QA / UI acceptance). The inputs are captures or video from the build (app on a real device, web staging, embedded display or test bench) and the matching Figma link.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-build-parity.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `audit`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Build captures: at the display's exact resolution, unscaled; named by ScreenID + state + mode + language (for example `MED-020_default_dark_de.png`). For web: a staging URL also works (capture with a browser at the standard breakpoints).
- Figma: the matching frames (`get_screenshot` at the same size, `get_metadata` for bounds, `get_variable_defs` for colours/fonts).
- Accepted tolerance (default: position/size ±1 px at 1x, colour ΔE ≤ 2 or the same token, font same family/weight/size).

**Tokens and components as files** (CSS, JSON, a list of properties) instead of pictures: `token_bridge.py compare` of `xnm-design-tokens`, `component_tool.py compare` of `xnm-component-spec`. Then a table: design · code · same or what differs · who leads. Without the code nothing is said about the code.

## Which way in
| Asked | Read |
|---|---|
| "Does it match?", two pictures, a recording, a photograph, staging | `references/comparing.md` |
| UAT: "prepare me for it", notes taken there, "write the UAT report", people trying a build | `references/uat.md`, one file of data, page and workbook with `scripts/uat_report.py` |
| "Are the defects fixed?", a list in Excel, a new build, "may we accept it?", a summary for a manager | `references/acceptance.md` |

Take what is there and begin. In the first lines: the verdict as far as it can be told, and what the material does not show.

## Process
0. **Baseline.** Which approved design, which build, same window, theme, language, state? If not, stop comparing sizes: `references/comparing.md`.
1. **Pair build captures ↔ Figma frames by ScreenID/state; report missing pairs (a state not in the build, or a build screen not in Figma).
2. **Image comparison** by `scripts/image_compare.py`; moving content (clock, map, names, amounts) under a mask. Look at each place it reports: most are something, some are nothing.
3. **Structured comparison** when data exists: for web read the DOM/computed styles (font, colour, size) through a browser; for apps and embedded Android use a layout dump if dev provides one (Android `uiautomator dump`, layout inspector).
4. **Classify the differences**:
   | Code | Type | Default level |
   |---|---|---|
   | PAR-01 | Missing element / state | M (C if safety, security or lock-out related) |
   | PAR-02 | Wrong string / wrong language / hard text | M |
   | PAR-03 | Wrong colour token (warning colours above all) | M (C for a warning colour) |
   | PAR-04 | Wrong font / weight / size | M |
   | PAR-05 | Position / size outside tolerance | m; M if it affects a touch target |
   | PAR-06 | Different spacing / alignment | m |
   | PAR-07 | Overflow / clipped text only in the build (different font rendering) | M |
   | PAR-08 | Light/dark (or another mode) does not switch correctly | M |
   | PAR-09 | Different effects (corner radius, shadow, blur) | m |
   | PAR-10 | Animation / duration differs from the spec (from video) | m |
5. **Separate build defects from design defects**: if the build exposes a design problem (a real string longer than the mock), record it separately as "design to fix" instead of blaming dev.
6. One finding for one cause, with all its places. Mark them on a copy of the picture with `scripts/annotate.py`; list or workbook by `references/acceptance.md`; tickets through `xnm-review-publisher`.
7. Agreed deviations are named and not counted. Nothing differs: say so, with what was not looked at.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Difference | "The build looks different." | "PAY-030, title: design 28 pt at y = 96; build 24 pt at y = 104." |
| Cause | "Developers ignored the design." | The difference and its size only; the cause is for the team |
| Tolerance | Every 1 px reported | Differences beyond the agreed tolerance, or that change meaning or layout |
| State | "Error state is wrong." | "The build shows no error state for a declined card; the design has one (node 14:301)." |
| Many places | 40 defects "wrong button colour" | One: the token, with its 40 places |
| Fixed | "Dev says it is done, closed." | "Ready for retest; build 3.1 shows it mended, picture 14: verified." |
| Accepted | "97 %, can go live." | "12 of 60 cases looked at. Not enough to recommend it." |
| Capture | Compared against a screenshot at another size | Same device size, scale, theme and language as the design frame, stated in the report |

## Output
```
# Design–Build Parity – <feature> – <build version> – <date>
Pairs compared: <n> · States missing in the build: <n> · Differences: C <n> · M <n> · m <n>
## Comparison images (Figma | Build | Diff) per screen
## Difference list (code, level, screen, element, Figma value → build value, who fixes)
## Design problems exposed by the build (back to the designer)
## Not compared, and why (dynamic content, missing captures)
```
State the limitation: a photograph of a display taken with a camera (not a screenshot) allows only a qualitative comparison; colour cannot be judged through a camera.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
