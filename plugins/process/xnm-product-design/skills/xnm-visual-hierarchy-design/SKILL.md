---
name: xnm-visual-hierarchy-design
description: "Compose a screen so that the eye goes where it should: rank the content, then use size, weight, contrast, space, position and grouping to show that rank. Use when designing or restructuring a screen that feels flat or cluttered. Not for a review with findings (xnm-visual-design-review) or deciding what the product should look like at all (xnm-art-direction)."
user-invocable: false
---

# Visual Hierarchy Design

Use when a screen has the right content and the wrong emphasis. Hierarchy is deciding what matters most here, and then making the screen say so before anyone reads a word.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-visual-hierarchy-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Inputs
- The screen, its purpose, and the user's main question or task on arriving.
- The content and actions it must hold.
- The layout, type and colour systems in force, if they exist.

## Process
One element or one complaint: name the cause, change that, say what stays; `references/composition.md` has the table "It feels wrong". For a whole screen or page, or one that looks like every other, read all of it first: what comes first, arrangement by task, rhythm through the page or a run of screens, the one accent, the small window. Heavy, dirty or noisy, cards and shadows everywhere, or the material still open: `references/surfaces.md`. A record, a long form or a workplace with much on it: `references/dense-screens.md`. An agreed art direction is kept; without one and with a new product, `xnm-art-direction` comes before.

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
7. **Finish it.** Built here: part 3 of `visual-gate.md` of `xnm-visual-design-review` first. Enlarge the three places the eye meets first: `references/finish.md`; for a running page also its part on what the browser draws (selection, scrollbar, underline, native controls).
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
| VHI-14 | On a long page or a run of screens the form changes where the job changes; at most one accent breaks the rule, and it says what the page is about |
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
