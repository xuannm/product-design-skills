---
name: xnm-browser-check
description: "Open a prototype or web page in a real browser: pictures at several sizes, a click through its flows, and measured cut text, overlaps, contrast, names, keyboard, motion, type, colours, spacing, longer languages and dark mode. Use to see whether an HTML prototype or page works, or whether earlier faults are gone. Not for taste (xnm-visual-design-review), a full accessibility review (xnm-accessibility-review), Figma geometry (xnm-ui-pixel-qa), a rehearsal for a user test (xnm-prototype-test-readiness), building it (xnm-figma-to-prototype) or a build against its design (xnm-design-build-parity)."
user-invocable: false
---

# Browser Check

Use when something can be opened in a browser and the question is whether it runs, does what it should, or has faults that can be measured. Two scripts do the looking; you choose what to look at, read the result and look at the pictures.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-browser-check.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `audit`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The page: an HTML file or folder, or the address of a server that already runs on this computer. An address elsewhere only when the user says it may be opened.
- What it has to do: a flow, a list of requirements or the sentence of the user.
- Optional: sizes, themes, languages, a list of agreed exceptions, an earlier report.

## Choose by what was asked
| The user wants | Do | Leave out |
|---|---|---|
| "Does it work", "click through it", "test the main flow" | `scripts/page_run.py` with a scenario | measuring the look |
| "Show it at mobile and desktop", "render at 1440x900" | `scripts/page_run.py` with `--view`, no scenario | findings nobody asked for |
| "Any visual faults", "is text cut", "check it before handover" | `scripts/page_check.py`; one question with `--only` | a scenario, unless a state has to be reached first |
| "Is the contrast fine", "does the keyboard work", "dark mode" | `scripts/page_check.py --only` with those checks, `--theme dark` | the other areas |
| "Does it look like a template" | `scripts/page_check.py --only BRC-40,BRC-44,BRC-45,BRC-46,BRC-47,BRC-65,BRC-66,BRC-67` to find the places, then `xnm-visual-design-review` to judge them | calling a pattern a fault |
| "Are the sizes, line lengths, colours and distances right" | `scripts/page_check.py --only` with BRC-48 to 56, 62 to 64, 68 to 71; for a dense tool or a campaign first the limits in `references/checks.md` | calling a limit that is a judgement a fault |
| "Does it keep to our tokens" | the lists of the project under `design` in the configuration, then BRC-59 to 61 | lists guessed from the page itself |
| "Are the faults from last time gone" | `scripts/page_check.py --retest <report.json>` in the same sizes | new improvements |
| "Before and after side by side" | `scripts/beside.py` with the pictures of two runs | a verdict: a changed picture is not a better one |
| "Fix what is broken" | check, change, check again, as under "Correcting" | a redesign |

## Process
1. **See what is possible here.** A file that can be opened, Python with `playwright`, and a browser: run the scripts. Only a preview of the platform: open it there, look, and say that nothing was measured. Neither: read the code or the picture, and say what stays unverified. Try it once instead of guessing.
2. **Write the scenario** before running it: from the requirements, not from the code, so that it can fail. After each action comes what a person would then see. Format: `references/scenarios.md`.
3. **Run it** with `--set comprehensive`, unless the user wants a quick or normal check, in the sizes that matter for the product. The sizes in `scripts/profiles.json` are examples. A display with a fixed size gets its own: `--view 1280x480`, and `"fixed_display": true` in the configuration.
4. **Read the result, then look at the pictures yourself.** A page can pass every measurement and look wrong, and a finding can be meant. The catalogue of checks and their limits: `references/checks.md`.
5. **Sort what you found.** A fault is measured and matters to a task. An observation, such as one button that differs, is a question to the designer. Taste is a suggestion and is called one.
6. **Report** the first thing to fix, then the rest by its effect on people, with size, state, place and picture. Name what was not looked at.

## Correcting
Only when the user asked for it; "review" and "check" change nothing.
- Keep a copy of the report, change the cause and nothing else, run the same check again with `--retest`, and run the scenarios again.
- At most three rounds. Stop earlier when what is left needs a decision, or when a correction brings a new fault.
- Approved colours, texts and rules are not changed to satisfy a number: name the conflict and ask their owner.
- A fault is gone when the same check in the same situation no longer finds it. A changed file proves nothing.

## How far the evidence goes
Say which of these was reached, and never let one stand for the next:
code written → page opened → page drawn → actions carried out → expected result seen → faults measured → looked at by you → approved by a person.

No scan shows that a page is accessible, that it is good, or that people can use it.

## Safety
The scripts open a page in a browser without the user's sign-ins, answer its requests only from its own folder, and refuse the network. Do not add an address, install the packages of a project or start its server without a yes. Never use a page that sends real orders, payments or messages for a scenario.

## Rules
| Code | Rule |
|---|---|
| BRR-01 | Nothing is called run, seen or tested that was not |
| BRR-02 | Each scenario expects something that can turn out wrong |
| BRR-03 | A fault names place, size, state and measurement; without a measurement it is an observation |
| BRR-04 | What could not be measured is named and never counted as fine |
| BRR-05 | A review changes no file |
| BRR-06 | A correction is checked in the situation in which the fault was found |
| BRR-07 | Numbers from a browser are CSS pixels and say nothing about millimetres, brightness or a real device |

## Output
For a short question: the answer, the picture, and one sentence on what was not covered. For a report:
```
# Browser check – <page> – <date>
<what works and what to fix first, in two sentences>
Opened in: <browser, sizes, themes, language> · Scenarios: <n passed of n>
## Faults
| # | Level | Where: size, state, element | Seen | Expected | Fix | Test again |
## To look at (observations)
## Not covered, and who can check it
## Pictures
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
