---
name: xnm-art-direction
description: "Choose which way a product or screen goes, in how it is arranged and how it looks, from what it is, how people use it, how much they must see at once and where. Then turn it into decisions that can be built. Use for which direction suits this product, dense or airy, guided or free, it looks generic, find us a look, three concepts, a look from a moodboard, redesign the look. Not for a small change inside an agreed look (use xnm-visual-hierarchy-design), judging a finished screen (use xnm-visual-design-review), ideas for functions (use xnm-ideation) or building tokens and components from it (use xnm-concept-to-system)."
user-invocable: false
---

# Art Direction

Use when somebody has to decide which way a product goes: how it works and is arranged for these people, what it looks like, and why it may not look like any other. The result is a direction that two people can build separately and arrive at screens that belong together.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-art-direction.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Which way in
| The user has | Do |
|---|---|
| A question which way to go: how it leads, what stands together, how dense; or a new product where this is open | `references/choosing-direction.md` first. Only this asked: answer with it, no picture needed |
| A brief, an idea | One direction, shown on the hardest real screen. Three only if a choice is asked for: `references/concepts.md` |
| Pictures or a product they like, or a product of their own | `references/references-and-existing.md` first |
| An approved look and a small wish | No direction. Do the wish |

**Read little, look much.** This page is enough for one screen. The time belongs to the picture: build, open, look, improve.

## Process
1. **Take the facts.** Who, where, in what moment; what they do here, how often; how much they need to see at once; the real texts and numbers; what stays from brand and system. If two of them pull in different directions, `references/choosing-direction.md`.
2. **Find a picture or form that says the content.** Not a style. Best is one in which the content is the picture: the slice of a circle is the tax that is taken off; the page goes down through the river it writes about. Different content gets different form also inside one page.
3. **Give the main thing the strongest place and ground,** together with its action. Everything else is quieter: the colour that calls belongs only to what waits for the person, and the largest picture never to what is already fine. If there is a way out, it is seen in the picture, not only named. On a phone all this stands in the first view.
4. **Decide in values:** letters (one family can have character), two or three colours with jobs, corners, distances, how numbers are set. Reasons come from the subject.
5. **Build it whole,** with real content, large and small window, and with joy in the details: a drawing one looks at twice, a line break that sits, a colour of this season or place.
6. **Open it and look.** What is seen first? Does it need an explanation? Is a title in one piece, a field a field? Is anything there only to be special? Is everything to be read there at once, not faded in? If it feels wrong and you cannot say why, the page on composition in `xnm-visual-hierarchy-design` has the reasons and the smallest correction. Then enlarged: letters, corners, seams (the page on finish in `xnm-visual-hierarchy-design`). Correct, once or twice. `xnm-browser-check` finds cut text and contrast.
7. **Say it in a few lines** for the people who go on: `references/brief.md` when several will build from it.

## Rules
| Code | Rule |
|---|---|
| ART-01 | The idea comes from the subject and helps to understand the content |
| ART-02 | Every recommendation has a value that can be built |
| ART-03 | What stays from brand and system is listed first and kept |
| ART-04 | The main thing and its action stand together, first, in both windows |
| ART-05 | Contrast, focus, targets and reading order belong to the direction |
| ART-06 | A reference gives relations and spirit, never a layout, a drawing or a mark |
| ART-07 | Several concepts share content and task and differ in what comes first and in form; each is finished |
| ART-08 | Familiar controls, lists and reading order stay, unless the content gains by a change |
| ART-09 | A direction is a proposal until the people responsible have chosen it |
| ART-10 | A look nobody has seen rendered is called "not seen" |
| ART-11 | How it works and is arranged follows from named facts, each seen, said or assumed; the kind of product alone is no reason |
| ART-12 | A direction says what it gives up, who pays, and which fact would turn it round |
| ART-13 | Pulls that contradict are separated or decided, never averaged and never added up in points |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Idea | "Modern, trustworthy, human" | "A repair is a hand-written tag on the tool: what was done, by whom, when" |
| Picture | A nice circle beside a sum | The circle is the sum |
| Colour | "Blue for trust" | Copper only for heat: the lid, the tea time, the button that orders |
| Cleverness | A heading cut in half by a drawn zip | The heading whole, the bag open beside it so that one sees what fits |

## Output
Only the way to go was asked: the answer in part 7 of `references/choosing-direction.md`. Otherwise the picture and the idea in one sentence, then the decisions. With several concepts: what each puts first, strong at, weak at, and one recommendation. Say what was looked at and what was not.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
