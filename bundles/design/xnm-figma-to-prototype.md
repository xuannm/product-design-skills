# xnm-figma-to-prototype

> Build a working HTML prototype people can click through, from a brief, requirements, a screenshot, a technical description or a Figma design, or change an existing one: real screens, task paths, wrong turns, states, realistic data. Use when something has to be tried, shown or tested with users. Not for what to prototype (xnm-prototype-plan), building inside Figma (xnm-figma-production), installing it on devices (xnm-prototype-device-packaging), whether it works (xnm-browser-check), a website that presents a strategy (xnm-presentation-website) or production code.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Figma to Prototype

Use when an idea, a requirement or a design has to become something people can really operate: type into, scroll, make mistakes in. The result answers a question; it is no product.

**Two ways in.** For a user test follow the process below as it is written, with a design in Figma or without. For everything else (a first idea, a demonstration, a changed screen, a prototype from a PRD, a screenshot or an API) read `references/quick-prototype.md` first: it says what to leave out and how to get to something that can be clicked soon.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-figma-to-prototype.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Must be loaded, and shown
Naming a skill is not loading it, and a script of one's own does not replace it. Load each at its moment, **before** the action, and hand over this table filled in. A line that did not run says "not run" with the reason; without the table the work is not called done.

| Load | When | Ran? | What came out |
|---|---|---|---|
| `html-page.md` in the references of `xnm-presentation-website` | before the first line of HTML | | the purpose in one sentence |
| `visual-gate.md` of `xnm-visual-design-review` | before the first screen (parts 1 and 2) and before it goes out (part 3) | | the three lines; the gate in one line; what was corrected |
| `xnm-browser-check` | before the first test in a browser | | scenarios passed of all, sizes |
| `xnm-prototype-test-readiness` | for a study, before the hand-over | | go, go with workarounds, no-go |

## Inputs
- What it is built from: the Figma file or frames (a link with a Figma connection, or exported images), requirements, a brief, a technical description, or an existing prototype or project.
- The prototype plan and the test tasks: which question the prototype answers and what each task's success looks like. Without them, ask for the tasks first; see `xnm-prototype-plan` and `xnm-usability-test-plan`.
- The device and browser of the test, and whether there will be a network connection.
- Realistic content and data; never real personal data.

## Process
1. **Decide whether to build at all.**
   | The test needs | Use |
   |---|---|
   | Tapping through fixed screens | Figma's own prototype; stop here |
   | Typing, validation, lists that filter or scroll with real data, conditional paths, timing, device features | An HTML prototype, this skill |
   | Real back-end behaviour or performance | A coded build by engineers; out of scope |
2. **Read the design.** From Figma collect, for the frames in scope: the frame list and sizes, the flow connections, components and their variants, text, colour, type and spacing variables, images and icons. Record the node ID of every frame, so that each prototype screen can be traced to its source.
3. **Write the screen map** before any code: every screen and state the tasks can reach, what moves between them, and which design frame each comes from. Mark what the design does not show (error, empty, loading, keyboard open) and ask the designer or state the assumption.
4. **Set the scope from the tasks:**
   | Part | Build |
   |---|---|
   | The main path of each task | Fully, with real content |
   | Likely wrong turns | Enough that the participant can go wrong and recover |
   | Everything else visible | Present, and answering with a neutral "Not part of this test" message, never a dead tap |
5. **Build one self-contained file,** from a copy of `references/prototype-shell.html`, by `references/prototype-shell.md`: HTML, styles and script in one file, images embedded, no network requests, no framework needed. Design variables become CSS custom properties with the same names. Screens are sections shown one at a time; state is held in memory.
6. **Make it behave like the real thing where the question depends on it:** real text entry with the right keyboard, validation with the designed messages, scrolling and fixed bars, the designed loading delay where waiting is part of the experience, and the platform's back behaviour. The design names a sound or a vibration: read `references/sound-haptic.md` and build it. It names none: leave it out without a word.
7. **Fill in the study, not only the screens.** The shell opens with the plan: topic, why, what is decided and by whom, questions, method and its reason, who takes part, measures with their aim, words before and after, limits. Take it from `xnm-usability-test-plan` or from the user; what is not known stays empty and is named, never invented. Each situation is a switch that shows all its values, the present one, and what will be seen.
   **The instruments are in the shell;** keep them, and keep them off the participant's screen:
   | Instrument | Behaviour |
   |---|---|
   | Reset | A gesture or key the moderator knows returns to the start and clears all state |
   | Task start | The moderator can jump to the start state of each task |
   | Log | Every screen change, tap, input and error with a timestamp, kept on the device and exportable as a file |
   | Version | Build name and date shown on a hidden info screen |
   The log records what was done, not who did it: no names, no typed personal data.
8. **Check against the design** frame by frame at the test device's size: layout, text, colour, states. List every deliberate difference. Then the gate of `visual-gate.md` of `xnm-visual-design-review`. A screen that no design shows gets its three lines, or the skill named there, before it is built.
9. **Walk every task** from start to success and through each wrong turn, on the target device. Where a browser can be driven, write the walks as scenarios and let `xnm-browser-check` run them at the sizes of the test. Then run `xnm-prototype-test-readiness`.
10. **Hand over** the file, the screen map, the list of what is faked and how, and the known limits to tell participants.

## Rules
| Code | Rule |
|---|---|
| FTP-01 | Every prototype screen is traced to a design frame, or marked as an assumption that the designer has seen |
| FTP-02 | The prototype is one file that works with no network connection |
| FTP-03 | Every task can be completed, and each likely wrong turn has a way back |
| FTP-04 | No visible control is a dead tap: out-of-scope controls answer with a neutral message |
| FTP-05 | Content is realistic and consistent across screens; no placeholder text, no real personal data |
| FTP-06 | A moderator can reset to a clean state in one action, without reloading or reinstalling |
| FTP-07 | Interactions are logged with timestamps and can be exported; the log holds no personal data |
| FTP-08 | Faked behaviour is listed, so that nobody mistakes the prototype's behaviour for a decision |
| FTP-09 | Differences from the design are deliberate and listed |
| FTP-10 | The prototype is labelled as a prototype inside its info screen and is not reused as production code |
| FTP-11 | The study can be read from the page itself: why, what is decided, questions, method, people, measures, limits; gaps are shown as gaps |
| FTP-12 | With room, tasks, prototype and controls stand side by side and stay open; nothing covers the prototype |
| FTP-13 | The researcher sees which task, screen and situation hold now, and what a press will do |
| FTP-15 | Sound and vibration are there if and only if the design asks for them; then each named moment has its cue, is also seen, and stands in the log: `references/sound-haptic.md` |
| FTP-16 | Every screen no design shows is directed and arranged before it is built, and nothing goes out, also not a quick one, without the gate: `visual-gate.md` of `xnm-visual-design-review` |
| FTP-14 | One theme through the flow, chosen from the scene (a breakfast order is no night screen); the other theme only as marked pairs |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Choice | Coding a prototype for a test of five fixed screens | Figma's prototype for that; code only where typing and data matter |
| Scope | Every screen of the app, half finished | Three tasks complete, with their wrong turns; the rest answers "Not part of this test" |
| Content | "Lorem ipsum", "User Name", 0.00 | A consistent invented customer, order and prices across all screens |
| Dead ends | A wrong tap does nothing and the participant is stuck | The wrong screen opens and Back works |
| Between sessions | The moderator clears the browser and reloads | Triple-tap in a corner returns to the start with clean state |
| Evidence | Notes from memory | A log: screen, action, time, errors, exported after each session |
| Honesty | Stakeholders assume the search really works | Hand-over lists: search returns a fixed set for three queries |

## Output
```
# Prototype – <concept> – build <name> – <date>
## Question and tasks it supports
## Skills loaded: table above, filled in
## Study: why · decision · questions · method · people · measures · limits, or what is not decided
## Screen map: screen or state · design frame (node ID) · how it is reached · assumption?
## Scope: built fully · wrong turns · out of scope
## What is faked, and how
## Differences from the design, with reasons
## Test instruments: reset · task start · log export · info screen
## Checked on: device, browser, size
## Known limits to tell participants
## Files
```

---

## File: `references/prototype-shell.html`

