---
name: xnm-visual-hierarchy-design
description: "Compose a screen so that the eye goes where it should: rank the content, then use size, weight, contrast, space, position and grouping to show that rank. Use when designing or restructuring a screen that feels flat or cluttered. Not for a review with findings (use xnm-visual-design-review) or deciding what the product should look like at all (use xnm-art-direction)."
user-invocable: false
---

# Visual Hierarchy Design

Use when a screen has the right content and the wrong emphasis. Hierarchy is deciding what matters most here, and then making the screen say so before anyone reads a word.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-visual-hierarchy-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Inputs
- The screen, its purpose, and the user's main question or task on arriving.
- The content and actions it must hold.
- The layout, type and colour systems in force, if they exist.

## Process
One element or one complaint: name the cause, change that, say what stays; `references/composition.md` has the table "It feels wrong". For a whole screen or page, or one that looks like every other, read all of it first: what comes first, arrangement by task, rhythm, the small window. An agreed art direction is kept; without one and with a new product, `xnm-art-direction` comes before.

1. **Write the screen's job** in one sentence, and the one thing a user should see first.
2. **Rank the content** in three levels, no more: primary (one thing, or one group), secondary (what supports it), tertiary (everything that must be present but need not be noticed). Rank the actions too: one primary action, a few secondary, the rest in menus.
3. **Group before styling.** Put related items together and unrelated items apart, using space first, then alignment, then a shared background or a line only if space is not enough.
4. **Set emphasis with the fewest signals that work,** in this order of strength:
   | Tool | Raises emphasis by | Note |
   |---|---|---|
   | Position | Top and start of the reading direction; alone in space | People scan in an F or Z shape |
   | Size | Larger | Strong; use sparingly |
   | Weight | Bolder | Good for labels and values |
   | Contrast and colour | Darker against light, saturated against neutral | Lowering the rest often beats raising the one |
   | Space | More room around it | Signals importance and separates groups |
   | Depth | Raised, in front | For what is temporary or on top |
   One or two tools per level. De-emphasise secondary and tertiary content rather than making everything louder.
5. **Choose density on purpose.** More space and fewer items for occasional tasks and reading; tighter rows and more per screen for expert monitoring and comparison. Density is not clutter when grouping and alignment are strong.
6. **Run the checks:**
   | Check | How | Pass when |
   |---|---|---|
   | Squint | Blur the screen or step back | The primary element and the groups are still visible |
   | Greyscale | Remove colour | The ranking survives |
   | Five seconds | Show it briefly to someone | They can say what the screen is for and what to do |
   | Count | Count distinct sizes, weights, colours | Few, and each maps to a level |
   | Real content | Longest name, empty field, 200 rows | The hierarchy holds |
7. **Finish it.** Enlarge the three places the eye meets first: `references/finish.md`.
8. **Annotate the result:** which element is at which level and which tool expresses it, so that the reasoning can be reviewed and reused.

## Rules
| Code | Rule |
|---|---|
| VHI-01 | The screen has one stated job and one primary element or group |
| VHI-02 | There is exactly one primary action per view; destructive actions are never the most prominent by default |
| VHI-03 | Content is ranked in at most three levels and each level looks distinct |
| VHI-04 | Grouping is shown by space first; lines and boxes are added only when space is not enough |
| VHI-05 | Each level uses at most two emphasis tools |
| VHI-06 | The ranking survives the squint and greyscale checks |
| VHI-07 | Labels are quieter than the values they describe |
| VHI-08 | The hierarchy holds with real, long, missing and numerous content |
| VHI-09 | The arrangement follows from content and task, and one sentence says why it is this one and not the usual one |
| VHI-10 | The small window has a composition of its own with the same first thing |
| VHI-12 | Balance is judged by eye: a heavy side has its counterweight, and an empty half has a reason |
| VHI-13 | Distances come in few steps with clear jumps; a heading is nearer to its own text than to the text before |
| VHI-11 | What the eye meets first, second and third is read off a rendered picture, or is called not checked |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Ranking | Everything bold, three coloured buttons | One headline number, supporting details in grey, one primary button |
| Labels | "TOTAL:" in bold capitals, the amount in small grey | Small grey "Total", the amount large and dark |
| Grouping | Every item in its own bordered box | Space separates groups; one divider between two regions |
| Emphasis | Larger, bolder, red and boxed together | Larger only |
| Actions | "Delete" in solid red next to "Save" | "Save" primary, "Delete" quiet and apart |
| Density | Sparse dashboard that needs four scrolls to compare two numbers | Compact rows, aligned numbers, clear groups |

## Output
```
# Visual hierarchy – <screen> – <date>
## The screen's job and what must be seen first
## Ranking: primary · secondary · tertiary (content and actions)
## Groups and how each is separated
## Emphasis map: element · level · tools used
## Density choice and reason
## Checks: squint · greyscale · five seconds · count · real content
## Before and after notes
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
