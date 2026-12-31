---
name: xnm-presentation-website
description: "Present a UX strategy as a website for a meeting (use cases with IDs, prototypes that move with the steps, video), or a design review, benchmark or findings as a report website: logo, left menu, two languages, fixed top bar and footer with author, version and date. Use for a demo to management or a client, or for a report people open in a browser. Not for slides or what the findings should say (xnm-findings-presentation), the strategy itself (xnm-ux-strategy), use cases as a specification (xnm-use-case-writer) or only a prototype (xnm-figma-to-prototype)."
user-invocable: false
---

# Presentation Website

Use when a UX strategy has to be shown and believed: people see why, see each use case, and see it work in the same place. The page is a presentation, not a product website and not the specification.

**A report, not a demo?** A design review, a benchmark, findings: `references/report.md` and `scripts/report_site.py`; the process below is for the strategy with use cases. Both keep to `references/html-page.md`, which holds for every HTML page of this library.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-presentation-website.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Inputs
- The strategy: problem, direction, principles, measures, what is left out. Missing: `xnm-ux-strategy` first, or a short version marked as assumed.
- The use cases and what is known about each: research, data, complaints. IDs the project already has are kept.
- Something to see: a prototype as an HTML file, a recording, or a picture. None: `xnm-figma-to-prototype`, in the team's present design system.
- The brand of whoever presents: logo for a light and for a dark ground, colours, copyright line. Asked for once and kept in the project's `brand.json`. Without it the page goes out neutral, with a mark from the author's initials in a report, and says what is missing; never invent a company's logo or take one from the web.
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
