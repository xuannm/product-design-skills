---
name: xnm-design-build-parity
description: "Compare the real build (captures from a device, staging site or test bench) with the approved design: differences marked on the picture, defect list or workbook, retest of a new build, states nobody checked, recommendation for UI acceptance. Use when a build exists. Not for defects inside the design file itself (use xnm-ui-pixel-qa or xnm-design-system-lint) or what changed between two design versions (use xnm-design-change-log)."
user-invocable: false
---

# Design–Build Parity

Use when dev has finished screens and the designer needs to check "does it match the design" (design QA / visual QA / UI acceptance). The inputs are captures or video from the build (app on a real device, web staging, embedded display or test bench) and the matching Figma link.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-design-build-parity.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Inputs
- Build captures: at the display's exact resolution, unscaled; named by ScreenID + state + mode + language (for example `MED-020_default_dark_de.png`). For web: a staging URL also works (capture with a browser at the standard breakpoints).
- Figma: the matching frames (`get_screenshot` at the same size, `get_metadata` for bounds, `get_variable_defs` for colours/fonts).
- Accepted tolerance (default: position/size ±1 px at 1x, colour ΔE ≤ 2 or the same token, font same family/weight/size).

**Tokens and components as files** (CSS, JSON, a list of properties) instead of pictures: `token_bridge.py compare` of `xnm-design-tokens`, `component_tool.py compare` of `xnm-component-spec`. Then a table: design · code · same or what differs · who leads. Without the code nothing is said about the code.

## Which way in
| Asked | Read |
|---|---|
| "Does it match?", two pictures, a recording, a photograph, staging | `references/comparing.md` |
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
