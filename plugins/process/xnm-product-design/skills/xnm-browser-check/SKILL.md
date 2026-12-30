---
name: xnm-browser-check
description: "Open a prototype or web page in a real browser: take pictures at several sizes, click through its flows, and measure cut text, overlaps, contrast, names, keyboard and motion, also for longer languages and dark mode. Use to see whether an HTML prototype or page works, or whether earlier faults are gone. Not for judging taste (use xnm-visual-design-review), a full accessibility review (use xnm-accessibility-review), Figma geometry (use xnm-ui-pixel-qa), a rehearsal for a user test (use xnm-prototype-test-readiness), building it (use xnm-figma-to-prototype) or comparing a build with its design (use xnm-design-build-parity)."
user-invocable: false
---

# Browser Check

Use when something can be opened in a browser and the question is whether it runs, does what it should, or has faults that can be measured. Two scripts do the looking; you choose what to look at, read the result and look at the pictures.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-browser-check.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
| "Does it look like a template" | `scripts/page_check.py --only BRC-40,BRC-44,BRC-45,BRC-46,BRC-47` to find the places, then `xnm-visual-design-review` to judge them | calling a pattern a fault |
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