<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Refund an order</title>
<style>
/* ---- 1. the product: replace with the variables of the design ---- */
:root { --surface:#ffffff; --text:#16202b; --soft:#55636f; --action:#1d5fd1; --line:#d9dfe5; --bad:#b3261e; --radius:12px; }
:is(#stage, .product) { background:var(--surface); color:var(--text); font:16px/1.5 Inter, system-ui, sans-serif; }
:is(#stage, .product) section { padding:calc(24px + env(safe-area-inset-top)) 20px 24px; }
:is(#stage, .product) h1 { font-size:24px; line-height:1.25; font-weight:650; margin:0 0 16px; }
:is(#stage, .product) button { font:600 16px Inter, system-ui, sans-serif; min-height:48px; padding:0 20px; border:0; border-radius:var(--radius); background:var(--action); color:#fff; cursor:pointer; }
:is(#stage, .product) button.quiet { background:none; color:var(--action); padding:0; }
:is(#stage, .product) .order { display:flex; justify-content:space-between; align-items:center; gap:12px; width:100%; margin:0 0 10px; padding:14px 16px; border:1px solid var(--line); background:var(--surface); color:var(--text); text-align:left; font-weight:400; }
:is(#stage, .product) .order b { font-weight:600; }
:is(#stage, .product) input { font:inherit; width:100%; min-height:48px; padding:0 14px; border:1px solid #6b7280; border-radius:var(--radius); }
:is(#stage, .product) .error { color:var(--bad); min-height:24px; margin:6px 0 14px; }

/* ---- 2. the research workspace: leave as it is; --lab-accent may take the colour of the team ---- */
/* one typeface for everything: the one of the device, which knows its scripts; the language of the page chooses the forms for its own script */
:root{--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,system-ui,sans-serif}:root:lang(ja){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Hiragino Sans","Yu Gothic UI","Yu Gothic",Meiryo,"Noto Sans JP","Noto Sans CJK JP",system-ui,sans-serif}:root:lang(ko){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif}:root:lang(zh){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei UI","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC",system-ui,sans-serif}:root:lang(zh-TW),:root:lang(zh-Hant),:root:lang(zh-HK){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang TC","Microsoft JhengHei UI","Microsoft JhengHei","Noto Sans TC","Noto Sans CJK TC",system-ui,sans-serif}:root:lang(th){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Leelawadee UI",Thonburi,"Noto Sans Thai",system-ui,sans-serif}:root:lang(ar),:root:lang(fa),:root:lang(ur){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Geeza Pro","Noto Sans Arabic",Tahoma,system-ui,sans-serif}:root:lang(he){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Arial Hebrew","Noto Sans Hebrew",system-ui,sans-serif}:root:lang(hi),:root:lang(mr),:root:lang(ne){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Nirmala UI","Kohinoor Devanagari","Noto Sans Devanagari",system-ui,sans-serif}:root:is(:lang(th),:lang(ar),:lang(fa),:lang(ur),:lang(hi),:lang(mr),:lang(ne)) body{line-height:1.8}:root:is(:lang(ja),:lang(zh),:lang(ko)) body{line-height:1.7}:root:lang(ko) body{word-break:keep-all}
:root { --accent0:#1857c9; --lab-accent:var(--accent0); --ink:#19222c; --mute:#44515e; --rule:#e1e6eb; --bg:#f3f5f7; --edge:color-mix(in srgb,var(--lab-accent) 14%,#fff); --edge-line:color-mix(in srgb,var(--lab-accent) 34%,#fff); --on:color-mix(in srgb,var(--lab-accent) 50%,#0b1622); --wash:#f7f9fa; --paper:#fff; --field:#cdd5dc; --tint:color-mix(in srgb,var(--accent0) 8%,#fff); --seg:#e9edf1; --fill:var(--lab-accent); }
body[data-theme=dark] { --fill:color-mix(in srgb,var(--accent0) 80%,#fff); --lab-accent:color-mix(in srgb,var(--accent0) 45%,#fff); --paper:#161b21; --ink:#e7ebef; --mute:#bcc6cf; --rule:#2c3640; --bg:#0f1318; --edge:#2a343e; --edge-line:#4a5866; --on:color-mix(in srgb,var(--lab-accent) 30%,#fff); --wash:#1c232b; --field:#414d59; --tint:color-mix(in srgb,var(--lab-accent) 15%,var(--paper)); --seg:#0f1318; color-scheme:dark; }
body[data-theme=dark] .lab .seg [aria-pressed=true] { background:#3a4753; color:#fff; }
* { box-sizing:border-box; min-width:0; }
html, body { margin:0; height:100%; overflow:hidden; overscroll-behavior:none; -webkit-tap-highlight-color:transparent; }
body { background:var(--bg); color:var(--ink); font:14px/1.5 var(--sans); }
[hidden] { display:none !important; }
#app { display:grid; height:100%; grid-template:56px minmax(0,1fr) 34px / minmax(0,1fr); }
#bar { grid-column:1 / -1; display:flex; align-items:center; gap:8px; padding:0 24px; background:var(--edge); border-bottom:1px solid var(--edge-line); }
#bar .logo { display:flex; align-items:center; gap:12px; margin-inline-end:28px; font-size:14px; font-weight:600; white-space:nowrap; } .logo svg, .logo img { height:28px; width:auto; display:block; }
#foot { grid-column:1 / -1; grid-row:3; display:flex; align-items:center; gap:8px 28px; padding:0 24px; background:var(--edge); border-top:1px solid var(--edge-line); font-size:13px; color:var(--mute); white-space:nowrap; overflow-x:auto; scrollbar-width:none; } #foot span, .logo svg, #bar nav button { flex:none; } #foot b { font-weight:500; color:var(--ink); } #foot :last-child { margin-inline-start:auto; } #bar .seg { background:color-mix(in srgb,var(--paper) 65%,transparent); margin-inline-start:4px; } .seg svg { width:17px; height:17px; display:block; margin:auto; fill:none; stroke:currentColor; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round; } #bar nav { display:flex; height:100%; margin-inline-end:auto; overflow-x:auto; scrollbar-width:none; }
#bar nav button { border:0; border-radius:0; background:none; min-height:55px; padding:0 14px; color:var(--mute); font-weight:500; } #bar nav [aria-selected=true] { color:var(--ink); font-weight:600; box-shadow:inset 0 -2px 0 var(--lab-accent); }
.lab button { font:500 14px/1.2 var(--sans); min-height:36px; padding:0 12px; border:1px solid var(--field); border-radius:5px; background:var(--paper); color:var(--ink); cursor:pointer; }
.lab button:hover { background:var(--wash); } .lab button.main { background:var(--fill); border-color:var(--fill); color:#fff; font-weight:600; } .lab button.text { border-color:transparent; background:none; color:var(--mute); padding:0 6px; }
.lab button:disabled { opacity:.45; cursor:default; } .lab :focus-visible { outline:2px solid var(--lab-accent); outline-offset:2px; }
.seg { flex:none; display:flex; padding:3px; border-radius:6px; background:var(--seg); } .lab .seg button { flex:1; min-height:32px; border:0; background:none; border-radius:4px; color:var(--mute); padding:0 6px; white-space:nowrap; } .lab .seg [aria-pressed=true] { background:var(--paper); color:var(--ink); font-weight:600; box-shadow:0 1px 2px rgba(25,34,44,.18); }
#dock { overflow:auto; background:var(--paper); } .pane { padding:20px; } .pane h2 { font-size:14px; font-weight:600; margin:0 0 10px; } .pane > * + section { margin-top:22px; } .pane h3 { font-size:14px; font-weight:600; margin:0 0 8px; } .lab p { margin:0; } .mute { color:var(--mute); font-size:13px; }
.head { display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:14px; } .head h2 { margin:0; }
.task { border-top:1px solid var(--rule); } .task:last-of-type { border-bottom:1px solid var(--rule); } .lab .task > button { display:flex; align-items:center; gap:10px; width:100%; min-height:46px; padding:8px 0; border:0; background:none; text-align:start; } .task > button b { font-weight:600; } .mark { margin-inline-start:auto; font-size:13px; color:var(--mute); }
.task .in { padding:0 0 18px; } .say { font-size:15px; line-height:1.5; margin:2px 0 10px !important; padding-inline-start:12px; border-inline-start:2px solid var(--lab-accent); } .task .in button.main { width:100%; margin-top:14px; min-height:40px; }
.pane section section { margin-top:18px; }
.shotbox.flat { align-self:center; height:auto; padding:32px 0; } .shotbox.flat > div { border-radius:12px; } 
.live { display:flex; align-items:baseline; gap:10px; } .live b { font-size:28px; line-height:1.1; font-weight:600; font-variant-numeric:tabular-nums; } .counts { display:flex; gap:18px; margin-top:6px; } .counts b { font-weight:600; font-variant-numeric:tabular-nums; }
.lab textarea { width:100%; min-height:72px; padding:9px 11px; font:inherit; border:1px solid var(--field); border-radius:8px; resize:vertical; background:var(--paper); color:var(--ink); } .row { display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
#bench { position:relative; overflow:hidden; display:flex; align-items:center; justify-content:center; } #frame { position:relative; overflow:hidden; background:#fff; border-radius:18px; box-shadow:0 0 0 1px rgba(25,34,44,.1), 0 24px 60px -24px rgba(25,34,44,.35); } #stage, .product { overflow:auto; transform-origin:0 0; } #stage section[data-screen] { display:none; min-height:100%; } #stage section.on, .product section.on { display:block; }
#toast { position:absolute; left:50%; bottom:24px; transform:translateX(-50%); padding:10px 16px; border-radius:10px; background:#19222c; color:#fff; font:500 14px var(--sans); white-space:nowrap; display:none; z-index:5; }
#cue { position:absolute; right:16px; top:16px; z-index:8; display:flex; align-items:center; gap:14px; padding:10px 14px; border-radius:8px; background:var(--paper); box-shadow:0 0 0 1px var(--rule), 0 12px 32px -12px rgba(25,34,44,.4); font-size:13px; line-height:1.4; } [data-size=small] #cue { display:none; }
#corner { position:fixed; left:0; top:0; width:64px; height:64px; z-index:6; } #handle { position:fixed; z-index:7; right:0; top:50%; transform:translateY(-50%); writing-mode:vertical-rl; border-radius:10px 0 0 10px !important; min-height:120px !important; background:#19222c !important; color:#fff !important; border:0 !important; }
#demo { position:absolute; left:50%; bottom:14px; transform:translateX(-50%); z-index:8; display:flex; align-items:center; gap:10px; width:min(720px,calc(100% - 24px)); padding:8px 10px; border-radius:12px; background:var(--paper); box-shadow:0 0 0 1px var(--rule), 0 12px 32px -12px rgba(25,34,44,.4); } #demo p { flex:1; } .pointed { outline:3px solid #e08a00 !important; outline-offset:3px; }
.story { list-style:none; margin:0; padding:0; } .story button { display:block; width:100%; text-align:start; border:0; padding:9px 10px; line-height:1.45; } .story [aria-current] { background:var(--tint); font-weight:600; }
#page { grid-column:1 / -1; overflow:auto; background:var(--paper); } #page > div { max-width:1120px; margin:0 auto; padding:44px 32px 72px; } #page > div:empty { display:none; } #page .hero { max-width:none; padding:0; margin:0; border-bottom:1px solid var(--rule); } .hero > div { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,420px); gap:48px; align-items:center; max-width:1120px; margin:0 auto; padding:0 32px; min-height:340px; } .hero .words { padding:44px 0; } .hero h1 { font-size:26px !important; line-height:1.3 !important; } .shotbox { align-self:end; height:320px; overflow:hidden; display:flex; justify-content:center; } .shotbox > div { flex:none; border-radius:18px 18px 0 0; background:var(--paper); box-shadow:0 0 0 1px rgba(25,34,44,.1), 0 20px 50px -20px rgba(25,34,44,.4); overflow:hidden; pointer-events:none; margin-top:28px; } #page h1 { font-size:22px; line-height:1.25; font-weight:600; letter-spacing:-.01em; margin:0 0 8px; text-wrap:balance; } #page h2 { font-size:15px; font-weight:600; margin:36px 0 10px; } #page .lead { font-size:15px; color:var(--mute); max-width:64ch; }
.plan { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr)); gap:32px 56px; margin-top:32px; } .plan h2 { margin:0 0 6px !important; } .plan ul, .plan ol { margin:0; padding-inline-start:18px; } .plan li + li { margin-top:4px; } .plan .full { grid-column:1 / -1; } .ask { padding:20px 24px; border-radius:12px; background:var(--tint); } .ask p { font-size:15px; line-height:1.45; max-width:62ch; } .gap { color:#9a5b00; } body[data-theme=dark] .gap { color:#f0b45c; }
.lab table { width:100%; border-collapse:collapse; border:1px solid var(--rule); } .lab th { text-align:start; font-weight:600; font-size:13px; padding:10px 14px; background:var(--tint); border-inline-end:1px solid var(--rule); } .lab th::first-letter { text-transform:uppercase; } .lab td { padding:10px 14px; border-top:1px solid var(--rule); border-inline-end:1px solid var(--rule); vertical-align:top; font-variant-numeric:tabular-nums; } .lab tbody tr:nth-child(even) { background:var(--wash); } .wide { overflow-x:auto; }
.sum { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:24px 40px; margin:28px 0 8px; } .sum b.big { display:block; font-size:28px; line-height:1.15; font-weight:600; } .dots { display:flex; gap:5px; margin:10px 0 6px; } .dots i { width:14px; height:14px; border-radius:50%; border:2px solid var(--lab-accent); } .dots .done { background:var(--lab-accent); } .dots .helped { background:linear-gradient(90deg,var(--lab-accent) 50%,transparent 50%); } .dots .failed { border-color:#9aa5b0; }
#pad { height:160px; margin-top:12px; display:flex; align-items:center; justify-content:center; border-radius:12px; background:#19222c; color:#fff; font-size:16px; font-weight:500; touch-action:none; user-select:none; } #pad.good { background:#17694a; }
.checks { list-style:none; padding:0; margin:20px 0; } .checks li { padding:9px 0 9px 28px; border-top:1px solid var(--rule); position:relative; } .checks li::before { content:"✓"; position:absolute; left:4px; color:#2f9e6e; font-weight:700; } .checks .no::before { content:"✕"; color:#d64545; }
/* how the parts stand: wide = tasks, screen, controls; mid = screen and one column; small = one at a time */
[data-view=work][data-size=wide] #app { grid-template-columns:324px minmax(0,1fr) 280px; } [data-size=wide] #dock { display:contents; } [data-size=wide] .pane { overflow:auto; background:var(--paper); grid-row:2; } [data-size=wide] #left { grid-column:1; border-inline-end:1px solid var(--rule); } [data-size=wide] #right { grid-column:3; border-inline-start:1px solid var(--rule); } [data-size=wide] #bench { grid-column:2; grid-row:2; }
[data-view=work][data-size=mid] #app { grid-template-columns:minmax(0,1fr) 332px; } [data-size=mid] #dock { grid-column:2; grid-row:2; border-inline-start:1px solid var(--rule); } [data-size=mid] #bench { grid-column:1; grid-row:2; } [data-size=mid] #right, [data-size=small] #right { border-bottom:1px solid var(--rule); } [data-size=mid] #dock, [data-size=small] #dock { display:flex; flex-direction:column; }
[data-view=work][data-tall] #app { grid-template:56px calc((100vw - 48px) / var(--ratio) + 48px) minmax(0,1fr) auto / minmax(0,1fr); } [data-view=work][data-tall] #bench { grid-area:2 / 1; } [data-view=work][data-tall] #dock { grid-area:3 / 1; display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); border-inline-start:0; border-top:1px solid var(--rule); } [data-view=work][data-tall] #foot { grid-row:4; } [data-view=work][data-tall] #right { order:0; border-bottom:0; border-inline-start:1px solid var(--rule); }
[data-view=work][data-size=small] #bench { display:none; } [data-view=page] #bench, [data-view=page] #dock { display:none !important; } [data-view=person] #bar, [data-view=person] #foot, [data-view=person] #dock { display:none !important; } [data-view=person] #app { grid-template:minmax(0,1fr) / minmax(0,1fr); } [data-view=person] #bench { grid-area:1 / 1; }
[data-view=story][data-size=wide] #app, [data-view=story][data-size=mid] #app { grid-template-columns:320px minmax(0,1fr); } [data-view=story] #dock { display:block !important; grid-column:1; grid-row:2; border-inline-end:1px solid var(--rule); } [data-view=story] #bench { grid-column:2; grid-row:2; padding-bottom:76px; } [data-view=story] #right { display:none; } 
.remote #app { grid-template-columns:minmax(0,1fr) minmax(0,1fr) !important; } .remote #dock { display:contents !important; } .remote .pane { overflow:auto; background:var(--paper); grid-row:2; order:0 !important; border-bottom:0 !important; } .remote #right { border-inline-start:1px solid var(--rule); } .remote #bench { display:none !important; } .remote #left { grid-column:1; } .remote #right { grid-column:2; }
@media (pointer:coarse) { .lab button { min-height:44px; } .lab .seg button { min-height:40px; } }
@media (max-width:720px) { #bar { padding:0 10px; } #bar .logo span { display:none; } #bar .logo { margin-inline-end:4px; } #foot { gap:16px; padding:0 12px; } #page > div { padding:24px 16px 60px; } .hero > div { grid-template-columns:minmax(0,1fr); padding:0 16px; gap:0; } .hero .words { padding:28px 0; } .shotbox { display:none; } }
@media print { html, body { overflow:visible; height:auto; } #bar, .noprint { display:none !important; } #app { display:block; } }
.tongue,.lab .theme button{height:36px;border:1px solid transparent;border-radius:18px;color:var(--ink);background:none}.tongue:hover,.lab .theme button:hover{background:color-mix(in srgb,var(--paper) 70%,transparent);border-color:var(--edge-line)}.tongue{flex:none;position:relative;display:flex;align-items:center;font-size:14px}.tongue svg,.theme svg{width:18px;height:18px;flex:none;display:block;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.tongue svg{position:absolute;inset-inline-start:11px;pointer-events:none}.tongue::after{content:"";position:absolute;inset-inline-end:14px;width:6px;height:6px;border:solid currentColor;border-width:0 1.5px 1.5px 0;transform:translateY(-2px) rotate(45deg);pointer-events:none}.tongue select{appearance:none;-webkit-appearance:none;border:0;background:none;font:inherit;font-weight:500;color:inherit;height:34px;padding:0 30px;padding-inline-start:36px;border-radius:18px;cursor:pointer}.tongue option{background:var(--paper);color:var(--ink)}.theme{flex:none;display:flex}.lab .theme button{width:36px;padding:0;display:grid;place-items:center}.lab .theme [aria-pressed=true]{display:none} .lab .theme button { min-height:0; }
:root { --head:var(--sans); } #bar .logo { font:700 17px/1.3 var(--head); margin-inline-end:16px; padding-inline-end:24px; border-inline-end:1px solid var(--edge-line); height:32px; }
#bar nav button { font-size:14px; font-weight:400; } .hero h1 { font-size:30px !important; line-height:1.25 !important; font-weight:700 !important; font-family:var(--head); letter-spacing:0 !important; } #page h1 { font-size:26px; font-weight:700; font-family:var(--head); letter-spacing:0; } #page h2 { font-size:17px; font-weight:700; } .pane h2 { font-size:16px; font-weight:700; } .pane h3 { font-size:14px; font-weight:600; } #page p, #page li { font-size:15px; line-height:1.6; } #page .mute { font-size:13px; } .lab .live b, .lab .sum b.big { font-size:28px; font-weight:700; }
@media (max-width:720px) { .tongue{width:44px;height:44px}.tongue select{position:absolute;inset:0;width:100%;height:100%;padding:0;color:transparent}.tongue svg{position:static;margin:auto}.tongue::after{display:none}.lab .theme button{width:44px;height:44px} }
@media (max-height:500px) { #app { grid-template-rows:48px minmax(0,1fr) 26px; } #bar nav button { min-height:47px; } #bar .logo svg, #bar .logo img { height:26px; } }
@media (min-width:1800px) { #page > div, .hero > div { max-width:1360px; } }
@media (max-width:720px) { #bar .logo { border:0; padding:0; margin-inline-end:0; } }
.lab [data-a=csv]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 4h16v16H4zM4 10h16M10 10v10%22/%3E%3C/svg%3E")}.lab [data-a=json]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M12 3v12M7 10l5 5 5-5M4 20h16%22/%3E%3C/svg%3E")}.lab [data-a=copy]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Crect x=%228%22 y=%228%22 width=%2212%22 height=%2212%22 rx=%222%22/%3E%3Cpath d=%22M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3%22/%3E%3C/svg%3E")}.lab [data-a=clear]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v6M14 11v6%22/%3E%3C/svg%3E")}.lab [data-a=person]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Ccircle cx=%2210%22 cy=%228%22 r=%224%22/%3E%3Cpath d=%22M3 20c.6-4 3.4-6 7-6 1.600 0 3 .4 4.200 1.200M18 14v6M15 17h6%22/%3E%3C/svg%3E")}.lab [data-a=only]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5%22/%3E%3C/svg%3E")}.lab [data-a=second]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Crect x=%223%22 y=%227%22 width=%2213%22 height=%2213%22 rx=%221.500%22/%3E%3Cpath d=%22M8 4h13v13%22/%3E%3C/svg%3E")}.lab [data-a=enddemo]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M6 6l12 12M18 6L6 18%22/%3E%3C/svg%3E")}.lab [data-a=play]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M7 4.5v15l12-7.5z%22/%3E%3C/svg%3E")}.lab .main[data-a=begin]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M7 4.5v15l12-7.5z%22/%3E%3C/svg%3E")}.lab .main[data-a=begin].redo{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 12a8 8 0 1 0 2.5-5.8L4 8.5M4 4v4.5h4.5%22/%3E%3C/svg%3E")}.lab .main[data-a=tab]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M5 12h14M13 6l6 6-6 6%22/%3E%3C/svg%3E")}:is(.lab [data-a=csv],.lab [data-a=json],.lab [data-a=copy],.lab [data-a=clear],.lab [data-a=person],.lab [data-a=only],.lab [data-a=second],.lab [data-a=enddemo],.lab [data-a=play],.lab .main[data-a=begin],.lab .main[data-a=tab]){display:inline-flex;align-items:center;justify-content:center;gap:8px}:is(.lab [data-a=csv],.lab [data-a=json],.lab [data-a=copy],.lab [data-a=clear],.lab [data-a=person],.lab [data-a=only],.lab [data-a=second],.lab [data-a=enddemo],.lab [data-a=play],.lab .main[data-a=begin],.lab .main[data-a=tab])::before{content:"";flex:none;width:16px;height:16px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}[dir=rtl] .lab .main[data-a=tab]::before{transform:scaleX(-1)}
.lab td{overflow-wrap:break-word;hyphens:auto}#page #rows td,#page tr:has(~ #rows) th,#page .many th{padding:9px 10px}
@media(max-width:760px){.lab table.many,.lab table.many tbody,.lab table.many tr{display:block;border:0;min-width:0}.lab table.many thead{display:none}.lab table.many tr{border:1px solid var(--rule);border-radius:8px;padding:8px 14px;margin-bottom:10px}.lab table.many td{display:grid;grid-template-columns:minmax(90px,34%) minmax(0,1fr);gap:12px;padding:6px 0;border:0;white-space:normal;min-width:0;background:none}.lab table.many td::before{content:attr(data-h);color:var(--mute);font-size:13px}.lab table.many td:empty{display:none}}
#bar{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr)}#bar .logo{justify-self:start;margin:0;border:0;padding:0;max-width:100%;overflow:hidden}#bar .logo span{overflow:hidden;text-overflow:ellipsis}#bar .tools{justify-self:end;display:flex;align-items:center;gap:4px}#bar nav{margin:0}
@media(max-width:1180px){#bar .logo{font-size:15px}.tongue{width:40px;height:40px}.tongue select{position:absolute;inset:0;width:100%;height:100%;padding:0;color:transparent}.tongue svg{position:static;margin:auto}.tongue::after{display:none}}
@media(max-width:1060px){#bar{grid-template-columns:auto minmax(0,1fr) auto}#bar .logo span{display:none}#bar nav{justify-self:center;max-width:100%}}
@media(max-width:560px){#bar nav button{padding:0 10px}}
.lab [data-a=drop]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13%22/%3E%3C/svg%3E");min-height:32px;width:36px;padding:0;display:grid;place-items:center}.lab .out [data-a=drop]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3%22/%3E%3C/svg%3E");opacity:1}.lab [data-a=drop]::before{content:"";width:16px;height:16px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}.lab .out td:not(:last-child){opacity:.5;text-decoration:line-through}
#bar .logo,#bar nav button,#foot,#foot b,.tongue,.lab .theme button{color:var(--on)}#foot b{font-weight:600}#bar nav button{font-weight:500}#bar nav button:hover{background:color-mix(in srgb,var(--paper) 45%,transparent)}#bar nav [aria-selected=true]{color:var(--lab-accent);font-weight:700;box-shadow:inset 0 -3px 0 var(--lab-accent)}
#foot svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;vertical-align:-2px;margin-inline-end:6px}
.pane .steps{list-style:none;margin:0;padding:0;display:grid;gap:8px}.lab .steps .task,.lab .steps .task:last-of-type{border:1px solid var(--rule);border-radius:10px;background:var(--paper)}.lab .steps .task>button{padding:8px 12px;min-height:48px;border-radius:10px;gap:12px;line-height:1.35}.steps .task>button b{flex:none;width:32px;height:28px;border-radius:6px;display:grid;place-items:center;background:var(--seg);font-size:13px}
.lab .steps .on{border-color:var(--lab-accent);box-shadow:0 0 0 1px var(--lab-accent),0 10px 26px -16px var(--lab-accent);background:var(--tint)}.lab .steps .on>button{font-weight:700}.lab .steps .on>button:hover{background:none}.steps .on>button b{background:var(--fill);color:#fff}.steps .over:not(.on)>button b{background:color-mix(in srgb,#2f9e6e 22%,var(--paper));color:var(--ink)}.steps .in{padding:0 12px 14px}[data-size=wide] #left{padding:18px 14px}.steps .task>button>span:nth-child(2){flex:1;min-width:0}.steps .mark{margin:0;font-size:12px}.record .seg button{font-size:13px;padding:0 3px}.mark{white-space:nowrap}.going{color:var(--lab-accent);font-weight:600}.going::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:currentColor;margin-inline-end:6px}
.record{margin-top:16px;padding-top:14px;border-top:1px solid color-mix(in srgb,var(--lab-accent) 25%,var(--rule))}.record .counts{gap:4px 14px;flex-wrap:wrap}.record section{margin-top:16px!important}.on .seg{background:color-mix(in srgb,var(--lab-accent) 14%,var(--paper))}
#right{background:var(--wash)}[data-size=wide] #right{background:var(--wash)}#right>h2+.mute{margin:-4px 0 18px}
#bench{flex-direction:column;gap:0}#tools{display:flex;flex-wrap:wrap;align-items:center;gap:8px;width:100%;padding:0 20px;min-height:48px;flex:none;margin-bottom:auto}#tools[hidden]{display:none}#tools:not([hidden])+#frame{margin-bottom:auto}#tools>span:first-child{margin-inline-end:auto}#tools b{color:var(--ink);font-weight:600}#tools label{display:flex;align-items:center;gap:6px}#dock #tools{padding:12px 16px;background:var(--bg)}
.lab .planpage{padding-top:40px!important}.planpage>section{margin-top:56px}.planpage>section:first-child{margin-top:0}.lab #page .planpage h2,#page .planpage h2{font-size:22px;margin:0 0 18px}#page .planpage h3{font-size:16px;font-weight:700;margin:0 0 8px}
#page .planpage .ask{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px 48px;align-items:end;padding:30px 34px;border-radius:14px;background:var(--fill);color:#fff}#page .ask h2{font-size:14px;font-weight:600;margin:0 0 10px;opacity:.86}#page .ask p{font-size:21px;line-height:1.45;font-weight:600;max-width:40em}#page .ask .gap{color:#ffd9a0}#page .ask .by{font-size:13px;font-weight:400}.ask .by b{display:block;font-size:16px;margin-top:2px}
.goals{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:0 48px;align-items:start}.goals h2{grid-column:1/-1}.goals ol{list-style:none;counter-reset:q;margin:0;padding:0}#page .goals li{font-size:15px}#page .goals ol li{counter-increment:q;display:grid;grid-template-columns:44px minmax(0,1fr);padding:16px 0;border-top:1px solid var(--rule);font-size:17px;line-height:1.5}#page .goals ol li:first-child{border-top:0;padding-top:0}.goals ol li::before{content:counter(q);font:700 26px/1 var(--head);color:var(--lab-accent)}.goals aside{padding:22px 24px;border-radius:12px;background:var(--tint)}.goals aside ul{margin:0;padding-inline-start:18px}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 40px}.trio>div{position:relative;padding-top:52px}.trio>div::before{content:"";position:absolute;top:0;inset-inline-start:0;width:36px;height:36px;background:var(--lab-accent);-webkit-mask:var(--i) center/34px no-repeat;mask:var(--i) center/34px no-repeat}.trio .mute{margin-top:8px}.trio dl{margin:0}.trio dl div{display:grid;gap:0;padding:8px 0;border-top:1px solid var(--rule);font-size:14px}.trio dl div:first-child{border-top:0;padding-top:0}.trio dd{margin:0;color:var(--mute)}
.band{background:var(--wash);margin-inline:calc(50% - 50vw);padding:36px calc(50vw - 50%)}.path{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:24px 28px}.path li{position:relative;padding-top:50px}.path li b{position:absolute;top:0;inset-inline-start:0;min-width:38px;height:32px;padding:0 9px;display:grid;place-items:center;border-radius:8px;background:var(--fill);color:#fff;font-size:14px}.path li:not(:last-child)::after{content:"";position:absolute;top:15px;inset-inline:50px -18px;border-top:2px solid color-mix(in srgb,var(--lab-accent) 35%,var(--paper))}
.script{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr) minmax(0,1fr);gap:28px 40px;align-items:start}.script ul{margin:0;padding-inline-start:18px}.script blockquote{margin:0;padding:22px 26px;border-radius:12px;border:1px solid var(--rule);box-shadow:0 14px 34px -26px rgba(12,22,40,.6)}#page .script blockquote p{font-size:17px;line-height:1.55}
#page .cannot{padding:24px 28px;border-radius:12px;background:color-mix(in srgb,#e79a2b 13%,var(--paper))}#page .planpage .cannot h2{font-size:17px;margin-bottom:10px}.cannot ul{margin:0;padding-inline-start:18px;columns:2;column-gap:48px}.cannot li{break-inside:avoid}
@media(max-width:900px){.goals,.script,#page .planpage .ask{grid-template-columns:minmax(0,1fr)}.goals aside{margin-top:12px}.trio{grid-template-columns:minmax(0,1fr);gap:32px}.cannot ul{columns:1}.planpage>section{margin-top:40px}#page .planpage .ask{padding:22px 20px}#page .ask p{font-size:18px}}@media(max-width:640px){.path{grid-template-columns:minmax(0,1fr)}.path li{padding:0 0 0 52px;min-height:34px}.path li:not(:last-child)::after{display:none}}
.i-method{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.6%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 5h16v11H9l-5 4z%22/%3E%3Cpath d=%22M8 9h8M8 12h5%22/%3E%3C/svg%3E")}.i-people{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.6%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Ccircle cx=%229%22 cy=%228%22 r=%223.500%22/%3E%3Cpath d=%22M2.500 20c.5-4 3-6 6.500-6s6 2 6.500 6M16 5a3.500 3.500 0 0 1 0 6.500M18 14.500c2 .8 3.200 2.600 3.500 5.500%22/%3E%3C/svg%3E")}.i-measure{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.6%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 20V10M10 20V4M16 20v-7M21 20H3%22/%3E%3C/svg%3E")}
.lab .story button{display:grid;grid-template-columns:28px minmax(0,1fr);gap:12px;align-items:start;padding:10px 8px;font-weight:400;line-height:1.5;border-radius:8px;color:var(--ink);position:relative}.story i{font-style:normal;width:26px;height:26px;display:grid;place-items:center;border-radius:50%;font-size:12px;font-weight:600;background:var(--paper);border:1.5px solid var(--field);color:var(--mute);position:relative;z-index:1}.story li{position:relative}.story li:not(:last-child)::before{content:"";position:absolute;inset-inline-start:21px;top:30px;bottom:-14px;width:1.5px;background:var(--rule);z-index:1}.story b{display:block;font-weight:600}
.story .seen i{background:color-mix(in srgb,var(--lab-accent) 16%,var(--paper));border-color:transparent;color:var(--lab-accent)}.story .seen::before{background:color-mix(in srgb,var(--lab-accent) 45%,var(--paper))!important}.lab .story .seen button{color:var(--mute)}.lab .story [aria-current]{background:var(--tint);font-weight:500;font-size:15px}.story [aria-current] i{background:var(--fill);border-color:var(--fill);color:#fff}
.origin{margin-top:36px;border-top:1px solid var(--rule);padding-top:16px}.origin summary{cursor:pointer;font-size:15px;font-weight:600;width:max-content}.origin>p{margin:10px 0 14px!important;max-width:62ch}#page .origin ul{list-style:none;margin:0;padding:0;columns:2;column-gap:32px}.origin li{break-inside:avoid}.lab .origin button{width:100%;display:flex;justify-content:space-between;gap:16px;text-align:start;border:0;border-bottom:1px solid var(--rule);border-radius:0;background:none;padding:10px 4px;font-weight:400}@media(max-width:760px){#page .origin ul{columns:1}}
#page .methods .approach{font-size:17px;line-height:1.55;max-width:46em;margin:-6px 0 24px}.methods>ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.methods>ul>li{padding:20px 22px;border:1px solid var(--rule);border-radius:12px}.methods>ul>.main{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:0 40px;align-items:start;background:var(--tint);border-color:transparent}.methods .main .mute{grid-row:2}.methods .main dl{grid-column:2;grid-row:1/4}#page .planpage .methods .main h3{font-size:19px;line-height:1.35}#page .planpage .methods h3{margin-bottom:4px}.methods dl{margin:14px 0 0}.methods .main dl{margin:0;display:grid;grid-template-columns:1fr 1fr;gap:0 32px}.methods dl div+div{margin-top:12px}.methods .main dl div+div{margin-top:0}.methods dt{font-size:13px;font-weight:600;color:var(--lab-accent)}.methods dd{margin:2px 0 0;font-size:14px;line-height:1.55}.methods .not{margin-top:22px}.methods .not ul{margin:0;padding-inline-start:18px}.duo{grid-template-columns:repeat(2,minmax(0,1fr))}
@media(max-width:900px){.methods>ul,.methods>ul>.main,.methods .main dl,.duo{grid-template-columns:minmax(0,1fr)}.methods .main dl,.methods .main .mute{grid-column:1;grid-row:auto}.methods .main dl{margin-top:14px;gap:12px}}
:root{--mark-1:var(--fill);--mark-2:color-mix(in srgb,var(--fill) 48%,#7fe0ff);--mark-3:color-mix(in srgb,var(--fill) 78%,#04122a)}body[data-theme=dark]{--mark-1:color-mix(in srgb,var(--fill) 74%,#bfe4ff);--mark-2:color-mix(in srgb,var(--fill) 25%,#c9f0ff);--mark-3:color-mix(in srgb,var(--fill) 92%,#9fd0ff)}
.aloud{margin:4px 0 12px;padding:14px 16px 16px;border-radius:10px;background:color-mix(in srgb,var(--fill) 78%,#04122a);color:#fff}.pane .aloud h3{display:flex;align-items:center;gap:8px;margin:0 0 8px;font-size:13px;font-weight:600;color:#fff}.aloud h3::before,.eye::before{content:"";flex:none;width:18px;height:18px;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 9.500v5h3.500L13 19V5L7.500 9.500z%22/%3E%3Cpath d=%22M16.500 9a4.200 4.200 0 0 1 0 6M19 6.500a8 8 0 0 1 0 11%22/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 9.500v5h3.500L13 19V5L7.500 9.500z%22/%3E%3Cpath d=%22M16.500 9a4.200 4.200 0 0 1 0 6M19 6.500a8 8 0 0 1 0 11%22/%3E%3C/svg%3E") center/contain no-repeat}.lab .aloud p{font-size:18px;line-height:1.5;font-weight:600}
.lab .eye{position:relative;padding-inline-start:28px;font-size:14px;line-height:1.5}.lab .eye::before{position:absolute;inset-inline-start:2px;top:2px;-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12z%22/%3E%3Ccircle cx=%2212%22 cy=%2212%22 r=%222.800%22/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12z%22/%3E%3Ccircle cx=%2212%22 cy=%2212%22 r=%222.800%22/%3E%3C/svg%3E");color:var(--lab-accent)}.eye b{font-weight:600}.lab .task .in .main.redo{background:var(--paper);color:var(--ink);border-color:var(--field)}
#bar .names{display:grid;line-height:1.15}#bar .names strong{font:800 20px/1.15 var(--head);letter-spacing:0;overflow:hidden;text-overflow:ellipsis}#bar .names small{font:500 12.500px/1.3 var(--sans);opacity:.85;overflow:hidden;text-overflow:ellipsis}#bar .logo svg,#bar .logo img{height:32px}
#bar .logo{height:auto;align-items:center}#bar .names{padding-block:2px}.steps .on{--tint:color-mix(in srgb,var(--accent0) 7%,var(--paper))}@media(min-width:1181px){#bar .logo .names{display:flex;align-items:center}#bar .names small{font-size:14px;margin-inline-start:14px;padding-inline-start:14px;border-inline-start:1px solid color-mix(in srgb,currentColor 35%,transparent)}}
/* small windows: everything is still there, only arranged another way */
@media(max-width:1060px){#bar .logo .names{display:grid}#bar .names small{display:block}#bar .logo span{display:grid}}
#burger{display:none}
@media(max-width:860px){#app{grid-template-rows:56px minmax(0,1fr) auto}#bar{position:relative;z-index:20;grid-template-columns:44px minmax(0,1fr) auto!important;gap:0 6px;padding:0 10px}#burger{display:grid;place-items:center;width:44px;min-height:44px;padding:0;border:0;background:none;color:inherit}#burger svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}#bar nav{display:none}[data-menu] #bar nav{display:grid;position:absolute;inset-inline-start:0;top:100%;width:min(300px,100vw);height:auto;padding:8px 0;background:var(--paper);border-end-end-radius:10px;box-shadow:0 0 0 1px var(--rule),0 24px 48px -16px rgba(12,22,40,.45)}[data-menu] #bar nav button{height:auto;min-height:48px;padding:0 24px;text-align:start;border:0;border-inline-start:3px solid transparent;border-radius:0;color:var(--ink);box-shadow:none}[data-menu] #bar nav button::after{display:none}[data-menu] #bar nav [aria-selected=true]{border-inline-start-color:var(--lab-accent);background:var(--tint);color:var(--lab-accent);font-weight:700}}
@media(max-width:1180px){#foot{flex-wrap:wrap;white-space:normal;gap:0 16px;padding-block:6px;overflow:visible;font-size:12px;line-height:1.55}#app{grid-template-rows:56px minmax(0,1fr) auto}}
@media(max-width:720px){.shotbox{display:flex!important;align-self:center;height:auto;padding:0 0 28px;max-width:100%;overflow:hidden}}
@media(max-height:500px){#bar{padding-top:0}#bar .names small{display:inline}#foot{padding-block:2px}}
[data-view=story][data-size=small] #app{grid-template:auto minmax(0,1fr) minmax(0,.8fr) auto / minmax(0,1fr)!important}[data-view=story][data-size=small] #bench{display:flex!important;grid-area:2 / 1}[data-view=story][data-size=small] #dock{display:block!important;grid-area:3 / 1;border:0;border-top:1px solid var(--rule)}[data-view=story][data-size=small] #foot{grid-row:4}
/* devices: the same text as in device-frames.html */
.device{--rim:#8d96a3;--rim2:#4d5561;--glass:#0b0d11;--bar:#fff;--bar-ink:#1b222b;display:block;position:relative;width:fit-content;max-width:100%;margin-inline:auto;padding:20px}.device .screen{display:block;position:relative;background:var(--bar)}.device .screen img{display:block}.device .edge{position:absolute;inset:0;container-type:inline-size;pointer-events:none;z-index:3}.device .edge>span{position:absolute;box-sizing:border-box}.device .edge>span::before,.device .edge>span::after{content:"";position:absolute}.device .strip{display:none;position:relative;background:var(--bar);color:var(--bar-ink)}.device .strip::before,.device .strip::after{content:"";position:absolute}
.device:is(.phone,.tablet) .strip{display:block}.device.full .strip{display:none!important}.device.phone .strip{aspect-ratio:390/44}.device.tablet .strip{aspect-ratio:820/26}.device:is(.phone,.tablet) .strip::after{inset:0;background:currentColor;-webkit-mask:var(--status) center/100% 100% no-repeat;mask:var(--status) center/100% 100% no-repeat}
.device.phone{--status:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 390 44'%3E%3Ctext x='36' y='28' font-family='system-ui,sans-serif' font-size='15' font-weight='600'%3E10:24%3C/text%3E%3Cpath d='M292 27h3v-4h-3zm5 0h3v-7h-3zm5 0h3V17h-3zm5 0h3V14h-3z'/%3E%3Cpath d='M318 18.500a11 11 0 0 1 15 0M321 22a6.500 6.500 0 0 1 9 0' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round'/%3E%3Ccircle cx='325.500' cy='25.500' r='1.700'/%3E%3Crect x='341' y='14.500' width='23' height='12' rx='3.500' fill='none' stroke='%23000' stroke-width='1.300'/%3E%3Crect x='343.200' y='16.700' width='15' height='7.600' rx='1.700'/%3E%3Cpath d='M366 18.500v4q2-.6 2-2t-2-2z'/%3E%3C/svg%3E")}
.device.tablet{--status:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 820 26'%3E%3Ctext x='22' y='18' font-family='system-ui,sans-serif' font-size='13' font-weight='600'%3E10:24%3C/text%3E%3Cpath d='M734 17.500a8 8 0 0 1 11.500 0M730.500 13.500a13 13 0 0 1 18.500 0' transform='translate(0 -3)' fill='none' stroke='%23000' stroke-width='1.800' stroke-linecap='round'/%3E%3Ccircle cx='739.800' cy='17.500' r='1.500'/%3E%3Crect x='764' y='7.500' width='22' height='11' rx='3' fill='none' stroke='%23000' stroke-width='1.200'/%3E%3Crect x='766' y='9.500' width='15' height='7' rx='1.500'/%3E%3C/svg%3E")}
.device.phone .strip:not(.end)::before{z-index:1;left:50%;top:27%;height:46%;aspect-ratio:1;border-radius:50%;transform:translateX(-50%);background:radial-gradient(circle at 42% 40%,#33465f 0 16%,#0a0d12 40%);box-shadow:0 0 0 1px rgba(0,0,0,.35)}.device:is(.phone,.tablet) .strip.end::after{inset:auto;left:33%;width:34%;top:42%;height:22%;border-radius:9px;-webkit-mask:none;mask:none}.device.phone .strip.end{aspect-ratio:390/24}.device.tablet .strip.end{aspect-ratio:820/20}
.device.phone .edge>span{inset:-3.9cqw;border:3.9cqw solid var(--glass);border-radius:13cqw;box-shadow:inset 0 0 0 .3cqw #23272e,0 0 0 .55cqw var(--rim2),0 0 0 1.05cqw var(--rim),0 0 0 1.25cqw #59616d,0 7cqw 12cqw -5cqw rgba(12,22,40,.5)}.device.phone .edge>span::after{z-index:-1;inset:-3.9cqw -5.9cqw;background:linear-gradient(var(--rim2),var(--rim)) 0 28%/1.1cqw 12cqw no-repeat,linear-gradient(var(--rim2),var(--rim)) 0 38%/1.1cqw 12cqw no-repeat,linear-gradient(var(--rim2),var(--rim)) 100% 33%/1.1cqw 18cqw no-repeat;border-radius:.6cqw}
.device.tablet .edge>span{inset:-3.4cqw;border:3.4cqw solid var(--glass);border-radius:6cqw;box-shadow:inset 0 0 0 .15cqw #23272e,0 0 0 .3cqw var(--rim2),0 0 0 .65cqw var(--rim),0 0 0 .75cqw #59616d,0 4cqw 8cqw -4cqw rgba(12,22,40,.5)}.device.tablet .edge>span::before{left:50%;top:-2.2cqw;width:1cqw;height:1cqw;margin-left:-.5cqw;border-radius:50%;background:radial-gradient(circle at 42% 40%,#3a4f6c 0 22%,#151a21 55%)}
.device.laptop{padding:14px 9% 5%}.device.laptop .edge>span{inset:-1.5cqw -1.3cqw -1.7cqw;border:solid var(--glass);border-width:1.5cqw 1.3cqw 1.7cqw;border-radius:2.2cqw 2.2cqw .4cqw .4cqw;box-shadow:0 0 0 .14cqw var(--rim2),0 0 0 .34cqw var(--rim)}.device.laptop .edge>span::before{left:-9cqw;right:-9cqw;bottom:-4.2cqw;height:2.3cqw;border-radius:.3cqw .3cqw 2.2cqw 2.2cqw/.3cqw .3cqw 1.7cqw 1.7cqw;background:radial-gradient(ellipse 7.5cqw .9cqw at 50% 0,#7d8793 96%,transparent),linear-gradient(#eef1f4,#c3cad2 32%,#a3acb7 60%,#6c7683);box-shadow:0 1.6cqw 2.4cqw -.9cqw rgba(12,22,40,.5)}.device.laptop .edge>span::after{left:50%;top:-1.05cqw;width:.6cqw;height:.6cqw;margin-left:-.3cqw;border-radius:50%;background:radial-gradient(circle at 42% 40%,#46607f 0 25%,#171c23 60%)}
.device.monitor{padding:12px 12px 17%}.device.monitor .edge>span{inset:-1cqw -1cqw -1.8cqw;border:solid var(--glass);border-width:1cqw 1cqw 1.8cqw;border-radius:1cqw;box-shadow:0 0 0 .25cqw var(--rim2)}.device.monitor .edge>span::before{z-index:-1;left:42%;right:42%;bottom:-11.6cqw;height:10cqw;background:linear-gradient(#5c6570,#aab2bc 24%,#d5dae0)}.device.monitor .edge>span::after{left:33%;right:33%;bottom:-12.6cqw;height:1.3cqw;border-radius:.8cqw .8cqw .2cqw .2cqw;background:linear-gradient(#e6eaee,#98a2ad);box-shadow:0 1.4cqw 2.4cqw -.4cqw rgba(12,22,40,.45)}
.device.browser{padding:4px 4px 22px}.device.browser .screen{padding:0;border-radius:0 0 9px 9px}.device.browser .strip:not(.end){display:block;height:40px;border-radius:10px 10px 0 0;background:#e4e8ed}.device.browser .strip::before{inset:0;background:radial-gradient(circle at 20px 20px,#ec6a5e 5px,transparent 5.6px),radial-gradient(circle at 37px 20px,#f0b23f 5px,transparent 5.6px),radial-gradient(circle at 54px 20px,#5dbb55 5px,transparent 5.6px)}.device.browser .strip::after{inset:7px 14px 7px 78px;border-radius:13px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='150' height='26' fill='none' stroke='%236b7683' stroke-width='1.500'%3E%3Crect x='13' y='11.500' width='9' height='7' rx='1.500'/%3E%3Cpath d='M15 11.500V9.700a2.500 2.500 0 0 1 5 0v1.800'/%3E%3Cpath d='M32 13.500h96' stroke='%23c3cad2' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E") left center no-repeat #fff}.device.browser .edge>span{inset:0;border-radius:10px;box-shadow:0 0 0 1px rgba(25,34,44,.2),0 22px 44px -20px rgba(12,22,40,.45)}
.device:is(.display,.laptop,.monitor) .screen{background:var(--glass)}.device.display .edge>span{inset:-1.5cqw;border:1.5cqw solid var(--glass);border-radius:2.6cqw;box-shadow:inset 0 0 0 .1cqw #2a3038,inset 0 .5cqw .5cqw -.3cqw rgba(255,255,255,.16),0 0 0 .16cqw #343b45,0 0 0 .42cqw var(--rim),0 0 0 .55cqw #59616d,0 3cqw 6cqw -2.4cqw rgba(12,22,40,.6)}.device.display .edge>span::before{inset:-1.5cqw;border-radius:2.6cqw;border:1.5cqw solid transparent;background:linear-gradient(112deg,rgba(255,255,255,.13),transparent 24%) border-box;-webkit-mask:linear-gradient(#000 0 0) padding-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) padding-box exclude,linear-gradient(#000 0 0)}
[data-theme=dark] .device{--rim:#77818e;--rim2:#3b434d}@media print{.device *{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
/* end of devices */
#case.bare,#case.bare .screen{display:contents}#case.bare .strip,#case.bare .edge{display:none}#case.device{padding:0;flex:none;max-width:none}#handle{display:inline-flex!important;align-items:center;gap:8px;padding:14px 9px!important;background:var(--fill)!important;font-weight:600!important;box-shadow:0 0 0 2px #fff,0 8px 24px rgba(0,0,0,.4)!important}#handle[hidden]{display:none!important}#handle svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}#leave button{pointer-events:auto}#leave{pointer-events:none;position:fixed;z-index:30;top:14px;left:50%;transform:translateX(-50%);width:min(640px,calc(100vw - 28px));display:flex;align-items:center;gap:16px;padding:12px 12px 12px 18px;border-radius:10px;background:var(--paper);color:var(--ink);box-shadow:0 0 0 1px var(--rule),0 18px 48px -12px rgba(0,0,0,.6);font-size:14px;line-height:1.45}#leave[hidden]{display:none}#leave p{flex:1}#leave button{flex:none;min-height:44px}@media(max-width:520px){#leave{flex-direction:column;align-items:stretch;padding:14px}}#frame,#peek .screen>div{direction:ltr}[dir=rtl] :is(#stage,.product){direction:rtl}@media(max-width:420px){#bar .names strong{font-size:16px;white-space:normal;line-height:1.15}#bar .names small{font-size:12px;white-space:normal;line-height:1.2}#bar .logo svg,#bar .logo img{height:28px}#bar .tools{gap:0}}#case.device #frame{border-radius:0;box-shadow:none}#bench #tools:not([hidden]){margin-bottom:0}#tools:not([hidden])+#case,#tools:not([hidden])+#case.bare #frame{margin-block:auto}[data-view=story][data-size=small] #app{grid-template-rows:56px minmax(0,1fr) minmax(0,.8fr) auto!important}#peek>.device{padding:0;max-width:none}.shotbox{align-self:center!important;height:auto!important;overflow:visible!important;padding:32px 0 44px!important}#page .shotbox>div{margin:0;border-radius:0;box-shadow:none;background:none;overflow:visible}#demo{flex-wrap:wrap}@media(max-width:720px){#page .shotbox{padding:4px 0 44px!important}#demo p{order:-1;flex:1 0 100%}#demo .mute{flex:1}}
</style>
</head>
<body data-view="page" data-size="wide">
<div id="app">
<header id="bar" class="lab"></header>
<div id="dock"><aside id="left" class="pane lab"></aside><aside id="right" class="pane lab"></aside></div>
<div id="bench"><div id="tools" class="lab" hidden></div><div id="case" class="bare"><div class="screen"><span class="strip"></span><div id="frame"><div id="stage">

<!-- ---- 3. the screens: replace. data-from names the frame of the design ---- -->
<section data-screen="orders" data-from="Orders (invented)">
  <h1 data-t="orders">Your orders</h1>
  <button class="order" data-go="order" data-name="order-kettle"><span><b data-t="kettle">Kettle, steel</b><br><span data-t="came">Arrived 4 March</span></span><span>48.00</span></button>
  <button class="order" data-go="other" data-name="order-lamp"><span><b data-t="lamp">Desk lamp</b><br><span data-t="way">On its way</span></span><span>35.50</span></button>
  <p><button class="quiet" data-out data-name="help" data-t="help">Help</button></p>
</section>
<section data-screen="order" data-from="Order (invented)">
  <button class="quiet" data-go="orders" data-name="back" data-t="back">Back</button>
  <h1 data-t="kettle">Kettle, steel</h1><p data-t="paid">48.00, paid by card</p>
  <button data-go="reason" data-name="start-refund" data-t="send">Send it back</button>
</section>
<section data-screen="other" data-from="assumption">
  <button class="quiet" data-go="orders" data-name="back" data-t="back">Back</button>
  <h1 data-t="lamp">Desk lamp</h1><p data-t="wait">It can be sent back once it has arrived.</p>
</section>
<section data-screen="reason" data-from="Reason (invented)">
  <button class="quiet" data-go="order" data-name="back" data-t="back">Back</button>
  <h1 data-t="why">Why are you sending it back?</h1>
  <label for="reason" data-t="reason">Reason</label><input id="reason" name="reason" autocomplete="off">
  <p class="error" id="reason-error" role="alert"></p>
  <button id="send" data-name="send-refund" data-t="request">Send request</button>
</section>
<section data-screen="done" data-from="Done (invented)">
  <h1 data-t="sent">Request sent</h1><p data-t="answer">We answer within 2 working days.</p>
  <button data-go="orders" data-name="to-orders" data-t="toorders">To your orders</button>
</section>
<section data-screen="offline" data-from="assumption">
  <h1 data-t="off">No connection</h1><p data-t="offtext">Nothing was sent. Your reason is kept.</p>
  <button data-go="reason" data-name="retry" data-t="again">Try again</button>
</section>
</div><div id="toast" role="status"></div></div><span class="strip end"></span><span class="edge"><span></span></span></div></div><div id="cue" class="lab" role="status" hidden></div><div id="demo" class="lab" hidden></div><div id="leave" class="lab" role="status" hidden></div></div>
<main id="page" class="lab"></main>
<footer id="foot"></footer>
</div>
<div id="corner" aria-hidden="true"></div>
<div class="lab"><button id="handle" hidden></button></div>

<script>
{
/* ---- 4. what this study is about: replace. A text is a string, or one for each language: {en: '...', fr: '...'} ---- */
const STUDY = {
  name: 'Refund an order', build: 'refund-a, 2026-01-15', first: 'orders',
  author: 'Mai Keller (invented)', version: '1.0', released: '2026-01-15',      // released: the day of this version
  company: 'Orderly (invented)', department: 'Product Design', classification: '',        // how it may be passed on; empty: Confidential. All stand in the footer
  logo: '',                               // a data: address of the team's logo; empty: a mark from the initials of the author
  frame: [390, 780],                      // size of the device in CSS pixels; null: fills the room there is
  device: 'phone',                        // drawn around the screen: phone, tablet, laptop, monitor, browser, display (built in: a vehicle, a kiosk); '': none
  languages: ['en', 'fr'],                // language of the team and English; one entry: no switch
  // why there is a study at all. What nobody has decided stays empty: the page and the check say so
  plan: {
    topic: 'Sending one article back in the shop app',
    why: 'One refund in three ends in a call. Before the page is built we want to know whether people find the way alone.',
    decision: 'Build this flow as it is, change the start, or go back to one form for all orders.', decider: 'Product lead, after the sessions',
    questions: ['Do people find where a refund begins, without help?', 'Do they notice when nothing was sent?'],
    expect: ['Most people open the order first. If they go to Help, the start is in the wrong place.'],
    // named as the trade names them, each with its reason for this very topic. The first one is the main one; several that go together stand on this one page
    approach: ['Formative, mixed-methods study', 'The page is not built yet: the aim is to find what stops people and why, not to give it a mark.'],
    methods: [
      { term: 'Moderated usability testing, concurrent think-aloud', name: 'One person at a time, speaking while doing', why: 'People leave the page without a word. Only watching and listening shows what they looked for.', gives: 'Where they stop and why. Speaking slows people down, so time is not used to compare speed.' },
      { term: 'Behavioural logging', name: 'Actions recorded by this page', why: 'Wrong taps are too quick to note by eye.', gives: 'Way, taps, errors, time for each task.' },
      { term: 'Single Ease Question (SEQ)', name: 'One question on ease, 1 to 7', why: 'Asked right after a task, while the impression is fresh.', gives: 'Which task feels harder. With few people it supports a finding and proves none.' },
      { term: 'Post-test interview', name: 'Short talk at the end', why: 'What people expect afterwards cannot be seen in the tasks.', gives: 'Expectations in their words.' }
    ],
    notChosen: [['Survey', 'shows that people stop, not why'], ['A/B test', 'needs a live page and many visitors']],
    people: 'People who bought online in the last 6 months, half of them over 55', count: 6, setup: 'Quiet room, phone, 20 minutes each, screen recorded after a yes',
    measures: [['Done without help', 'T1: 5 of 6 or more'], ['Notices that nothing was sent', 'T2: all 6'], ['Ease, 1 to 7, asked after each task', 'median 5 or more']],
    welcome: 'Thank you for coming. We test the page, not you. Please say aloud what you think. You can stop at any time.',
    before: ['Yes to taking part and to the recording', 'Phone on the table, notifications off', 'Nothing on the screen from the person before'],
    close: ['What was the hardest moment?', 'What did you expect that was not there?'],
    limits: ['Six people show problems, not how frequent they are.', 'Prices and orders are invented, so nobody loses money here.']
  },
  // the words are read aloud. success: the screen, or a function
  tasks: [
    { id: 'T1', name: 'Send the kettle back', start: 'orders', success: 'done', limit: 180, say: 'The kettle you bought does not work. Please do what you would do now.', watch: 'Do they open the order, or look for Help first?' },
    { id: 'T2', name: 'Finish without a connection', start: 'reason', before: () => { state.net = 'off'; }, success: 'done', limit: 120, say: 'You are on this page. Please send your request.', watch: 'Do they notice that nothing was sent?' }
  ],
  // what can be changed around the person: each shows which value holds now, and says what will be seen
  situations: [
    { name: 'Connection', values: ['On', 'Off'], get: () => state.net === 'off' ? 'Off' : 'On', set: v => { state.net = v.toLowerCase(); }, see: () => state.net === 'off' ? 'The next request is not sent, and the page says so. It comes back by itself after that.' : 'Requests go out. Choose Off, then let the person send.' }
  ],
  // a demonstration that works every time: go to a screen, say something, point at a control by its name
  demo: [
    { go: 'orders', say: 'Two orders. The broken kettle is the first.', point: 'order-kettle' },
    { go: 'order', say: 'One main action: send it back.', point: 'start-refund' },
    { go: 'reason', say: 'One question, nothing else.', point: 'send-refund' },
    { go: 'offline', say: 'Without a connection people see that nothing was sent.', point: 'retry' },
    { go: 'done', say: 'Sent, and when an answer comes.' }
  ],
  faked: ['Orders, prices and answers are invented.', 'Nothing is sent anywhere.', 'Help is out of scope and says so.']
};
const WORDS = { fr: { orders: 'Vos commandes', kettle: 'Bouilloire en acier', came: 'Arrivée le 4 mars', lamp: 'Lampe de bureau', way: 'En route', help: 'Aide', back: 'Retour', paid: '48,00, payé par carte', send: 'Renvoyer', wait: 'Vous pourrez la renvoyer après son arrivée.', why: 'Pourquoi la renvoyez-vous ?', reason: 'Raison', request: 'Envoyer la demande', sent: 'Demande envoyée', answer: 'Réponse sous 2 jours ouvrés.', toorders: 'Vers vos commandes', off: 'Pas de connexion', offtext: 'Rien n’a été envoyé. Votre raison est gardée.', again: 'Réessayer', missing: 'Dites-nous pourquoi', out: 'Ne fait pas partie de ce test' } };
let state = { net: 'on' };

/* ---- 5. how the screens behave: replace ---- */
const productScript = () => {
  $('send').addEventListener('click', () => {
    if (!$('reason').value.trim()) { $('reason-error').textContent = tr('missing', 'Tell us why'); rec('error', 'reason empty'); return; }
    $('reason-error').textContent = '';
    if (state.net === 'off') { state.net = 'on'; go('offline'); } else go('done');
  });
};
const productReset = () => { $('reason').value = ''; $('reason-error').textContent = ''; };
// screens drawn by a script (a map, a climate slider): productDraw(name) gives the HTML of a screen, productShow(name) wires it. Controls carry data-act
const productDraw = null, productShow = null;
const productColumns = [];   // more columns in the results: [['Fingers', r => r.data && r.data.fingers]]

/* ---- 6. the instruments: leave as they are. Another language: add its words to UI ---- */
const UI = {
  en: { whythis: 'Why for this topic', gives: 'What it tells us', notchosen: 'Considered and not chosen', maphint: 'For whoever has to find out why a screen looks as it does: each one with the frame of the design it was built from. Press one to see it.', assumed: 'not in the design, an assumption', context: 'Situation', contexthint: 'What happens around the person. It holds for every task.', goals: 'What we want to find out', how: 'How we go about it', script: 'The session from beginning to end', first: 'Before', company: 'Company', department: 'Department', released: 'Released', confidential: 'Confidential', drop: 'Leave out', keepin: 'Count again', counted: 'Counted', yes: 'yes', no: 'no', dropped: 'left out: greyed, not in the figures, marked in the file', menu: 'Menu', plan: 'Plan', session: 'Session', results: 'Results', demo: 'Demo', check: 'Check', about: 'About', tasks: 'Tasks', next: 'Next person', start: 'Start task', restart: 'Start again', read: 'Read aloud', watch: 'Watch', person: 'Person', give: 'Show only the screen', second: 'Second window', controls: 'Controls', handle: 'Show the button "Back" on the screen', goback: 'Back to the controls', backhint: 'Only the screen is shown now, for the person. Back: the button at the right edge, or Escape. On a touch screen: three quick taps in the top left corner.', situations: 'Situation', now: 'Screen now', running: 'running', reached: 'reached', idle: 'Choose a task and press Start.', taps: 'taps', outside: 'out of scope or empty', errors: 'errors', result: 'Result', done: 'Alone', helped: 'With help', failed: 'Not done', ease: 'How easy was it?', hard: 'very hard', easy: 'very easy', note: 'Note', notehint: 'What you saw. No names.', save: 'Save note', limit: 'time is up', open: 'open', none: 'No results yet', nonetext: 'They stay on this device and hold no names and no typed text.', task: 'Task', time: 'Time', median: 'median', easeshort: 'Ease', way: 'Way', csv: 'Table (CSV)', json: 'Everything (JSON)', copy: 'Copy table', clear: 'Delete all', sure: 'Press again to delete', copied: 'Copied.', of: 'of', alone: 'alone', target: 'Aim', play: 'Start the demo', story: 'The story', back: 'Back', on: 'Next', end: 'End', ready: 'Ready for a session', fix: 'Put right before a session', device: 'This device', map: 'Screens and where they come from', faked: 'What is simulated', build: 'Build', noproduct: 'A prototype for a study, not product code.', topic: 'Topic', why: 'Why this study', decision: 'What will be decided', decider: 'By', questions: 'Research questions', expect: 'What we expect', method: 'Method', people: 'Who takes part', setup: 'Setting', measures: 'What we measure', welcome: 'Before the first task', close: 'After the last task', limits: 'What this cannot show', missing: 'Not decided yet', author: 'Author', version: 'Version', created: 'Created', changed: 'Changed', look: 'Appearance', light: 'Light', dark: 'Dark', signals: 'Sound and touch', sound: 'Sound', haptic: 'Vibration', isOn: 'on', isOff: 'off', listen: 'Play', nofeel: 'This device does not vibrate. The pattern is shown, not felt.', settings: 'Settings', try: 'Try the fingers', put: 'Fingers to put here:', most: 'Most fingers at once:', count: 'number of people', begin: 'Go to the session', tasklist: 'Tasks and when they are done', persons: 'people' },
  fr: { whythis: 'Pourquoi pour ce sujet', gives: 'Ce qu’elle apporte', notchosen: 'Envisagé et écarté', maphint: 'Pour savoir d’où vient un écran : chacun avec le cadre du design dont il est tiré. Appuyez pour le voir.', assumed: 'absent du design, une hypothèse', context: 'Situation', contexthint: 'Ce qui se passe autour de la personne. Vaut pour chaque tâche.', goals: 'Ce que nous voulons savoir', how: 'Comment nous procédons', script: 'La séance du début à la fin', first: 'Avant', company: 'Entreprise', department: 'Service', released: 'Publié le', confidential: 'Confidentiel', drop: 'Écarter', keepin: 'Reprendre', counted: 'Compté', yes: 'oui', no: 'non', dropped: 'écartés : en gris, hors des chiffres, signalés dans le fichier', menu: 'Menu', plan: 'Plan', session: 'Séance', results: 'Résultats', demo: 'Démo', check: 'Contrôle', about: 'À propos', tasks: 'Tâches', next: 'Personne suivante', start: 'Commencer', restart: 'Recommencer', read: 'À lire', watch: 'Observer', person: 'Personne', give: 'Écran seul', second: 'Autre fenêtre', controls: 'Commandes', handle: 'Montrer le bouton « Retour » sur l’écran', goback: 'Retour aux commandes', backhint: 'Seul l’écran est affiché, pour la personne. Retour : le bouton au bord droit, ou Échap. Sur un écran tactile : trois touches rapides dans le coin en haut à gauche.', situations: 'Situation', now: 'Écran actuel', running: 'en cours', reached: 'atteint', idle: 'Choisissez une tâche, puis Commencer.', taps: 'touches', outside: 'hors sujet ou vides', errors: 'erreurs', result: 'Résultat', done: 'Seul', helped: 'Avec aide', failed: 'Pas réussi', ease: 'Était-ce facile ?', hard: 'très difficile', easy: 'très facile', note: 'Note', notehint: 'Ce que vous avez vu. Pas de noms.', save: 'Garder la note', limit: 'temps écoulé', open: 'ouvert', none: 'Pas encore de résultats', nonetext: 'Ils restent sur cet appareil, sans noms ni textes saisis.', task: 'Tâche', time: 'Temps', median: 'médiane', easeshort: 'Facilité', way: 'Chemin', csv: 'Tableau (CSV)', json: 'Tout (JSON)', copy: 'Copier le tableau', clear: 'Tout effacer', sure: 'Appuyer encore pour effacer', copied: 'Copié.', of: 'sur', alone: 'seuls', target: 'But', play: 'Lancer la démo', story: 'L’histoire', back: 'Retour', on: 'Suite', end: 'Fin', ready: 'Prêt pour une séance', fix: 'À corriger avant une séance', device: 'Cet appareil', map: 'Écrans et leur origine', faked: 'Ce qui est simulé', build: 'Version', noproduct: 'Un prototype pour une étude, pas du code de produit.', topic: 'Sujet', why: 'Pourquoi cette étude', decision: 'Ce qui sera décidé', decider: 'Par', questions: 'Questions de recherche', expect: 'Ce que nous attendons', method: 'Méthode', people: 'Participants', setup: 'Cadre', measures: 'Ce que nous mesurons', welcome: 'Avant la première tâche', close: 'Après la dernière tâche', limits: 'Ce que l’étude ne montre pas', missing: 'Pas encore décidé', author: 'Auteur', version: 'Version', created: 'Créé le', changed: 'Modifié le', look: 'Apparence', light: 'Clair', dark: 'Sombre', signals: 'Sons et vibrations', sound: 'Son', haptic: 'Vibration', isOn: 'oui', isOff: 'non', listen: 'Écouter', nofeel: 'Cet appareil ne vibre pas. Le motif est montré, pas ressenti.', settings: 'Réglages', try: 'Essayer les doigts', put: 'Doigts à poser ici :', most: 'Doigts en même temps :', count: 'nombre de personnes', checks: { 'The plan says why, for whom, how, and what is decided': 'Le plan dit pourquoi, avec qui, comment et ce qui sera décidé', 'The footer names company, department, author, version and its day': 'Le pied de page nomme entreprise, service, auteur, version et sa date', 'Every word of the workspace in every language': 'Chaque mot de l’espace de travail dans chaque langue', 'Every way leads to a screen': 'Chaque chemin mène à un écran', 'No dead control': 'Aucune commande sans effet', 'Every task has its start and its end': 'Chaque tâche a un début et une fin', 'The demo finds its screens and controls': 'La démo trouve ses écrans et commandes', 'Every situation shows its value and says what will be seen': 'Chaque situation montre sa valeur et ce qu’on verra', 'No placeholder text': 'Aucun texte provisoire', 'Every sound and vibration is used, has a meaning and is also seen': 'Chaque son et vibration sert, a un sens et se voit aussi', 'Loads nothing from the network': 'Ne charge rien du réseau', 'Every text of the screens in every language': 'Chaque texte des écrans dans chaque langue', 'Results survive a new load of the page': 'Les résultats restent après un rechargement', 'The display takes enough fingers': 'L’écran accepte assez de doigts' }, begin: 'Vers la séance', tasklist: 'Tâches et fin de chaque tâche', persons: 'personnes' }
};
const $ = id => document.getElementById(id), all = (s, r) => [...(r || document).querySelectorAll(s)], stage = $('stage'), body = document.body;
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const KEY = 'proto-' + STUDY.build, REMOTE = location.hash === '#console' && window.opener;
const keep = v => { try { if (v === undefined) return JSON.parse(localStorage.getItem(KEY)) || []; localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { return []; } };
let runs = keep() || [], run = null, screen = '', tab = 'plan', lang = 0, only = false, more = false, handle = true, pick = 0, step = -1, other = null, sit = '';
let person = runs.reduce((m, r) => Math.max(m, r.person), 0) || 1;
const code = () => STUDY.languages[lang], u = k => (UI[code()] || UI.en)[k] || UI.en[k], S = x => x && typeof x === 'object' && !Array.isArray(x) ? x[code()] || x.en || '' : x || '', tr = (k, d) => (WORDS[code()] || {})[k] || d;
const secs = r => ((r.end || Date.now()) - r.t0) / 1000, clock = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0'), P = n => 'P' + String(n).padStart(2, '0');
function rec(type, detail) { if (!run || run.end && type !== 'note') return; run.events.push({ t: Date.now() - run.t0, screen, type, detail: detail || '' }); if (type === 'error') run.errors++; }
const store = () => { keep(runs); show(); };

// ---- sound and touch: only when the study names cues; without them nothing of this is seen
const CUES = STUDY.cues || {}, sensed = { sound: true, haptic: true }; let audio = null, playing = [], rank = 0, until = 0, lastCues = [];
const hum = Object.values(CUES).some(c => c.haptic), feels = () => !!navigator.vibrate && matchMedia('(pointer:coarse)').matches;
function hush() { playing.forEach(o => { try { o.stop(); } catch (e) { /* it has ended */ } }); playing = []; until = 0; rank = 0; if (navigator.vibrate) navigator.vibrate(0); }
function cue(name) {
  const c = CUES[name]; if (!c) { toast('?' + name); return; }
  const now = Date.now(), mine = c.rank || 0; if (now < until && mine < rank) { rec('cue', name + ', held back'); return; } if (now < until) hush();   // the higher one is heard, the lower one waits for nothing
  const notes = c.sound || [], long = Math.max(notes.reduce((s, n) => s + n[1], 0), (c.haptic || []).reduce((s, n) => s + n, 0)); rank = mine; until = now + long;
  if (notes.length && sensed.sound) { try { audio = audio || new (window.AudioContext || window.webkitAudioContext)(); audio.resume(); let at = audio.currentTime + .01;
    for (const [hz, ms, vol = .5] of notes) { if (hz) { const o = audio.createOscillator(), g = audio.createGain(); o.type = c.wave || 'sine'; o.frequency.value = hz; g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(vol * .4, at + .008); g.gain.setValueAtTime(vol * .4, at + Math.max(.01, ms / 1000 - .03)); g.gain.linearRampToValueAtTime(0, at + ms / 1000); o.connect(g).connect(audio.destination); o.start(at); o.stop(at + ms / 1000 + .02); playing.push(o); } at += ms / 1000; } } catch (e) { /* no sound here: it is shown */ } }
  if (c.haptic && sensed.haptic && navigator.vibrate) navigator.vibrate(c.haptic);
  const how = [notes.length ? (sensed.sound ? 'sound' : 'sound off') : '', c.haptic ? (!sensed.haptic ? 'haptic off' : feels() ? 'haptic' : 'haptic shown only') : ''].filter(Boolean).join(', ');
  rec('cue', name + ': ' + how); lastCues = [[name, how], ...lastCues].slice(0, 3); flash(c); }
// what is heard and felt is also seen: beside the prototype for the researcher, never on the screen of the person
const drawCue = c => { const all = (c.sound || []).reduce((s, n) => s + n[1], 0), hap = c.haptic || [], long = Math.max(all, hap.reduce((s, n) => s + n, 0), 1); let x = 0, y = 0; const w = v => (v / long * 200).toFixed(1), hz = (c.sound || []).map(n => n[0]).filter(Boolean), lo = Math.min(...hz), hi = Math.max(...hz);
  return `<svg viewBox="0 0 200 40" width="200" height="40" aria-hidden="true">${(c.sound || []).map(([f, ms]) => { const s = f ? `<rect x="${w(x)}" y="${(hi > lo ? 14 - 12 * (f - lo) / (hi - lo) : 8).toFixed(1)}" width="${w(ms)}" height="6" rx="3" fill="var(--lab-accent)"/>` : ''; x += ms; return s; }).join('')}${hap.map((ms, i) => { const s = i % 2 ? '' : `<rect x="${w(y)}" y="28" width="${Math.max(2, w(ms))}" height="10" rx="2" fill="#19222c"/>`; y += ms; return s; }).join('')}</svg>`; };
const cueText = c => [c.sound ? u('sound') + ' ' + c.sound.reduce((s, n) => s + n[1], 0) + ' ms' : '', c.haptic ? u('haptic') + ' ' + c.haptic.filter((n, i) => i % 2 === 0).join(', ') + ' ms' : ''].filter(Boolean).join(' · ');
function flash(c) { const e = $('cue'); if (only) return; e.innerHTML = drawCue(c) + `<span><b>${esc(S(c.means))}</b><br>${cueText(c)}</span>`; e.hidden = false; clearTimeout(flash.x); flash.x = setTimeout(() => { e.hidden = true; }, 2600); }
const cuePanel = () => Object.keys(CUES).length ? `<section><h3>${u('signals')}</h3><div class="row">${[['sound', Object.values(CUES).some(c => c.sound)], ['haptic', hum]].filter(x => x[1]).map(([k]) => `<button data-a="sense" data-v="${k}" aria-pressed="${sensed[k]}">${u(k)}: ${u(sensed[k] ? 'isOn' : 'isOff')}</button>`).join('')}</div>${lastCues.map(([n, h]) => `<p class="mute" style="margin-top:6px">${esc(S(CUES[n].means))} (${esc(h)})</p>`).join('')}${hum && !feels() ? `<p class="mute" style="margin-top:6px">${u('nofeel')}</p>` : ''}</section>` : '';
const cueList = () => Object.keys(CUES).length ? `<h2>${u('signals')}</h2><div class="wide"><table><tbody>${Object.entries(CUES).map(([n, c]) => `<tr><td><button data-a="play" data-v="${esc(n)}">${u('listen')}</button></td><td><b>${esc(S(c.means))}</b><br><span class="mute">${esc(S(c.when))}</span></td><td>${drawCue(c)}</td><td class="mute">${cueText(c)}</td><td class="mute">${esc(S(c.also))}</td><td class="mute">${esc(S(c.from))}</td></tr>`).join('')}</tbody></table></div>` : '';

// ---- the prototype
function toast(t) { const e = $('toast'); e.textContent = t; e.style.display = 'block'; clearTimeout(toast.x); toast.x = setTimeout(() => { e.style.display = 'none'; }, 2200); }
function go(name) {
  const s = all('section[data-screen]', stage).find(x => x.dataset.screen === name); if (!s) { toast('?' + name); return; }
  all('section[data-screen]', stage).forEach(x => x.classList.toggle('on', x === s)); screen = name; stage.scrollTop = 0; if (productDraw) { all('section[data-screen]', stage).forEach(x => { x.innerHTML = x === s ? productDraw(name) : ''; }); } rec('screen', name); if (s.dataset.cue) cue(s.dataset.cue); if (productShow) productShow(name);
  if (run && !run.end) { const t = STUDY.tasks.find(x => x.id === run.task); if (typeof t.success === 'function' ? t.success(name) : t.success === name) { run.end = Date.now(); run.result = run.result || 'done'; keep(runs); } }
  window.prototypeState = Object.assign({ screen, task: run && !run.end ? run.task : '' }, state); show();
}
const fresh = JSON.stringify(state);
function clean(to) { state = JSON.parse(fresh); productReset(); $('toast').style.display = 'none'; hush(); lastCues = []; if (to) go(to); }
function begin(id) { const t = STUDY.tasks.find(x => x.id === id); endDemo(); run = null; clean(); run = { person, task: id, at: new Date().toISOString(), build: STUDY.build, lang: code(), t0: Date.now(), end: 0, result: '', ease: '', taps: 0, outside: 0, errors: 0, note: '', events: [] }; runs.push(run); pick = STUDY.tasks.indexOf(t); if (t.before) t.before(); tab = 'session'; if (size() === 'small') only = true; go(t.start); store(); }
stage.addEventListener('click', e => { const el = e.target.closest('[data-go],[data-out],[data-name],button,a,input,select,textarea,label'); if (run && !run.end) { run.taps++; if (!el || el.hasAttribute('data-out')) run.outside++; }
  const r = stage.getBoundingClientRect(); rec('tap', (el ? el.dataset.name || el.id || el.tagName.toLowerCase() : 'empty') + ' ' + Math.round((e.clientX - r.left) / r.width * 100) + '/' + Math.round((e.clientY - r.top) / r.height * 100));
  if (el && el.hasAttribute('data-out')) toast(tr('out', 'Not part of this test')); if (el && el.dataset.cue) cue(el.dataset.cue); if (el && el.dataset.go) go(el.dataset.go); else show(); });
stage.addEventListener('change', e => { if (e.target.name) rec('input', e.target.name + ', ' + String(e.target.value).length + ' characters'); });   // never the text itself

// ---- how the parts stand
function size() { const w = innerWidth, f = STUDY.frame ? Math.min(STUDY.frame[0], 760) : 700; return w >= 324 + 280 + f + 48 ? 'wide' : w >= 332 + Math.min(f, 420) + 32 ? 'mid' : 'small'; }
// what a device needs around its screen, in parts of the screen's width: both sides together, bars and rim, what stands below
const AROUND = { phone: [.13, .27, 0], tablet: [.09, .14, 0], laptop: [.22, .04, .05], monitor: [.05, .04, .13], browser: [.01, .05, 0], display: [.05, .05, 0] };
function ground(c, s) { const g = getComputedStyle(s).backgroundColor, m = g.match(/[\d.]+/g) || []; if (m.length < 3 || m[3] === '0') return; c.style.setProperty('--bar', g); c.style.setProperty('--bar-ink', m[0] * .3 + m[1] * .59 + m[2] * .11 < 130 ? '#fff' : '#1b222b'); }
function fit() { body.dataset.size = size(); body.toggleAttribute('data-run', !!run); body.toggleAttribute('data-tall', !!STUDY.frame && STUDY.frame[0] >= 600 && innerHeight > innerWidth && size() === 'mid'); body.style.setProperty('--ratio', STUDY.frame ? STUDY.frame[0] / STUDY.frame[1] : 1); body.dataset.view = only ? 'person' : tab === 'demo' ? 'story' : tab === 'session' ? 'work' : 'page'; $('corner').hidden = !only; $('handle').hidden = !(only && handle) || step >= 0;
  const f = STUDY.frame, b = $('bench'), fr = $('frame'), dev = f && (!only || f[0] < 600 && innerWidth > f[0] * 1.3) ? STUDY.device || '' : ''; if (!b.clientWidth) return; $('case').className = dev ? 'device ' + dev : 'bare'; b.style.paddingBottom = step >= 0 ? $('demo').offsetHeight + 26 + 'px' : 0;
  const x = dev ? AROUND[dev] || [0, 0, 0] : [0, 0, 0], pad = only && f && innerWidth <= f[0] + 60 || !f && only ? 0 : dev ? 18 : 24, W = b.clientWidth - pad * 2, H = b.clientHeight - pad * 2 - (step >= 0 ? $('demo').offsetHeight + 26 : 0) - (tab === 'session' && !only && !REMOTE ? $('tools').offsetHeight || 48 : 0) - (dev === 'browser' ? 44 : 0);
  let w = W, h = H, k = 1; if (f && dev) { k = Math.min(W / (f[0] * (1 + x[0])), Math.max(H / (f[1] + f[0] * (x[1] + x[2])), f[0] < 600 ? .28 : 0), f[0] < 600 ? 1 : 1.5); w = f[0]; h = f[0] < 600 ? Math.min(f[1], Math.max(H / k - f[0] * (x[1] + x[2]), f[0])) : f[1]; } else if (f) { if (f[0] < 600) { if (pad) { w = Math.min(f[0], W); h = Math.min(f[1], H); } } else { k = Math.min(W / f[0], H / f[1], 1.5); w = f[0]; h = f[1]; } }
  stage.style.width = w + 'px'; stage.style.height = h + 'px'; stage.style.transform = k === 1 ? '' : 'scale(' + k + ')'; fr.style.width = w * k + 'px'; fr.style.height = h * k + 'px'; fr.style.borderRadius = pad ? '' : 0; $('case').style.top = dev ? -x[2] * w * k / 2 + 'px' : ''; if (dev) ground($('case'), stage); }

// ---- the demonstration: one story, the same every time, never counted
function demoTo(i) { if (i < 0 || i >= STUDY.demo.length) return; run = null; step = i; tab = 'demo'; const d = STUDY.demo[i]; if (i === 0) clean(); if (d.run) d.run(); go(d.go || screen); }
function endDemo() { step = -1; $('demo').hidden = true; all('.pointed').forEach(x => x.classList.remove('pointed')); }
function drawDemo() { all('.pointed').forEach(x => x.classList.remove('pointed')); $('demo').hidden = step < 0; if (step < 0) return; const d = STUDY.demo[step], p = d.point && all('[data-name="' + d.point + '"]', stage).find(x => x.offsetParent); if (p) p.classList.add('pointed');
  $('demo').innerHTML = `<button data-a="demo" data-v="${step - 1}"${step ? '' : ' disabled'}>${u('back')}</button><p>${esc(S(d.say))}</p><span class="mute">${step + 1}/${STUDY.demo.length}</span><button class="main" data-a="demo" data-v="${step + 1}"${step + 1 < STUDY.demo.length ? '' : ' disabled'}>${u('on')}</button><button class="text" data-a="enddemo">${u('end')}</button>`; fit(); }

// fingers on the pad of the page Check: what the display really takes
let most = 0; const fingers = new Set(), pad = e => { const p = $('pad'); if (!p) return; if (e.type === 'pointerdown') { if (!p.contains(e.target)) return; fingers.add(e.pointerId); } else if (!fingers.delete(e.pointerId)) return; most = Math.max(most, fingers.size); p.textContent = u('most') + ' ' + most; p.classList.toggle('good', most >= STUDY.fingers); if (!fingers.size) { page.last = ''; show(); } };
for (const n of ['pointerdown', 'pointerup', 'pointercancel']) document.addEventListener(n, pad);

// ---- is it fit for a session: what can be seen without a person
function drawn() { if (!productDraw) return stage; const d = document.createElement('div'); d.innerHTML = all('section[data-screen]', stage).map(s => productDraw(s.dataset.screen)).join(''); return d; }
function checks() { const every = drawn();  const names = all('section[data-screen]', stage).map(s => s.dataset.screen), out = [], say = (ok, t, more) => out.push([ok, ((UI[code()] || {}).checks || {})[t] || t, ok ? '' : more || '']), p = STUDY.plan || {};
  const holes = ['why', 'decision', 'decider', 'questions', 'method', 'people', 'count', 'measures', 'limits'].filter(k => k === 'method' && (p.methods || []).length ? p.methods.some(m => !m.term || !m.why) : !p[k] || Array.isArray(p[k]) && !p[k].length); say(!holes.length, 'The plan says why, for whom, how, and what is decided', holes.map(u).join(', ')); const sig = ['company', 'department', 'author', 'version', 'released'].filter(k => !STUDY[k]); say(!sig.length, 'The footer names company, department, author, version and its day', sig.map(u).join(', '));
  const lost = all('[data-go]', every).map(e => e.dataset.go).filter(n => !names.includes(n)); say(!lost.length, 'Every way leads to a screen', lost.join(', '));
  const dead = all('button, a', every).filter(b => !b.dataset.go && !b.dataset.act && !b.hasAttribute('data-out') && !b.id); say(!dead.length, 'No dead control', dead.map(b => b.textContent.trim().slice(0, 24)).join(', '));
  const bad = STUDY.tasks.filter(t => !names.includes(t.start) || typeof t.success === 'string' && !names.includes(t.success)); say(!bad.length, 'Every task has its start and its end', bad.map(t => t.id).join(', '));
  const tell = STUDY.demo.filter(d => d.go && !names.includes(d.go) || d.point && !all('[data-name="' + d.point + '"]', every).length); say(!tell.length, 'The demo finds its screens and controls', tell.map(d => d.go || d.point).join(', '));
  const mute = STUDY.situations.filter(s => !s.see || !s.values.includes(s.get())); say(!mute.length, 'Every situation shows its value and says what will be seen', mute.map(s => S(s.name)).join(', '));
  if (Object.keys(CUES).length) { const used = [...all('[data-cue]', every).map(e => e.dataset.cue), ...String(productScript).matchAll(/\bcue\('([\w-]+)'\)/g)].map(x => Array.isArray(x) ? x[1] : x), odd = Object.entries(CUES).filter(([n, c]) => !used.includes(n) || !c.means || !c.also || !c.sound && !c.haptic).map(x => x[0]).concat(used.filter(n => !CUES[n])); say(!odd.length, 'Every sound and vibration is used, has a meaning and is also seen', [...new Set(odd)].join(', ')); } say(!/lorem ipsum|xxx|<name>/i.test(every.textContent), 'No placeholder text'); say(!all('script[src],link[href],img[src^="http"]').length, 'Loads nothing from the network');
  const own = STUDY.languages.filter(l => l !== 'en').map(l => [l, Object.keys(UI.en).filter(k => !(UI[l] || {})[k])]).filter(x => x[1].length); say(!own.length, 'Every word of the workspace in every language', own.map(([l, k]) => l + ': ' + k.length + ' (' + k.slice(0, 5).join(', ') + ')').join('; '));
  const none = STUDY.languages.filter(l => l !== 'en').flatMap(l => all('[data-t]', every).map(e => e.dataset.t).filter(k => !(WORDS[l] || {})[k]).map(k => l + ' ' + k)); say(!none.length, 'Every text of the screens in every language', [...new Set(none)].slice(0, 6).join(', '));
  let ok = true; try { localStorage.setItem(KEY + '-t', '1'); localStorage.removeItem(KEY + '-t'); } catch (e) { ok = false; } say(ok, 'Results survive a new load of the page'); if (STUDY.fingers > 1) say(Math.max(most, navigator.maxTouchPoints || 0) >= STUDY.fingers, 'The display takes enough fingers', u('put') + ' ' + STUDY.fingers); return out; }

// ---- what is written on the pages
const cols = () => [[u('person'), r => P(r.person)], [u('task'), r => r.task], [u('result'), r => u(r.result || 'open')], [u('time') + ' (s)', r => r.end ? secs(r).toFixed(1) : ''], [u('taps'), r => r.taps], [u('outside'), r => r.outside], [u('errors'), r => r.errors], [u('easeshort'), r => r.ease], ...productColumns.map(c => [S(c[0]), r => { const v = c[1](r); return v === undefined || v === null ? '' : v; }]), [u('way'), r => r.events.filter(e => e.type === 'screen').map(e => e.detail).join(' > ')], [u('note'), r => r.note]];
const filled = () => cols().filter(c => runs.some(r => c[1](r) !== ''  && c[1](r) !== undefined));   // on the page only columns that hold something; the file has all
const csv = () => [[...cols().map(c => c[0]), u('counted')], ...runs.map(r => [...cols().map(c => c[1](r)), u(r.out ? 'no' : 'yes')])].map(l => l.map(v => '"' + String(v).replace(/^([=+@-])/, "'$1").replace(/"/g, '""') + '"').join(',')).join('\r\n');
const mid = a => { a = a.slice().sort((x, y) => x - y); return a.length % 2 ? a[(a.length - 1) / 2] : (a[a.length / 2 - 1] + a[a.length / 2]) / 2; };
const list = (x, tag) => (x || []).length ? `<${tag || 'ul'}>${x.map(i => `<li>${esc(S(i))}</li>`).join('')}</${tag || 'ul'}>` : gap(), gap = () => `<p class="gap">${u('missing')}</p>`, text = x => x ? `<p>${esc(S(x))}</p>` : gap();
const word = (s, v) => S((s.words || {})[v]) || v, choice = (s, i) => `<section><h3>${esc(S(s.name))}</h3><div class="seg">${s.values.map(v => `<button data-a="set" data-v="${i}|${esc(v)}" aria-pressed="${s.get() === v}">${esc(word(s, v))}</button>`).join('')}</div><p class="mute" style="margin-top:8px">${esc(S(typeof s.see === 'function' ? s.see() : s.see))}</p></section>`;
const situations = () => STUDY.situations.map((s, i) => s.setting ? '' : choice(s, i)).join(''), settings = () => { const l = STUDY.situations.map((s, i) => s.setting ? choice(s, i) : '').join(''); return l && `<section><button class="text" data-a="more" aria-expanded="${more}">${u('settings')} ${more ? '−' : '+'}</button>${more ? l : ''}</section>`; };
const lastOf = id => runs.filter(r => r.person === person && r.task === id).pop();
function drawLeft() { if (tab === 'demo') { $('left').innerHTML = `<h2>${u('story')}</h2><ol class="story">${STUDY.demo.map((d, i) => `<li${i < step ? ' class="seen"' : ''}><button data-a="demo" data-v="${i}"${i === step ? ' aria-current="step"' : ''}><i>${i + 1}</i><span>${d.title ? `<b>${esc(S(d.title))}</b>` : ''}${esc(S(d.say))}</span></button></li>`).join('')}</ol>${step < 0 ? `<button class="main" data-a="demo" data-v="0" style="margin-top:16px">${u('play')}</button>` : ''}`; return; }
  const n = $('note'), typed = n && document.activeElement === n ? [n.value, n.selectionStart] : null;
  $('left').innerHTML = `<div class="head"><h2>${u('person')} ${P(person)}</h2><button data-a="person">${u('next')}</button></div><ol class="steps">` + STUDY.tasks.map((t, i) => { const r = lastOf(t.id), on = i === pick, going = r && r === run; return `<li class="task${on ? ' on' : ''}${r && r.end ? ' over' : ''}"><button data-a="pick" data-v="${i}" aria-expanded="${on}"><b>${esc(t.id)}</b><span>${esc(S(t.name))}</span><span class="mark${r && !r.end ? ' going' : ''}">${r ? u(r.result || (r.end ? 'open' : 'running')) : ''}</span></button>${on ? `<div class="in"><div class="aloud"><h3>${u('read')}</h3><p>${esc(S(t.say))}</p></div><p class="eye"><b>${u('watch')}.</b> ${esc(S(t.watch))}</p><button class="main${r ? ' redo' : ''}" data-a="begin" data-v="${esc(t.id)}">${u(r ? 'restart' : 'start')}</button>${going ? record(r, t) : ''}</div>` : ''}</li>`; }).join('') + '</ol>';
  if (typed && $('note')) { $('note').value = typed[0]; $('note').focus(); $('note').setSelectionRange(typed[1], typed[1]); } }
// what is written down about one step stands in that step
const record = (r, t) => `<div class="record"><div class="live"><b id="clock">${clock(secs(r))}</b><span class="mute">${r.end ? u('reached') : t.limit && secs(r) > t.limit ? u('limit') : u('running')}</span></div><div class="counts mute"><span><b>${r.taps}</b> ${u('taps')}</span><span><b>${r.outside}</b> ${u('outside')}</span><span><b>${r.errors}</b> ${u('errors')}</span></div>
  <section><h3>${u('result')}</h3><div class="seg">${['done', 'helped', 'failed'].map(k => `<button data-a="result" data-v="${k}" aria-pressed="${r.result === k}">${u(k)}</button>`).join('')}</div></section><section><h3>${u('ease')}</h3><div class="seg">${[1, 2, 3, 4, 5, 6, 7].map(k => `<button data-a="ease" data-v="${k}" aria-pressed="${+r.ease === k}">${k}</button>`).join('')}</div><div class="head mute" style="margin:4px 0 0"><span>${u('hard')}</span><span>${u('easy')}</span></div></section><section><h3>${u('note')}</h3><textarea id="note" placeholder="${u('notehint')}">${esc(r.note)}</textarea><button data-a="note" style="margin-top:8px">${u('save')}</button></section></div>`;
// the right side holds only what goes on around the person, never a step
function drawRight() { const all_ = REMOTE ? sit : situations() + cuePanel(); $('right').innerHTML = `<h2>${u('context')}</h2><p class="mute">${u('contexthint')}</p>` + (all_ || '') + (REMOTE ? '' : settings()); }
// how the prototype is shown is neither a step nor a situation: a bar of its own above the screen
function drawTools() { const b = $('tools'), here = tab === 'session' && !only && !REMOTE; b.hidden = !here; (size() === 'small' ? $('dock') : $('bench')).prepend(b); if (here) b.innerHTML = `<span class="mute">${u('now')}: <b>${esc(S((STUDY.screens || {})[screen]) || screen)}</b></span><button data-a="only">${u('give')}</button><button data-a="second">${u('second')}</button><label class="mute"><input type="checkbox" id="showhandle"${handle ? ' checked' : ''}><span>${u('handle')}</span></label>`; }
const page = {
  plan: () => { const p = STUDY.plan || {}; return `</div><div class="hero"><div><div class="words"><p class="mute">${u('plan')}</p><h1>${esc(S(p.topic) || S(STUDY.name))}</h1><p class="lead">${p.why ? esc(S(p.why)) : `<span class="gap">${u('missing')}</span>`}</p><p class="noprint" style="margin-top:24px"><button class="main" data-a="tab" data-v="session">${u('begin')}</button></p></div><div class="shotbox" aria-hidden="true"><div id="peek"></div></div></div></div><div class="planpage"><section class="ask"><div><h2>${u('decision')}</h2>${text(p.decision)}</div><p class="by">${u('decider')}<b>${p.decider ? esc(S(p.decider)) : u('missing')}</b></p></section>
    <section class="goals"><h2>${u('goals')}</h2><ol>${(p.questions || []).map(x => `<li>${esc(S(x))}</li>`).join('') || `<li class="gap">${u('missing')}</li>`}</ol><aside><h3>${u('expect')}</h3>${list(p.expect)}</aside></section>
    ${(p.methods || []).length ? `<section class="methods"><h2>${u('method')}</h2>${p.approach ? `<p class="approach"><b>${esc(S(p.approach[0]))}.</b> ${esc(S(p.approach[1]))}</p>` : ''}<ul>${p.methods.map((m, i) => `<li${i ? '' : ' class="main"'}><h3>${esc(S(m.term))}</h3><p class="mute">${esc(S(m.name))}</p><dl><div><dt>${u('whythis')}</dt><dd>${esc(S(m.why))}</dd></div><div><dt>${u('gives')}</dt><dd>${esc(S(m.gives))}</dd></div></dl></li>`).join('')}</ul>${(p.notChosen || []).length ? `<div class="not"><h3>${u('notchosen')}</h3><ul>${p.notChosen.map(x => `<li><b>${esc(S(x[0]))}:</b> ${esc(S(x[1]))}</li>`).join('')}</ul></div>` : ''}</section>` : ''}
    <section><h2>${u('how')}</h2><div class="trio${(p.methods || []).length ? ' duo' : ''}">${(p.methods || []).length ? '' : `<div class="i-method"><h3>${u('method')}</h3>${text(p.method)}<p class="mute">${esc(S(p.methodWhy))}</p></div>`}<div class="i-people"><h3>${u('people')}</h3><p>${p.count ? '<b>' + esc(p.count) + ' ' + u('persons') + '.</b> ' : ''}${esc(S(p.people))}</p>${p.people && p.count ? '' : gap()}<p class="mute">${esc(S(p.setup))}</p></div><div class="i-measure"><h3>${u('measures')}</h3>${(p.measures || []).length ? `<dl>${p.measures.map(m => `<div><dt>${esc(S(m[0]))}</dt><dd>${esc(S(m[1]))}</dd></div>`).join('')}</dl>` : gap()}</div></div></section>
    <section class="band"><div><h2>${u('tasklist')}</h2><ol class="path">${STUDY.tasks.map(t => `<li><b>${esc(t.id)}</b><h3>${esc(S(t.name))}</h3><p class="mute">${esc(S(t.watch))}</p></li>`).join('')}</ol></div></section>
    <section><h2>${u('script')}</h2><div class="script"><div><h3>${u('first')}</h3>${list(p.before)}</div><blockquote><h3>${u('welcome')}</h3><p>${esc(S(p.welcome)) || gap()}</p></blockquote><div><h3>${u('close')}</h3>${list(p.close)}</div></div></section>
    <section class="cannot"><h2>${u('limits')}</h2>${list(p.limits)}</section></div><div>`; },
  results: () => runs.length ? `<h1>${u('results')}</h1><div class="sum">${STUDY.tasks.map(t => { const r = runs.filter(x => x.task === t.id && x.result && !x.out), ok = r.filter(x => x.result === 'done'), e = r.filter(x => x.ease); return `<div><p class="mute">${esc(t.id)} ${esc(S(t.name))}</p><b class="big">${r.length ? ok.length + ' ' + u('of') + ' ' + r.length : '–'}</b><div class="dots">${r.map(x => `<i class="${x.result}" title="${P(x.person)}: ${u(x.result)}"></i>`).join('')}</div><p class="mute">${r.length ? u('alone') : u('none')}${ok.length ? `, ${u('median')} ${mid(ok.map(secs)).toFixed(0)} s` : ''}${e.length ? `, ${u('easeshort').toLowerCase()} ${mid(e.map(x => +x.ease))}` : ''}</p></div>`; }).join('')}</div>${(STUDY.plan || {}).measures ? `<h2>${u('target')}</h2><table><tbody>${STUDY.plan.measures.map(m => `<tr><td>${esc(S(m[0]))}</td><td>${esc(S(m[1]))}</td></tr>`).join('')}</tbody></table>` : ''}<h2>${u('session')}</h2><div class="wide"><table><thead><tr>${filled().map(c => `<th>${esc(c[0])}</th>`).join('')}<th class="noprint"></th></tr></thead><tbody id="rows">${runs.map((r, i) => `<tr${r.out ? ' class="out"' : ''}>${filled().map(c => `<td>${esc(c[1](r))}</td>`).join('')}<td class="noprint"><button class="text" data-a="drop" data-v="${i}" title="${u(r.out ? 'keepin' : 'drop')}" aria-label="${u(r.out ? 'keepin' : 'drop')}: ${P(r.person)}, ${esc(r.task)}"></button></td></tr>`).join('')}</tbody></table></div>${runs.some(r => r.out) ? `<p class="mute" style="margin-top:10px">${runs.filter(r => r.out).length} ${u('dropped')}</p>` : ''}<div class="row noprint" style="margin-top:20px"><button class="main" data-a="csv">${u('csv')}</button><button data-a="json">${u('json')}</button><button data-a="copy">${u('copy')}</button><button class="text" data-a="clear">${u('clear')}</button></div><div id="out" style="margin-top:12px"></div>` : `<h1>${u('none')}</h1><p class="lead">${u('nonetext')}</p>`,
  check: () => { const c = checks(); return `<h1>${u(c.every(x => x[0]) ? 'ready' : 'fix')}</h1><ul class="checks">${c.map(x => `<li${x[0] ? '' : ' class="no"'}>${esc(x[1])}${x[2] ? `<br><span class="mute">${esc(x[2])}</span>` : ''}</li>`).join('')}</ul><p class="mute">${u('device')}: ${innerWidth} × ${innerHeight} px, ${navigator.maxTouchPoints || 0} touch points</p>${STUDY.fingers > 1 ? `<h2>${u('try')}</h2><div id="pad">${most ? u('most') + ' ' + most : u('put') + ' ' + STUDY.fingers}</div>` : ''}`; },
  about: () => `<h1>${esc(S(STUDY.name))}</h1><p class="lead">${u('build')} ${esc(STUDY.build)}. ${u('noproduct')}</p><h2>${u('faked')}</h2>${list(STUDY.faked)}${cueList()}<details class="origin"><summary>${u('map')} (${all('section[data-screen]', stage).length})</summary><p class="mute">${u('maphint')}</p><ul>${all('section[data-screen]', stage).map(s => `<li><button data-a="open" data-v="${esc(s.dataset.screen)}"><span>${esc(S((STUDY.screens || {})[s.dataset.screen]) || s.dataset.screen)}</span><span class="${s.dataset.from ? 'mute' : 'gap'}">${esc(s.dataset.from || u('assumed'))}</span></button></li>`).join('')}</ul></details>`
};
// no logo given: a mark from the initials of the author. It is a mark of the paper, never the logo of a company
const logo = () => { if (/^\s*<svg/.test(STUDY.logo || '')) return STUDY.logo;                 // drawn in the page: may use --mark-1, -2, -3, which change with light and dark
  if (STUDY.logo) return `<img src="${esc(STUDY.logo)}" alt="">`; return letter(S(STUDY.author) || S(STUDY.company) || S(STUDY.name)); };
// the first letter of the name, of any script, folded from three planes; the same way for everybody, another mark for each name
// the name of the page in two steps: what stands before the first comma is the name, the rest says what it is
const title = s => { const i = s.search(/[,:：、،]\s*/); return `<span class="names"><strong>${esc(i > 0 ? s.slice(0, i) : s)}</strong>${i > 0 ? `<small>${esc(s.slice(i + 1).trim())}</small>` : ''}</span>`; };
const letter = name => { const c = ([...String(name).replace(/\(.*?\)/g, '').trim()][0] || '?').toLocaleUpperCase(), open = `<svg viewBox="0 0 48 48" role="img" aria-label="${esc(c)}">`;
  return c === 'X' ? open + '<path d="M3 5h15l12 19-12 19H3l12-19z" fill="var(--mark-1)"/><path d="M46.200 4.400H32.700l-8 12.600 6.200 9.900z" fill="var(--mark-2)"/><path d="M46.200 43.600H32.700l-8-12.600 6.200-9.900z" fill="var(--mark-3)"/></svg>' : `${open}<defs><clipPath id="glyph"><text x="24" y="41" text-anchor="middle" font-size="49" font-weight="900"${/[MW]/.test(c) ? ' textLength="46" lengthAdjust="spacingAndGlyphs"' : ''} font-family="Inter,-apple-system,'Segoe UI',Roboto,'Noto Sans',sans-serif">${esc(c)}</text></clipPath></defs><g clip-path="url(#glyph)"><path d="M0 0h48v48H0z" fill="var(--mark-1)"/><path d="M25 24 34 0H50V24z" fill="var(--mark-2)"/><path d="M25 24H50V50H34z" fill="var(--mark-3)"/></g></svg>`; };
function peek() { const p = $('peek'), first = all('section[data-screen]', stage).find(x => x.dataset.screen === STUDY.first); if (!p || !first) return; const f = STUDY.frame || [1280, 800], dev = STUDY.device || '', x = AROUND[dev] || [0, 0, 0], room = Math.min(420, innerWidth - 32), k = Math.min(room / (f[0] * (1 + x[0])), 440 / (f[1] + f[0] * (x[1] + x[2])), 1), c = stage.cloneNode(false), s = first.cloneNode(true); s.classList.add('on'); c.style.cssText = `width:${f[0]}px;height:${f[1]}px;transform:scale(${k});overflow:hidden`; c.inert = true; if (productDraw) s.innerHTML = productDraw(STUDY.first); all('[id]', s).forEach(x => x.removeAttribute('id')); c.append(s); c.removeAttribute('id'); c.className = 'product'; const r = document.createElement('div'); r.style.cssText = `width:${f[0] * k}px;height:${f[1] * k}px;overflow:hidden`; r.append(c); const d = document.createElement('div'); if (dev) { d.className = 'device ' + dev; d.innerHTML = '<div class="screen"><span class="strip"></span><span class="strip end"></span><span class="edge"><span></span></span></div>'; d.firstChild.insertBefore(r, d.firstChild.children[1]); d.style.marginBottom = x[2] * f[0] * k + 'px'; } else d.append(r); p.replaceChildren(d); p.style.width = 'auto'; ground(d, c); }
// light or dark for the workspace; the prototype keeps the theme of its design
const ICONS = { light: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M18.5 5.5l-1.7 1.7M7.2 16.8l-1.7 1.7"/></svg>', dark: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.2A8.2 8.2 0 0 1 9.8 4a8.2 8.2 0 1 0 10.2 10.2z"/></svg>' };
try { body.dataset.theme = localStorage.getItem('proto-theme') === 'dark' ? 'dark' : 'light'; } catch (e) { body.dataset.theme = 'light'; }
// the way back out of "only the screen": said on entering, a button at the edge, Escape, the browser's own Back, a mouse at the top edge
function leaveOnly() { if (!only) return; only = false; if (tab !== 'demo') tab = 'session'; show(); }
function wayBack(on) { const l = $('leave'); clearTimeout(wayBack.x); l.hidden = !on; if (on) { l.innerHTML = `<p>${u('backhint')}</p><button class="main" data-a="leave">${u('goback')}</button>`; wayBack.x = setTimeout(() => { l.hidden = true; }, 8000); } }
function entered() { if (only === !!entered.was) return; entered.was = only; wayBack(only && step < 0); try { if (only) history.pushState({ only: true }, ''); else if (history.state && history.state.only) { entered.own = true; history.back(); } } catch (e) { /* a preview without a history */ } }
stage.addEventListener('pointerdown', () => { if (!$('leave').hidden) wayBack(false); }, true); addEventListener('popstate', () => { if (entered.own) entered.own = false; else leaveOnly(); }); addEventListener('pointermove', e => { if (only && e.pointerType === 'mouse' && e.clientY < 8 && $('leave').hidden) wayBack(true); });
function show() { entered(); fit(); $('foot').innerHTML = `<span><b>${esc(S(STUDY.company) || u('company') + ': ?')}</b>, ${esc(S(STUDY.department) || u('department') + ': ?')}</span><span>${u('author')} <b>${esc(S(STUDY.author) || '?')}</b></span><span>${u('version')} <b>${esc(STUDY.version || '?')}</b>, ${esc(STUDY.released || '?')}</span><span>${u('noproduct')}</span><span><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="1.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg><b>${esc(S(STUDY.classification) || u('confidential'))}</b></span>`;
  $('bar').innerHTML = `<button id="burger" aria-label="${u('menu')}" title="${u('menu')}" aria-expanded="${body.hasAttribute('data-menu')}" aria-controls="tabs"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button><div class="logo">${logo()}${title(S(STUDY.name))}</div><nav id="tabs" role="tablist">${['plan', 'session', 'results', 'demo', 'check', 'about'].map(n => `<button role="tab" data-a="tab" data-v="${n}" aria-selected="${n === tab}">${u(n)}</button>`).join('')}</nav><div class="tools">${STUDY.languages.length > 1 ? `<label class="tongue"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.4 5 12.6 0 18M12 3c-5 5.4-5 12.6 0 18"/></svg><select aria-label="Language">${STUDY.languages.map((l, i) => `<option value="${i}" lang="${l}"${i === lang ? ' selected' : ''}>${esc(tongue(l))}</option>`).join('')}</select></label>` : ''}<div class="theme">${Object.keys(ICONS).map(k => `<button data-a="theme" data-v="${k}" aria-label="${u(k)}" title="${u(k)}" aria-pressed="${k === body.dataset.theme}">${ICONS[k]}</button>`).join('')}</div></div>`;
  $('handle').innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg><span>${u('goback')}</span>`; $('page').hidden = body.dataset.view !== 'page'; if (page[tab]) { if (page.last !== tab + lang || tab === 'results' && !$('out')?.firstChild) $('page').innerHTML = '<div>' + page[tab]() + '</div>'; page.last = tab + lang; if (tab === 'plan') peek(); heads($('page')); } else page.last = ''; if (!only) { drawLeft(); drawRight(); } drawTools(); drawDemo(); fit(); send(); }
const tongue = l => { try { const x = new Intl.DisplayNames([l], { type: 'language' }).of(l); return x[0].toLocaleUpperCase(l) + x.slice(1); } catch (e) { return l.toUpperCase(); } };
function heads(root) { root.querySelectorAll('table').forEach(t => { const h = [...t.querySelectorAll('thead th')].map(x => x.textContent.trim()); if (h.length < 4 || t.matches('.heat')) return; t.classList.add('many'); t.querySelectorAll('tbody tr').forEach(r => [...r.cells].forEach((c, i) => { c.dataset.h = h[i] || ''; })); }); }
function speech() { document.documentElement.lang = code(); document.documentElement.dir = /^(ar|he|fa|ur|yi|ps|ckb|dv)(-|$)/i.test(code()) ? 'rtl' : 'ltr'; }
function language(i) { lang = i; speech(); all('[data-t]', stage).forEach(e => { if (!e.dataset.o) e.dataset.o = e.textContent; e.textContent = tr(e.dataset.t, e.dataset.o); }); show(); }
function file(name, t, type) { try { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([t], { type })); a.download = name; body.appendChild(a); a.click(); a.remove(); } catch (e) { plain(t); } }
function plain(t) { const b = $('out'); b.innerHTML = '<textarea readonly></textarea>'; b.firstChild.value = t; b.firstChild.select(); }
const DO = {
  tab: v => { only = false; if (tab === 'demo' && v !== 'demo') endDemo(); tab = v; page.last = ''; $('page').scrollTop = 0; if (v === 'session' && !run && !REMOTE) go(screen || STUDY.first); else show(); }, lang: v => language(+v), theme: v => { body.dataset.theme = v; try { localStorage.setItem('proto-theme', v); } catch (e) { /* private window */ } show(); }, begin, pick: v => { pick = pick === +v ? -1 : +v; show(); }, only: () => { only = true; show(); }, leave: leaveOnly, demo: v => demoTo(+v), enddemo: () => { endDemo(); show(); },
  person: () => { person = runs.reduce((m, r) => Math.max(m, r.person), 0) + 1; run = null; pick = 0; clean(STUDY.first); }, set: v => { const k = v.indexOf('|'), s = STUDY.situations[+v.slice(0, k)], to = v.slice(k + 1); if (s.get() !== to) { rec('situation', S(s.name) + ': ' + s.get() + ' > ' + to); s.set(to); } show(); },
  result: v => { if (run) { run.result = v; if (!run.end) run.end = Date.now(); store(); } }, ease: v => { if (run) { run.ease = v; store(); } }, note: v => { if (run) { run.note = v; rec('note', v); store(); } },
  csv: () => file('results.csv', '\ufeff' + csv(), 'text/csv'), json: () => file('results.json', JSON.stringify({ study: STUDY.name, plan: STUDY.plan, build: STUDY.build, exported: new Date().toISOString(), runs }, null, 1), 'application/json'),
  copy: () => { const t = csv(); (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(() => { $('out').textContent = u('copied'); }, () => plain(t)); },
  clear: (v, b) => { if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = u('sure'); } else if (REMOTE) toMain('wipe'); else DO.wipe(); }, more: () => { more = !more; show(); }, sense: v => { sensed[v] = !sensed[v]; rec('situation', v + ' ' + (sensed[v] ? 'on' : 'off')); hush(); show(); }, play: v => cue(v), open: v => { DO.tab('session'); go(v); }, drop: v => { runs[+v].out = !runs[+v].out; page.last = ''; store(); document.querySelector(`[data-a=drop][data-v="${v}"]`)?.focus(); }, wipe: () => { runs = []; run = null; person = 1; page.last = ''; store(); }, second: () => { other = window.open(location.href.split('#')[0] + '#console', 'console', 'width=860,height=820'); }
};
const toMain = (a, v) => window.opener.postMessage({ proto: a, v }, '*'), LOCAL = ['open', 'theme', 'tab', 'pick', 'lang', 'csv', 'json', 'copy', 'clear'];
// the menu of small windows
function menu(on, back) { body.toggleAttribute('data-menu', on); const m = $('burger'); if (!m) return; m.setAttribute('aria-expanded', on); if (on) $('tabs').querySelector('[aria-selected=true]')?.focus(); else if (back) m.focus(); }
document.addEventListener('click', e => { if (e.target.closest('#burger')) menu(!body.hasAttribute('data-menu')); else if (body.hasAttribute('data-menu')) menu(false); }, true);
document.addEventListener('keydown', e => { if (e.key === 'Escape' && body.hasAttribute('data-menu')) menu(false, true); });
document.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (!b || stage.contains(b)) return; const a = b.dataset.a, v = a === 'note' ? $('note').value : b.dataset.v; if (REMOTE && !LOCAL.includes(a)) toMain(a, v); else DO[a](v, b); });
document.addEventListener('change', e => { if (e.target.closest('.tongue')) language(+e.target.value); if (e.target.id === 'showhandle') handle = e.target.checked; });
$('handle').addEventListener('click', leaveOnly);
let taps = []; $('corner').addEventListener('click', () => { const n = Date.now(); taps = taps.filter(t => n - t < 900).concat(n); if (taps.length > 2) { taps = []; only = false; tab = 'session'; show(); } });
document.addEventListener('keydown', e => { if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return; if (e.shiftKey && e.key.toUpperCase() === 'I') { only = !only; if (tab !== 'demo') tab = 'session'; show(); } if (e.key === 'Escape' && only && step < 0) { leaveOnly(); return; } if (step < 0) return; if (['ArrowRight', 'PageDown'].includes(e.key)) { e.preventDefault(); demoTo(step + 1); } if (['ArrowLeft', 'PageUp'].includes(e.key)) demoTo(step - 1); if (e.key === 'Escape') DO.enddemo(); });
// ---- the console in a second window shows this window's state and sends its presses here
function send() { if (other && !other.closed && !REMOTE) other.postMessage({ now: { runs, i: runs.indexOf(run), person, pick, screen, sit: situations() + cuePanel() } }, '*'); }
addEventListener('message', e => { const m = e.data || {}; if (REMOTE) { if (e.source === window.opener && m.now) { ({ runs, person, screen, sit } = m.now); run = runs[m.now.i] || null; show(); } } else if (other && e.source === other && m.proto) { if (m.proto === 'hello') send(); else if (DO[m.proto] && !['second', 'only', 'tab'].includes(m.proto)) DO[m.proto](m.v); } });
setInterval(() => { const c = $('clock'); if (c && run && !run.end) c.textContent = clock(secs(run)); }, 500);
addEventListener('resize', () => { fit(); });
all('section[data-screen]', stage).forEach(x => { if (productDraw) x.innerHTML = ''; }); productScript(); const q = new URLSearchParams(location.search);
speech(); if (REMOTE) { body.classList.add('remote'); tab = 'session'; document.title = S(STUDY.name) + ' (console)'; toMain('hello'); show(); } else { document.title = S(STUDY.name); go(STUDY.first); if (q.get('task')) begin(q.get('task')); else if (q.has('demo')) demoTo(0); else if (q.has('plain')) DO.only(); }
}
</script>
</body>
</html>

---

## File: `references/prototype-shell.md`

# Prototype shell for a study or a demonstration

`prototype-shell.html` beside this page is a complete example (invented): a plan, a session, results, a demo, a check. **Copy the file and replace its parts 1, 3, 4 and 5.** Parts 2 and 6 are the workspace of the researcher; they stay as they are, except for the words of another language in `UI`. Do not write a console of your own. One file, nothing from the network.

## What the researcher gets
| Page | For |
|---|---|
| **Plan** (opens first) | Topic, why this study, what will be decided and by whom, research questions, what is expected, method and why this one, who takes part, tasks, what is measured with its aim, words before and after, limits |
| **Session** | Left: only the steps of the test. The chosen one stands out and carries its words to read aloud, the strongest thing in the column because they are read word for word, time, result, ease and note. Middle: the prototype, above it how it is shown (screen only, second window). Right: only the situation around the person, which holds for every step. The three are never mixed |
| **Results** | For each task how many did it alone, median time and ease; every run in a table; CSV, JSON, copy |
| **Demo** | One story, step by step, the same every time; arrow keys; never counted as a result |
| **Check** | What can be tested without a person: gaps in the plan, ways without a screen, dead controls, missing words |
| **About** | Build, what is simulated; folded away, for designers and developers, each screen with the frame it comes from, one press to open it |

The top bar holds the logo (the team's; none: the first letter of the author, folded from three planes, made by the page for every name and script) with the name of the study beside it (`Name, what it is`: the part before the comma stands large, the rest small below) and the language switch and light or dark at the right (it changes the workspace, never the prototype); the footer stays in place and names company, department, author, version with the day it was released, and how it may be passed on (Confidential unless said otherwise). A name nobody gave is asked for once and shows as "?", never invented. Ask for the author once.

**Room decides what is seen.** Wide window: all three columns stay open, nothing covers the prototype. Middle: prototype and one column; in an upright window a wide display stands above and both columns below it. Small, or the participant's device: one at a time, and the pages of the workspace fold into a menu button at the top left. **Only the screen, and back:** on entering, a short notice says how to return, and lets every touch through. Back leads the button at the right edge, Escape, the browser's Back, and three quick taps in the top left corner, for a session in which the button is switched off. "Second window" puts the controls on another screen of the same computer.

## What to replace
| Part | Holds |
|---|---|
| 1 | Colours and type of the product. The workspace keeps its own quiet look; `--accent0` in part 2 may take the colour of the team, and every other colour of the workspace, light and dark, follows from it |
| 3 | Screens: `<section data-screen="name" data-from="frame">`. `data-go` leads on, `data-out` answers "Not part of this test", `data-name` names a control in the log, `data-t` marks a text for other languages |
| 4 | `STUDY`: plan, tasks, situations, demo, what is faked, languages, `frame` (size of the screen) and `device` (`phone`, `tablet`, `laptop`, `monitor`, `browser`, `display` for one built in; `''` for none), drawn around the screen on the page Plan, in the session and in the demo |
| 5 | Behaviour of the screens, and `productReset` that clears everything a person left |

- **Plan:** from `xnm-usability-test-plan` or what the user said. What nobody decided stays empty; the page shows "Not decided yet" and Check names it. Never fill in a reason, a number of people or an aim.
- **Situations** are what the researcher changes around the person (connection, role, an empty account, a message that comes in). Each is a switch with **all its values, the one that holds now, and one sentence on what will be seen and how it goes back**. A button that only says "Scenario 3" leaves the researcher guessing.
- **Languages:** the team's language first, then English. A text is a string or `{en: '...', xx: '...'}`; words of the workspace for another language go into `UI`: the shell brings English and French; for any other language translate them all, what is missing shows in English and Check names it. Arabic, Hebrew, Persian and Urdu turn the page round by themselves.
- **Settings** of the prototype itself (length of a long press, distance of a slide) are situations with `setting: true`; they stand folded below the others. `words` gives a value its label: `words: {off: {en: 'None'}}`. `STUDY.screens` gives the screens names that people understand.
- **Screens drawn by a script** (a map, a slider, a wide display with a scene): leave the sections empty, `productDraw(name)` gives the HTML, `productShow(name)` wires it, controls carry `data-act` and `data-name`. `productColumns` adds columns to the results, for example the number of fingers or how long somebody held; keep the values in `run.data`.
- **Several fingers:** `fingers: 3` in `STUDY`. The page Check then has a pad that shows how many the display really takes.
- A prototype that is there already moves into this file; an own console beside it is not kept.
- **Methods by their names.** `plan.methods`: each with the term of the trade (`Moderated usability testing, concurrent think-aloud`), what it is in the words of the team, **why it fits this topic**, and what it gives, with its limit. `plan.approach` says what kind of study it is (formative or summative, one or mixed methods). Several go together on one page when each answers something the others cannot: observation for the why, the log for what is too quick to see, one question on ease after each task, a short interview at the end. The first is the main one. `plan.notChosen`: what was considered and why not. Choosing them: `xnm-usability-test-plan`, `xnm-discovery-plan`. A method that cannot be done with this page or these people is not listed for show.
- **Sound and vibration,** only when the design asks for them: `cues`, by `sound-haptic.md`.
- **A trial run or a wrong press in the results:** the researcher leaves out the row. It turns grey, no longer counts, can be taken back, and stands in the file with "Counted: no". A session is not deleted one by one, so that nobody has to ask later where a person went; "Clear all" empties the device before a study. Say in the report how many were left out and why.
- `success` is the name of a screen or a function. `rec('error', 'what')` counts an error.
- Addresses: `?task=T1` starts a task, `?demo` the demo, `?plain` shows only the screen.

## What is kept
Times, screens, names of controls, places of taps, results, notes. Typed text is never kept, only its length. Results stay in this browser until they are deleted; export them after each day.

## Not covered
No recording of voice or screen, no several devices in one table, no proof of a real device. Gestures of several fingers and long presses are written in part 5 with pointer events and tried on the device itself.

---

## File: `references/quick-prototype.md`

# From an idea to something that can be clicked

Read this when the prototype is not an instrument for a user test. The aim is something people can try soon, and that can be changed later.

## What is asked for
| Word | What it is | Say so when it is handed over |
|---|---|---|
| Exploration | One idea made visible, to talk about | nothing in it is decided |
| Wireframe | Order and flow without a look | the look is no proposal |
| Visual prototype | The look of real screens, few paths | which controls do nothing |
| Interactive prototype | Paths, input, states | what is simulated |
| Demonstration | One story that works every time, with a reset | that it is a demonstration |
| Reference for the build | States and rules complete, with names of the project | what engineering still has to confirm. Never "ready for production" |

Take the smallest one that answers the question. Nothing said: interactive, main path, the states that decide.

## Way
1. **One sentence:** who does what here, and what is the prototype to show? Take it from the material. Ask only if two answers would give two different prototypes.
2. **List what is given:** requirements, limits, texts, tokens, an existing project. What cannot be opened is missing, whatever its name promises. Decisions that were made stay.
3. **The smallest path** that makes the main task work, with one way that goes wrong. Three to seven screens or states are usually enough.
4. **Build it now.** No long specification first, only the three lines of part 2 in `visual-gate.md` of `xnm-visual-design-review` (Quick: they are enough). Fill gaps with assumptions that can be taken back, and keep a list of those that change the behaviour.
5. **Open it.** With `xnm-browser-check` if a browser can be driven; otherwise ask the user to open it once, and say that it was not run.
6. **Correct what is broken,** at most three rounds.
7. **Look at it:** the gate, part 3 of the same page, one round. That it works does not say that it looks right. Then hand over.

## Form
| Given | Build |
|---|---|
| Nothing technical | One HTML file: styles and script inside, no network, no framework |
| An existing project | In its framework, with its components, tokens, names and folders. No new framework, no new package without a yes |
| A changed wish for an existing prototype | In its file. Touch only the screens and states concerned; keep the rest working; run its scenarios again |
| No way to make files or run code | Screens as text or drawings, with what happens on each action. Say that nothing was run |

## From other material
- **A screenshot:** rebuild what can be seen. Behaviour, hidden states, exact sizes and fonts are assumptions.
- **An API, signals or state logic:** keep apart what was asked for and what was confirmed. Every request has: sent, waiting, confirmed, refused, no answer, not reachable. Show success only after it was reported. Mark simulated answers.
- **"Three alternatives":** three ideas of structure or emphasis for the same task and the same content, not three colours. Rules and a check for copies: `xnm-art-direction`.
- **"Nicer, but keep the flow":** steps, texts and rules stay; say what of the look changed and why.

## Work that looks made on purpose
Rules for every page, purpose, type of 14 to 16, room and windows: `html-page.md` in the references of `xnm-presentation-website`. A demonstration for others, or anything that will be tried with people: take the shell, `prototype-shell.md`.

How much direction and critique the job needs: part 1 of `visual-gate.md` of `xnm-visual-design-review`.

Start from the task and the design system of the project. Without one, decide a few things and keep to them: one family of type with clear steps, one spacing step, one accent colour, one kind of corner.
- The most important thing is the largest or the first. Everything else is quieter.
- Real content: names, amounts, dates and long words that could occur. Mark invented numbers as examples where somebody could take them for real ones. No "lorem ipsum".
- Habits that make every page look alike, to be used only with a reason: colour gradients, a card around everything, cards in cards, shadows everywhere, rows of numbers nobody asked for, small pictures from the emoji set as icons, explaining text above each part.
- Every control that looks usable does something. What is out of scope answers, or looks switched off and says why.
- Labels, headings and focus that work without a mouse. Text of at least 4.5:1 contrast.
- What the browser draws belongs to the page: `color-scheme` for its theme, `accent-color` from its main colour, fields in its typeface. Selection, scrollbar, underline: "What the browser draws" in `finish.md` of `xnm-visual-hierarchy-design`.

## States and showing them
Include the states the feature can really be in, among: loading, empty, one, many, error, waiting, confirmed, refused, no answer, disabled, selected. Give each an address (`?state=error`) or an event, so that it can be shown and checked.

For a review meeting add a bar that switches states, and only with `?review` in the address. It lies outside the product, looks different from it, and is not in normal pictures. "Start again" always brings back the same beginning.

To try what goes wrong, let all requests go through one small function that reads the address: `?net=slow`, `?net=fail`, `?net=refuse`, `?net=lost` (done, but the answer never comes), `?net=conflict`, `?net=signedout`.
```js
const net = new URLSearchParams(location.search).get('net') || 'ok';
const ask = (what, answer) => new Promise((yes, no) => setTimeout(() => { if (net === 'lost') { done.add(what); return; } if (net === 'ok' || net === 'slow') { done.add(what); yes(answer); } else no(net); }, net === 'slow' ? 4000 : 400));
```
Say in the hand-over that these answers are simulated. A screen that waits needs its own limit for "no answer".

Keep `window.prototypeState` up to date with the state in plain names. Then a scenario can ask for it.

## Nothing real
Payments, orders, messages and saving are simulated. Nothing leaves the page. No real personal data.

## Hand over
The file; what can be tried, in one line; what is simulated or assumed; what was run and seen, the gate in one line, and what was not checked; the next question. For engineering also: scenarios with their results, states that were checked and not checked, known limits. Do not paste a long account of the work.

To go on in another chat, bring the file and its scenarios. The session card of `xnm-design-workflows` names the version, the decisions, what is simulated and what is open.

---

## File: `references/sound-haptic.md`

# Sound and vibration in a prototype and in a design file

**If and only if the design asks for them.** It does when one of these is in the material:
- the brief, the specification or the design names a sound, a tone, a voice, a vibration or a feel at some moment;
- the product that is there already sounds or vibrates at this moment, and the moment stays;
- a rule that applies here asks for it: a law, a standard, a guideline of the platform or the team, an industry pack.

None of them: leave it out in silence. No cue, no layer, no page, no line in the answer, no question whether some are wanted. One of them: every moment it names is covered, in the prototype and in the design file, as below. A moment that is not named gets nothing; "a sound for every tap" is no reading of "the payment has a sound".

## The list of cues
One row for each moment, before anything is built. Values come from the source; a value nobody gave is a proposal and called so.

| Column | Holds |
|---|---|
| Moment | What happened, not which button: "payment accepted" |
| Meaning | What a person understands without looking |
| Sound | Notes or file, length, loudness against the rest; or none |
| Vibration | Pattern on and off in ms, where it is felt; or none |
| Seen as well | The sign on the screen that says the same |
| Rank | Which one is heard when two come at once |
| Off when | Silent mode, do not disturb, a setting; what stays even then, and by which rule |
| From | The source, or "proposed" |

## Rules
| Code | Rule |
|---|---|
| CUE-01 | Nothing is told by sound or vibration alone: the same is seen |
| CUE-02 | One meaning, one cue, everywhere; two meanings never share one |
| CUE-03 | Two at once: the higher rank is heard, the lower one is held back or dropped, as the list says. They never lie over each other |
| CUE-04 | Nothing sounds before a person has touched the page, and everything can be switched off, apart from what a rule keeps on |
| CUE-05 | What a device cannot do is said and shown as a pattern; it is never reported as felt |
| CUE-06 | Loudness, feel and whether people tell two cues apart are found out on the real device with people, not in a browser |

## In the HTML prototype
`STUDY.cues` in `prototype-shell.html`; without it the page shows nothing about sound.
```
cues: {
  paid: { means: 'Paid', when: 'The bank has accepted', also: 'Tick and "Paid"', from: 'Specification 4.2',
          sound: [[660, 90], [0, 40], [990, 140]],     // [pitch in Hz, ms, loudness 0 to 1]; pitch 0 is a pause
          haptic: [30], rank: 1 }                      // ms on, off, on ...
}
```
- `data-cue="paid"` on a screen plays it when the screen opens, on a control when it is pressed; `cue('paid')` in part 5 at any other moment.
- The researcher sees each cue as a pattern beside the prototype, switches sound and vibration off to test without them, and finds every cue in the log with what really came out: `sound`, `sound off`, `haptic shown only`. "About" lists all cues with a button to play them. On the participant's screen nothing of this is seen.
- Tones are made by the browser, so the file stays whole. A recorded sound of the team: decode it from a `data:` address in part 5 and call it at the same moment.
- **Vibration:** Android browsers vibrate; iPhones, iPads and computers do not from a web page. If the question of the test is how it feels, `xnm-native-prototype` or the real hardware.

## In Figma
Layers make no sound, so the design says it beside the screen, never inside it:
- **A mark at the moment:** outside the frame, on the side of the element, joined by a thin line: icon for sound or vibration, the name of the cue, its length. Kept in one group "Cues", so that it can be hidden and never goes to export.
- **A page "Sound and vibration":** the list above, each cue with its pattern drawn to scale (pitch and length as bars, vibration as blocks below on the same time line), and one time line for each flow in which two cues can meet.
- **Names:** `cue/<moment>`; the same name in the prototype, the specification and the sound files.
- In the prototype view of Figma a cue can only be shown. Say so, and give the HTML prototype when it has to be heard.

## Hand over
The list of cues, what was heard and felt on which device, and what was only shown.

**Sources:** Vibration from web pages: W3C Vibration API, and the table of browsers of MDN; look it up when the target browser matters. Sound only after a gesture: autoplay rules of the browsers. "Not by one sense alone" follows WCAG 2.2, 1.3.3 and 1.4.1, carried over to sound and touch by our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
