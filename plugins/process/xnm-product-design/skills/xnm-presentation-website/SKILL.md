---
name: xnm-presentation-website
description: "Present a UX strategy as a website to show in a meeting: the direction, the list of use cases with IDs, a deep analysis of each one, prototypes that move with the steps, video, two languages, the team's logo, author, date and copyright, on desktop and phone. Use for a demo to management, a client or another department. Not for slides or a report of study results (use xnm-findings-presentation), the strategy itself (use xnm-ux-strategy), use cases as a specification (use xnm-use-case-writer) or only a prototype (use xnm-figma-to-prototype)."
user-invocable: false
---

# Presentation Website

Use when a UX strategy has to be shown and believed: people see why, see each use case, and see it work in the same place. The page is a presentation, not a product website and not the specification.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-presentation-website.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## Inputs
- The strategy: problem, direction, principles, measures, what is left out. Missing: `xnm-ux-strategy` first, or a short version marked as assumed.
- The use cases and what is known about each: research, data, complaints. IDs the project already has are kept.
- Something to see: a prototype as an HTML file, a recording, or a picture. None: `xnm-figma-to-prototype`, in the team's present design system.
- The brand of whoever presents: logo for a light and for a dark ground, colours, copyright line. Asked for once and kept in the project's `brand.json`. Without it the page goes out neutral and says what is missing; never invent a logo or take one from the web.
- Who watches, on which screen, with or without network, and the two languages. The original comes first.

## Process
1. **Say what the audience should decide** at the end. It chooses which use cases are shown first and how deep.
2. **List the use cases,** usually three to eight, each with an ID that stays the same everywhere: `UC-<AREA>-01`. A use case is a goal of a person, not a screen and not a function.
3. **Analyse each one** as in `references/files.md`: who, what starts it, what must be true before, when it is done; what is known and what it rests on; the flow as steps of person and system; what happens when it goes another way, attached to the step where it does; the decisions, each with its reason and the alternative it beat; how success is measured; what is open.
4. **Give every use case something to see.** Choose the cheapest that shows the point:
   | What has to be understood | Show |
   |---|---|
   | What people do and get | A prototype to tap |
   | Timing, motion, sound, a change of state | A prototype with animation; each step of the flow has its place in it |
   | A place, a machine, several displays at once | A simulated scene in the prototype (drawn, or 3D), with what lights up where |
   | Something that cannot be run on the day | A video, with captions and a sentence on what it shows |
   | A single screen | A picture |
5. **Connect steps and prototype** with the short bridge in `references/files.md`, so that a click on step 3 shows step 3, and a tap in the prototype marks the step.
6. **Write the content file** in both languages. Translate the meaning, keep terms the same as in the product, and let `xnm-ux-writing` settle the wording. Short: a title says the point, a text has one to three sentences.
7. **Build and check:**
   ```
   python scripts/presentation_site.py example my-site                       a complete invented example to begin from
   python scripts/presentation_site.py check my-site/site.json
   python scripts/presentation_site.py build my-site/site.json --out out     a folder for a web server or a disk
   python scripts/presentation_site.py build my-site/site.json --one-file demo.html    one file to send
   ```
   The brand comes from `brand.json` beside the content, or `--brand FILE`. Another team changes that file and nothing else.
8. **Open it and look** at a large and a small window, in both languages, and go through it once with the arrow keys as it will be shown (`xnm-browser-check`). Correct, look again.
9. **Hand over** the page, the content and brand files, a line for each use case on what is simulated, and a video as a reserve if the demo must not fail.

Without a place to run Python: write the page by hand after the same structure (`references/files.md`, "What stands where"), with colours and logo as variables at the top.

## Rules
The script reports these codes; PWS-11 to PWS-14 need eyes.

| Code | Rule |
|---|---|
| PWS-01 | There are use cases, and every ID is there once |
| PWS-02 | Each says who, what starts it, when it is done, and its steps; the strategy has a direction, and measures have a target and a way to measure |
| PWS-03 | Each says what happens when it goes another way |
| PWS-04 | Each names its design decisions, with the reason and the alternative it beat |
| PWS-05 | What a use case rests on is named, assumed included; every text exists in every language |
| PWS-06 | Each has something to see, and the prototype knows every step that points to it |
| PWS-07 | A video has words that say what it shows |
| PWS-08 | Prototypes load nothing from the network, so the demo runs without it |
| PWS-09 | Name, logo, copyright, author and date are there, and come from the project's files |
| PWS-10 | The brand's colours can be read on each other |
| PWS-11 | What is simulated, invented or not decided is said on the page |
| PWS-12 | The prototype uses the team's present design system; a new look is a decision of its own |
| PWS-13 | The page can be shown with the keyboard alone, and nothing plays sound by itself |
| PWS-14 | Nothing confidential leaves with the page: names, real customer data, dates of unreleased products |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Opening | "UX Strategy 2027" and a picture from a library | The promise in one line, and the prototype already running beside it |
| Use case | "Alerts screen" | "UC-BOX-02 Skip a week: do not pay for a box while away" |
| Analysis | A list of functions | Three offers, because people gave up on a list of 24; instead of a search over everything in stock |
| Other ways | "Error handling: to do" | "2a Tuesday, 8 pm has passed: the box is shown as packed, with the day the next one opens" |
| Demo | The presenter leaves the page, looks for a tab, signs in | The arrow key moves the step and the prototype together |
| Brand | A logo drawn into the template | One brand file; the next team changes it in a minute |
| Honesty | Target numbers that look measured | "Illustrative", "assumed, to be checked", beside the number |

## Output
```
<name>/  site.json · brand.json · logo files · prototypes · videos     the source, kept with the project
out/     index.html and what it needs                                  or one file
Message: link or file · what to decide · what is simulated · what is open
```

## Where this comes from
Goals, triggers and extensions numbered by step: Alistair Cockburn, *Writing Effective Use Cases* (2000). The answer before its reasons: Barbara Minto, *The Pyramid Principle*. Decisions with the alternatives they beat: design rationale, MacLean and others, *Questions, Options and Criteria* (1991). Captions, contrast, keyboard, reduced motion: WCAG 2.2.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
