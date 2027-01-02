# xnm-presentation-website

> Present a UX strategy as a website for a meeting (use cases with IDs, prototypes that move with the steps, video), or a design review, benchmark or findings as a report website: logo, left menu, two languages, fixed top bar and footer with author, version and date. Use for a demo to management or a client, or for a report people open in a browser. Not for slides or what the findings should say (xnm-findings-presentation), the strategy itself (xnm-ux-strategy), use cases as a specification (xnm-use-case-writer) or only a prototype (xnm-figma-to-prototype).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Presentation Website

Use when a UX strategy has to be shown and believed: people see why, see each use case, and see it work in the same place. The page is a presentation, not a product website and not the specification.

**A report, not a demo?** A design review, a benchmark, findings: `references/report.md` and `scripts/report_site.py`; the process below is for the strategy with use cases. Both keep to `references/html-page.md`, which holds for every HTML page of this library.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-presentation-website.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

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

## File: `references/device-frames.html`

<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Device frames</title>
<!-- Frames that make a screen look like the device it runs on. No script, no picture, no network, no maker's design: any page and any assistant can use them.
How: 1. copy the part between "devices" and "end of devices" into the styles of your page. 2. Put the picture or the live screen where SCREEN stands:
<div class="device phone"><div class="screen"><span class="strip"></span> SCREEN <span class="strip end"></span><span class="edge"><span></span></span></div></div>
Kinds: phone, tablet, laptop, monitor, browser, display. Everything grows with the width of the screen. The width comes from the picture, or give the device a width.
The bar takes its colour from --bar and --bar-ink: set them to the top of your picture, for example style="--bar:#101820;--bar-ink:#fff". Nothing of the picture is covered. -->
<style>
/* devices */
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
body{margin:0;padding:32px;font:15px/1.5 system-ui,sans-serif;color:#1b222b;background:#f5f7f9;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:40px 32px;align-items:end}figure{margin:0}figcaption{margin-top:14px;text-align:center;color:#59636f}figcaption b{color:#1b222b}.device{width:100%;box-sizing:border-box}.n .device{width:290px}.ui{background:#fff;padding:20px;box-sizing:border-box}.ui small{display:block;color:#59636f}.ui strong{display:block;font-size:18px}.p{height:430px}.p>b{font-size:20px}.card{margin:14px 0;padding:14px;border-radius:10px;background:#e9f0fc}.card u{display:inline-block;margin-top:10px;padding:5px 12px;border-radius:6px;background:#1857c9;color:#fff;text-decoration:none}.ui p{margin:0;padding:11px 0;border-top:1px solid #dfe4ea}.w{display:grid;grid-template-columns:28% 1fr;gap:20px;aspect-ratio:16/9;overflow:hidden}.w i{display:block;height:9px;margin-top:14px;border-radius:5px;background:#e2e7ed}.v{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;aspect-ratio:16/7;background:#0f1a26;color:#fff}.v div{padding:16px;border-radius:10px;background:#1c2c3e}.v small{color:#b5c2d1}.v strong{font-size:22px}
</style></head><body>
<figure class="n"><div class="device phone"><div class="screen"><span class="strip"></span><div class="ui p"><b>Your box</b><div class="card"><small>Next box</small><strong>Thursday, 12 March</strong><u>Skip this week</u></div><p>Contents</p><p>Payment</p><p>Address</p></div><span class="strip end"></span><span class="edge"><span></span></span></div></div><figcaption><b>phone</b> A telephone. A picture that already has its own bar: add the class full</figcaption></figure>
<figure class=""><div class="device tablet"><div class="screen"><span class="strip"></span><div class="ui w"><nav><b>Orders</b><i></i><i></i><i></i></nav><div><b>Today</b><p>Kettle, steel</p><p>Desk lamp</p><p>Rug, small</p></div></div><span class="strip end"></span><span class="edge"><span></span></span></div></div><figcaption><b>tablet</b> A tablet</figcaption></figure>
<figure class=""><div class="device laptop"><div class="screen"><span class="strip"></span><div class="ui w"><nav><b>Orders</b><i></i><i></i><i></i></nav><div><b>Today</b><p>Kettle, steel</p><p>Desk lamp</p><p>Rug, small</p></div></div><span class="strip end"></span><span class="edge"><span></span></span></div></div><figcaption><b>laptop</b> A laptop</figcaption></figure>
<figure class=""><div class="device monitor"><div class="screen"><span class="strip"></span><div class="ui w"><nav><b>Orders</b><i></i><i></i><i></i></nav><div><b>Today</b><p>Kettle, steel</p><p>Desk lamp</p><p>Rug, small</p></div></div><span class="strip end"></span><span class="edge"><span></span></span></div></div><figcaption><b>monitor</b> A screen on a desk</figcaption></figure>
<figure class=""><div class="device browser"><div class="screen"><span class="strip"></span><div class="ui w"><nav><b>Orders</b><i></i><i></i><i></i></nav><div><b>Today</b><p>Kettle, steel</p><p>Desk lamp</p><p>Rug, small</p></div></div><span class="strip end"></span><span class="edge"><span></span></span></div></div><figcaption><b>browser</b> A website, on any computer</figcaption></figure>
<figure class=""><div class="device display"><div class="screen"><span class="strip"></span><div class="ui v"><div><small>Outside</small><strong>12°</strong></div><div><small>Next stop</small><strong>18 min</strong></div><div><small>Charge</small><strong>64 %</strong></div></div><span class="strip end"></span><span class="edge"><span></span></span></div></div><figcaption><b>display</b> Built in: a vehicle, a machine, a kiosk</figcaption></figure>
</body></html>

---

## File: `references/files.md`

# The content file, the brand file and the bridge

`scripts/presentation_site.py example FOLDER` writes a complete example (invented). Change it, instead of beginning with an empty file.

Every text is a string, or one string for each language: `{"en": "...", "fr": "..."}`. Text is shown as it is written; HTML in it does nothing.

## What stands where
| View | Holds |
|---|---|
| Overview | Title as a promise, status, author, date, version, the prototype or picture; then the direction and the audience |
| Strategy | Problem and direction side by side, principles, measures as bars (today and target), what is not done |
| Use cases | The list: ID, name, goal, who, priority |
| One page for each use case | Goal, who, start, condition, end; the flow with its branches beside the prototype; then what is known, decisions, measures, open questions |
| Prototype | Every prototype at full size, with a start for each use case |
| What comes next | Steps with their result, sources |

One view is open at a time and has its own address (`#uc-box-01`), so a link leads straight to a use case. **Present** hides the menus: the right arrow goes through the steps, then to the next view; Escape leaves. In print every view is a section of its own.

## site.json
| Key | Meaning |
|---|---|
| `title`, `promise`, `status` | Headline, one sentence, and what kind of paper this is (draft, invented, confidential) |
| `languages` | Codes, the original first: `["fr", "en"]`. One entry: no switch |
| `labels` | Words of the page for each language: `{"fr": {"strategy": "Cap", ...}}`. English is built in; `check` lists what is missing |
| `author`, `date`, `version` | Shown on the overview and in the footer. The date is text, written as the language writes it |
| `hero` | `{"demo": {"prototype": ID, "go": PLACE}}`, or `video`, or `picture` |
| `strategy` | `problem`, `direction`, `audience`, `principles` (`title`, `text`), `measures` (`name`, `today`, `target`, `scale`, `unit`, `how`), `not` |
| `use_cases` | See below |
| `prototypes` | `id`, `name`, `note`, `file`, `kind` (`phone`, `tablet`, `desktop`, `wide`), `size` ([width, height], if another). `file` may be one for each language |
| `next` | `when`, `what`, `result` |
| `sources` | List of texts |

### A use case
| Key | Meaning |
|---|---|
| `id`, `name`, `goal` | `UC-BOX-01`; what the person does; what it is good for |
| `actor`, `priority`, `trigger`, `before`, `success` | Who, how important, what starts it, what must be true, when it is done |
| `insight`, `basis` | What is known, and `research`, `data`, `complaint` or `assumed` |
| `flow` | Steps: `by` (`person` or `system`), `text`, and `go`: the place in the prototype that shows this step |
| `otherwise` | `when`, `then`, and `at`: the number of the step it leaves from. Without `at` it can happen at any time |
| `decisions` | `choice`, `why`, `instead` |
| `measures`, `open` | Lists of texts |
| `demo`, `video`, `picture` | `{"prototype": ID, "go": PLACE}` · `{"name", "file", "poster", "captions", "transcript"}` · `{"file", "alt"}` |

## brand.json
| Key | Meaning |
|---|---|
| `name` | Name of the company or team, used where no logo is |
| `logo`, `logo_on_band` | Files beside brand.json: for the light header, and for the dark band and the footer. SVG or PNG |
| `copyright`, `notice` | `© 2026 Name`; a line such as "Confidential" |
| `colours` | `accent`, `ink`, `paper`, `band`, `on_band` as `#rrggbb`. Take them from the design system of the team |
| `font`, `font_files` | A font family, and files with `family`, `file`, `weight` that the team may pass on. None: the fonts of the device |
| `radius` | Corner radius in pixels |

The layout is the same for everybody; only this file changes the look. Keep one for each brand and choose with `--brand`.

## The bridge
The page and a prototype talk by message. A prototype without the bridge still works; it only does not follow the steps. Put this into the prototype and give it a function `go(place)` that shows a place, and `say(lang)` if it has its texts in several languages:

```js
let at = 'start';
function shown(place) { at = place; parent.postMessage({at: place}, '*'); }        // call it at the end of go()
addEventListener('message', e => {
  const m = e.data || {};
  if (m.lang) say(m.lang);
  if (m.go && m.go !== at) go(m.go);
});
addEventListener('keydown', e => {
  if (/^(Arrow(Left|Right)|Page(Up|Down)|Escape)$/.test(e.key)) parent.postMessage({key: e.key}, '*');
});
if (location.hash === '#embed' || document.documentElement.hasAttribute('data-embed')) { /* hide your own title and menus */ }
```

- Unknown places are ignored, never an error.
- A place can carry a variant after a colon, `warning:small`; the prototype reads it.
- Everything is in the prototype's one file: styles, scripts, pictures, 3D library. A frame opened from a disk cannot fetch.
- A frame exists only while its view is open, so ten use cases do not run ten animations.
- Animation respects `prefers-reduced-motion`. Sound starts only after a press.

## Before the meeting
Open the page on the computer of the meeting, without network. Go through it once with the arrow keys. Check both languages, the date and the version. Keep the one-file version and a recording as a reserve.

---

## File: `references/html-page.md`

# Every HTML page that is handed over

For each page made with these skills: prototype, report, board, tool. Read before the first line is written, and once more before it goes out. A design system or an agreed look decides colours and type; the rest holds all the same.

**Which rules for what.** Report, board, and the frame around a prototype: all. **The product itself** (screens of a prototype, a start page, an app): its look comes from its own direction, so HTM-02, 07, 09, 13, 14, 16, 17, 21, 23 and 24 do not bind it; a strong ground, very large letters or a face with character are right there when the direction says so. The others hold.

## Purpose first
Write one sentence before building: **who opens this, to do what, and what do they know or have afterwards?** The top of the page answers three questions without scrolling: what is this, why does it exist, what can I do here. A page that begins with controls and no reason has missed this.

## Rules
| Code | Rule |
|---|---|
| HTM-01 | The first screen says what the page is for, and shows its main thing or its one main action |
| HTM-02 | **Type in clear steps,** told apart by size, weight and tone together, not by one of them: title of the page 24 to 32 bold, title of a part 22 bold, small title 16 semibold, text 15, tables and controls 14, notes 13. Quieter text is still easy to read: at least 78 % of the ink, a menu 90 %, 7 to 1 on the ground; the first number 28 to 30. No size between these. A second typeface may carry the titles (`font_head` in the brand file) if it goes with the first; two are the most |
| HTM-03 | The room is used. In a wide window what belongs together stands side by side and stays open. Something is hidden behind a button only when there is no room; no panel covers what one is working on |
| HTM-04 | **Works on every device.** Looked at from 320 to 2560 wide, touch and pointer, and with a phone on its side (844 by 390): 320, 390, 768, 1024, 1440, 1920, 2560. **Nothing is lost on a small window:** every text, picture and control of the wide one is still there, arranged another way (stacked, wrapped, a card, a folded menu), never hidden, cut with dots or out of sight at the side; compare the two, section by section. Nothing runs out sideways, nothing lies on something else, no title is cut; targets for a finger are 44 high; when the menu at the left folds away, its button stands at the top left before the logo, on the side from which the menu comes; bars get lower when the window is low; on very wide windows the content stays in the middle and lines stay short |
| HTM-05 | Every control says what it does and shows its present state. A switch shows all its values. Something with an effect elsewhere says what will be seen there |
| HTM-06 | One main action in a view, the rest quieter. Order comes from space and alignment, then from lines, last from boxes |
| HTM-07 | Quiet ground, one accent, thin lines. No emoji as icons, no gradients or shadows without a job, no card around everything. No large areas of a strong brand colour: bars, menu and opening stay light, the accent stands in buttons, the chosen item and charts |
| HTM-08 | Real words. No placeholder, no text that explains the page's own making |
| HTM-09 | **Top bar and footer stay in place** and carry one light tone that is clearly not the content (about 14 % of the accent on white, with a line; text on it is a deep shade of the same accent, never grey, which looks dull on a tint); **the content between them is plain** white, or plain dark, and never fades out of the tone of the bar. Text on the bars keeps 4.5 to 1. Top left a logo as on any website: the team's own, or a plain mark from the initials of the company or the author, never a drawn stand-in for a logo; beside it the name of the page, larger and bolder than the menu, without a line between, on the same left edge as the content below. A menu in the bar stands in its middle. Footer, one short line: company and department, author, version with the day it was released, and how it may be passed on (Confidential unless said otherwise). Ask once for a name that is missing; never invent it. What is simulated or assumed is said |
| HTM-14 | **Languages and light or dark** at the top right, quiet: a globe with the full name of the language and a list to choose from, and beside it one round button, moon or sun; on small windows both are icons. No row of boxes. The choice is kept. Both themes are looked at: text, charts, logo, chosen buttons. A prototype keeps the theme of its design; only the frame around it changes |
| HTM-15 | **Tables can be read and used:** the head stays, every second row has a light tone, thin lines between the columns, a press on the head sorts, from nine rows on there is a search. **No scrolling sideways:** text wraps, columns without any value are left out on the page, and on a phone each row becomes a card with the names of its columns. A row changes its colour under the pointer only if it can be pressed |
| HTM-10 | Several languages: the language of the reader first, then English, and every text in both. **The typeface has the letters of every language used:** the typeface of the device by default, with one named for Japanese, Korean, Chinese, Thai, Arabic, Hebrew and Hindi; an own typeface only after its letters were checked. More line height for scripts with marks above and below, no letter spacing, and right-to-left languages turn the whole page |
| HTM-16 | A button that does something with data or leads on has an icon before its words: download, copy, delete, start, again, next. The icon never stands alone unless everybody knows it, and then it has a name for screen readers |
| HTM-17 | **Key figures: calm, precise, of value.** One tile leads, on a deep shade of the accent with white figures, a thin bar when it is a share. The others are white with a fine line and a soft shadow, figures of 32 to 38 in the colour of the text, their meaning as a short stroke of colour at the top edge; a zero is quiet. No row of pastel boxes in every colour, and no small grey figures. Colours of charts are few, deep and tested for colour blindness; red, amber and green are kept for their meaning |
| HTM-18 | **Every chart explains itself:** what it shows (title as a sentence), how to read it, what the groups or cards mean. Colour carries the order: what matters most is the strongest |
| HTM-19 | **A screen stands in its device** (phone, tablet, laptop, monitor, browser, built-in display) that looks like one: even rim, metal edge, keys, camera, corners that grow with its size; never a black box with round corners. Copy it from `device-frames.html` beside this page: styles only, for any page and any assistant, no maker's design. The whole device is seen, and nothing of the picture is covered. Before and after stand as a pair: two grounds, sign and word, what changed marked, an arrow between |
| HTM-20 | One way through the page. Where the menu is always seen there is no "Back" and "Next"; they appear where the menu is folded away. **On a small window the menu folds into one button at the top left** (three lines, 44 by 44) and opens on the same side, with the present page marked; it closes on a choice, a press outside and Escape. No row of tabs that runs out of the window. **Every state has a way back that can be seen:** whoever opens a view that hides the frame is told on entering how to return, and the button, Escape and the browser's Back all do it. Corners of controls are 6 to 8, no pills around a list to choose from |
| HTM-21 | **A long page has a rhythm.** Not every part is a heading with a list in two equal columns: the most important one stands on a solid ground, a sequence is a path, a warning has its own ground, words to be spoken stand as a quote, facts get a sign. No two neighbours look alike. Bold belongs to the title and the chosen item, not to every line |
| HTM-22 | A list or table is there for somebody who does something with it; the page says for whom and what. Otherwise it goes, or is folded away |
| HTM-23 | **A heading of a group in a menu is seen to be one:** a line above it, smaller and bolder in the accent, no hand and no ground under the pointer, its entries set in below it. It never looks like an entry that does not answer. What can be pressed looks pressable, everything else does not |
| HTM-24 | The name of the page and what it is stand on one line with a fine line between them, name bold, the rest lighter. Two lines only where there is no room |
| HTM-25 | **Pictures and movement have a job here,** or there are none; no photograph is imitated in SVG or CSS. Before one is chosen or made: `imagery-and-motion.md` in the references of `xnm-art-direction` |
| HTM-26 | **A small mark `XNM`** stands in the corner at the bottom right of a report, a presentation and a board: 9 to 11 high, pale, drawn by the style alone so that no screen reader speaks it, never over words or controls. `"watermark": false` in the file leaves it out, also when the user says so once. **Never on a prototype or a product,** where it would change what people are tested with |
| HTM-11 | Pointer, touch and keyboard work; focus can be seen; text has a contrast of 4.5 to 1 |
| HTM-12 | One theme through a flow, chosen from the scene it tells. The other theme is shown as pairs in a part of its own |
| HTM-13 | It looks like the website of a careful company: white ground, a wide first picture that shows the thing itself, one solid button, corners of 4 to 6, much room around few things. The manner may be learned from good sites; no name, logo, colour code, text or picture of another company goes in |

## Before it goes out
Open it in the three windows, take a picture of each and look, through part 3 of `visual-gate.md` of `xnm-visual-design-review`: what is seen first, is it the purpose, what is too large, what is covered, what is empty. Correct, look again. Then press every control once.

| Weak | Strong |
|---|---|
| A white page with large buttons and "Start test" | Why the study exists and what it decides, then the way to the session |
| A panel over the design, opened and closed for each step | Tasks, design and controls side by side |
| "Scenario 3" | A switch "Connection: On, Off", Off marked, "The next request is not sent. Back to On: it is sent again" |
| Everything 20 to 28 px | 14 to 16 for reading, one number at 30 |

The sizes are our own rule for pages read at a desk; the contrast is WCAG 2.2, 1.4.3.

---

## File: `references/report-example.html`

<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Skipping a box, design review</title><style>:root{--accent:#1857c9;--ink:#131c2b;--paper:#ffffff;--band:#0f2f6b;--on-band:#ffffff;--accent0:#1857c9;--critical:#c0324b;--major:#dd7f2a;--minor:#3f74c9;--best:#a3aebd;--done:#0f8a70;--helped:#dd7f2a;--failed:#c0324b;--s0:#2b5fd9;--s1:#d97b2f;--s2:#0e9c8a;--s3:#8a5cd0;--s4:#c99a1a;--s5:#d2557e;--font:var(--sans);--head:var(--font)}[data-theme=dark]{--critical:#e2657a;--major:#e59a55;--minor:#7ba6ec;--best:#7f8b9b;--done:#35ad92;--helped:#e59a55;--failed:#e2657a;--s0:#5b8af0;--s1:#cf7a34;--s2:#2aa794;--s3:#a078e0;--s4:#b8902c;--s5:#dd6c93;}
/* A report as a website. Colours, font and logo come from the brand file; nothing of a brand stands here. */
/* one typeface for everything: the one of the device, which knows its scripts; the language of the page chooses the forms for its own script */
:root{--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,system-ui,sans-serif}:root:lang(ja){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Hiragino Sans","Yu Gothic UI","Yu Gothic",Meiryo,"Noto Sans JP","Noto Sans CJK JP",system-ui,sans-serif}:root:lang(ko){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif}:root:lang(zh){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei UI","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC",system-ui,sans-serif}:root:lang(zh-TW),:root:lang(zh-Hant),:root:lang(zh-HK){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang TC","Microsoft JhengHei UI","Microsoft JhengHei","Noto Sans TC","Noto Sans CJK TC",system-ui,sans-serif}:root:lang(th){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Leelawadee UI",Thonburi,"Noto Sans Thai",system-ui,sans-serif}:root:lang(ar),:root:lang(fa),:root:lang(ur){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Geeza Pro","Noto Sans Arabic",Tahoma,system-ui,sans-serif}:root:lang(he){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Arial Hebrew","Noto Sans Hebrew",system-ui,sans-serif}:root:lang(hi),:root:lang(mr),:root:lang(ne){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Nirmala UI","Kohinoor Devanagari","Noto Sans Devanagari",system-ui,sans-serif}:root:is(:lang(th),:lang(ar),:lang(fa),:lang(ur),:lang(hi),:lang(mr),:lang(ne)) body{line-height:1.8}:root:is(:lang(ja),:lang(zh),:lang(ko)) body{line-height:1.7}:root:lang(ko) body{word-break:keep-all}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}body{--soft:color-mix(in srgb,var(--ink) 78%,var(--paper));--line:color-mix(in srgb,var(--ink) 13%,var(--paper));--wash:color-mix(in srgb,var(--ink) 4%,var(--paper));--tint:color-mix(in srgb,var(--accent) 8%,var(--paper));--edge:color-mix(in srgb,var(--accent) 14%,#fff);--edge-line:color-mix(in srgb,var(--accent) 34%,#fff);--on:color-mix(in srgb,var(--accent) 50%,#0b1622);--fill:var(--accent);--was:#a9b3be;margin:0;height:100vh;height:100dvh;overflow:hidden;display:grid;grid-template:56px minmax(0,1fr) 34px / 264px minmax(0,1fr);background:var(--paper);color:var(--ink);font:15px/1.6 var(--font)}
h1,h2,h3,p,ul,ol,dl,dd,figure,blockquote{margin:0;padding:0}h1{font-family:var(--head);font-size:clamp(24px,2.3vw,32px);line-height:1.25;font-weight:700;text-wrap:balance}h2{font-family:var(--head);font-size:22px;line-height:1.35;font-weight:700;text-wrap:balance}h3{font-size:16px;line-height:1.45;font-weight:600}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#bar{grid-column:1/-1;display:flex;align-items:center;gap:20px;padding:0 28px;border-bottom:1px solid var(--edge-line);background:var(--edge)}.home{flex:none;width:236px;margin-inline-end:36px;min-height:36px;display:flex;align-items:center;color:inherit;text-decoration:none}.logo{height:28px;width:auto;max-width:180px;display:block}.name{font-family:var(--head);font-weight:700;font-size:17px;padding-inline-start:0;margin-inline-end:auto;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tongue,.theme button{height:36px;border:1px solid transparent;border-radius:18px;color:var(--ink);background:none}.tongue:hover,.theme button:hover{background:color-mix(in srgb,var(--paper) 70%,transparent);border-color:var(--edge-line)}.tongue{flex:none;position:relative;display:flex;align-items:center;font-size:14px}.tongue svg,.theme svg{width:18px;height:18px;flex:none;display:block;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.tongue svg{position:absolute;inset-inline-start:11px;pointer-events:none}.tongue::after{content:"";position:absolute;inset-inline-end:14px;width:6px;height:6px;border:solid currentColor;border-width:0 1.5px 1.5px 0;transform:translateY(-2px) rotate(45deg);pointer-events:none}.tongue select{appearance:none;-webkit-appearance:none;border:0;background:none;font:inherit;font-weight:500;color:inherit;height:34px;padding:0 30px;padding-inline-start:36px;border-radius:18px;cursor:pointer}.tongue option{background:var(--paper);color:var(--ink)}.theme{flex:none;display:flex}.theme button{width:36px;padding:0;display:grid;place-items:center}.theme [aria-pressed=true]{display:none}
#menu{display:none;flex:none;border:1px solid var(--line);background:none;border-radius:4px;min-height:40px;padding:0 14px;font-size:14px}
#side{overflow:auto;padding:24px 0;border-inline-end:1px solid var(--line);font-size:14px;line-height:1.4}#side a{display:block;padding:9px 20px;padding-inline-start:28px;color:color-mix(in srgb,var(--ink) 90%,var(--paper));font-weight:500;text-decoration:none;border-inline-start:3px solid transparent}#side a:hover{color:var(--ink);background:var(--wash)}#side [aria-current]{color:var(--accent);font-weight:700;border-inline-start-color:var(--accent);background:var(--tint)}.group{margin:16px 0 4px;padding:18px 28px 6px;border-top:1px solid var(--line);font-size:12px;line-height:1.35;font-weight:700;letter-spacing:.02em;color:var(--accent);cursor:default;user-select:none}.group~a{padding-inline-start:40px}.group:first-child{margin-top:0;padding-top:0;border:0}
main{overflow:auto;position:relative}section{display:none;padding:44px 56px 40px;max-width:1240px}section.now{display:block}section>header{margin-bottom:32px}.lead{margin-top:10px;font-size:16px;line-height:1.55;color:var(--soft);max-width:44em}.status{font-size:14px;color:var(--soft);margin-bottom:14px}section.first{max-width:none;padding-top:0}.open{margin:0 -56px 36px!important;padding:40px 56px 32px;border-bottom:1px solid var(--line)}.open>*{max-width:30em}.open .lead{max-width:40em}
section>*+*{margin-top:32px}.text p+p{margin-top:12px}.text,.note{max-width:44em}.points{padding-inline-start:18px;max-width:46em}.points li+li{margin-top:6px}.note{padding:16px 20px;background:var(--wash);border-radius:4px}figcaption,.cap{font-size:14px;line-height:1.5;margin-top:12px}figcaption b{display:block}.before>figcaption .before{color:var(--critical)}.after>figcaption .after{color:var(--done)}
.shot{position:relative;display:block;width:100%;padding:0;border:1px solid var(--line);border-radius:6px;background:var(--wash);overflow:hidden;cursor:zoom-in}.pic{position:relative;display:table;margin:0 auto}.shot img{display:block;max-width:100%;width:auto;height:auto;max-height:min(560px,62vh)}.one ul{margin-top:12px}.shot i{position:absolute;border:3px solid var(--accent);border-radius:6px}.shot.none{display:grid;place-items:center;min-height:240px;color:var(--soft);border-style:dashed;cursor:default}.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px}.one{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:36px;align-items:start}
.flow{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:28px;counter-reset:s}.flow li{counter-increment:s}.flow figcaption b::before{content:counter(s) ". "}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:32px}.cards h3{margin:14px 0 4px}.cards p{color:var(--soft);font-size:14px}
.src{font-size:13px;color:var(--soft);margin-top:12px!important}blockquote p{font-size:16px;line-height:1.45;max-width:34em}blockquote footer{margin-top:8px;color:var(--soft);font-size:14px}
.decide{display:grid;gap:0;border-top:1px solid var(--line)}.decide>div{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:8px 40px;padding:20px 0;border-bottom:1px solid var(--line)}.decide dl{display:grid;gap:8px;font-size:14px}.decide dl div{display:grid;grid-template-columns:110px minmax(0,1fr);gap:12px}dt{color:var(--soft)}.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.5}th{text-align:start;font-weight:500;font-size:13px;color:var(--soft);padding:0 18px 8px 0}td{padding:12px 18px 12px 0;border-top:1px solid var(--line);vertical-align:top}
.near{display:flex;justify-content:space-between;gap:12px;padding:8px 56px 48px;max-width:1240px}.near button{min-height:44px;padding:0 20px;border-radius:4px;border:1px solid var(--line);background:none;font-size:14px}.near button:last-child{background:var(--fill);border-color:var(--fill);color:#fff;font-weight:600;margin-inline-start:auto}.near button[hidden]{display:none}
#foot{grid-column:1/-1;display:flex;align-items:center;gap:28px;padding:0 28px;border-top:1px solid var(--edge-line);background:var(--edge);font-size:13px;color:var(--soft);white-space:nowrap;overflow-x:auto;scrollbar-width:none}#foot span{flex:none}#foot b{font-weight:500;color:var(--ink)}.last{margin-inline-start:auto}
#big{border:0;padding:0;width:100vw;height:100vh;max-width:none;max-height:none;background:rgba(12,16,22,.92)}#big>div{width:100%;height:100%;display:grid;place-items:center;padding:56px 24px 24px}#big img{max-width:100%;max-height:calc(100vh - 80px);display:block}#big button{position:absolute;right:20px;top:12px;min-height:40px;padding:0 16px;border-radius:4px;border:1px solid #fff;background:none;color:#fff;z-index:1}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(126px,1fr));gap:24px 0;border:1px solid var(--line);border-radius:8px;padding:22px 0}.stats>div{padding:0 24px;border-inline-start:1px solid var(--line)}.stats>div:first-child{border-inline-start:0}.stats b{display:block;font-family:var(--head);font-size:30px;line-height:1.1;font-weight:700;}.stats .label{margin-top:6px;font-size:14px;line-height:1.4}.sub{font-size:14px;line-height:1.5;color:var(--soft)}
.dot,.legend i,.tag i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-inline-end:8px;flex:none}.critical.dot,.critical>i{background:var(--critical)}.major.dot,.major>i{background:var(--major)}.minor.dot,.minor>i{background:var(--minor)}.best.dot,.best>i{background:var(--best)}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}.chart{border:1px solid var(--line);border-radius:8px;padding:22px 24px 18px}.chart.full{grid-column:1/-1}.chart>.sub{margin-top:4px}.chart>h3+*,.chart>.sub+*{margin-top:18px}.chart>h3+.sub{margin-top:4px}
.legend{list-style:none;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:var(--soft)}.legend li{display:flex;align-items:center}.legend+*{margin-top:16px}.legend.wide{margin-top:16px;display:grid;gap:8px;font-size:14px}.legend.wide b{margin-inline-start:auto;color:var(--ink);font-weight:600;font-variant-numeric:tabular-nums}
.bars{list-style:none;display:grid;gap:12px;position:relative}.bars li{display:grid;grid-template-columns:minmax(90px,32%) minmax(0,1fr) minmax(36px,auto);align-items:center;gap:14px;font-size:14px;line-height:1.35}.bars b{font-weight:600;font-variant-numeric:tabular-nums}.track{position:relative;display:flex;gap:2px;height:20px}.track i{display:block;height:100%;background:color-mix(in srgb,var(--ink) 22%,var(--paper));border-radius:0 4px 4px 0}.bars .on .track i{background:var(--fill)}.stack .track i{border-radius:0}.stack .track i:last-child{border-radius:0 4px 4px 0}.track u{position:absolute;top:50%;height:2px;background:var(--ink);transform:translateY(-1px)}.track u::before,.track u::after{content:"";position:absolute;top:-4px;height:10px;width:2px;background:var(--ink)}.track u::before{left:0}.track u::after{right:0}
.aim .track::after{content:"";position:absolute;left:calc(var(--goal)*100%);top:-6px;bottom:-6px;border-inline-start:1.5px dashed var(--soft)}.goal{font-size:13px;color:var(--soft);margin-top:10px!important}.goal::before{content:"";display:inline-block;width:18px;border-top:1.5px dashed var(--soft);margin-inline-end:8px;vertical-align:middle}
.dumb .track{align-items:center;background:linear-gradient(var(--line),var(--line)) center/100% 1px no-repeat}.dumb s{position:absolute;height:4px;background:color-mix(in srgb,var(--accent) 35%,var(--paper))}.dumb em{position:absolute;width:14px;height:14px;margin-inline-start:-7px;border-radius:50%;background:var(--was);border:2px solid var(--paper)}.dumb em.now{background:var(--fill)}
.share{display:flex;gap:2px;height:36px}.share i{display:flex;align-items:center;padding:0 10px;font:600 14px/1 var(--font);border-radius:4px;min-width:4px;overflow:hidden}
.heat{font-size:14px;table-layout:fixed}.heat thead th:first-child{width:24%}.heat thead th{text-align:center}.heat th{color:var(--ink);font-size:13px;vertical-align:bottom;padding:0 8px 8px}.heat tbody th{font-size:14px;text-align:start;vertical-align:middle;padding:0 14px 0 0}.heat td{border:2px solid var(--paper);border-radius:6px;padding:10px 8px;text-align:center;font-variant-numeric:tabular-nums;background:color-mix(in srgb,var(--fill) var(--p),var(--paper))}.heat .on th{font-weight:700}
.line{display:block;width:100%;height:auto;overflow:visible}.line text{font:12px var(--font);fill:var(--soft)}.line .end{font-weight:600;font-size:13px;fill:var(--ink)}.line .grid{display:inline;stroke:var(--line);fill:none}.hit rect{fill:transparent}.hit path{stroke:var(--soft);opacity:0}.hit:hover path,.hit:focus path{opacity:.6}.hit{outline:0}
.astable{margin-top:16px;font-size:13px}.astable summary{cursor:pointer;color:var(--soft);width:max-content}.astable .scroll{margin-top:10px}.astable table{font-size:14px}.astable th,.astable td{padding:7px 12px;border-inline-end:1px solid var(--line)}.astable table{border:1px solid var(--line)}.astable tr:nth-child(even) td{background:var(--wash)}.chart .src{margin-top:10px!important}
.issues{list-style:none;border-top:1px solid var(--line)}.issues li{display:grid;grid-template-columns:112px minmax(0,1fr) auto;gap:6px 24px;padding:18px 0;border-bottom:1px solid var(--line);align-items:baseline}.issues p{color:var(--soft);font-size:14px;max-width:46em;margin-top:3px}.issues .meta{font-size:14px;white-space:nowrap;margin:0}.issues a{color:var(--accent);font-weight:600;text-decoration:none}.issues a:hover{text-decoration:underline}.tag{display:inline-flex;align-items:center;font-size:13px;font-weight:600;white-space:nowrap}
.filter{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;font-size:14px}.chips{display:flex;flex-wrap:wrap;gap:6px}.chips button,.plain{display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border:1px solid var(--line);border-radius:5px;background:none;font-size:14px}.chips b{margin-inline-start:6px;font-weight:600}.chips [aria-pressed=true]{border-color:var(--accent);background:var(--tint);font-weight:600}.filter label{display:flex;align-items:center;gap:8px;color:var(--soft)}.filter input,.filter select{font:inherit;color:var(--ink);min-height:36px;border:1px solid var(--line);border-radius:5px;padding:0 10px;background:var(--paper);max-width:220px}.filter .chips{flex-basis:100%}.filter [data-open]{margin-inline-start:auto}.filter{gap:12px 12px}.filter+.list{margin-top:18px}
.list{border-top:1px solid var(--line)}.finding.even{background:var(--wash)}.finding{border-bottom:1px solid var(--line)}.finding summary{display:grid;grid-template-columns:112px minmax(0,1fr) minmax(0,240px) 16px;gap:4px 24px;align-items:baseline;padding:13px 12px;cursor:pointer;list-style:none;font-size:14px}.finding summary::-webkit-details-marker{display:none}.finding summary::after{content:"+";color:var(--soft);font-size:16px;line-height:1}.finding[open] summary::after{content:"–"}.finding summary:hover{background:var(--wash)}.what{font-weight:600}.at{color:var(--soft);font-size:14px}.finding .body{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:24px;padding:4px 12px 24px 148px}.finding dl{display:grid;gap:10px;align-content:start;font-size:14px}.finding dl div{display:grid;grid-template-columns:128px minmax(0,1fr);gap:12px}.empty{color:var(--soft)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:28px 56px}.facts .full{grid-column:1/-1}.facts p,.facts ul{margin-top:4px;color:color-mix(in srgb,var(--ink) 86%,var(--paper));font-size:14px}
.outcomes{list-style:none;display:grid;gap:0}.outcomes li{display:grid;grid-template-columns:minmax(120px,34%) minmax(0,1fr) auto;gap:4px 16px;align-items:center;padding:12px 0;border-top:1px solid var(--line);font-size:14px}.outcomes li:first-child{border-top:0}.outcomes .sub{grid-column:2/-1}.marks{display:flex;flex-wrap:wrap;gap:6px}.marks i{width:20px;height:20px;border-radius:50%;background:var(--done)}.marks .helped{background:linear-gradient(90deg,var(--helped) 50%,color-mix(in srgb,var(--helped) 28%,var(--paper)) 50%)}.marks .failed{background:none;border:3px solid var(--failed)}
.prio{display:grid;grid-template-columns:24px minmax(0,1fr);gap:6px 10px}.up{writing-mode:vertical-rl;transform:rotate(180deg);text-align:center;font-size:13px;color:var(--soft)}.right{grid-column:2;text-align:center;font-size:13px;color:var(--soft)}.nine{display:grid;grid-template-columns:auto repeat(3,minmax(0,1fr));gap:4px}.axis{font-size:13px;color:var(--soft);align-self:center;padding-inline-end:8px}.axis.x{text-align:center;padding:4px 0 0}.cell{min-height:84px;background:var(--wash);border-radius:5px;padding:10px;display:flex;flex-wrap:wrap;gap:6px;align-content:flex-start}.cell.best{background:var(--tint);box-shadow:inset 0 0 0 1.5px var(--accent)}.hint{width:100%;font-size:13px;font-weight:600;color:var(--accent)}.chip{background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:4px 9px;font-size:14px;line-height:1.35}
#tip{position:fixed;z-index:20;max-width:300px;padding:8px 12px;border-radius:6px;background:var(--ink);color:var(--paper);font-size:13px;line-height:1.5;white-space:pre-line;pointer-events:none}#tip[hidden]{display:none}
@media(max-width:1000px){body{grid-template-columns:minmax(0,1fr)}#menu{display:block}#side{display:none;position:fixed;z-index:9;inset-inline-start:0;top:56px;bottom:34px;width:min(320px,88vw);background:var(--paper);box-shadow:16px 0 40px rgba(0,0,0,.18)}#side.on{display:block}section{padding:36px 32px 28px}.open{margin:0 -32px 32px!important;padding:40px 32px}.near{padding:8px 32px 40px}}
.grid-lines{border:1px solid var(--line)}.data .scroll{max-height:70vh;overflow:auto;border-radius:8px}.grid-lines th{position:sticky;top:0;z-index:1;background:var(--tint);text-align:start;padding:0;border-bottom:1px solid var(--line);border-inline-end:1px solid var(--line)}.grid-lines th button{width:100%;border:0;background:none;text-align:start;font-size:14px;font-weight:600;padding:11px 26px 11px 14px;position:relative}.grid-lines th button::after{content:"";position:absolute;right:11px;top:50%;width:7px;height:7px;border:solid var(--soft);border-width:0 1.5px 1.5px 0;transform:translateY(-70%) rotate(45deg);opacity:.4}.grid-lines [aria-sort=ascending] button::after{transform:translateY(-20%) rotate(225deg);opacity:1}.grid-lines [aria-sort=descending] button::after{opacity:1}.grid-lines td{padding:11px 14px;vertical-align:top;border-inline-end:1px solid var(--line)}.grid-lines .even{background:var(--wash)}.find{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:12px;font-size:14px;color:var(--soft)}.find label{display:flex;align-items:center;gap:10px}
/* dark: the same page on another ground; the brand's accent is lifted so that it can be read */
html{color-scheme:light}html[data-theme=dark]{color-scheme:dark;--paper:#161b21;--ink:#e7ebef;--accent:color-mix(in srgb,var(--accent0) 50%,#fff)}[data-theme=dark] body{--fill:color-mix(in srgb,var(--accent0) 82%,#fff);--was:#6b7682;--tint:color-mix(in srgb,var(--accent) 13%,var(--paper));--edge:color-mix(in srgb,var(--accent) 9%,#29333d);--edge-line:#4a5866;--on:color-mix(in srgb,var(--accent) 30%,#fff)}.night{display:none}[data-theme=dark] .day{display:none}[data-theme=dark] .night{display:block}[data-theme=dark] .plate{background:#fff;border-radius:4px;padding:3px 7px}
input[type=search]{font:inherit;color:var(--ink);min-height:36px;border:1px solid var(--line);border-radius:5px;padding:0 10px;background:var(--paper)}
[dir=rtl] .track{direction:ltr;transform:scaleX(-1)}[dir=rtl] .line{direction:ltr}
#bar,#foot,#foot b,.tongue,.theme button,#menu{color:var(--on)}#foot b{font-weight:600}#menu{border-color:var(--edge-line)}
.home{gap:10px}.firm{font-size:16px;font-weight:700;color:var(--on);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#foot svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;vertical-align:-2px;margin-inline-end:6px}
.tongue,.theme button{border-radius:6px}.tongue select{border-radius:6px;outline-offset:-2px}.tongue:has(:focus-visible){background:var(--paper)}
.stats{border:0;padding:0;gap:14px;grid-template-columns:repeat(auto-fit,minmax(136px,1fr))}.stats>div,.stats>div:first-child{position:relative;overflow:hidden;border:1px solid var(--line);border-radius:12px;padding:22px 20px 18px;--c:var(--fill);background:var(--paper);box-shadow:0 1px 2px rgba(12,22,40,.05),0 10px 24px -18px rgba(12,22,40,.35)}.stats>div::before{content:"";position:absolute;inset-inline-start:20px;top:0;width:32px;height:4px;border-radius:0 0 4px 4px;background:var(--c)}.stats b{font-size:36px;line-height:1;font-weight:700;letter-spacing:-.02em;color:var(--ink)}.stats .label{margin-top:12px;font-weight:600;color:var(--ink)}.stats .dot{display:none}
.stats .critical{--c:var(--critical)}.stats .major{--c:var(--major)}.stats .minor{--c:var(--minor)}.stats .best{--c:var(--best)}.stats .done{--c:var(--done)}.stats>div.sum.sum{border-color:transparent;background:linear-gradient(135deg,color-mix(in srgb,var(--accent0) 62%,#0a1430),#0a1430 130%);color:#fff;box-shadow:0 16px 32px -20px color-mix(in srgb,var(--accent0) 70%,#0a1430)}.stats>.sum::before{display:none}.stats>.sum b,.stats>.sum .label{color:#fff}.stats>.sum .sub{color:#d3dcee}.meter{display:block;height:4px;margin-top:14px;border-radius:4px;background:rgba(255,255,255,.22);overflow:hidden}.meter i{display:block;height:100%;border-radius:4px;background:#fff}.stats>div.none:not(.sum){box-shadow:none;--c:var(--line)}.stats>.none:not(.sum) b,.stats>.none:not(.sum) .label{color:var(--soft)}
.read{font-size:13px;line-height:1.55;color:var(--soft);max-width:60em;margin-top:6px!important}.read b{color:var(--ink);font-weight:600;margin-inline-end:4px}.chart>.read+*{margin-top:18px}
.cell{--k:6%;background:color-mix(in srgb,var(--accent) var(--k),var(--paper));min-height:92px;border-radius:8px}.z0{--k:5%}.z1{--k:10%}.z2{--k:18%}.z3{--k:32%}.cell.best{background:var(--fill);box-shadow:none}.hint{color:var(--soft)}.best .hint{color:#fff}.z3 .hint,.z2 .hint{color:var(--ink)}.chip{border-color:transparent;font-weight:500;box-shadow:0 1px 3px rgba(12,22,40,.16)}.up,.right{font-weight:600;color:var(--ink)}
.shot{width:fit-content;max-width:100%;margin-inline:auto;background:var(--paper)}.shot.none{width:100%}.shot>.pic{margin:0}.one{grid-template-columns:auto minmax(0,1fr)}.one>figure{max-width:min(560px,58vw)}
.versus{display:grid;grid-template-columns:minmax(0,1fr) 44px minmax(0,1fr);align-items:stretch}.half{--c:var(--critical);border-radius:12px;padding:20px 24px 28px;background:color-mix(in srgb,var(--c) 7%,var(--paper));display:flex;flex-direction:column}.half.after{--c:var(--done)}.half figure{margin-top:20px}.half .shot{border:0;box-shadow:0 0 0 1px color-mix(in srgb,var(--c) 30%,var(--paper)),0 14px 34px -16px rgba(12,22,40,.38)}.half .shot i{border-color:var(--c);box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 22%,transparent)}
.flag{display:flex;align-items:center;gap:10px;font:700 18px/1.3 var(--head);color:color-mix(in srgb,var(--c) 82%,var(--ink))}.flag i{width:26px;height:26px;border-radius:50%;background:var(--c);position:relative;flex:none}.flag i::before,.flag i::after{content:"";position:absolute;left:12px;top:7px;width:2px;height:12px;background:#fff;transform:rotate(45deg)}.flag i::after{transform:rotate(-45deg)}.after .flag i::before{left:10px;top:6px;width:5px;height:10px;background:none;border:solid #fff;border-width:0 2px 2px 0}.after .flag i::after{display:none}.half .cap{margin-top:8px;font-size:15px}
.turn{align-self:center;justify-self:center;z-index:1;width:44px;height:44px;margin-inline:-2px;border-radius:50%;background:var(--paper);box-shadow:0 0 0 1px var(--line),0 6px 18px -8px rgba(12,22,40,.4);position:relative}.turn::before{content:"";position:absolute;left:14px;top:16px;width:10px;height:10px;border:solid var(--ink);border-width:2px 2px 0 0;transform:rotate(45deg)}[dir=rtl] .turn{transform:scaleX(-1)}
.shot.on,.half .shot.on{border:0;overflow:visible;background:none;border-radius:0;box-shadow:none;color:inherit}
td.nb{white-space:nowrap}.lvl{display:inline-block;padding:2px 9px;border-radius:6px;font-weight:600;white-space:nowrap;--c:var(--minor);background:color-mix(in srgb,var(--c) 16%,var(--paper));color:color-mix(in srgb,var(--c) 70%,var(--ink))}.lvl.critical{--c:var(--critical)}.lvl.major{--c:var(--major)}.lvl.best{--c:var(--best)}.find{flex-wrap:wrap;gap:12px 20px}.find select{font:inherit;color:var(--ink);min-height:36px;max-width:220px;margin-inline-start:8px;border:1px solid var(--line);border-radius:5px;padding:0 8px;background:var(--paper)}.note.danger{border-inline-start:5px solid var(--critical);background:color-mix(in srgb,var(--critical) 9%,var(--paper));max-width:none}.note h3{margin:0 0 6px}.note p+p{margin-top:8px}@media(max-width:1000px){.find select{min-height:44px}}@media print{.find{display:none!important}.data .scroll{max-height:none!important;overflow:visible!important}.facts,.facts>div,.issues li{break-inside:avoid}thead{display:table-header-group}.shot img{max-height:380px}}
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
@media(min-width:1001px){.near{display:none}section.now{padding-bottom:64px}}
@media(max-width:760px){.stats{gap:10px}.stats>div,.stats>div:first-child,.stats>div:nth-child(odd){padding:20px 18px 14px}.stats b{font-size:32px}.stats>.sum{grid-column:1/-1}.versus{grid-template-columns:minmax(0,1fr)}.turn{margin-block:-8px;transform:rotate(90deg)!important}.one{grid-template-columns:minmax(0,1fr)}.one>figure{max-width:none}.half{padding:16px 14px 20px}}
html{--mark-1:var(--accent0);--mark-2:color-mix(in srgb,var(--accent0) 48%,#7fe0ff);--mark-3:color-mix(in srgb,var(--accent0) 78%,#04122a)}html[data-theme=dark]{--mark-1:color-mix(in srgb,var(--accent0) 62%,#bfe4ff);--mark-2:color-mix(in srgb,var(--accent0) 22%,#c9f0ff);--mark-3:color-mix(in srgb,var(--accent0) 80%,#9fd0ff)}
.name{padding-block:2px;display:flex;align-items:center}.name b{font:800 19px/1.25 var(--head);overflow:hidden;text-overflow:ellipsis}.name small{font:500 14px/1.35 var(--font);overflow:hidden;text-overflow:ellipsis;margin-inline-start:14px;padding-inline-start:14px;border-inline-start:1px solid color-mix(in srgb,var(--on) 35%,transparent)}@media(max-width:860px){.name{display:block}.name b{display:block}.name small{display:block;margin:0;padding:0;border:0;font-size:12.5px}}.logo:not(img){height:32px}
@media(max-width:1180px){.grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:640px){.line text{font-size:17px}.line .end{font-size:18px}#bar .logo{max-width:112px}.issues li,.finding summary{grid-template-columns:minmax(0,1fr) auto}.issues li>div,.issues .meta,.finding .what,.finding .at{grid-column:1/-1}.finding summary::after{grid-row:1;grid-column:2}.finding .body{padding-inline-start:0}.finding dl div{grid-template-columns:minmax(0,1fr);gap:0}.chart{padding:18px 16px 14px}.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.outcomes li{grid-template-columns:minmax(0,1fr) auto}.outcomes .marks{grid-column:1/-1;grid-row:2}.outcomes .sub{grid-column:1/-1}.axis{font-size:12px;padding-inline-end:2px}.cell{padding:6px}.chip{font-size:12px;padding:3px 6px}#bar{padding:0 14px;gap:10px}.name{visibility:hidden;width:0;flex:1}section{padding:28px 18px 24px}.open{margin:0 -18px 28px!important;padding:32px 18px}.two,.one,.decide>div{grid-template-columns:minmax(0,1fr)}.near{padding:8px 18px 32px}#foot{padding:0 14px;gap:18px}h2{font-size:21px}}
[data-csv],[data-open],[data-near],#menu{display:inline-flex;align-items:center;justify-content:center;gap:8px}#menu{display:none}[data-csv]::before,[data-open]::before,[data-near="-1"]::before,[data-near="1"]::after,#menu::before{content:"";flex:none;width:16px;height:16px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}:root{--i-csv:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M12 3v12M7 10l5 5 5-5M4 20h16%22/%3E%3C/svg%3E")}[data-csv]{--i:var(--i-csv)}[data-open]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M7 10l5 5 5-5%22/%3E%3C/svg%3E")}[data-near="-1"]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M19 12H5M11 6l-6 6 6 6%22/%3E%3C/svg%3E")}[data-near="1"]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M5 12h14M13 6l6 6-6 6%22/%3E%3C/svg%3E")}#menu{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 7h16M4 12h16M4 17h16%22/%3E%3C/svg%3E")}[dir=rtl] [data-near]::before,[dir=rtl] [data-near]::after{transform:scaleX(-1)}th,td{overflow-wrap:break-word;hyphens:auto}@media(max-width:760px){table.many,table.many tbody,table.many tr{display:block;border:0;min-width:0}table.many thead{display:none}table.many tr{border:1px solid var(--line);border-radius:8px;padding:8px 14px;margin-bottom:10px}table.many td{display:grid;grid-template-columns:minmax(90px,34%) minmax(0,1fr);gap:12px;padding:6px 0;border:0;white-space:normal;min-width:0;background:none}table.many td::before{content:attr(data-h);color:var(--soft);font-size:13px}table.many td:empty{display:none}}
@media(max-width:1000px){#menu{display:inline-flex;width:44px;height:44px;min-height:0;padding:0;margin-inline:-10px 0;border:0}#menu::before{width:20px;height:20px}#menu span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#bar{gap:8px;padding-inline:16px}}
@media(max-width:1000px){.home{width:auto;margin-inline-end:0}.tongue{width:44px;height:44px}.tongue select{position:absolute;inset:0;width:100%;height:100%;padding:0;color:transparent}.tongue svg{position:static;margin:auto}.tongue::after{display:none}.theme button{width:44px;height:44px}.name{font-size:16px}#bar{gap:14px}#side a{padding-block:12px}.issues a{display:inline-block;padding:8px 0}.chips button,.plain,.filter select,.filter input{min-height:44px}}
@media(max-width:350px){.firm{display:none}#bar .logo{max-width:84px}}
@media(max-width:640px){#bar{gap:4px}.stats b{font-size:26px}}
@media(max-height:500px){body{grid-template-rows:46px minmax(0,1fr) 26px}#side{top:46px!important;bottom:26px!important}.logo{height:24px}section{padding-top:24px}.open{padding-top:24px!important}}
@media(min-width:1800px){main{padding-inline:max(0px,calc((100% - 1500px)/2))}section,.near{max-width:1500px}.open{border-bottom-color:var(--line)}}
/* small windows: everything is still there, only arranged another way */
@media(max-width:1000px){body{grid-template-rows:56px minmax(0,1fr) auto!important}#foot{flex-wrap:wrap;white-space:normal;gap:0 16px;padding:6px 16px;overflow:visible;font-size:12px;line-height:1.55}#side{bottom:0!important;z-index:9}}
@media(max-width:640px){.name{visibility:visible!important;width:auto!important;flex:1;min-width:0}.name b{font-size:16px}#bar .home{flex:none}.firm{display:none}}
@media(max-height:500px){body{grid-template-rows:46px minmax(0,1fr) auto!important}#foot{padding-block:2px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}@media print{.filter,.astable{display:none!important}.chart,.issues li,.finding{break-inside:avoid}@page{size:A4 landscape;margin:12mm}body{display:block;height:auto;overflow:visible}#side,.near,#menu,.tongue,.theme,#big{display:none!important}main{overflow:visible}section{display:block;break-before:page;padding:0}section.first{break-before:auto}.open{margin:0!important}figure,.decide>div,tr{break-inside:avoid}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
body::after{content:"XNM";content:"XNM" / "";position:fixed;right:6px;bottom:2px;z-index:40;font:9px/1 system-ui,sans-serif;letter-spacing:.1em;color:#6b7280;opacity:.28;pointer-events:none}</style></head><body><header id="bar"><button id="menu" aria-expanded="false" aria-controls="side"><span>Contents</span></button><a class="home" href="#overview"><svg class="logo" viewBox="0 0 48 48" role="img" aria-label="W"><defs><clipPath id="glyph"><text x="24" y="41" text-anchor="middle" font-size="49" font-weight="900" textLength="46" lengthAdjust="spacingAndGlyphs" font-family="Inter,-apple-system,Segoe UI,Roboto,Noto Sans,sans-serif">W</text></clipPath></defs><g clip-path="url(#glyph)"><path d="M0 0h48v48H0z" fill="var(--mark-1)"/><path d="M25 24 34 0H50V24z" fill="var(--mark-2)"/><path d="M25 24H50V50H34z" fill="var(--mark-3)"/></g></svg><span class="firm">Weekbox</span></a><span class="name"><b>Skipping a box</b><small>design review</small></span><div class="theme" role="group" aria-label="Appearance"><button data-theme-to="light" aria-label="Light" title="Light" aria-pressed="true"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M18.5 5.5l-1.7 1.7M7.2 16.8l-1.7 1.7"/></svg></button><button data-theme-to="dark" aria-label="Dark" title="Dark" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.2A8.2 8.2 0 0 1 9.8 4a8.2 8.2 0 1 0 10.2 10.2z"/></svg></button></div></header><nav id="side" aria-label="Contents"><a href="#overview"><span>Overview</span></a><a href="#figures"><span>Figures</span></a><a href="#problems"><span>Problems in short</span></a><p class="group">Detail</p><a href="#find"><span>The skip is hidden</span></a><a href="#fear"><span>The words frighten</span></a><a href="#way"><span>The new way</span></a><p class="group">Decide</p><a href="#decide"><span>To decide</span></a><p class="group">Appendix</p><a href="#list"><span>All findings</span></a></nav><main><section id="overview" class="first"><header class="open"><p class="status">Invented example</p><h1>People stop the whole subscription because they do not find how to skip one week</h1><p class="lead">Put the skip beside the date of the next box, and say what it costs before people press. The box itself and its prices stay as they are.</p></header><div class="stats"><div class="sum"><b>8</b><p class="label"><span>Findings</span></p></div><div class="critical none"><b>0</b><p class="label"><i class="dot critical"></i><span>Critical</span></p></div><div class="major"><b>4</b><p class="label"><i class="dot major"></i><span>Major</span></p></div><div class="minor"><b>3</b><p class="label"><i class="dot minor"></i><span>Minor</span></p></div><div class="best"><b>1</b><p class="label"><i class="dot best"></i><span>Best practice</span></p></div></div><div class="one"><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Zb3VyIGJveDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iOTAiIHdpZHRoPSIzNDIiIGhlaWdodD0iMTUwIiByeD0iMTAiIGZpbGw9IiNlYWYxZmQiIHN0cm9rZT0iI2VhZjFmZCIvPjx0ZXh0IHg9IjQ0IiB5PSIxMjQiIGZvbnQtc2l6ZT0iMTQiIGZpbGw9IiM0YTU4NmUiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+TmV4dCBib3g8L3RleHQ+PHRleHQgeD0iNDQiIHk9IjE1NiIgZm9udC1zaXplPSIyMiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5UaHVyc2RheSwgMTIgTWFyY2g8L3RleHQ+PHRleHQgeD0iNDQiIHk9IjE4NCIgZm9udC1zaXplPSIxNSIgZmlsbD0iIzRhNTg2ZSIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5DaGFuZ2UgaXQgdW50aWwgVHVlc2RheSwgOCBwbTwvdGV4dD48cmVjdCB4PSI0NCIgeT0iMTk2IiB3aWR0aD0iMTQwIiBoZWlnaHQ9IjMyIiByeD0iNiIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjMTg1N2M5Ii8+PHRleHQgeD0iMTE0IiB5PSIyMTciIGZvbnQtc2l6ZT0iMTQiIGZpbGw9IiMxODU3YzkiIGZvbnQtd2VpZ2h0PSI2MDAiIHRleHQtYW5jaG9yPSJtaWRkbGUiPlNraXAgdGhpcyB3ZWVrPC90ZXh0PjxyZWN0IHg9IjI0IiB5PSIyNjIiIHdpZHRoPSIzNDIiIGhlaWdodD0iNjIiIHJ4PSIxMCIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjZDVkY2U4Ii8+PHRleHQgeD0iNDAiIHk9IjI5OSIgZm9udC1zaXplPSIxNiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Db250ZW50czwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMzM2IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIzNzMiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UGF5bWVudDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iNDEwIiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI0NDciIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+QWRkcmVzczwvdGV4dD48cmVjdCB4PSIyNCIgeT0iNDg0IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI1MjEiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+U2V0dGluZ3M8L3RleHQ+PC9zdmc+Cg==" alt="The new start: date, last moment and the skip in one place"></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button></figure><div><p class="cap">The new start: date, last moment and the skip in one place</p><ul class="points"><li>Stays: the calm list, the blue of the brand, one box a week.</li><li>New: the next box comes first, with its one frequent action.</li></ul></div></div></section><section id="figures"><header><h2>Half of the problems stand on the page where people pause</h2><p class="lead">Four of the eight are major. Nothing blocks people completely, but wording and missing certainty lead them to the wrong button.</p></header><div class="grid"><figure class="chart full"><h3>Pause has the most problems, Your box the same number of major ones</h3><p class="read"><b><span>How to read it</span></b> <span>Each bar is one group; its length is the total. The colours split the total; what they mean stands beside the dots.</span> <span>A group is a page of the product; one finding is counted at the page where people met it.</span></p><ul class="legend"><li><i style="background:var(--major)"></i><span>Major</span></li><li><i style="background:var(--minor)"></i><span>Minor</span></li><li><i style="background:var(--best)"></i><span>Best practice</span></li></ul><ul class="bars stack"><li><span class="lbl">Pause page</span><span class="track"><i tabindex="0" style="width:50.00%;background:var(--major)" data-tip="0"></i><i tabindex="0" style="width:50.00%;background:var(--minor)" data-tip="1"></i></span><b>4</b></li><li><span class="lbl">Your box</span><span class="track"><i tabindex="0" style="width:50.00%;background:var(--major)" data-tip="2"></i><i tabindex="0" style="width:25.00%;background:var(--best)" data-tip="3"></i></span><b>3</b></li><li><span class="lbl">Confirmation mail</span><span class="track"><i tabindex="0" style="width:25.00%;background:var(--minor)" data-tip="4"></i></span><b>1</b></li></ul><details class="astable"><summary><span>As a table</span></summary><div class="scroll"><table><thead><tr><th>Place</th><th>Major</th><th>Minor</th><th>Best practice</th></tr></thead><tbody><tr><td>Pause page</td><td>2</td><td>2</td><td>0</td></tr><tr><td>Your box</td><td>2</td><td>0</td><td>1</td></tr><tr><td>Confirmation mail</td><td>0</td><td>1</td><td>0</td></tr></tbody></table></div></details><p class="src"><span>Source</span>: <span>counted from the list of findings</span></p></figure><figure class="chart"><h3>Four of eight are major</h3><p class="read"><b><span>How to read it</span></b> <span>The whole bar is everything that was counted. Each part shows how much of it belongs to one group.</span> <span>Counted are all eight findings. Major: the text or the way misleads people.</span></p><div class="share"><i tabindex="0" style="flex:4;background:var(--major);color:#12151c" data-tip="5"><span>50%</span></i><i tabindex="0" style="flex:3;background:var(--minor);color:#fff" data-tip="6"><span>38%</span></i><i tabindex="0" style="flex:1;background:var(--best);color:#12151c" data-tip="7"><span>12%</span></i></div><ul class="legend wide"><li><i style="background:var(--major)"></i><span>Major</span><b><span>4</span></b></li><li><i style="background:var(--minor)"></i><span>Minor</span><b><span>3</span></b></li><li><i style="background:var(--best)"></i><span>Best practice</span><b><span>1</span></b></li></ul><p class="src"><span>Source</span>: <span>counted from the list of findings</span></p></figure><figure class="chart"><h3>Finding and being sure weigh more than wording</h3><p class="read"><b><span>How to read it</span></b> <span>Each bar is one group. The longer the bar, the higher the number beside it.</span> <span>Being sure: people do not know whether it worked. Finding the way: they look in the wrong place. Wording: a word is taken for something else.</span></p><ul class="bars"><li class="on" tabindex="0" data-tip="8"><span class="lbl">Being sure</span><span class="track"><i style="width:100.00%"></i></span><b>3</b></li><li class="on" tabindex="0" data-tip="9"><span class="lbl">Finding the way</span><span class="track"><i style="width:100.00%"></i></span><b>3</b></li><li class="on" tabindex="0" data-tip="10"><span class="lbl">Wording</span><span class="track"><i style="width:66.67%"></i></span><b>2</b></li></ul><details class="astable"><summary><span>As a table</span></summary><div class="scroll"><table><thead><tr><th>Theme</th><th>Findings</th></tr></thead><tbody><tr><td>Being sure</td><td>3</td></tr><tr><td>Finding the way</td><td>3</td></tr><tr><td>Wording</td><td>2</td></tr></tbody></table></div></details><p class="src"><span>Source</span>: <span>counted from the list of findings</span></p></figure></div></section><section id="problems"><header><h2>Three things lie behind the eight findings</h2></header><ol class="issues"><li><span class="tag major"><i></i><span>Major</span></span><div><h3>The way to skip is hidden</h3><p>It stands at the end of the page and asks for dates people have to work out.</p></div><p class="meta"><span>3 Findings</span> · <a href="#find"><span>See the detail</span></a></p></li><li><span class="tag major"><i></i><span>Major</span></span><div><h3>The words frighten</h3><p>No price, and a sentence that sounds like the end of the subscription.</p></div><p class="meta"><span>2 Findings</span> · <a href="#fear"><span>See the detail</span></a></p></li><li><span class="tag major"><i></i><span>Major</span></span><div><h3>Nobody can be sure it worked</h3><p>The last moment, the result and the way back are not shown.</p></div><p class="meta"><span>3 Findings</span> · <a href="#way"><span>See the detail</span></a></p></li></ol><figure class="chart full"><h3>Two small changes settle most of it</h3><p class="read"><b><span>How to read it</span></b> <span>Each card is one change. The higher it stands, the more it helps people; the further right, the more work it is. Top left comes first.</span> <span>The four cards are the changes proposed in this report; effort is our estimate and not yet confirmed by the developers.</span></p><div class="prio"><p class="up"><span>Effect on people</span> →</p><div class="nine"><div class="axis"><span>high</span></div><div class="cell z4 best"><p class="hint">Do first</p><span class="chip">Skip beside the next date</span><span class="chip">Say cost and next box</span></div><div class="cell z3"></div><div class="cell z2"><p class="hint">Plan it</p></div><div class="axis"><span>middle</span></div><div class="cell z3"></div><div class="cell z2"><span class="chip">Way back until Tuesday</span></div><div class="cell z1"></div><div class="axis"><span>low</span></div><div class="cell z2"><span class="chip">Groups in Settings</span></div><div class="cell z1"></div><div class="cell z0"><p class="hint">Later</p></div><div></div><div class="axis x"><span>low</span></div><div class="axis x"><span>middle</span></div><div class="axis x"><span>high</span></div></div><p class="right"><span>Effort</span> →</p></div></figure></section><section id="find"><header><h2>The way to skip stands in small grey letters under six other things</h2></header><div class="versus"><div class="half before"><p class="flag"><i></i><span>Before</span></p><p class="cap">The only hint is the last line, and it leads to Settings.</p><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Zb3VyIGJveDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iOTAiIHdpZHRoPSIzNDIiIGhlaWdodD0iNjIiIHJ4PSIxMCIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjZDVkY2U4Ii8+PHRleHQgeD0iNDAiIHk9IjEyNyIgZm9udC1zaXplPSIxNiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Db250ZW50czwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMTY0IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIyMDEiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UGF5bWVudDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMjM4IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIyNzUiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+QWRkcmVzczwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMzEyIiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIzNDkiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UmVjaXBlczwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMzg2IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI0MjMiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+SW52aXRlIGZyaWVuZHM8L3RleHQ+PHJlY3QgeD0iMjQiIHk9IjQ2MCIgd2lkdGg9IjM0MiIgaGVpZ2h0PSI2MiIgcng9IjEwIiBmaWxsPSIjZmZmIiBzdHJva2U9IiNkNWRjZTgiLz48dGV4dCB4PSI0MCIgeT0iNDk3IiBmb250LXNpemU9IjE2IiBmaWxsPSIjMTMxYzJiIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPlNldHRpbmdzPC90ZXh0Pjx0ZXh0IHg9IjI0IiB5PSI1NzAiIGZvbnQtc2l6ZT0iMTMiIGZpbGw9IiM4YTk0YTUiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UGF1c2UsIGNoYW5nZSBvciBzdG9wOiBzZWUgU2V0dGluZ3M8L3RleHQ+PC9zdmc+Cg==" alt="The only hint is the last line, and it leads to Settings."><i style="left:4.00%;top:86.00%;width:62.00%;height:5.00%"></i></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button></figure></div><span class="turn" aria-hidden="true"></span><div class="half after"><p class="flag"><i></i><span>After</span></p><p class="cap">The date of the next box is seen first, the skip stands beside it.</p><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Zb3VyIGJveDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iOTAiIHdpZHRoPSIzNDIiIGhlaWdodD0iMTUwIiByeD0iMTAiIGZpbGw9IiNlYWYxZmQiIHN0cm9rZT0iI2VhZjFmZCIvPjx0ZXh0IHg9IjQ0IiB5PSIxMjQiIGZvbnQtc2l6ZT0iMTQiIGZpbGw9IiM0YTU4NmUiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+TmV4dCBib3g8L3RleHQ+PHRleHQgeD0iNDQiIHk9IjE1NiIgZm9udC1zaXplPSIyMiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5UaHVyc2RheSwgMTIgTWFyY2g8L3RleHQ+PHRleHQgeD0iNDQiIHk9IjE4NCIgZm9udC1zaXplPSIxNSIgZmlsbD0iIzRhNTg2ZSIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5DaGFuZ2UgaXQgdW50aWwgVHVlc2RheSwgOCBwbTwvdGV4dD48cmVjdCB4PSI0NCIgeT0iMTk2IiB3aWR0aD0iMTQwIiBoZWlnaHQ9IjMyIiByeD0iNiIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjMTg1N2M5Ii8+PHRleHQgeD0iMTE0IiB5PSIyMTciIGZvbnQtc2l6ZT0iMTQiIGZpbGw9IiMxODU3YzkiIGZvbnQtd2VpZ2h0PSI2MDAiIHRleHQtYW5jaG9yPSJtaWRkbGUiPlNraXAgdGhpcyB3ZWVrPC90ZXh0PjxyZWN0IHg9IjI0IiB5PSIyNjIiIHdpZHRoPSIzNDIiIGhlaWdodD0iNjIiIHJ4PSIxMCIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjZDVkY2U4Ii8+PHRleHQgeD0iNDAiIHk9IjI5OSIgZm9udC1zaXplPSIxNiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Db250ZW50czwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMzM2IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIzNzMiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UGF5bWVudDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iNDEwIiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI0NDciIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+QWRkcmVzczwvdGV4dD48cmVjdCB4PSIyNCIgeT0iNDg0IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI1MjEiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+U2V0dGluZ3M8L3RleHQ+PC9zdmc+Cg==" alt="The date of the next box is seen first, the skip stands beside it."><i style="left:10.00%;top:30.00%;width:38.00%;height:6.00%"></i></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button></figure></div></div><ul class="points"><li>People who were away for a week looked in Payment and Address first.</li><li>Now the action is on the first page and needs no search.</li></ul></section><section id="fear"><header><h2>&quot;Status will be changed&quot; makes people think they lose the subscription</h2></header><div class="versus"><div class="half before"><p class="flag"><i></i><span>Before</span></p><p class="cap">Two dates to work out, and no word about money.</p><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5QYXVzZTwvdGV4dD48dGV4dCB4PSIyNCIgeT0iMTA0IiBmb250LXNpemU9IjE1IiBmaWxsPSIjNGE1ODZlIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPlN1YnNjcmlwdGlvbiBzdGF0dXMgd2lsbCBiZSBjaGFuZ2VkLjwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMTMwIiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjUyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIxNjIiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+U3RhcnQgZGF0ZTwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMTk2IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjUyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIyMjgiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+RW5kIGRhdGU8L3RleHQ+PHJlY3QgeD0iMjQiIHk9IjI3MiIgd2lkdGg9IjM0MiIgaGVpZ2h0PSI1MiIgcng9IjEwIiBmaWxsPSIjMTg1N2M5IiBzdHJva2U9IiMxODU3YzkiLz48dGV4dCB4PSIxOTUiIHk9IjMwNCIgZm9udC1zaXplPSIxNiIgZmlsbD0iI2ZmZiIgZm9udC13ZWlnaHQ9IjYwMCIgdGV4dC1hbmNob3I9Im1pZGRsZSI+Q29uZmlybTwvdGV4dD48L3N2Zz4K" alt="Two dates to work out, and no word about money."></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button></figure></div><span class="turn" aria-hidden="true"></span><div class="half after"><p class="flag"><i></i><span>After</span></p><p class="cap">What happens, what it costs and when the next box comes.</p><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Ta2lwIGEgd2Vlaz88L3RleHQ+PHRleHQgeD0iMjQiIHk9IjEwNCIgZm9udC1zaXplPSIxNiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5ObyBib3ggb24gVGh1cnNkYXksIDEyIE1hcmNoLjwvdGV4dD48dGV4dCB4PSIyNCIgeT0iMTMwIiBmb250LXNpemU9IjE2IiBmaWxsPSIjMTMxYzJiIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPllvdSBwYXkgbm90aGluZyBmb3IgdGhhdCB3ZWVrLjwvdGV4dD48dGV4dCB4PSIyNCIgeT0iMTU2IiBmb250LXNpemU9IjE2IiBmaWxsPSIjMTMxYzJiIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPlRoZSBuZXh0IG9uZSBjb21lcyBvbiAxOSBNYXJjaC48L3RleHQ+PHJlY3QgeD0iMjQiIHk9IjE5MCIgd2lkdGg9IjM0MiIgaGVpZ2h0PSI1MiIgcng9IjEwIiBmaWxsPSIjMTg1N2M5IiBzdHJva2U9IiMxODU3YzkiLz48dGV4dCB4PSIxOTUiIHk9IjIyMiIgZm9udC1zaXplPSIxNiIgZmlsbD0iI2ZmZiIgZm9udC13ZWlnaHQ9IjYwMCIgdGV4dC1hbmNob3I9Im1pZGRsZSI+U2tpcCB0aGlzIHdlZWs8L3RleHQ+PHRleHQgeD0iMTk1IiB5PSIyNzYiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxODU3YzkiIGZvbnQtd2VpZ2h0PSI2MDAiIHRleHQtYW5jaG9yPSJtaWRkbGUiPktlZXAgdGhlIGJveDwvdGV4dD48L3N2Zz4K" alt="What happens, what it costs and when the next box comes."></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button></figure></div></div><ul class="points"><li>One question instead of a form with two dates.</li></ul></section><section id="way"><header><h2>Two presses, and a way back until Tuesday evening</h2></header><ol class="flow"><li><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Zb3VyIGJveDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iOTAiIHdpZHRoPSIzNDIiIGhlaWdodD0iMTUwIiByeD0iMTAiIGZpbGw9IiNlYWYxZmQiIHN0cm9rZT0iI2VhZjFmZCIvPjx0ZXh0IHg9IjQ0IiB5PSIxMjQiIGZvbnQtc2l6ZT0iMTQiIGZpbGw9IiM0YTU4NmUiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+TmV4dCBib3g8L3RleHQ+PHRleHQgeD0iNDQiIHk9IjE1NiIgZm9udC1zaXplPSIyMiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5UaHVyc2RheSwgMTIgTWFyY2g8L3RleHQ+PHRleHQgeD0iNDQiIHk9IjE4NCIgZm9udC1zaXplPSIxNSIgZmlsbD0iIzRhNTg2ZSIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5DaGFuZ2UgaXQgdW50aWwgVHVlc2RheSwgOCBwbTwvdGV4dD48cmVjdCB4PSI0NCIgeT0iMTk2IiB3aWR0aD0iMTQwIiBoZWlnaHQ9IjMyIiByeD0iNiIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjMTg1N2M5Ii8+PHRleHQgeD0iMTE0IiB5PSIyMTciIGZvbnQtc2l6ZT0iMTQiIGZpbGw9IiMxODU3YzkiIGZvbnQtd2VpZ2h0PSI2MDAiIHRleHQtYW5jaG9yPSJtaWRkbGUiPlNraXAgdGhpcyB3ZWVrPC90ZXh0PjxyZWN0IHg9IjI0IiB5PSIyNjIiIHdpZHRoPSIzNDIiIGhlaWdodD0iNjIiIHJ4PSIxMCIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjZDVkY2U4Ii8+PHRleHQgeD0iNDAiIHk9IjI5OSIgZm9udC1zaXplPSIxNiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Db250ZW50czwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMzM2IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIzNzMiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UGF5bWVudDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iNDEwIiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI0NDciIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+QWRkcmVzczwvdGV4dD48cmVjdCB4PSIyNCIgeT0iNDg0IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI1MjEiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+U2V0dGluZ3M8L3RleHQ+PC9zdmc+Cg==" alt="See the next box"></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button><figcaption><b>See the next box</b> <span>The date and the last moment are there without a search.</span></figcaption></figure></li><li><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Ta2lwIGEgd2Vlaz88L3RleHQ+PHRleHQgeD0iMjQiIHk9IjEwNCIgZm9udC1zaXplPSIxNiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5ObyBib3ggb24gVGh1cnNkYXksIDEyIE1hcmNoLjwvdGV4dD48dGV4dCB4PSIyNCIgeT0iMTMwIiBmb250LXNpemU9IjE2IiBmaWxsPSIjMTMxYzJiIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPllvdSBwYXkgbm90aGluZyBmb3IgdGhhdCB3ZWVrLjwvdGV4dD48dGV4dCB4PSIyNCIgeT0iMTU2IiBmb250LXNpemU9IjE2IiBmaWxsPSIjMTMxYzJiIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPlRoZSBuZXh0IG9uZSBjb21lcyBvbiAxOSBNYXJjaC48L3RleHQ+PHJlY3QgeD0iMjQiIHk9IjE5MCIgd2lkdGg9IjM0MiIgaGVpZ2h0PSI1MiIgcng9IjEwIiBmaWxsPSIjMTg1N2M5IiBzdHJva2U9IiMxODU3YzkiLz48dGV4dCB4PSIxOTUiIHk9IjIyMiIgZm9udC1zaXplPSIxNiIgZmlsbD0iI2ZmZiIgZm9udC13ZWlnaHQ9IjYwMCIgdGV4dC1hbmNob3I9Im1pZGRsZSI+U2tpcCB0aGlzIHdlZWs8L3RleHQ+PHRleHQgeD0iMTk1IiB5PSIyNzYiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxODU3YzkiIGZvbnQtd2VpZ2h0PSI2MDAiIHRleHQtYW5jaG9yPSJtaWRkbGUiPktlZXAgdGhlIGJveDwvdGV4dD48L3N2Zz4K" alt="Decide"></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button><figcaption><b>Decide</b> <span>The cost is said before the press.</span></figcaption></figure></li><li><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij4xMiBNYXJjaCBpcyBza2lwcGVkPC90ZXh0Pjx0ZXh0IHg9IjI0IiB5PSIxMDQiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+WW91ciBuZXh0IGJveDogVGh1cnNkYXksIDE5IE1hcmNoLjwvdGV4dD48dGV4dCB4PSIyNCIgeT0iMTMwIiBmb250LXNpemU9IjE1IiBmaWxsPSIjNGE1ODZlIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPllvdSBjYW4gdGFrZSBpdCBiYWNrIHVudGlsIFR1ZXNkYXksIDggcG0uPC90ZXh0PjxyZWN0IHg9IjI0IiB5PSIxNjAiIHdpZHRoPSIzNDIiIGhlaWdodD0iNTIiIHJ4PSIxMCIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjMTg1N2M5Ii8+PHRleHQgeD0iMTk1IiB5PSIxOTIiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxODU3YzkiIGZvbnQtd2VpZ2h0PSI2MDAiIHRleHQtYW5jaG9yPSJtaWRkbGUiPlRha2UgaXQgYmFjazwvdGV4dD48L3N2Zz4K" alt="Be sure"></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button><figcaption><b>Be sure</b> <span>The new date is confirmed, and it can be taken back.</span></figcaption></figure></li></ol></section><section id="decide"><header><h2>Two decisions before it is built</h2></header><div class="decide"><div><h3>How late can a box still be skipped?</h3><dl><div><dt>Our advice</dt><dd>Tuesday, 8 pm, as long as the kitchen can still change its order.</dd></div><div><dt>Who</dt><dd>Head of the kitchen</dd></div><div><dt>By when</dt><dd>2026-03-13</dd></div></dl></div><div><h3>May people skip several weeks at once?</h3><dl><div><dt>Our advice</dt><dd>Not in the first version; one week covers what people asked for.</dd></div><div><dt>Who</dt><dd>Product lead</dd></div><div><dt>By when</dt><dd>2026-03-13</dd></div></dl></div></div></section><section id="list"><header><h2>All findings, for those who repair</h2></header><div class="filter"><div class="chips" role="group"><button data-level="" aria-pressed="true"><span>All</span> <b>8</b></button><button data-level="major" aria-pressed="false"><i class="dot major"></i><span>Major</span> <b>4</b></button><button data-level="minor" aria-pressed="false"><i class="dot minor"></i><span>Minor</span> <b>3</b></button><button data-level="best" aria-pressed="false"><i class="dot best"></i><span>Best practice</span> <b>1</b></button></div><label><span>Where</span><select><option value="">–</option><option value="0">Pause page</option><option value="1">Your box</option><option value="2">Confirmation mail</option></select></label><label><span>Search</span><input type="search"></label><button class="plain" data-open><span>Open all</span></button><button class="plain" data-csv><span>Download the list (CSV)</span></button></div><div class="list"><details class="finding" data-level="major" data-area="1"><summary><span class="tag major"><i></i><span>Major</span></span><span class="what"><span>The skip is only a grey line at the end of the page</span></span><span class="at">Last line</span></summary><div class="body"><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Zb3VyIGJveDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iOTAiIHdpZHRoPSIzNDIiIGhlaWdodD0iNjIiIHJ4PSIxMCIgZmlsbD0iI2ZmZiIgc3Ryb2tlPSIjZDVkY2U4Ii8+PHRleHQgeD0iNDAiIHk9IjEyNyIgZm9udC1zaXplPSIxNiIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjQwMCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5Db250ZW50czwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMTY0IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIyMDEiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UGF5bWVudDwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMjM4IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIyNzUiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+QWRkcmVzczwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMzEyIiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIzNDkiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UmVjaXBlczwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMzg2IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjYyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSI0MjMiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+SW52aXRlIGZyaWVuZHM8L3RleHQ+PHJlY3QgeD0iMjQiIHk9IjQ2MCIgd2lkdGg9IjM0MiIgaGVpZ2h0PSI2MiIgcng9IjEwIiBmaWxsPSIjZmZmIiBzdHJva2U9IiNkNWRjZTgiLz48dGV4dCB4PSI0MCIgeT0iNDk3IiBmb250LXNpemU9IjE2IiBmaWxsPSIjMTMxYzJiIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPlNldHRpbmdzPC90ZXh0Pjx0ZXh0IHg9IjI0IiB5PSI1NzAiIGZvbnQtc2l6ZT0iMTMiIGZpbGw9IiM4YTk0YTUiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+UGF1c2UsIGNoYW5nZSBvciBzdG9wOiBzZWUgU2V0dGluZ3M8L3RleHQ+PC9zdmc+Cg==" alt="The skip is only a grey line at the end of the page"><i style="left:4.00%;top:86.00%;width:62.00%;height:5.00%"></i></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button></figure><dl><div><dt>Evidence</dt><dd>13 px, contrast 2.6 to 1, below six other entries</dd></div><div><dt>Effect</dt><dd>People who are away do not find it and stop the subscription</dd></div><div><dt>Proposed change</dt><dd>The action beside the date of the next box</dd></div><div><dt>How sure</dt><dd>Measured in the design</dd></div></dl></div></details><details class="finding" data-level="major" data-area="0"><summary><span class="tag major"><i></i><span>Major</span></span><span class="what"><span>The page does not say what a skipped week costs</span></span><span class="at">Below the dates</span></summary><div class="body"><figure class=""><button class="shot on" title="Show larger"><span class="device phone"><span class="screen"><span class="strip"></span><span class="pic"><img src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiB2aWV3Qm94PSIwIDAgMzkwIDY0MCIgZm9udC1mYW1pbHk9IkludGVyLHN5c3RlbS11aSxzYW5zLXNlcmlmIj48cmVjdCB3aWR0aD0iMzkwIiBoZWlnaHQ9IjY0MCIgZmlsbD0iI2ZmZiIvPjx0ZXh0IHg9IjI0IiB5PSI2MCIgZm9udC1zaXplPSIyNCIgZmlsbD0iIzEzMWMyYiIgZm9udC13ZWlnaHQ9IjY1MCIgdGV4dC1hbmNob3I9InN0YXJ0Ij5QYXVzZTwvdGV4dD48dGV4dCB4PSIyNCIgeT0iMTA0IiBmb250LXNpemU9IjE1IiBmaWxsPSIjNGE1ODZlIiBmb250LXdlaWdodD0iNDAwIiB0ZXh0LWFuY2hvcj0ic3RhcnQiPlN1YnNjcmlwdGlvbiBzdGF0dXMgd2lsbCBiZSBjaGFuZ2VkLjwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMTMwIiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjUyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIxNjIiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+U3RhcnQgZGF0ZTwvdGV4dD48cmVjdCB4PSIyNCIgeT0iMTk2IiB3aWR0aD0iMzQyIiBoZWlnaHQ9IjUyIiByeD0iMTAiIGZpbGw9IiNmZmYiIHN0cm9rZT0iI2Q1ZGNlOCIvPjx0ZXh0IHg9IjQwIiB5PSIyMjgiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiMxMzFjMmIiIGZvbnQtd2VpZ2h0PSI0MDAiIHRleHQtYW5jaG9yPSJzdGFydCI+RW5kIGRhdGU8L3RleHQ+PHJlY3QgeD0iMjQiIHk9IjI3MiIgd2lkdGg9IjM0MiIgaGVpZ2h0PSI1MiIgcng9IjEwIiBmaWxsPSIjMTg1N2M5IiBzdHJva2U9IiMxODU3YzkiLz48dGV4dCB4PSIxOTUiIHk9IjMwNCIgZm9udC1zaXplPSIxNiIgZmlsbD0iI2ZmZiIgZm9udC13ZWlnaHQ9IjYwMCIgdGV4dC1hbmNob3I9Im1pZGRsZSI+Q29uZmlybTwvdGV4dD48L3N2Zz4K" alt="The page does not say what a skipped week costs"></span><span class="strip end"></span><span class="edge"><span></span></span></span></span></button></figure><dl><div><dt>Evidence</dt><dd>No word about money on the whole page</dd></div><div><dt>Effect</dt><dd>People fear they pay twice, or lose their price</dd></div><div><dt>Proposed change</dt><dd>&quot;You pay nothing for this week&quot; above the button</dd></div><div><dt>How sure</dt><dd>Judged</dd></div></dl></div></details><details class="finding" data-level="major" data-area="0"><summary><span class="tag major"><i></i><span>Major</span></span><span class="what"><span>&quot;Status will be changed&quot; sounds like the end of the subscription</span></span><span class="at">Text above Confirm</span></summary><div class="body"><dl><div><dt>Evidence</dt><dd>A word of the system, no word about the next box</dd></div><div><dt>Effect</dt><dd>People leave the page and write to the service</dd></div><div><dt>Proposed change</dt><dd>Say which box is left out and when the next one comes</dd></div><div><dt>How sure</dt><dd>Judged</dd></div></dl></div></details><details class="finding" data-level="major" data-area="1"><summary><span class="tag major"><i></i><span>Major</span></span><span class="what"><span>The last moment to skip is not shown</span></span><span class="at">Next to the date</span></summary><div class="body"><dl><div><dt>Evidence</dt><dd>The rule &quot;Tuesday, 8 pm&quot; stands only in the terms</dd></div><div><dt>Effect</dt><dd>People try on Wednesday and get a box they do not want</dd></div><div><dt>Proposed change</dt><dd>&quot;Change it until Tuesday, 8 pm&quot; under the date</dd></div><div><dt>How sure</dt><dd>Measured in the design</dd></div></dl></div></details><details class="finding" data-level="minor" data-area="0"><summary><span class="tag minor"><i></i><span>Minor</span></span><span class="what"><span>There is no way back after Confirm</span></span><span class="at">After Confirm</span></summary><div class="body"><dl><div><dt>Evidence</dt><dd>The page closes and shows nothing</dd></div><div><dt>Effect</dt><dd>People open it again to see whether it worked</dd></div><div><dt>Proposed change</dt><dd>Say what was done, with a way to take it back</dd></div><div><dt>How sure</dt><dd>Measured in the design</dd></div></dl></div></details><details class="finding" data-level="minor" data-area="0"><summary><span class="tag minor"><i></i><span>Minor</span></span><span class="what"><span>Two dates have to be worked out for one week</span></span><span class="at">From and until</span></summary><div class="body"><dl><div><dt>Evidence</dt><dd>Two date fields for a case that is always seven days</dd></div><div><dt>Effect</dt><dd>More work, and wrong weeks</dd></div><div><dt>Proposed change</dt><dd>Name the week, no date fields</dd></div><div><dt>How sure</dt><dd>Measured in the design</dd></div></dl></div></details><details class="finding" data-level="minor" data-area="2"><summary><span class="tag minor"><i></i><span>Minor</span></span><span class="what"><span>The mail does not name the next box</span></span><span class="at">Subject line</span></summary><div class="body"><dl><div><dt>Evidence</dt><dd>The subject says &quot;Your account&quot;</dd></div><div><dt>Effect</dt><dd>People cannot tell later which week was skipped</dd></div><div><dt>Proposed change</dt><dd>Date of the next box in the subject</dd></div><div><dt>How sure</dt><dd>Measured in the design</dd></div></dl></div></details><details class="finding" data-level="best" data-area="1"><summary><span class="tag best"><i></i><span>Best practice</span></span><span class="what"><span>Settings holds seven entries without groups</span></span><span class="at">Settings</span></summary><div class="body"><dl><div><dt>Evidence</dt><dd>Seven entries of the same weight</dd></div><div><dt>Effect</dt><dd>Slower to read</dd></div><div><dt>Proposed change</dt><dd>Two groups: box, account</dd></div><div><dt>How sure</dt><dd>Judged</dd></div></dl></div></details></div><p class="empty" hidden><span>Nothing fits this choice.</span></p><script type="application/json" class="sheet">[[["Level", "Where", "Problem", "Evidence", "Effect", "Proposed change", "How sure", "Rule"], ["Major", "Last line", "The skip is only a grey line at the end of the page", "13 px, contrast 2.6 to 1, below six other entries", "People who are away do not find it and stop the subscription", "The action beside the date of the next box", "Measured in the design", ""], ["Major", "Below the dates", "The page does not say what a skipped week costs", "No word about money on the whole page", "People fear they pay twice, or lose their price", "\"You pay nothing for this week\" above the button", "Judged", ""], ["Major", "Text above Confirm", "\"Status will be changed\" sounds like the end of the subscription", "A word of the system, no word about the next box", "People leave the page and write to the service", "Say which box is left out and when the next one comes", "Judged", ""], ["Major", "Next to the date", "The last moment to skip is not shown", "The rule \"Tuesday, 8 pm\" stands only in the terms", "People try on Wednesday and get a box they do not want", "\"Change it until Tuesday, 8 pm\" under the date", "Measured in the design", ""], ["Minor", "After Confirm", "There is no way back after Confirm", "The page closes and shows nothing", "People open it again to see whether it worked", "Say what was done, with a way to take it back", "Measured in the design", ""], ["Minor", "From and until", "Two dates have to be worked out for one week", "Two date fields for a case that is always seven days", "More work, and wrong weeks", "Name the week, no date fields", "Measured in the design", ""], ["Minor", "Subject line", "The mail does not name the next box", "The subject says \"Your account\"", "People cannot tell later which week was skipped", "Date of the next box in the subject", "Measured in the design", ""], ["Best practice", "Settings", "Settings holds seven entries without groups", "Seven entries of the same weight", "Slower to read", "Two groups: box, account", "Judged", ""]]]</script><aside class="note"><p>Not judged: use with a screen reader, and very long names of recipes. Nothing here was measured with people; the example is invented.</p></aside></section><div class="near"><button data-near="-1"><span>Back</span></button><button data-near="1"><span>Next</span></button></div></main><footer id="foot"><span><b>Weekbox</b>, <span>Product Design</span></span><span><span>Author</span> <b><span>Mai Keller</span></b></span><span><span>Version</span> <b><span>1.0</span></b>, <span>2026-03-04</span></span><span class="last"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="1.500"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg><b>Confidential</b></span></footer><dialog id="big"><button><span>Close</span></button><div></div></dialog><div id="tip" hidden></div><script type="application/json" id="data">{"langs": ["en"], "words": {"en": ["Pause page\nMajor 2", "Pause page\nMinor 2", "Your box\nMajor 2", "Your box\nBest practice 1", "Confirmation mail\nMinor 1", "Major\n4 · 50%", "Minor\n3 · 38%", "Best practice\n1 · 12%", "Being sure\n3", "Finding the way\n3", "Wording\n2"]}, "title": ["Skipping a box, design review"]}</script><script>// One section at a time with its own address, two languages, pictures that open large.
{
  const D = JSON.parse(document.getElementById('data').textContent), all = s => [...document.querySelectorAll(s)], side = document.getElementById('side'), main = document.querySelector('main'), big = document.getElementById('big'), menu = document.getElementById('menu'), parts = all('section');
  let lang = 0; const store = {get() { try { return localStorage.getItem('report-lang'); } catch { return null; } }, set(v) { try { localStorage.setItem('report-lang', v); } catch { /* private window */ } }};
  const at = () => Math.max(0, parts.findIndex(p => p.id === location.hash.slice(1))), shut = () => { side.classList.remove('on'); menu.setAttribute('aria-expanded', 'false'); };
  function show() { const i = at(); parts.forEach((p, k) => p.classList.toggle('now', k === i)); all('#side a').forEach(a => { if (a.hash.slice(1) === parts[i].id) { a.setAttribute('aria-current', 'page'); a.scrollIntoView({block: 'nearest'}); } else a.removeAttribute('aria-current'); }); all('[data-near]').forEach(b => { b.hidden = !parts[i + +b.dataset.near]; }); main.scrollTo({top: 0, behavior: 'instant'}); shut(); }
  const tongue = document.querySelector('.tongue select');
  if (tongue) { all('option', tongue).forEach(o => { try { const x = new Intl.DisplayNames([o.lang], {type: 'language'}).of(o.lang); o.textContent = x[0].toLocaleUpperCase(o.lang) + x.slice(1); } catch { /* the code stays */ } }); tongue.addEventListener('change', () => { speak(+tongue.value); show(); }); }
  function heads(root) { root.querySelectorAll('table').forEach(t => { const h = [...t.querySelectorAll('thead th')].map(x => x.textContent.trim()); if (h.length < 4 || t.matches('.heat')) return; t.classList.add('many'); t.querySelectorAll('tbody tr').forEach(r => [...r.cells].forEach((c, i) => { c.dataset.h = h[i] || ''; })); }); }
  function speak(n) { lang = n; store.set(D.langs[n]); document.documentElement.lang = D.langs[n]; document.documentElement.dir = /^(ar|he|fa|ur|yi|ps|ckb|dv)(-|$)/i.test(D.langs[n]) ? 'rtl' : 'ltr'; document.title = D.title[n]; hide(); const w = D.words[D.langs[n]]; all('[data-t]').forEach(x => { x.textContent = w[+x.dataset.t]; }); tongue.value = n; heads(document); }
  const root = document.documentElement, paint = k => { root.dataset.theme = k; all('[data-theme-to]').forEach(b => b.setAttribute('aria-pressed', b.dataset.themeTo === k)); };
  const tint = rows => { let n = 0; rows.forEach(x => { if (!x.hidden) x.classList.toggle('even', n++ % 2 === 1); }); };
  addEventListener('hashchange', show);
  document.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) { if (!side.contains(e.target)) shut(); return; } if (b.dataset.themeTo) { paint(b.dataset.themeTo); document.querySelector('[data-theme-to][aria-pressed=false]').focus(); try { localStorage.setItem('report-theme', b.dataset.themeTo); } catch { /* private window */ } } else if (b.dataset.near) location.hash = parts[at() + +b.dataset.near].id; else if (b === menu) menu.setAttribute('aria-expanded', side.classList.toggle('on')); else if (b.matches('.shot')) { big.querySelector('div').replaceChildren(b.querySelector('img').cloneNode()); big.showModal(); } else if (big.contains(b)) big.close(); });
  // the bar of a phone takes the colour of the picture under it; a picture that is a whole screen already keeps its own bar
  for (const d of all('.device')) { const im = d.querySelector('.pic img'), go = () => { const w = im.naturalWidth, h = im.naturalHeight; if (d.matches('.phone') && h / w > 1.95) d.classList.add('full'); try { const c = document.createElement('canvas').getContext('2d'); c.canvas.width = c.canvas.height = 40; c.drawImage(im, 0, 0, 40, 40); const [r, g, b, a] = c.getImageData(20, 0, 1, 1).data; if (a > 250) { d.style.setProperty('--bar', `rgb(${r},${g},${b})`); d.style.setProperty('--bar-ink', r * .3 + g * .59 + b * .11 < 130 ? '#fff' : '#1b222b'); } } catch { /* a picture from another place cannot be read */ } }; if (im) im.complete && im.naturalWidth ? go() : im.addEventListener('load', go); }
  big.addEventListener('click', e => { if (e.target.tagName !== 'IMG') big.close(); });
  addEventListener('keydown', e => { if (e.target.closest('input,textarea,select') || big.open || e.ctrlKey || e.metaKey || e.altKey) return; const s = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (s && parts[at() + s]) location.hash = parts[at() + s].id; });
  // a word on every mark that is pointed at or reached with the keyboard
  const tip = document.getElementById('tip'); function hide() { tip.hidden = true; }
  const point = (x, X, Y) => { tip.textContent = D.words[D.langs[lang]][+x.dataset.tip]; tip.hidden = false; const b = tip.getBoundingClientRect(); tip.style.left = Math.max(8, Math.min(innerWidth - b.width - 8, X + 14)) + 'px'; tip.style.top = (Y + 18 + b.height > innerHeight ? Y - b.height - 12 : Y + 18) + 'px'; };
  addEventListener('pointermove', e => { const x = e.target.closest && e.target.closest('[data-tip]'); if (x) point(x, e.clientX, e.clientY); else hide(); });
  addEventListener('focusin', e => { const x = e.target.closest('[data-tip]'); if (x && x.matches(':focus-visible')) { const b = x.getBoundingClientRect(); point(x, b.left + b.width / 2, b.bottom - 8); } else hide(); }); main.addEventListener('scroll', hide);
  // the list of findings: level, place, search, open all, take away
  all('.filter').forEach(f => { const list = f.nextElementSibling, rows = [...list.children], chips = [...f.querySelectorAll('[data-level]')], area = f.querySelector('select'), find = f.querySelector('input'); let level = '';
    const sift = () => { const w = find.value.trim().toLowerCase(); let n = 0; rows.forEach(r => { const on = (!level || r.dataset.level === level) && (!area || !area.value || r.dataset.area === area.value) && (!w || r.textContent.toLowerCase().includes(w)); r.hidden = !on; n += on; }); tint(rows); list.nextElementSibling.hidden = n > 0; };
    f.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if ('level' in b.dataset) { level = b.dataset.level; chips.forEach(c => c.setAttribute('aria-pressed', c === b)); sift(); } else if ('open' in b.dataset) { const some = rows.some(r => !r.hidden && !r.open); rows.forEach(r => { if (!r.hidden) r.open = some; }); } else if ('csv' in b.dataset) { const s = JSON.parse(f.parentNode.querySelector('.sheet').textContent)[lang], a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + s.map(r => r.map(c => '"' + c.replace(/^([=+@-])/, "'$1").replace(/"/g, '""') + '"').join(',')).join('\r\n')], {type: 'text/csv'})); a.download = 'findings.csv'; a.click(); } });
    tint(rows); find.addEventListener('input', sift); if (area) area.addEventListener('change', sift); });
  // tables: stripes that hold while somebody searches, order by a press on the head
  all('.data').forEach(d => { const body = d.querySelector('tbody'), rows = [...body.rows], heads = [...d.querySelectorAll('th')], find = d.querySelector('input'), many = d.querySelector('.find b'), picks = [...d.querySelectorAll('.find select')]; for (const s of picks) for (const o of s.options) if (o.value) o.keep = new Set(rows.filter(x => x.cells[+s.dataset.col].textContent.trim() === o.textContent.trim())); tint(rows); const value = (x, i) => { const s = x.cells[i].textContent.trim(), n = parseFloat(s.replace(/[\s\u2009]/g, '').replace(',', '.')); return /^[-+]?[\d.,\s\u2009]+\D{0,4}$/.test(s) && !isNaN(n) ? n : s; };
    heads.forEach((h, i) => h.firstChild.addEventListener('click', () => { const up = h.getAttribute('aria-sort') !== 'ascending'; heads.forEach(x => x.setAttribute('aria-sort', 'none')); h.setAttribute('aria-sort', up ? 'ascending' : 'descending'); rows.sort((a, b) => { const x = value(a, i), y = value(b, i); return (typeof x === 'number' && typeof y === 'number' ? x - y : String(x).localeCompare(String(y), D.langs[lang], {numeric: true})) * (up ? 1 : -1); }); body.append(...rows); tint(rows); }));
    const sift = () => { const w = find.value.trim().toLowerCase(); let n = 0; rows.forEach(x => { x.hidden = !!(w && !x.textContent.toLowerCase().includes(w)) || picks.some(s => s.value && !s.selectedOptions[0].keep.has(x)); n += !x.hidden; }); many.textContent = n; tint(rows); }; if (find) { find.addEventListener('input', sift); picks.forEach(s => s.addEventListener('change', sift)); } });
  let old = null; try { old = localStorage.getItem('report-theme'); } catch { /* private window */ } paint(old === 'dark' ? 'dark' : 'light');
  addEventListener('beforeprint', () => paint('light')); addEventListener('beforeprint', () => all('.finding').forEach(x => { x.open = true; }));
  const wish = D.langs.indexOf(store.get()); if (wish > 0) speak(wish); else heads(document); show();
}
</script></body></html>

---

## File: `references/report.md`

# A report as a website

For whatever people read by themselves and decide on: a review, an audit, results of a study, a comparison, an analysis, a plan, the state of a project. It looks like a website: logo at the top left, title, **language switch at the top right** (the language of the document, English unless the project is set up in another; then a second one the readers use) and light or dark beside it, as icons, **menu on the left**, one section at a time, top bar and footer that stay in place and carry a light tone of their own. The footer names author, version, created and changed. One file, nothing from the network.

```
python scripts/report_site.py kinds                                         the kinds and their order
python scripts/report_site.py start my-report --kind audit --lang vi,en     the empty order; what is to be written says TODO
python scripts/report_site.py check my-report/report.json
python scripts/report_site.py build my-report/report.json --one-file report.html
```
**No place to run Python** (many assistants in a chat): copy `report-example.html` where it lies beside this page, a finished invented report with style and script in it. Keep the head, the bars, the style and the script; replace the sections inside `<main>`, the links in the menu, the names and the footer; count the figures by hand and say so. Not there: take the text of `CSS` and `JS` out of `scripts/report_site.py`. The result is the same page, whichever assistant made it. No file can be handed over at all: the same order in the reply.

## The order, always
A reader who stops after any section has understood as much as the time allowed. **Never a row of findings first.**

| | Section | Holds |
|---|---|---|
| 1 | **Overview** | The answer as one sentence, three to five key figures, one large picture |
| 2 | **Figures** | Two to five charts, each with a sentence as its title: where, how serious, what about, against what |
| 3 | **Problems in short** | Three to seven problems that lie behind the findings, the heaviest first: whom it hits, how many findings, the way to the detail. Then what to do first |
| 4 | **Detail** | One section for each larger problem: before and after, or the place marked, evidence, change |
| 5 | **What next** | What has to be decided, our advice, who, by when |
| 6 | **Appendix** | All findings with level, place and search; how it was done; what could not be judged |

`kinds` prints how a study, a comparison and a plan differ. A small job has fewer sections, in the same order: one problem needs no list of problems.

## Charts
**Say in the title what the chart shows** ("Half of the problems stand on the pause page"), not its subject ("Problems by page").

| To show | Kind |
|---|---|
| Amounts beside each other, with an aim or an interval | `bars`, `goal`, `low` and `high` |
| Parts of several wholes, such as level by screen | `stack` |
| Parts of one whole | `share` |
| A course over time, up to six lines | `line` |
| Many against many: product by criterion | `heat`; a gap is a word such as "not seen", never 0 |
| Then and now | `change` |
| Who managed what, few people | `outcomes`: a mark for each person, no percentages |
| Effect against effort | `priority` |

- Figures about findings are **counted by the script** (`"from": "findings"`, `by` = `area`, `theme` or `level`); type none of them, also not in a sentence before you have looked at the built page.
- **Every chart explains itself.** Under its title stands how to read it (the script writes this) and, in `read`, what is counted here and what the groups or cards mean, in one or two sentences for somebody who has never seen the study. An estimate is called one.
- One axis from zero. No second axis, no pie with many slices, no three dimensions. A colour keeps its meaning through the report. Every chart has a source, and a table behind it.
- Nothing to count (four talks, one idea): no invented figures; `"no_figures": "why"`, and the problems follow the overview.

## report.json
| Key | Meaning |
|---|---|
| `about` | The kind. `review`: the check asks for a screen before and after |
| `title`, `purpose`, `status` | Name of the paper; who reads it and what they decide afterwards; draft, invented, confidential |
| `languages`, `labels` | Codes, the language of the document first: `["en", "vi"]`; words of the frame for each: `{"vi": {"author": "..."}}`. `check` lists what is missing |
| `company`, `department`, `author`, `version`, `released`, `classification` | Stand in the footer, in one short line: company and department, author, version with the day it was released, and how it may be passed on (`Confidential` unless said otherwise). Ask once for what is missing; never invent a name |
| `device` | What the screens run on: `phone`, `tablet`, `laptop`, `monitor`, `browser`, `display` (built in, a vehicle or a kiosk). Draws the device around every picture, a bar with the time above a phone's picture in the colour of the picture (none where the picture is a whole screen already), and covers nothing of it; a single picture can say another one, or `""`. Leave it out when the picture already shows a device or is no screen |
| `watermark` | `false` leaves out the small pale `XNM` in the corner at the bottom. Say so to a user who sends the page to customers or has rules for its own look |
| `findings` | The one list of everything found: `id`, `level` (`critical`, `major`, `minor`, `best`), `title`, `area`, `theme`, `where`, `problem`, `evidence`, `effect`, `fix`, `confidence`, `code`, and `file` with `marks` |
| `sections` | `id` (address), `title` (a sentence that says the point), `menu` (short), `lead`, `group` (heading in the menu), `appendix`, `blocks` |

A text is a string, or one for each language. Other kinds of `blocks`:

| Kind | Holds |
|---|---|
| `stats` | `items`: `value`, `label`, `unit`, `note`; or `"from": "findings"` |
| `charts` | `items`: charts side by side; `"wide": true` takes the whole width |
| `issues` | `items`: `title`, `text`, `findings` (ids behind it), `section` (its detail) |
| `findings` | The full list; `only`: some ids |
| `picture`, `compare`, `flow` | `file`, `caption`, `marks`, `points`; `before` and `after`; `items` in order |
| `facts` | `items`: `title`, `text`, `points`; for a plan or a method |
| `cards`, `quote`, `decisions` | `title`, `text`, `file`; `text`, `who`, `source`; `what`, `advice`, `who`, `by` |
| `table`, `text`, `note` | `head`, `rows`, for the appendix, with stripes, sorting and a search from nine rows on; `filter`: numbers of the columns to choose by, from 0; `levels`: `{"S1": "major"}` colours a word; a `note` takes a `title`, and `"tone": "danger"` for what cannot wait; paragraphs |

Rows: `bars` `{"label", "value"}`, with `mark` for the one that matters; `stack` and `heat` `{"label", "values"}` with `series`; `line` `{"label", "value"}` or `values`; `change` `{"label", "before", "after"}`; `outcomes` `{"label", "results": ["done", "helped", "failed"]}`; `priority` `{"label", "effect", "effort"}` with low, middle, high. `marks` are places on a picture as shares: `{"x": 0.1, "y": 0.2, "w": 0.3, "h": 0.1}`.

`brand.json` beside it: `name`, `logo` and `logo_on_band` (for dark ground), `colours` (`accent`, `ink`, `paper`), `font`, `font_head` (titles), `copyright`. No logo: a **mark from the initials of the company** beside its name, or of the author. It stands for the paper; no company logo is ever invented or taken from the web.

## What the check says
| Code | |
|---|---|
| RPT-01, 02, 03 | Purpose; company, department, author, version with its day, logo, colours that can be read; one address for each section |
| RPT-04, 05, 06 | Something to see in the overview and most sections; tables in the appendix; pictures are there and have words |
| RPT-07, 08, 09 | Short titles, every text in every language; figures and quotes with a source; no "(findings 6, 10)" to look up |
| RPT-10 | Nothing says TODO any more |
| RPT-11 | Overview, figures, problems in short, then the detail |
| RPT-12 | Every finding has place, evidence and change; every critical or major one stands behind a problem in short |

It does not know whether a statement is true, or a chart title fits its bars. Look at each section in a wide and a small window, and read the titles alone, one after the other: they must tell the story.

## What stays another file
Texts checked string by string, trackers, forms to fill in, data: a workbook. Designs: the design file. Requirements and test specifications: the document the project uses. Slides, Word, PDF or Figma when somebody asks for them: the same order.

---

## File: `scripts/example/brand.json`

```json
{
 "name": "Greenbox",
 "logo": "logo.svg",
 "logo_on_band": "logo-on-band.svg",
 "copyright": "© 2026 Greenbox (invented company)",
 "notice": {"en": "For internal discussion. Not a promise of features.", "fr": "Pour discussion interne. Aucune fonction n’est promise."},
 "radius": 16,
 "colours": {"accent": "#1d6b3a", "ink": "#17231b", "paper": "#ffffff", "band": "#12402a", "on_band": "#ffffff"}
}
```

---

## File: `scripts/example/logo-on-band.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 36" width="190" height="36"><path d="M4 12h28l-3 20H7z" fill="#8fd3a5"/><path d="M18 14C10 10 10 3 18 1c8 2 8 9 0 13z" fill="#e4572e"/><text x="42" y="26" font-family="system-ui,Segoe UI,Arial,sans-serif" font-size="23" font-weight="750" fill="#ffffff">Greenbox</text></svg>

---

## File: `scripts/example/logo.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 36" width="190" height="36"><path d="M4 12h28l-3 20H7z" fill="#1d6b3a"/><path d="M18 14C10 10 10 3 18 1c8 2 8 9 0 13z" fill="#e4572e"/><text x="42" y="26" font-family="system-ui,Segoe UI,Arial,sans-serif" font-size="23" font-weight="750" fill="#17231b">Greenbox</text></svg>

---

## File: `scripts/example/prototype.html`

<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Greenbox prototype</title>
<style>
*{box-sizing:border-box}html,body{height:100%;margin:0}body{font:16px/1.4 system-ui,"Segoe UI",Roboto,Arial,sans-serif;color:#17231b;background:#f5f1e6;overflow:hidden;-webkit-user-select:none;user-select:none}
section{position:absolute;inset:0;padding:22px 20px 20px;display:flex;flex-direction:column;opacity:0;transform:translateX(26px);pointer-events:none;visibility:hidden;transition:opacity .28s,transform .32s cubic-bezier(.2,.7,.2,1),visibility 0s .3s}section.on{opacity:1;transform:none;pointer-events:auto;visibility:visible;transition-delay:0s}
h1{font-size:28px;line-height:1.15;margin:4px 0 4px}p{margin:0 0 12px;color:#4d5a51}button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer;text-align:left}button:focus-visible{outline:3px solid #1d6b3a;outline-offset:2px}
.big{background:#1d6b3a;color:#fff;font-weight:700;text-align:center;border-radius:14px;min-height:54px;width:100%}.big.quiet{background:none;color:#1d6b3a;box-shadow:inset 0 0 0 2px #1d6b3a}.bottom{margin-top:auto;display:grid;gap:10px}.back{min-height:44px;font-weight:600;color:#1d6b3a;align-self:flex-start}
.crate{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;background:#b98a56;border-radius:16px;padding:14px;margin:8px 0 14px;box-shadow:inset 0 0 0 5px #a27543}.it{background:#fffaf0;border-radius:12px;height:112px;display:grid;justify-items:center;align-content:center;gap:4px;font-weight:600;font-size:14px;transition:transform .2s}.it:active{transform:scale(.95)}.it svg{width:54px;height:54px}
.it.gone{animation:go .5s forwards}.it.new{animation:come .6s .1s backwards cubic-bezier(.3,1.5,.5,1);box-shadow:0 0 0 3px #e4572e}@keyframes go{to{transform:translateY(-90px) rotate(20deg);opacity:0}}@keyframes come{from{transform:translateY(-120px) scale(.6);opacity:0}}
.row{display:flex;align-items:center;gap:14px;width:100%;background:#fff;border-radius:14px;padding:10px 14px;margin-bottom:10px;font-weight:650}.row svg{width:48px;height:48px;flex:none}.row small{display:block;font-weight:400;color:#4d5a51;font-size:14px}.weeks{display:grid;gap:10px}.week{display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:14px;padding:16px;font-weight:650}.week.off{background:none;box-shadow:inset 0 0 0 2px #b9b29c;color:#5d665f}.week span{font-weight:500;font-size:15px}
.note{background:#fff;border-left:5px solid #e4572e;border-radius:0 12px 12px 0;padding:14px;color:#17231b}.pic{flex:1;max-height:270px;border-radius:16px;background:#26352c;display:grid;place-items:center;margin-bottom:14px;position:relative;overflow:hidden}.pic svg{width:150px;height:150px}.pic::after{content:"";position:absolute;inset:26px;border:3px solid #fff;border-radius:14px;opacity:.75}.shot .pic{animation:flash .5s}@keyframes flash{30%{filter:brightness(3)}}
#toast{position:absolute;left:20px;right:20px;bottom:84px;background:#17231b;color:#fff;border-radius:12px;padding:12px 16px;opacity:0;transition:opacity .2s;pointer-events:none;text-align:center}#toast.on{opacity:1}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body>
<section data-screen="box"><h1 data-w="box"></h1><p data-w="boxsub"></p><div class="crate" id="crate"></div><div class="bottom"><button class="big" data-go="skip" data-w="skipweek"></button><button class="big quiet" data-go="report" data-w="damaged"></button></div></section>
<section data-screen="swap"><button class="back" data-go="box" data-w="back"></button><h1 data-w="swap"></h1><p data-w="swapsub"></p><div id="choice"></div><div class="bottom"><button class="big quiet" data-go="box" data-w="keep"></button></div></section>
<section data-screen="swapped"><h1 data-w="done"></h1><p data-w="donesub"></p><div class="crate" id="crate2"></div><div class="bottom"><button class="big quiet" id="undo" data-w="undo"></button><button class="big" data-go="box" data-w="ok"></button></div></section>
<section data-screen="skip"><button class="back" data-go="box" data-w="back"></button><h1 data-w="skip"></h1><p data-w="skipsub"></p><div class="weeks" id="weeks"></div></section>
<section data-screen="skipped"><h1 data-w="skipped"></h1><p class="note" data-w="skippedsub"></p><div class="bottom"><button class="big quiet" data-go="skip" data-w="undoskip"></button><button class="big" data-go="box" data-w="ok"></button></div></section>
<section data-screen="report"><button class="back" data-go="box" data-w="back"></button><h1 data-w="report"></h1><p data-w="reportsub"></p><div class="pic" id="pic"></div><div class="bottom"><button class="big" data-go="reported" data-w="send"></button></div></section>
<section data-screen="reported"><h1 data-w="sent"></h1><p class="note" data-w="sentsub"></p><div class="bottom"><button class="big" data-go="box" data-w="ok"></button></div></section>
<div id="toast" role="status"></div>
<script>
{
const W={en:{box:'Your box for Thursday',boxsub:'Tap what you do not want. You can change it until Tuesday, 8 pm.',skipweek:'Skip a week',damaged:'Something arrived damaged',back:'‹ Back',swap:'Swap the beetroot',swapsub:'Same price, picked this week.',keep:'Keep the beetroot',done:'Peas instead of beetroot',donesub:'Your box is changed. Nothing else to do.',undo:'Undo',ok:'Back to my box',skip:'Which week are you away?',skipsub:'A skipped week costs nothing.',skipped:'No box on 20 August',skippedsub:'You pay nothing for that week. The next box comes on 27 August.',undoskip:'Change',report:'Show us what happened',reportsub:'One picture is enough. No form.',send:'Take the picture',sent:'We have your picture',sentsub:'You hear from us by tomorrow evening. Nothing has been refunded yet.',out:'Not part of this prototype',names:{carrot:'Carrots',beet:'Beetroot',leek:'Leeks',tomato:'Tomatoes',lettuce:'Lettuce',corn:'Corn',peas:'Peas',cour:'Courgette'},how:{peas:'500 g, good raw',cour:'2 pieces',corn:'3 cobs'},weeks:['13 August','20 August','27 August'],comes:'comes',tap:'tap to skip'},
fr:{box:'Votre panier de jeudi',boxsub:'Touchez ce dont vous ne voulez pas. Modifiable jusqu’à mardi 20 h.',skipweek:'Sauter une semaine',damaged:'Un produit est arrivé abîmé',back:'‹ Retour',swap:'Remplacer la betterave',swapsub:'Même prix, cueilli cette semaine.',keep:'Garder la betterave',done:'Des petits pois à la place',donesub:'Votre panier est modifié. Rien d’autre à faire.',undo:'Annuler',ok:'Retour à mon panier',skip:'Quelle semaine êtes-vous absent ?',skipsub:'Une semaine sautée ne coûte rien.',skipped:'Pas de panier le 20 août',skippedsub:'Vous ne payez rien pour cette semaine. Prochain panier le 27 août.',undoskip:'Modifier',report:'Montrez-nous le problème',reportsub:'Une photo suffit. Pas de formulaire.',send:'Prendre la photo',sent:'Nous avons votre photo',sentsub:'Réponse d’ici demain soir. Rien n’est encore remboursé.',out:'Hors de ce prototype',names:{carrot:'Carottes',beet:'Betterave',leek:'Poireaux',tomato:'Tomates',lettuce:'Laitue',corn:'Maïs',peas:'Petits pois',cour:'Courgette'},how:{peas:'500 g, bons crus',cour:'2 pièces',corn:'3 épis'},weeks:['13 août','20 août','27 août'],comes:'livré',tap:'toucher pour sauter'}};
const P={carrot:'<path d="M20 26l24 32c4-10 8-22 6-32z" fill="#f0862e"/><path d="M34 26C28 10 24 12 20 8M36 26V6M38 26c4-12 10-10 14-16" stroke="#3c8a4b" stroke-width="5" fill="none"/>',beet:'<circle cx="34" cy="40" r="18" fill="#8b2252"/><path d="M34 56v10" stroke="#8b2252" stroke-width="4"/><path d="M32 24C24 12 18 14 16 6M36 24c2-12 10-12 12-20" stroke="#3c8a4b" stroke-width="6" fill="none"/>',leek:'<path d="M28 62V30h12v32z" fill="#f3f7e4"/><path d="M28 34L12 6l18 14 4-16 4 16L56 6 40 34z" fill="#3c8a4b"/>',tomato:'<circle cx="34" cy="38" r="21" fill="#e4572e"/><path d="M34 22l-10-5M34 22l10-5M34 22V10" stroke="#3c8a4b" stroke-width="5"/>',lettuce:'<path d="M34 62C10 60 6 36 14 24 18 8 50 8 54 24c8 12 4 36-20 38z" fill="#79b851"/><path d="M34 58V26M34 44L22 32M34 44l12-12" stroke="#dff0c8" stroke-width="4" fill="none"/>',corn:'<rect x="24" y="8" width="20" height="48" rx="10" fill="#f6c945"/><path d="M34 64C14 58 14 36 18 28c8 6 14 18 16 36zM34 64c20-6 20-28 16-36-8 6-14 18-16 36z" fill="#3c8a4b"/>',peas:'<path d="M6 44C16 14 50 10 62 22 56 50 22 62 6 44z" fill="#3c8a4b"/><circle cx="22" cy="42" r="7" fill="#a7d86d"/><circle cx="35" cy="36" r="8" fill="#a7d86d"/><circle cx="48" cy="29" r="7" fill="#a7d86d"/>',cour:'<rect x="4" y="26" width="58" height="19" rx="9" fill="#3f7d3a" transform="rotate(-20 34 36)"/><path d="M14 46l38-14" stroke="#8fbf73" stroke-width="4"/>'};
const pic=k=>`<svg viewBox="0 0 68 68" aria-hidden="true">${P[k]}</svg>`,$=(s,r=document)=>[...r.querySelectorAll(s)],id=x=>document.getElementById(x);let lang='en',at='box',full=['carrot','beet','leek','tomato','lettuce','corn'],t;
const tile=(k,c='')=>`<button class="it ${c}" data-item="${k}">${pic(k)}${W[lang].names[k]}</button>`;
function fill(){document.documentElement.lang=lang;$('[data-w]').forEach(e=>e.textContent=W[lang][e.dataset.w]);id('crate').innerHTML=full.map(k=>tile(k)).join('');id('crate2').innerHTML=full.map(k=>tile(k==='beet'?'peas':k,k==='beet'?'new':'')).join('');id('choice').innerHTML=['peas','cour','corn'].map(k=>`<button class="row" data-take="${k}">${pic(k)}<span>${W[lang].names[k]}<small>${W[lang].how[k]}</small></span></button>`).join('');id('weeks').innerHTML=W[lang].weeks.map((w,i)=>`<button class="week" data-week="${i}">${w}<span>${W[lang].tap}</span></button>`).join('');id('pic').innerHTML=pic('tomato')}
function toast(x){const e=id('toast');e.textContent=x;e.classList.add('on');clearTimeout(t);t=setTimeout(()=>e.classList.remove('on'),1800)}
function go(x){if(!$(`[data-screen=${x}]`).length)return;at=x;fill();$('section').forEach(s=>{const on=s.dataset.screen===x;s.classList.toggle('on',on);s.inert=!on});parent.postMessage({at:x},'*')}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;if(d.item){if(at==='box'&&d.item==='beet'){b.classList.add('gone');setTimeout(()=>go('swap'),330)}else toast(W[lang].out)}else if(d.take)d.take==='peas'?go('swapped'):toast(W[lang].out);else if(d.week)d.week==='1'?(b.classList.add('off'),setTimeout(()=>go('skipped'),300)):toast(W[lang].out);else if(b.id==='undo')go('box');else if(d.go==='reported'){id('pic').parentNode.classList.add('shot');setTimeout(()=>{id('pic').parentNode.classList.remove('shot');go('reported')},480)}else if(d.go)go(d.go)});
// the bridge to the presentation page
addEventListener('message',e=>{const m=e.data||{};if(m.lang&&W[m.lang]){lang=m.lang;fill()}if(m.go&&m.go!==at)go(m.go)});addEventListener('keydown',e=>{if(/^(Arrow(Left|Right)|Page(Up|Down)|Escape)$/.test(e.key))parent.postMessage({key:e.key},'*')});
go('box');
}
</script></body></html>

---

## File: `scripts/example/site.json`

```json
{
 "title": {
  "en": "Get the box you want",
  "fr": "Le panier que vous voulez"
 },
 "languages": [
  "en",
  "fr"
 ],
 "promise": {
  "en": "Members change their weekly vegetable box in two taps, so they stay instead of cancelling.",
  "fr": "Les membres modifient leur panier hebdomadaire en deux gestes et restent au lieu de résilier."
 },
 "status": {
  "en": "Invented example. Company, numbers and people are made up.",
  "fr": "Exemple inventé. Entreprise, chiffres et personnes sont fictifs."
 },
 "author": {
  "en": "Greenbox product design",
  "fr": "Design produit Greenbox"
 },
 "date": {
  "en": "3 August 2026",
  "fr": "3 août 2026"
 },
 "version": "0.3",
 "hero": {
  "demo": {
   "prototype": "app",
   "go": "box"
  }
 },
 "strategy": {
  "problem": {
   "en": "Members who get the same thing they threw away last week cancel. Changing a box takes a call before noon on Monday.",
   "fr": "Les membres qui reçoivent encore ce qu’ils ont jeté la semaine passée résilient. Modifier un panier demande un appel avant lundi midi."
  },
  "direction": {
   "en": "Let people correct a box instead of choosing one from nothing.",
   "fr": "Laisser corriger un panier plutôt que le composer de zéro."
  },
  "audience": {
   "en": "For members in their first three months, when most cancellations happen.",
   "fr": "Pour les membres des trois premiers mois, quand la plupart des résiliations ont lieu."
  },
  "principles": [
   {
    "title": {
     "en": "The box comes ready",
     "fr": "Le panier est prêt"
    },
    "text": {
     "en": "Doing nothing gives a good box.",
     "fr": "Ne rien faire donne un bon panier."
    }
   },
   {
    "title": {
     "en": "One tap to say no",
     "fr": "Un geste pour dire non"
    },
    "text": {
     "en": "Changing starts on the vegetable itself.",
     "fr": "La modification part du légume lui-même."
    }
   },
   {
    "title": {
     "en": "Say what is certain",
     "fr": "Dire ce qui est sûr"
    },
    "text": {
     "en": "Sent is not refunded; the text says which.",
     "fr": "Envoyé ne veut pas dire remboursé ; le texte le précise."
    }
   }
  ],
  "measures": [
   {
    "name": {
     "en": "Members who cancel in three months",
     "fr": "Membres qui résilient en trois mois"
    },
    "today": 31,
    "target": 22,
    "scale": 40,
    "unit": " %",
    "how": {
     "en": "subscription data, by month of joining",
     "fr": "données d’abonnement, par mois d’inscription"
    }
   },
   {
    "name": {
     "en": "Calls about changes, each week",
     "fr": "Appels pour modification, par semaine"
    },
    "today": 240,
    "target": 60,
    "scale": 300,
    "how": {
     "en": "reasons for calls noted by the service team",
     "fr": "motifs d’appel notés par le service client"
    }
   }
  ],
  "not": [
   {
    "en": "No free choice from the whole shop: that is another product.",
    "fr": "Pas de choix libre dans toute la boutique : c’est un autre produit."
   },
   {
    "en": "No points or badges.",
    "fr": "Ni points ni badges."
   }
  ]
 },
 "use_cases": [
  {
   "id": "UC-BOX-01",
   "name": {
    "en": "Swap one vegetable for another",
    "fr": "Remplacer un légume par un autre"
   },
   "actor": {
    "en": "Member",
    "fr": "Membre"
   },
   "priority": {
    "en": "Must",
    "fr": "Indispensable"
   },
   "goal": {
    "en": "Get a box without the one thing nobody at home eats.",
    "fr": "Recevoir un panier sans ce que personne ne mange à la maison."
   },
   "trigger": {
    "en": "The message that next week’s box is packed on Tuesday",
    "fr": "Le message annonçant la préparation du panier mardi"
   },
   "before": {
    "en": "The box can still be changed (until Tuesday, 8 pm)",
    "fr": "Le panier est encore modifiable (jusqu’à mardi 20 h)"
   },
   "success": {
    "en": "The box shows the new vegetable, at the same price",
    "fr": "Le panier montre le nouveau légume, au même prix"
   },
   "insight": {
    "en": "Seven of nine people who cancelled named one vegetable they kept throwing away.",
    "fr": "Sept personnes sur neuf ayant résilié ont cité un légume qu’elles jetaient toujours."
   },
   "basis": "research",
   "flow": [
    {
     "by": "person",
     "text": {
      "en": "Looks at the box for Thursday",
      "fr": "Regarde le panier de jeudi"
     },
     "go": "box"
    },
    {
     "by": "person",
     "text": {
      "en": "Taps the beetroot",
      "fr": "Touche la betterave"
     },
     "go": "swap"
    },
    {
     "by": "system",
     "text": {
      "en": "Offers three vegetables of the same price",
      "fr": "Propose trois légumes au même prix"
     }
    },
    {
     "by": "person",
     "text": {
      "en": "Takes the peas",
      "fr": "Prend les petits pois"
     },
     "go": "swapped"
    },
    {
     "by": "system",
     "text": {
      "en": "Changes the box and offers to undo",
      "fr": "Modifie le panier et propose d’annuler"
     }
    }
   ],
   "otherwise": [
    {
     "at": 2,
     "when": {
      "en": "Tuesday, 8 pm has passed.",
      "fr": "Mardi 20 h est passé."
     },
     "then": {
      "en": "The box is shown as packed, with the day the next one opens.",
      "fr": "Le panier est indiqué comme prêt, avec la date du prochain."
     }
    },
    {
     "at": 3,
     "when": {
      "en": "Fewer than three are left.",
      "fr": "Il en reste moins de trois."
     },
     "then": {
      "en": "Shows what there is, and \"a little more of the rest\".",
      "fr": "Montre ce qu’il y a, et « un peu plus du reste »."
     }
    },
    {
     "when": {
      "en": "No connection",
      "fr": "Pas de connexion"
     },
     "then": {
      "en": "The box stays readable. The swap is kept and marked \"not sent yet\".",
      "fr": "Le panier reste lisible. L’échange est gardé et marqué « pas encore envoyé »."
     }
    }
   ],
   "decisions": [
    {
     "choice": {
      "en": "Three offers, not the whole list",
      "fr": "Trois propositions, pas toute la liste"
     },
     "why": {
      "en": "People in the test compared and gave up on a list of 24.",
      "fr": "Pendant le test, une liste de 24 a fait abandonner."
     },
     "instead": {
      "en": "a search field over everything in stock",
      "fr": "un champ de recherche sur tout le stock"
     }
    },
    {
     "choice": {
      "en": "Changed at once, with undo",
      "fr": "Modifié tout de suite, annulable"
     },
     "why": {
      "en": "Nothing is lost by a wrong tap before Tuesday.",
      "fr": "Un faux geste avant mardi ne coûte rien."
     },
     "instead": {
      "en": "a question \"are you sure?\"",
      "fr": "une question « êtes-vous sûr ? »"
     }
    }
   ],
   "open": [
    {
     "en": "May two items be swapped, or more? The packing line has to say.",
     "fr": "Peut-on échanger deux produits ou plus ? L’atelier doit le dire."
    }
   ],
   "demo": {
    "prototype": "app",
    "go": "box"
   }
  },
  {
   "id": "UC-BOX-02",
   "name": {
    "en": "Skip a week",
    "fr": "Sauter une semaine"
   },
   "actor": {
    "en": "Member",
    "fr": "Membre"
   },
   "priority": {
    "en": "Must",
    "fr": "Indispensable"
   },
   "goal": {
    "en": "Not pay for a box while away.",
    "fr": "Ne pas payer un panier pendant une absence."
   },
   "trigger": {
    "en": "A holiday, or a full fridge",
    "fr": "Des vacances, ou un frigo plein"
   },
   "success": {
    "en": "The week is marked as skipped, and the next delivery is named",
    "fr": "La semaine est marquée comme sautée et la prochaine livraison est nommée"
   },
   "insight": {
    "en": "\"Holiday\" is the second most common reason given for cancelling.",
    "fr": "« Vacances » est le deuxième motif de résiliation."
   },
   "basis": "data",
   "flow": [
    {
     "by": "person",
     "text": {
      "en": "Opens the coming weeks",
      "fr": "Ouvre les prochaines semaines"
     },
     "go": "skip"
    },
    {
     "by": "person",
     "text": {
      "en": "Taps 20 August",
      "fr": "Touche le 20 août"
     },
     "go": "skipped"
    },
    {
     "by": "system",
     "text": {
      "en": "Says what is not charged and when the next box comes",
      "fr": "Dit ce qui n’est pas facturé et quand vient le prochain panier"
     }
    }
   ],
   "otherwise": [
    {
     "at": 2,
     "when": {
      "en": "It would be the fourth skipped week.",
      "fr": "Ce serait la quatrième semaine sautée."
     },
     "then": {
      "en": "Offers a smaller box or a box every two weeks.",
      "fr": "Propose un panier plus petit ou un panier toutes les deux semaines."
     }
    }
   ],
   "decisions": [
    {
     "choice": {
      "en": "Say the date of the next box",
      "fr": "Nommer la date du prochain panier"
     },
     "why": {
      "en": "People feared the subscription had ended.",
      "fr": "Les gens craignaient que l’abonnement soit terminé."
     },
     "instead": {
      "en": "only \"week skipped\"",
      "fr": "seulement « semaine sautée »"
     }
    }
   ],
   "demo": {
    "prototype": "app",
    "go": "skip"
   }
  },
  {
   "id": "UC-BOX-03",
   "name": {
    "en": "Report something damaged",
    "fr": "Signaler un produit abîmé"
   },
   "actor": {
    "en": "Member",
    "fr": "Membre"
   },
   "priority": {
    "en": "Should",
    "fr": "Important"
   },
   "goal": {
    "en": "Be believed, and know when an answer comes.",
    "fr": "Être cru, et savoir quand viendra la réponse."
   },
   "trigger": {
    "en": "Unpacking a squashed tomato",
    "fr": "Une tomate écrasée au déballage"
   },
   "success": {
    "en": "The picture is with the service team, and the time of the answer is known",
    "fr": "Le service client a la photo et le délai de réponse est connu"
   },
   "insight": {
    "en": "Members wait for a refund they think has been made.",
    "fr": "Des membres attendent un remboursement qu’ils croient déjà fait."
   },
   "basis": "complaint",
   "flow": [
    {
     "by": "person",
     "text": {
      "en": "Opens the report",
      "fr": "Ouvre le signalement"
     },
     "go": "report"
    },
    {
     "by": "person",
     "text": {
      "en": "Takes one picture",
      "fr": "Prend une photo"
     },
     "go": "reported"
    },
    {
     "by": "system",
     "text": {
      "en": "Confirms the picture, names the time of the answer, says that nothing is refunded yet",
      "fr": "Confirme la photo, annonce le délai et précise que rien n’est encore remboursé"
     }
    }
   ],
   "otherwise": [
    {
     "at": 2,
     "when": {
      "en": "The camera is not allowed.",
      "fr": "L’appareil photo n’est pas autorisé."
     },
     "then": {
      "en": "Offers a picture from the phone, or a line of text.",
      "fr": "Propose une photo du téléphone ou une ligne de texte."
     }
    }
   ],
   "decisions": [
    {
     "choice": {
      "en": "Picture first, no form",
      "fr": "La photo d’abord, pas de formulaire"
     },
     "why": {
      "en": "The service team decided from the picture in most cases it looked back on.",
      "fr": "Le service client a presque toujours décidé d’après la photo."
     },
     "instead": {
      "en": "a form with six fields",
      "fr": "un formulaire de six champs"
     }
    }
   ],
   "open": [
    {
     "en": "Who answers at the weekend?",
     "fr": "Qui répond le week-end ?"
    }
   ],
   "demo": {
    "prototype": "app",
    "go": "report"
   }
  }
 ],
 "prototypes": [
  {
   "id": "app",
   "name": {
    "en": "Member app",
    "fr": "Application des membres"
   },
   "kind": "phone",
   "file": "prototype.html",
   "note": {
    "en": "Tap the beetroot, skip a week, or report a tomato. What is not built says so.",
    "fr": "Touchez la betterave, sautez une semaine ou signalez une tomate. Ce qui n’existe pas le dit."
   }
  }
 ],
 "next": [
  {
   "when": {
    "en": "August",
    "fr": "Août"
   },
   "what": {
    "en": "Test with eight members",
    "fr": "Test avec huit membres"
   },
   "result": {
    "en": "We know whether three offers are enough.",
    "fr": "Nous savons si trois propositions suffisent."
   }
  },
  {
   "when": {
    "en": "September",
    "fr": "Septembre"
   },
   "what": {
    "en": "Swap for one town",
    "fr": "Échange dans une ville"
   },
   "result": {
    "en": "First numbers from real boxes.",
    "fr": "Premiers chiffres sur de vrais paniers."
   }
  },
  {
   "when": {
    "en": "October",
    "fr": "Octobre"
   },
   "what": {
    "en": "Decide on skipping",
    "fr": "Décision sur les semaines sautées"
   },
   "result": {
    "en": "Built if cancellations go down.",
    "fr": "Réalisé si les résiliations baissent."
   }
  }
 ],
 "sources": [
  {
   "en": "Nine interviews with people who cancelled (invented).",
   "fr": "Neuf entretiens avec des personnes ayant résilié (inventés)."
  }
 ],
 "labels": {
  "fr": {
   "home": "Aperçu",
   "strategy": "Stratégie",
   "use_cases": "Cas d’utilisation",
   "prototype": "Prototype",
   "next": "La suite",
   "present": "Présenter",
   "leave": "Quitter",
   "language": "Langue",
   "author": "Auteur",
   "date": "Date",
   "version": "Version",
   "problem": "Le problème",
   "direction": "Notre direction",
   "audience": "Pour qui",
   "not": "Ce que nous ne faisons pas",
   "principles": "Principes",
   "measures": "Comment nous le saurons",
   "today": "Actuel",
   "target": "Objectif",
   "measured": "Mesuré par",
   "actor": "Qui",
   "goal": "But",
   "priority": "Priorité",
   "trigger": "Commence quand",
   "before": "Condition préalable",
   "success": "Terminé quand",
   "insight": "Ce que nous savons",
   "flow": "Déroulement",
   "person": "Personne",
   "system": "Système",
   "otherwise": "Quand cela se passe autrement",
   "decisions": "Décisions",
   "instead": "Au lieu de",
   "open": "Encore ouvert",
   "from_start": "Depuis le début",
   "previous": "Précédent",
   "following": "Suivant",
   "step": "Étape",
   "video": "Vidéo",
   "transcript": "Ce que montre la vidéo",
   "basis_research": "issu de la recherche",
   "basis_data": "issu des données",
   "basis_complaint": "issu des réclamations",
   "basis_assumed": "supposé, à vérifier",
   "sources": "Sources",
   "try": "Essayer",
   "all": "Tous les cas d’utilisation",
   "menu": "Menu",
   "keys": "Les flèches font avancer, Échap quitte"
  }
 }
}
```

---

## File: `scripts/example-report/box-after.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Your box</text><rect x="24" y="90" width="342" height="150" rx="10" fill="#eaf1fd" stroke="#eaf1fd"/><text x="44" y="124" font-size="14" fill="#4a586e" font-weight="400" text-anchor="start">Next box</text><text x="44" y="156" font-size="22" fill="#131c2b" font-weight="650" text-anchor="start">Thursday, 12 March</text><text x="44" y="184" font-size="15" fill="#4a586e" font-weight="400" text-anchor="start">Change it until Tuesday, 8 pm</text><rect x="44" y="196" width="140" height="32" rx="6" fill="#fff" stroke="#1857c9"/><text x="114" y="217" font-size="14" fill="#1857c9" font-weight="600" text-anchor="middle">Skip this week</text><rect x="24" y="262" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="299" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Contents</text><rect x="24" y="336" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="373" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Payment</text><rect x="24" y="410" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="447" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Address</text><rect x="24" y="484" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="521" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Settings</text></svg>

---

## File: `scripts/example-report/box-before.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Your box</text><rect x="24" y="90" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="127" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Contents</text><rect x="24" y="164" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="201" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Payment</text><rect x="24" y="238" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="275" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Address</text><rect x="24" y="312" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="349" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Recipes</text><rect x="24" y="386" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="423" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Invite friends</text><rect x="24" y="460" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="497" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Settings</text><text x="24" y="570" font-size="13" fill="#8a94a5" font-weight="400" text-anchor="start">Pause, change or stop: see Settings</text></svg>

---

## File: `scripts/example-report/brand.json`

```json
{
 "name": "Weekbox",
 "radius": 16,
 "colours": {
  "accent": "#1857c9",
  "ink": "#131c2b",
  "paper": "#ffffff",
  "band": "#0f2f6b",
  "on_band": "#ffffff"
 }
}
```

---

## File: `scripts/example-report/done.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">12 March is skipped</text><text x="24" y="104" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Your next box: Thursday, 19 March.</text><text x="24" y="130" font-size="15" fill="#4a586e" font-weight="400" text-anchor="start">You can take it back until Tuesday, 8 pm.</text><rect x="24" y="160" width="342" height="52" rx="10" fill="#fff" stroke="#1857c9"/><text x="195" y="192" font-size="16" fill="#1857c9" font-weight="600" text-anchor="middle">Take it back</text></svg>

---

## File: `scripts/example-report/report.json`

```json
{
 "about": "review",
 "languages": [
  "en",
  "fr"
 ],
 "title": {
  "en": "Skipping a box, design review",
  "fr": "Sauter un panier, revue de design"
 },
 "status": {
  "en": "Invented example",
  "fr": "Exemple inventé"
 },
 "purpose": {
  "en": "For the product team: what keeps people from skipping a week, and the change to agree on.",
  "fr": "Pour l’équipe produit : ce qui empêche de sauter une semaine, et le changement à décider."
 },
 "device": "phone",
 "author": "Mai Keller",
 "version": "1.0",
 "released": "2026-03-04",
 "company": "Weekbox",
 "department": {
  "en": "Product Design",
  "fr": "Design produit"
 },
 "labels": {
  "fr": {
   "author": "Auteur",
   "version": "Version",
   "before": "Avant",
   "after": "Après",
   "menu": "Sommaire",
   "appendix": "Annexe",
   "previous": "Retour",
   "following": "Suite",
   "source": "Source",
   "who": "Qui",
   "by": "Avant le",
   "advice": "Notre avis",
   "larger": "Agrandir",
   "close": "Fermer",
   "language": "Langue",
   "critical": "Critique",
   "major": "Majeur",
   "minor": "Mineur",
   "best": "Bonne pratique",
   "problem": "Problème",
   "evidence": "Preuve",
   "effect": "Effet",
   "fix": "Changement proposé",
   "where": "Où",
   "confidence": "Certitude",
   "code": "Règle",
   "level": "Niveau",
   "all": "Tous",
   "search": "Chercher",
   "table": "En tableau",
   "detail": "Voir le détail",
   "findings": "Constats",
   "none": "Rien ne correspond à ce choix.",
   "download": "Télécharger la liste (CSV)",
   "counted": "compté dans la liste des constats",
   "other": "Non précisé",
   "done": "Seul",
   "helped": "Avec aide",
   "failed": "Pas réussi",
   "of": "sur",
   "effort": "Effort",
   "gain": "Effet pour les gens",
   "low": "faible",
   "middle": "moyen",
   "high": "élevé",
   "first": "À faire d’abord",
   "expand": "Tout ouvrir",
   "light": "Clair",
   "dark": "Sombre",
   "theme": "Apparence",
   "rows": "lignes",
   "confidential": "Confidentiel",
   "reading": "Comment lire",
   "later": "Plus tard",
   "plan": "À planifier",
   "read_bars": "Chaque barre est un groupe. Plus la barre est longue, plus le nombre à côté est grand.",
   "read_stack": "Chaque barre est un groupe ; sa longueur est le total. Les couleurs divisent ce total ; leur sens est à côté des points.",
   "read_share": "La barre entière est tout ce qui a été compté. Chaque partie montre ce qui revient à un groupe.",
   "read_line": "De gauche à droite : le temps. Plus la ligne est haute, plus la valeur est grande.",
   "read_heat": "Une case pour chaque couple ligne et colonne. Plus la case est foncée, plus le nombre est grand.",
   "read_change": "Point gris : avant. Point coloré : maintenant. La ligne entre eux est le changement.",
   "read_priority": "Chaque carte est un changement. Plus elle est haute, plus elle aide ; plus elle est à droite, plus il y a de travail. En haut à gauche d’abord."
  }
 },
 "sections": [
  {
   "id": "overview",
   "menu": {
    "en": "Overview",
    "fr": "En bref"
   },
   "title": {
    "en": "People stop the whole subscription because they do not find how to skip one week",
    "fr": "Les gens arrêtent tout l’abonnement parce qu’ils ne trouvent pas comment sauter une semaine"
   },
   "lead": {
    "en": "Put the skip beside the date of the next box, and say what it costs before people press. The box itself and its prices stay as they are.",
    "fr": "Mettre le saut à côté de la date du prochain panier et dire ce qu’il coûte avant d’appuyer. Le panier et ses prix ne changent pas."
   },
   "blocks": [
    {
     "kind": "stats",
     "from": "findings"
    },
    {
     "kind": "picture",
     "file": "box-after.svg",
     "caption": {
      "en": "The new start: date, last moment and the skip in one place",
      "fr": "Le nouveau départ : date, dernier moment et saut au même endroit"
     },
     "points": [
      {
       "en": "Stays: the calm list, the blue of the brand, one box a week.",
       "fr": "Reste : la liste calme, le bleu de la marque, un panier par semaine."
      },
      {
       "en": "New: the next box comes first, with its one frequent action.",
       "fr": "Nouveau : le prochain panier d’abord, avec son action la plus fréquente."
      }
     ]
    }
   ]
  },
  {
   "id": "figures",
   "menu": {
    "en": "Figures",
    "fr": "Chiffres"
   },
   "title": {
    "en": "Half of the problems stand on the page where people pause",
    "fr": "La moitié des problèmes se trouve sur la page Pause"
   },
   "lead": {
    "en": "Four of the eight are major. Nothing blocks people completely, but wording and missing certainty lead them to the wrong button.",
    "fr": "Quatre sur huit sont majeurs. Rien ne bloque complètement, mais les mots et le manque de certitude mènent au mauvais bouton."
   },
   "blocks": [
    {
     "kind": "charts",
     "items": [
      {
       "kind": "stack",
       "wide": true,
       "title": {
        "en": "Pause has the most problems, Your box the same number of major ones",
        "fr": "Pause a le plus de problèmes, Votre panier autant de majeurs"
       },
       "from": "findings",
       "by": "area",
       "name": {
        "en": "Place",
        "fr": "Lieu"
       },
       "read": {
        "en": "A group is a page of the product; one finding is counted at the page where people met it.",
        "fr": "Un groupe est une page du produit ; un constat est compté à la page où on l’a rencontré."
       }
      },
      {
       "kind": "share",
       "title": {
        "en": "Four of eight are major",
        "fr": "Quatre sur huit sont majeurs"
       },
       "from": "findings",
       "read": {
        "en": "Counted are all eight findings. Major: the text or the way misleads people.",
        "fr": "Les huit constats sont comptés. Majeur : le texte ou le chemin induit en erreur."
       }
      },
      {
       "kind": "bars",
       "title": {
        "en": "Finding and being sure weigh more than wording",
        "fr": "Trouver et être sûr pèsent plus que les mots"
       },
       "from": "findings",
       "by": "theme",
       "name": {
        "en": "Theme",
        "fr": "Thème"
       },
       "measure": {
        "en": "Findings",
        "fr": "Constats"
       },
       "read": {
        "en": "Being sure: people do not know whether it worked. Finding the way: they look in the wrong place. Wording: a word is taken for something else.",
        "fr": "Être sûr : on ne sait pas si cela a marché. Trouver : on cherche au mauvais endroit. Mots : un mot est compris autrement."
       }
      }
     ]
    }
   ]
  },
  {
   "id": "problems",
   "menu": {
    "en": "Problems in short",
    "fr": "Problèmes en bref"
   },
   "title": {
    "en": "Three things lie behind the eight findings",
    "fr": "Trois choses expliquent les huit constats"
   },
   "blocks": [
    {
     "kind": "issues",
     "items": [
      {
       "title": {
        "en": "The way to skip is hidden",
        "fr": "Le chemin pour sauter est caché"
       },
       "text": {
        "en": "It stands at the end of the page and asks for dates people have to work out.",
        "fr": "Il est en bas de page et demande des dates à calculer."
       },
       "findings": [
        "R-01",
        "R-06",
        "R-08"
       ],
       "section": "find"
      },
      {
       "title": {
        "en": "The words frighten",
        "fr": "Les mots font peur"
       },
       "text": {
        "en": "No price, and a sentence that sounds like the end of the subscription.",
        "fr": "Pas de prix, et une phrase qui sonne comme la fin de l’abonnement."
       },
       "findings": [
        "R-02",
        "R-03"
       ],
       "section": "fear"
      },
      {
       "title": {
        "en": "Nobody can be sure it worked",
        "fr": "Personne n’est sûr que cela a marché"
       },
       "text": {
        "en": "The last moment, the result and the way back are not shown.",
        "fr": "Le dernier moment, le résultat et le retour ne sont pas montrés."
       },
       "findings": [
        "R-04",
        "R-05",
        "R-07"
       ],
       "section": "way"
      }
     ]
    },
    {
     "kind": "priority",
     "title": {
      "en": "Two small changes settle most of it",
      "fr": "Deux petits changements règlent l’essentiel"
     },
     "items": [
      {
       "label": {
        "en": "Skip beside the next date",
        "fr": "Saut à côté de la date"
       },
       "effect": "high",
       "effort": "low"
      },
      {
       "label": {
        "en": "Say cost and next box",
        "fr": "Dire le coût et le prochain panier"
       },
       "effect": "high",
       "effort": "low"
      },
      {
       "label": {
        "en": "Way back until Tuesday",
        "fr": "Retour jusqu’à mardi"
       },
       "effect": "middle",
       "effort": "middle"
      },
      {
       "label": {
        "en": "Groups in Settings",
        "fr": "Groupes dans les réglages"
       },
       "effect": "low",
       "effort": "low"
      }
     ],
     "read": {
      "en": "The four cards are the changes proposed in this report; effort is our estimate and not yet confirmed by the developers.",
      "fr": "Les quatre cartes sont les changements proposés ici ; l’effort est notre estimation, pas encore confirmée par les développeurs."
     }
    }
   ]
  },
  {
   "id": "find",
   "group": {
    "en": "Detail",
    "fr": "Détail"
   },
   "menu": {
    "en": "The skip is hidden",
    "fr": "Le saut est caché"
   },
   "title": {
    "en": "The way to skip stands in small grey letters under six other things",
    "fr": "Le chemin pour sauter est écrit en petit et gris sous six autres choses"
   },
   "blocks": [
    {
     "kind": "compare",
     "before": {
      "file": "box-before.svg",
      "caption": {
       "en": "The only hint is the last line, and it leads to Settings.",
       "fr": "Le seul indice est la dernière ligne, et elle mène aux réglages."
      },
      "marks": [
       {
        "x": 0.04,
        "y": 0.86,
        "w": 0.62,
        "h": 0.05
       }
      ]
     },
     "after": {
      "file": "box-after.svg",
      "caption": {
       "en": "The date of the next box is seen first, the skip stands beside it.",
       "fr": "La date du prochain panier se voit d’abord, le saut est à côté."
      },
      "marks": [
       {
        "x": 0.1,
        "y": 0.3,
        "w": 0.38,
        "h": 0.06
       }
      ]
     },
     "points": [
      {
       "en": "People who were away for a week looked in Payment and Address first.",
       "fr": "Les personnes absentes une semaine ont d’abord cherché dans Paiement et Adresse."
      },
      {
       "en": "Now the action is on the first page and needs no search.",
       "fr": "L’action est maintenant sur la première page, sans recherche."
      }
     ]
    }
   ]
  },
  {
   "id": "fear",
   "menu": {
    "en": "The words frighten",
    "fr": "Les mots font peur"
   },
   "title": {
    "en": "\"Status will be changed\" makes people think they lose the subscription",
    "fr": "« Le statut sera modifié » fait croire que l’on perd l’abonnement"
   },
   "blocks": [
    {
     "kind": "compare",
     "before": {
      "file": "skip-before.svg",
      "caption": {
       "en": "Two dates to work out, and no word about money.",
       "fr": "Deux dates à calculer, et pas un mot sur l’argent."
      }
     },
     "after": {
      "file": "skip-after.svg",
      "caption": {
       "en": "What happens, what it costs and when the next box comes.",
       "fr": "Ce qui se passe, ce que cela coûte et quand vient le prochain panier."
      }
     },
     "points": [
      {
       "en": "One question instead of a form with two dates.",
       "fr": "Une question au lieu d’un formulaire avec deux dates."
      }
     ]
    }
   ]
  },
  {
   "id": "way",
   "menu": {
    "en": "The new way",
    "fr": "Le nouveau chemin"
   },
   "title": {
    "en": "Two presses, and a way back until Tuesday evening",
    "fr": "Deux touches, et un retour possible jusqu’au mardi soir"
   },
   "blocks": [
    {
     "kind": "flow",
     "items": [
      {
       "file": "box-after.svg",
       "title": {
        "en": "See the next box",
        "fr": "Voir le prochain panier"
       },
       "text": {
        "en": "The date and the last moment are there without a search.",
        "fr": "La date et le dernier moment sont là sans chercher."
       }
      },
      {
       "file": "skip-after.svg",
       "title": {
        "en": "Decide",
        "fr": "Décider"
       },
       "text": {
        "en": "The cost is said before the press.",
        "fr": "Le coût est dit avant d’appuyer."
       }
      },
      {
       "file": "done.svg",
       "title": {
        "en": "Be sure",
        "fr": "Être sûr"
       },
       "text": {
        "en": "The new date is confirmed, and it can be taken back.",
        "fr": "La nouvelle date est confirmée, et on peut revenir en arrière."
       }
      }
     ]
    }
   ]
  },
  {
   "id": "decide",
   "menu": {
    "en": "To decide",
    "fr": "À décider"
   },
   "title": {
    "en": "Two decisions before it is built",
    "fr": "Deux décisions avant de construire"
   },
   "blocks": [
    {
     "kind": "decisions",
     "items": [
      {
       "what": {
        "en": "How late can a box still be skipped?",
        "fr": "Jusqu’à quand peut-on sauter un panier ?"
       },
       "advice": {
        "en": "Tuesday, 8 pm, as long as the kitchen can still change its order.",
        "fr": "Mardi 20 h, tant que la cuisine peut changer sa commande."
       },
       "who": {
        "en": "Head of the kitchen",
        "fr": "Responsable de la cuisine"
       },
       "by": "2026-03-13"
      },
      {
       "what": {
        "en": "May people skip several weeks at once?",
        "fr": "Peut-on sauter plusieurs semaines d’un coup ?"
       },
       "advice": {
        "en": "Not in the first version; one week covers what people asked for.",
        "fr": "Pas dans la première version ; une semaine couvre la demande."
       },
       "who": {
        "en": "Product lead",
        "fr": "Responsable produit"
       },
       "by": "2026-03-13"
      }
     ]
    }
   ],
   "group": {
    "en": "Decide",
    "fr": "Décider"
   }
  },
  {
   "id": "list",
   "appendix": true,
   "menu": {
    "en": "All findings",
    "fr": "Tous les constats"
   },
   "title": {
    "en": "All findings, for those who repair",
    "fr": "Tous les constats, pour ceux qui corrigent"
   },
   "blocks": [
    {
     "kind": "findings"
    },
    {
     "kind": "note",
     "text": {
      "en": "Not judged: use with a screen reader, and very long names of recipes. Nothing here was measured with people; the example is invented.",
      "fr": "Non évalué : lecteur d’écran et noms de recettes très longs. Rien n’a été mesuré avec des personnes ; l’exemple est inventé."
     }
    }
   ]
  }
 ],
 "findings": [
  {
   "id": "R-01",
   "level": "major",
   "title": {
    "en": "The skip is only a grey line at the end of the page",
    "fr": "Le saut n’est qu’une ligne grise en bas de page"
   },
   "area": {
    "en": "Your box",
    "fr": "Votre panier"
   },
   "theme": {
    "en": "Finding the way",
    "fr": "Trouver le chemin"
   },
   "where": {
    "en": "Last line",
    "fr": "Dernière ligne"
   },
   "evidence": {
    "en": "13 px, contrast 2.6 to 1, below six other entries",
    "fr": "13 px, contraste de 2,6 pour 1, sous six autres entrées"
   },
   "effect": {
    "en": "People who are away do not find it and stop the subscription",
    "fr": "Les personnes absentes ne le trouvent pas et arrêtent l’abonnement"
   },
   "fix": {
    "en": "The action beside the date of the next box",
    "fr": "L’action à côté de la date du prochain panier"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   },
   "file": "box-before.svg",
   "marks": [
    {
     "x": 0.04,
     "y": 0.86,
     "w": 0.62,
     "h": 0.05
    }
   ]
  },
  {
   "id": "R-02",
   "level": "major",
   "title": {
    "en": "The page does not say what a skipped week costs",
    "fr": "La page ne dit pas ce que coûte une semaine sautée"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Wording",
    "fr": "Les mots"
   },
   "where": {
    "en": "Below the dates",
    "fr": "Sous les dates"
   },
   "evidence": {
    "en": "No word about money on the whole page",
    "fr": "Pas un mot sur l’argent sur toute la page"
   },
   "effect": {
    "en": "People fear they pay twice, or lose their price",
    "fr": "On craint de payer deux fois ou de perdre son prix"
   },
   "fix": {
    "en": "\"You pay nothing for this week\" above the button",
    "fr": "« Vous ne payez rien cette semaine » au-dessus du bouton"
   },
   "confidence": {
    "en": "Judged",
    "fr": "Estimé"
   },
   "file": "skip-before.svg"
  },
  {
   "id": "R-03",
   "level": "major",
   "title": {
    "en": "\"Status will be changed\" sounds like the end of the subscription",
    "fr": "« Le statut sera modifié » sonne comme la fin de l’abonnement"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Wording",
    "fr": "Les mots"
   },
   "where": {
    "en": "Text above Confirm",
    "fr": "Texte au-dessus de Confirmer"
   },
   "evidence": {
    "en": "A word of the system, no word about the next box",
    "fr": "Un mot du système, rien sur le prochain panier"
   },
   "effect": {
    "en": "People leave the page and write to the service",
    "fr": "On quitte la page et on écrit au service client"
   },
   "fix": {
    "en": "Say which box is left out and when the next one comes",
    "fr": "Dire quel panier est omis et quand vient le suivant"
   },
   "confidence": {
    "en": "Judged",
    "fr": "Estimé"
   }
  },
  {
   "id": "R-04",
   "level": "major",
   "title": {
    "en": "The last moment to skip is not shown",
    "fr": "Le dernier moment pour sauter n’est pas indiqué"
   },
   "area": {
    "en": "Your box",
    "fr": "Votre panier"
   },
   "theme": {
    "en": "Being sure",
    "fr": "Être sûr"
   },
   "where": {
    "en": "Next to the date",
    "fr": "À côté de la date"
   },
   "evidence": {
    "en": "The rule \"Tuesday, 8 pm\" stands only in the terms",
    "fr": "La règle « mardi 20 h » n’est que dans les conditions"
   },
   "effect": {
    "en": "People try on Wednesday and get a box they do not want",
    "fr": "On essaie le mercredi et on reçoit un panier non voulu"
   },
   "fix": {
    "en": "\"Change it until Tuesday, 8 pm\" under the date",
    "fr": "« Modifiable jusqu’au mardi 20 h » sous la date"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-05",
   "level": "minor",
   "title": {
    "en": "There is no way back after Confirm",
    "fr": "Pas de retour possible après Confirmer"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Being sure",
    "fr": "Être sûr"
   },
   "where": {
    "en": "After Confirm",
    "fr": "Après Confirmer"
   },
   "evidence": {
    "en": "The page closes and shows nothing",
    "fr": "La page se ferme et n’affiche rien"
   },
   "effect": {
    "en": "People open it again to see whether it worked",
    "fr": "On la rouvre pour voir si cela a marché"
   },
   "fix": {
    "en": "Say what was done, with a way to take it back",
    "fr": "Dire ce qui a été fait, avec un moyen d’annuler"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-06",
   "level": "minor",
   "title": {
    "en": "Two dates have to be worked out for one week",
    "fr": "Il faut calculer deux dates pour une semaine"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Finding the way",
    "fr": "Trouver le chemin"
   },
   "where": {
    "en": "From and until",
    "fr": "Du et au"
   },
   "evidence": {
    "en": "Two date fields for a case that is always seven days",
    "fr": "Deux champs de date pour un cas qui fait toujours sept jours"
   },
   "effect": {
    "en": "More work, and wrong weeks",
    "fr": "Plus de travail, et de mauvaises semaines"
   },
   "fix": {
    "en": "Name the week, no date fields",
    "fr": "Nommer la semaine, sans champ de date"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-07",
   "level": "minor",
   "title": {
    "en": "The mail does not name the next box",
    "fr": "L’e-mail ne nomme pas le prochain panier"
   },
   "area": {
    "en": "Confirmation mail",
    "fr": "E-mail de confirmation"
   },
   "theme": {
    "en": "Being sure",
    "fr": "Être sûr"
   },
   "where": {
    "en": "Subject line",
    "fr": "Objet"
   },
   "evidence": {
    "en": "The subject says \"Your account\"",
    "fr": "L’objet dit « Votre compte »"
   },
   "effect": {
    "en": "People cannot tell later which week was skipped",
    "fr": "On ne sait plus quelle semaine a été sautée"
   },
   "fix": {
    "en": "Date of the next box in the subject",
    "fr": "La date du prochain panier dans l’objet"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-08",
   "level": "best",
   "title": {
    "en": "Settings holds seven entries without groups",
    "fr": "Les réglages ont sept entrées sans groupes"
   },
   "area": {
    "en": "Your box",
    "fr": "Votre panier"
   },
   "theme": {
    "en": "Finding the way",
    "fr": "Trouver le chemin"
   },
   "where": {
    "en": "Settings",
    "fr": "Réglages"
   },
   "evidence": {
    "en": "Seven entries of the same weight",
    "fr": "Sept entrées de même poids"
   },
   "effect": {
    "en": "Slower to read",
    "fr": "Plus lent à lire"
   },
   "fix": {
    "en": "Two groups: box, account",
    "fr": "Deux groupes : panier, compte"
   },
   "confidence": {
    "en": "Judged",
    "fr": "Estimé"
   }
  }
 ]
}
```

---

## File: `scripts/example-report/skip-after.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Skip a week?</text><text x="24" y="104" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">No box on Thursday, 12 March.</text><text x="24" y="130" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">You pay nothing for that week.</text><text x="24" y="156" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">The next one comes on 19 March.</text><rect x="24" y="190" width="342" height="52" rx="10" fill="#1857c9" stroke="#1857c9"/><text x="195" y="222" font-size="16" fill="#fff" font-weight="600" text-anchor="middle">Skip this week</text><text x="195" y="276" font-size="16" fill="#1857c9" font-weight="600" text-anchor="middle">Keep the box</text></svg>

---

## File: `scripts/example-report/skip-before.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Pause</text><text x="24" y="104" font-size="15" fill="#4a586e" font-weight="400" text-anchor="start">Subscription status will be changed.</text><rect x="24" y="130" width="342" height="52" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="162" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Start date</text><rect x="24" y="196" width="342" height="52" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="228" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">End date</text><rect x="24" y="272" width="342" height="52" rx="10" fill="#1857c9" stroke="#1857c9"/><text x="195" y="304" font-size="16" fill="#fff" font-weight="600" text-anchor="middle">Confirm</text></svg>

---

## File: `scripts/presentation_site.py`

```python
#!/usr/bin/env python3
"""Build a presentation website from a content file and a brand file: strategy, use cases with IDs, their analysis, working prototypes, video. Standard library only, no network.

  python presentation_site.py example folder                                 an invented example: site.json, brand.json, logo, prototype
  python presentation_site.py check folder/site.json                         gaps and faults (codes PWS-01 to PWS-10)
  python presentation_site.py build folder/site.json --out out-folder        index.html with its prototypes, pictures and videos beside it
  python presentation_site.py build folder/site.json --one-file page.html    everything in one file, to send

Every text is a string, or one string for each language: {"en": "...", "fr": "..."}. The first entry of "languages" is the original. The brand is a file of its own
(--brand FILE, else "brand" in the content file, else brand.json beside it), so the same content can go out under another name, and no brand stands in the script.
The form of both files stands in references/files.md. Exit code: 0 good, 1 findings (built all the same), 2 wrong call or unreadable file.
"""
import argparse, base64, html, json, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
UI = {"home": "Overview", "strategy": "Strategy", "use_cases": "Use cases", "prototype": "Prototype", "next": "What comes next", "present": "Present", "leave": "Leave", "language": "Language", "author": "Author", "date": "Date", "version": "Version",
      "problem": "The problem", "direction": "Our direction", "audience": "For whom", "not": "What we do not do", "principles": "Principles", "measures": "How we will know", "today": "Today", "target": "Target", "measured": "Measured by",
      "actor": "Who", "goal": "Goal", "priority": "Priority", "trigger": "Starts when", "before": "Must be true before", "success": "Done when", "insight": "What we know", "flow": "How it runs", "person": "Person", "system": "System",
      "otherwise": "When it goes another way", "decisions": "Decisions", "instead": "Instead of", "open": "Still open", "from_start": "From the start", "previous": "Back", "following": "Next", "step": "Step", "video": "Video", "transcript": "What the video shows",
      "basis_research": "from research", "basis_data": "from data", "basis_complaint": "from complaints", "basis_assumed": "assumed, to be checked", "sources": "Sources", "try": "Try it", "all": "All use cases", "menu": "Menu", "keys": "Arrow keys move on, Escape leaves"}
BASIS = ("research", "data", "complaint", "assumed")
KINDS = {"phone": (390, 780), "tablet": (820, 1100), "desktop": (1280, 800), "wide": (1280, 720)}
TYPES = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".mp4": "video/mp4", ".webm": "video/webm", ".woff2": "font/woff2", ".vtt": "text/vtt"}
BRAND = {"accent": "#2447d8", "ink": "#12151c", "paper": "#ffffff", "band": "#12151c", "on_band": "#ffffff"}
MARK = 'body::after{content:"XNM";content:"XNM" / "";position:fixed;right:6px;bottom:2px;z-index:40;font:9px/1 system-ui,sans-serif;letter-spacing:.1em;color:#6b7280;opacity:.28;pointer-events:none}'     # small mark of the library in the corner; "watermark": false in the file leaves it out


class Wrong(Exception):
    pass


def many(x):
    return [] if x in (None, "") else x if isinstance(x, list) else [x]


def load(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as e:
        raise Wrong("cannot read %s: %s" % (path, e))
    except json.JSONDecodeError as e:
        raise Wrong("%s is no valid JSON: %s" % (path, e))


def light(c):
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return sum(k * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for k, v in ((.2126, r), (.7152, g), (.0722, b)))


def contrast(a, b):
    x, y = sorted((light(a), light(b)), reverse=True)
    return (x + .05) / (y + .05)


class Site:
    def __init__(self, path, brand=None):
        self.dir = pathlib.Path(path).resolve().parent
        self.d = load(path)
        if not isinstance(self.d, dict) or not self.d.get("title"):
            raise Wrong('the content file needs "title"')
        self.langs = self.d.get("languages") or ["en"]
        if not isinstance(self.langs, list) or not all(isinstance(x, str) and re.fullmatch(r"[a-z]{2,3}(-[A-Za-z0-9]+)*", x) for x in self.langs):
            raise Wrong('"languages" is a list of codes such as ["vi", "en"]; the first one is the original')
        b = pathlib.Path(brand).resolve() if brand else self.dir / self.d.get("brand", "brand.json")
        self.brand_dir, self.b = b.parent, load(b) if b.exists() else {}
        if brand and not b.exists():
            raise Wrong("no brand file at %s" % b)
        self.colours = dict(BRAND, **self.b.get("colours", {}))
        for k, v in self.colours.items():
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v)):
                raise Wrong('brand: colour "%s" must be written like #2447d8' % k)
        self.protos = {}
        for p in many(self.d.get("prototypes")):
            if not isinstance(p, dict) or not p.get("id") or not p.get("file"):
                raise Wrong('every prototype needs "id" and "file"')
            if p.get("kind", "phone") not in KINDS:
                raise Wrong('prototype "%s": kind is one of %s' % (p["id"], ", ".join(KINDS)))
            self.protos[p["id"]] = p
        self.cases = many(self.d.get("use_cases"))
        for i, u in enumerate(self.cases, 1):
            if not isinstance(u, dict) or not u.get("id") or not u.get("name"):
                raise Wrong('use case number %d needs "id" and "name"' % i)
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", str(u["id"])):
                raise Wrong('use case "%s": an ID has letters, digits and hyphens' % u["id"])
        self.words, self.missing = {x: [] for x in self.langs}, []

    # texts: the page carries the original; the other languages lie in a list and are put in by script
    def text(self, x, where=""):
        if x is None:
            x = ""
        if not isinstance(x, dict):
            return [str(x)] * len(self.langs)
        for lang in self.langs:
            if not x.get(lang) and (lang, where) not in self.missing:
                self.missing.append((lang, where))
        first = next((x[k] for k in self.langs if x.get(k)), "")
        return [str(x.get(k) or first) for k in self.langs]

    def t(self, x, tag="span", cls="", where=""):
        v = self.text(x, where)
        attr = ' class="%s"' % cls if cls else ""
        if len(set(v)) > 1:
            attr += ' data-t="%d"' % len(self.words[self.langs[0]])
            for k, lang in enumerate(self.langs):
                self.words[lang].append(v[k])
        return "<%s%s>%s</%s>" % (tag, attr, html.escape(v[0]), tag)

    def ui(self, key):
        mine = self.d.get("labels", {})
        return {x: mine.get(x, {}).get(key) or UI[key] for x in self.langs}

    def u(self, key, tag="span", cls=""):
        return self.t(self.ui(key), tag, cls)

    def names(self, kind):
        """Files of a prototype, one or one for each language."""
        f = kind["file"]
        return [str(f.get(x) or f[next(iter(f))]) for x in self.langs] if isinstance(f, dict) else [str(f)] * len(self.langs)


def findings(s):
    out, d = [], s.d
    say = lambda code, level, where, text: out.append({"code": code, "level": level, "where": str(where), "finding": text})
    seen = [u["id"] for u in s.cases]
    if not seen:
        say("PWS-01", "C", "use cases", "there is none")
    for x in sorted({i for i in seen if seen.count(i) > 1}):
        say("PWS-01", "C", x, "this ID is there twice")
    for u in s.cases:
        w, flow = u["id"], many(u.get("flow"))
        lacks = [k for k in ("actor", "goal", "trigger", "success") if not u.get(k)]
        if lacks:
            say("PWS-02", "M", w, "not said: " + ", ".join(lacks))
        if len(flow) < 2:
            say("PWS-02", "M", w, "the flow has fewer than two steps")
        if not many(u.get("otherwise")):
            say("PWS-03", "M", w, "nothing says what happens when it goes another way")
        for x in many(u.get("decisions")):
            if not x.get("why") or not x.get("instead"):
                say("PWS-04", "M", w, "a decision without its reason or without the alternative it beat")
        if not many(u.get("decisions")):
            say("PWS-04", "m", w, "no design decision is named; the page describes, it does not argue")
        if u.get("basis") not in BASIS:
            say("PWS-05", "M", w, "basis must say what the use case rests on: " + ", ".join(BASIS))
        demo = u.get("demo") or {}
        if not demo and not u.get("video") and not u.get("picture"):
            say("PWS-06", "M", w, "nothing to see: no prototype, video or picture")
        if demo and demo.get("prototype") not in s.protos:
            say("PWS-06", "C", w, 'prototype "%s" is not listed' % demo.get("prototype"))
        elif demo:
            texts = [f.read_text(encoding="utf-8", errors="replace") for f in (s.dir / n for n in s.names(s.protos[demo["prototype"]])) if f.is_file()]
            for go in [demo.get("go")] + [x.get("go") for x in flow]:
                if go and texts and not all(str(go).split(":")[0] in t for t in texts):
                    say("PWS-06", "M", w, 'the prototype knows no place "%s"' % go)
        for x in many(u.get("video")):
            if not x.get("transcript"):
                say("PWS-07", "M", w, "a video without words that say what it shows")
    for m in many(d.get("strategy", {}).get("measures")):
        if m.get("target") in (None, "") or not m.get("how"):
            say("PWS-02", "m", s.text(m.get("name"))[0], "a measure needs a target and how it is measured")
    if not d.get("strategy", {}).get("direction"):
        say("PWS-02", "M", "strategy", "no direction: the page shows features without the choice behind them")
    for n, p in s.protos.items():
        for f in sorted(set(s.names(p))):
            if not (s.dir / f).is_file():
                say("PWS-06", "C", "prototype " + n, "%s is not there" % f)
                continue
            t = (s.dir / f).read_text(encoding="utf-8", errors="replace")
            if re.search(r"""<(?:script|img|iframe|video|source)\b[^>]*\bsrc=["']https?:|<link\b[^>]*\bhref=["']https?:|url\(["']?https?:""", t):
                say("PWS-08", "M", "prototype " + n, "%s loads something from the network; the demo fails without it" % f)
    for f in media(s):
        if not f.is_file():
            say("PWS-06", "C", f.name, "the file is not there")
        elif f.suffix.lower() not in TYPES:
            say("PWS-06", "M", f.name, "this kind of file is not shown by every browser; use " + ", ".join(sorted(TYPES)))
    b = s.b
    for k in ("name", "logo", "copyright"):
        if not b.get(k):
            say("PWS-09", "M", "brand", '"%s" is missing; the page goes without it' % k)
    for k in ("author", "date", "version"):
        if not d.get(k):
            say("PWS-09", "M", "content", '"%s" is missing' % k)
    for x, y, why in (("accent", "paper", "buttons and marks"), ("ink", "paper", "text"), ("on_band", "band", "text on the band")):
        c = contrast(s.colours[x], s.colours[y])
        if c < 4.5:
            say("PWS-10", "C" if c < 3 else "M", "brand", "%s %s on %s: contrast %.1f to 1, below 4.5 (%s)" % (x, s.colours[x], s.colours[y], c, why))
    if len(s.langs) > 1:
        for x in s.langs:
            if x != "en" and len([k for k in UI if not d.get("labels", {}).get(x, {}).get(k)]):
                say("PWS-05", "m", "labels", "%s: still in English: %s" % (x, ", ".join(k for k in UI if not d.get("labels", {}).get(x, {}).get(k))))
    page(s, lambda f: "", {})
    for lang, where in s.missing:
        say("PWS-05", "M", where or "text", "no text in '%s'" % lang)
    return sorted(out, key=lambda x: "CMm".index(x["level"]))


def media(s):
    """Pictures, videos and captions the content names, and logo and fonts of the brand."""
    d, out = s.d, []
    for x in [d.get("hero") or {}] + s.cases:
        out += [s.dir / x["picture"]["file"]] if x.get("picture") else []
        for v in many(x.get("video")):
            out += [s.dir / v[k] for k in ("file", "poster", "captions") if v.get(k)]
    out += [s.brand_dir / s.b[k] for k in ("logo", "logo_on_band") if s.b.get(k)]
    return out + [s.brand_dir / f["file"] for f in many(s.b.get("font_files"))]


def page(s, src, frames):
    """The whole page. src(file) gives the address of a file, frames {prototype: [address or text for each language]}."""
    d, b, t, u = s.d, s.b, s.t, s.u
    s.words = {x: [] for x in s.langs}
    e = lambda x: html.escape(str(x), quote=True)
    st = d.get("strategy", {})
    logo = lambda k: '<img class="logo" src="%s" alt="%s">' % (e(src(s.brand_dir / b[k])), e(b.get("name", ""))) if b.get(k) else '<b class="logo">%s</b>' % e(b.get("name", ""))
    alt = lambda x: e(s.text(x)[0])

    def stage(ref, go="", cls=""):
        p = s.protos[ref]
        w, h = p.get("size") or KINDS[p.get("kind", "phone")]
        return '<div class="stage %s %s" data-p="%s" data-go="%s" data-w="%d" data-h="%d" data-title="%s"></div>' % (p.get("kind", "phone"), cls, e(ref), e(go or ""), w, h, alt(p.get("name", ref)))

    def film(v):
        cap = '<track kind="captions" src="%s" srclang="%s" default>' % (e(src(s.dir / v["captions"])), s.langs[0]) if v.get("captions") else ""
        return '<figure class="film"><video controls playsinline preload="metadata"%s src="%s">%s</video><figcaption>%s%s</figcaption></figure>' % (
            ' poster="%s"' % e(src(s.dir / v["poster"])) if v.get("poster") else "", e(src(s.dir / v["file"])), cap, t(v.get("name", ""), "b"), "<details><summary>%s</summary>%s</details>" % (u("transcript"), t(v["transcript"], "p")) if v.get("transcript") else "")

    def show(x):
        if x.get("demo", {}).get("prototype") in s.protos:
            return stage(x["demo"]["prototype"], x["demo"].get("go", ""))
        if x.get("video"):
            return "".join(film(v) for v in many(x["video"]))
        return '<figure class="film"><img src="%s" alt="%s"></figure>' % (e(src(s.dir / x["picture"]["file"])), alt(x["picture"].get("alt", ""))) if x.get("picture") else ""

    o, views = [], [("home", s.ui("home"))]
    facts = "".join("<div>%s%s</div>" % (u(k, "dt"), t(d[k], "dd")) for k in ("author", "date", "version") if d.get(k))
    nav = [("strategy", "strategy")] * bool(st) + [("use-cases", "use_cases")] * bool(s.cases) + [("prototype", "prototype")] * bool(s.protos) + [("next", "next")] * bool(d.get("next"))
    hero = show(d.get("hero") or {})
    o.append('<section class="view home" id="home"><div class="band"><div class="in%s"><div class="lead">%s%s%s<p class="go">%s%s</p><dl class="facts">%s</dl></div>%s</div></div>' % (
        " two" if hero else "", t(d["title"], "h1", where="title"), t(d.get("promise", ""), "p", "promise", "promise"), t(d["status"], "p", "status", "status") if d.get("status") else "",
        '<a class="btn" href="#use-cases">%s</a>' % u("use_cases") if s.cases else "", '<a class="btn line" href="#prototype">%s</a>' % u("try") if s.protos else "", facts, hero))
    if st.get("direction"):
        o.append('<div class="in say">%s%s</div>' % (t(st["direction"], "p", "big", "direction"), t(st.get("audience", ""), "p", "soft", "audience")))
    o.append("</section>")
    if st:
        views.append(("strategy", s.ui("strategy")))
        o.append('<section class="view" id="strategy"><div class="in">%s<div class="turn"><div>%s%s</div><div class="to">%s%s</div></div>' % (u("strategy", "h2"), u("problem", "h3"), t(st.get("problem", ""), "p", where="problem"), u("direction", "h3"), t(st.get("direction", ""), "p", where="direction")))
        if st.get("principles"):
            o.append('%s<div class="rules">%s</div>' % (u("principles", "h3"), "".join("<div>%s%s</div>" % (t(x["title"], "b", where="principle"), t(x.get("text", ""), "p", where="principle")) for x in st["principles"])))
        rows = []
        for m in many(st.get("measures")):
            now, aim, top = m.get("today"), m.get("target"), max([x for x in (m.get("today"), m.get("target"), m.get("scale")) if isinstance(x, (int, float))] or [0])
            bar = lambda v, c, k: '<div class="bar %s"><span>%s</span><i style="width:%.1f%%"></i><b>%s</b></div>' % (c, u(k), 100 * v / top * .68, e("{:g}".format(v)) + e(m.get("unit", ""))) if isinstance(v, (int, float)) and top else '<div class="bar %s"><span>%s</span>%s</div>' % (c, u(k), t(v if v not in (None, "") else "?", "b", where="measure"))
            rows.append('<div class="measure">%s%s%s<p class="soft">%s: %s</p></div>' % (t(m["name"], "h4", where="measure"), bar(now, "now", "today"), bar(aim, "aim", "target"), u("measured"), t(m.get("how", ""), where="measure")))
        if rows:
            o.append('%s<div class="measures">%s</div>' % (u("measures", "h3"), "".join(rows)))
        if st.get("not"):
            o.append('<div class="nots">%s<ul>%s</ul></div>' % (u("not", "h3"), "".join(t(x, "li", where="not") for x in many(st["not"]))))
        o.append("</div></section>")
    if s.cases:
        views.append(("use-cases", s.ui("use_cases")))
        o.append('<section class="view" id="use-cases"><div class="in">%s<ol class="cases">%s</ol></div></section>' % (u("use_cases", "h2"), "".join('<li><a href="#%s"><code>%s</code><div>%s%s</div>%s%s</a></li>' % (
            e(c["id"].lower()), e(c["id"]), t(c["name"], "b", where=c["id"]), t(c.get("goal", ""), "p", where=c["id"]), t(c.get("actor", ""), "span", "who", c["id"]), t(c.get("priority", ""), "span", "prio", c["id"])) for c in s.cases)))
    for i, c in enumerate(s.cases):
        w = c["id"]
        views.append((w.lower(), {x: w + "  " + s.text(c["name"])[k] for k, x in enumerate(s.langs)}))
        seen = show(c)
        kind = s.protos[c["demo"]["prototype"]].get("kind", "phone") if c.get("demo", {}).get("prototype") in s.protos else "film-side"
        top = '<header><a class="back" href="#use-cases">%s</a><p><code>%s</code>%s</p>%s%s</header>' % (u("all"), e(w), t(c.get("priority", ""), "span", "prio", w), t(c["name"], "h2", where=w), t(c.get("goal", ""), "p", "promise", w))
        beside = seen and kind in ("phone", "tablet")                                # a tall prototype begins at the top of the page
        o.append('<section class="view case" id="%s"><div class="in">%s<div class="%s"><div class="how">%s' % (e(w.lower()), "" if beside else top, "pair " + kind if seen else "alone", top if beside else ""))
        o.append('<dl class="brief">%s</dl>%s<ol class="flow">' % ("".join("<div>%s%s</div>" % (u(k, "dt"), t(c[k], "dd", where=w)) for k in ("actor", "trigger", "before", "success") if c.get(k)), u("flow", "h3")))
        for n, x in enumerate(many(c.get("flow")), 1):
            turns = "".join('<p class="turnoff"><b>%d%s</b> %s <span>%s</span></p>' % (n, "abcdef"[j % 6], t(y.get("when", ""), "em", where=w), t(y.get("then", ""), where=w)) for j, y in enumerate([y for y in many(c.get("otherwise")) if y.get("at") == n]))
            body = '<i>%d</i><span class="by">%s</span>%s' % (n, u("system" if x.get("by") == "system" else "person"), t(x.get("text", ""), "span", "do", w))
            o.append('<li class="%s">%s%s</li>' % ("system" if x.get("by") == "system" else "person", '<button data-step="%s">%s</button>' % (e(x["go"]), body) if x.get("go") else '<div class="st">%s</div>' % body, turns))
        o.append("</ol></div>%s</div>" % ('<div class="see">%s</div>' % seen if seen else ""))
        if c.get("demo") and c.get("video"):
            o.append('<div class="films">%s%s</div>' % (u("video", "h3"), "".join(film(v) for v in many(c["video"]))))
        o.append('<div class="why">')
        rest = [y for y in many(c.get("otherwise")) if not isinstance(y.get("at"), int) or not 1 <= y["at"] <= len(many(c.get("flow")))]
        if c.get("insight"):
            o.append('<div class="know">%s%s%s</div>' % (u("insight", "h3"), t(c["insight"], "p", where=w), u("basis_" + c["basis"], "span", "tag " + c["basis"]) if c.get("basis") in BASIS else ""))
        if rest:
            o.append("<div>%s%s</div>" % (u("otherwise", "h3"), "".join("<p>%s<br>%s</p>" % (t(y.get("when", ""), "b", where=w), t(y.get("then", ""), where=w)) for y in rest)))
        if c.get("decisions"):
            o.append('<div class="wide">%s<div class="decide">%s</div></div>' % (u("decisions", "h3"), "".join('<div>%s%s<p class="soft">%s: %s</p></div>' % (t(x["choice"], "b", where=w), t(x.get("why", ""), "p", where=w), u("instead"), t(x.get("instead", ""), where=w)) for x in many(c["decisions"]))))
        if c.get("measures"):
            o.append("<div>%s<ul>%s</ul></div>" % (u("measures", "h3"), "".join(t(x, "li", where=w) for x in many(c["measures"]))))
        if c.get("open"):
            o.append("<div>%s<ul>%s</ul></div>" % (u("open", "h3"), "".join(t(x, "li", where=w) for x in many(c["open"]))))
        near = lambda k, key: '<a class="btn line" href="#%s">%s: %s</a>' % (e(s.cases[k]["id"].lower()), u(key), e(s.cases[k]["id"])) if 0 <= k < len(s.cases) else "<span></span>"
        o.append('</div><p class="near">%s%s</p></div></section>' % (near(i - 1, "previous"), near(i + 1, "following")))
    if s.protos:
        views.append(("prototype", s.ui("prototype")))
        o.append('<section class="view" id="prototype"><div class="in">%s' % u("prototype", "h2"))
        for n, p in s.protos.items():
            starts = "".join('<button data-start="%s">%s</button>' % (e(c["demo"].get("go") or next((x["go"] for x in many(c.get("flow")) if x.get("go")), "")), '<code>%s</code> %s' % (e(c["id"]), t(c["name"], where=c["id"]))) for c in s.cases if c.get("demo", {}).get("prototype") == n)
            o.append('<div class="proto %s"><div>%s%s<div class="starts">%s</div></div>%s</div>' % (p.get("kind", "phone"), t(p.get("name", n), "h3", where=n), t(p.get("note", ""), "p", "soft", n), starts, stage(n, "", "full")))
        o.append("</div></section>")
    if d.get("next"):
        views.append(("next", s.ui("next")))
        o.append('<section class="view" id="next"><div class="in">%s<ol class="lane">%s</ol>%s</div></section>' % (u("next", "h2"), "".join("<li>%s%s%s</li>" % (t(x.get("when", ""), "span", "when", "next"), t(x["what"], "b", where="next"), t(x.get("result", ""), "p", where="next")) for x in d["next"]),
                 '<div class="nots">%s<ul>%s</ul></div>' % (u("sources", "h3"), "".join(t(x, "li") for x in many(d["sources"]))) if d.get("sources") else ""))
    links = "".join('<a href="#%s">%s</a>' % (a, u(k)) for a, k in nav)
    langs = '<div class="langs" role="group" aria-label="%s">%s</div>' % (UI["language"], "".join('<button data-lang="%s" lang="%s" aria-pressed="%s">%s</button>' % (x, x, "true" if x == s.langs[0] else "false", x.upper()) for x in s.langs)) if len(s.langs) > 1 else ""
    top = '<header class="top"><div class="in"><a class="home-link" href="#home" aria-label="%s">%s</a><nav>%s</nav>%s<button class="present">%s</button></div></header>' % (e(b.get("name") or UI["home"]), logo("logo"), links, langs, u("present"))
    foot = '<footer><div class="in"><div>%s<p>%s</p></div><p>%s</p><dl class="facts">%s</dl></div></footer>' % (logo("logo_on_band" if b.get("logo_on_band") else "logo") if b.get("logo_on_band") or not b.get("logo") else '<span class="chip">%s</span>' % logo("logo"), t(b.get("copyright", "")), t(b.get("notice", "")), facts)
    bar = '<div class="bar-present"><button class="prev" aria-label="%s">‹</button><span class="where"></span><button class="fwd" aria-label="%s">›</button>%s<button class="stop">%s</button></div>' % (UI["previous"], UI["following"], langs, u("leave"))
    face = "".join('@font-face{font-family:"%s";src:url("%s") format("woff2");font-weight:%s;font-display:swap}' % (e(f.get("family", b.get("font", "Brand"))), src(s.brand_dir / f["file"]), e(f.get("weight", "100 900"))) for f in many(b.get("font_files")))
    look = face + ":root{" + "".join("--%s:%s;" % (k.replace("_", "-"), v) for k, v in s.colours.items()) + "--font:%s;--radius:%dpx}" % (('"%s",' % re.sub(r'["<>;{}]', "", b["font"]) if b.get("font") else "") + 'system-ui,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif', int(b.get("radius", 14)))
    safe = lambda x: json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")
    data = {"langs": s.langs, "words": s.words, "views": [[a, [n[x] for x in s.langs]] for a, n in views], "frames": frames, "title": s.text(d["title"]), "step": [s.ui("step")[x] for x in s.langs]}
    return '<!DOCTYPE html>\n<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><meta name="description" content="%s"><meta name="author" content="%s"><style>%s\n%s</style></head><body>\n%s<main>\n%s\n</main>%s%s\n<script type="application/json" id="data">%s</script>\n<script>%s</script></body></html>\n' % (
        s.langs[0], alt(d["title"]), alt(d.get("promise", "")), alt(d.get("author", "")), look, (HERE / "site.css").read_text(encoding="utf-8") + (MARK if d.get("watermark", True) else ""), top, "\n".join(o), foot, bar, safe(data), (HERE / "site.js").read_text(encoding="utf-8"))


def build(s, folder=None, one=None):
    if one:
        def src(f):
            f = pathlib.Path(f)
            return "data:%s;base64,%s" % (TYPES.get(f.suffix.lower(), "application/octet-stream"), base64.b64encode(f.read_bytes()).decode()) if f.is_file() else ""
        frames = {n: {"text": list(dict.fromkeys(s.names(p)))} for n, p in s.protos.items()}
        for n, x in frames.items():
            files = x["text"]
            frames[n] = {"which": [files.index(f) for f in s.names(s.protos[n])], "text": [(s.dir / f).read_text(encoding="utf-8") if (s.dir / f).is_file() else "" for f in files]}
        pathlib.Path(one).write_text(page(s, src, frames), encoding="utf-8")
        return pathlib.Path(one)
    out = pathlib.Path(folder)
    if out.resolve() in (s.dir, s.brand_dir):
        raise Wrong("give another folder than the one with the content")
    out.mkdir(parents=True, exist_ok=True)
    taken = {}

    def put(f, sub):
        f = pathlib.Path(f).resolve()
        if not f.is_file():
            return ""
        if f not in taken:
            name = f.name
            while "%s/%s" % (sub, name) in taken.values():
                name = "x-" + name
            (out / sub).mkdir(exist_ok=True)
            shutil.copyfile(f, out / sub / name)
            taken[f] = "%s/%s" % (sub, name)
        return taken[f]
    frames = {n: {"file": [put(s.dir / f, "prototypes") for f in s.names(p)]} for n, p in s.protos.items()}
    (out / "index.html").write_text(page(s, lambda f: put(f, "media"), frames), encoding="utf-8")
    return out / "index.html"


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("path")
    ap.add_argument("--brand")
    ap.add_argument("--out")
    ap.add_argument("--one-file")
    a = ap.parse_args()
    try:
        if a.job == "example":
            if pathlib.Path(a.path).exists():
                raise Wrong("%s is there already; nothing is replaced" % a.path)
            shutil.copytree(HERE / "example", a.path)
            print("Wrote %s" % a.path)
            return 0
        s = Site(a.path, a.brand)
        found = findings(s)
        for x in found:
            print("%s  %s  %s: %s" % (x["level"], x["code"], x["where"], x["finding"]))
        print("%d use cases, %d prototypes, languages %s: %s" % (len(s.cases), len(s.protos), ", ".join(s.langs), "%d findings" % len(found) if found else "no finding"))
        if a.job == "build":
            if not a.out and not a.one_file:
                raise Wrong("say where to: --out FOLDER or --one-file FILE")
            made = build(s, a.out, a.one_file)
            print("Wrote %s (%.1f MB)" % (made, made.stat().st_size / 1e6))
        return 1 if found else 0
    except (Wrong, OSError, KeyError, TypeError, AttributeError) as x:
        print("Stopped: %s" % (x if isinstance(x, (Wrong, OSError)) else "the content file does not have the expected form (%s: %s); see references/files.md" % (type(x).__name__, x)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/report_site.py`

```python
#!/usr/bin/env python3
"""Build a report as a website that opens on one overview, then figures as charts, then the problems in short, and only then the detail. For a design
review, an audit, a study, a comparison, an analysis, a plan, a state of a project. One file, standard library only, no network.

  python report_site.py kinds                                          the kinds of report and the order of their sections
  python report_site.py start folder --kind audit --lang en,de         a report.json with that order; what is to be written says TODO
  python report_site.py check folder/report.json                       gaps and faults (codes RPT-01 to RPT-12)
  python report_site.py build folder/report.json --one-file page.html  one file to send
  python report_site.py build folder/report.json --out out-folder      index.html with its pictures beside it
  python report_site.py example folder                                 an invented report, where one lies beside this script

Every text is a string, or one string for each language: {"en": "...", "de": "..."}; the first of "languages" is that of the reader. The brand is a file of
its own (--brand FILE, else brand.json beside the content). Figures about problems are counted from the list "findings", never typed. The form of the
file stands in references/report.md. Exit code: 0 good, 1 findings (built all the same), 2 wrong call or unreadable file.
"""
import argparse, base64, collections, html, json, pathlib, re, shutil, sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
UI = {"author": "Author", "version": "Version", "confidential": "Confidential", "before": "Before", "after": "After", "menu": "Contents", "appendix": "Appendix", "previous": "Back", "following": "Next", "source": "Source",
      "who": "Who", "by": "By when", "advice": "Our advice", "larger": "Show larger", "close": "Close", "language": "Language", "critical": "Critical", "major": "Major", "minor": "Minor", "best": "Best practice", "problem": "Problem",
      "evidence": "Evidence", "effect": "Effect", "fix": "Proposed change", "where": "Where", "confidence": "How sure", "code": "Rule", "level": "Level", "all": "All", "search": "Search", "table": "As a table", "detail": "See the detail",
      "findings": "Findings", "none": "Nothing fits this choice.", "download": "Download the list (CSV)", "counted": "counted from the list of findings", "other": "Not named", "done": "Alone", "helped": "With help", "failed": "Not done", "of": "of",
      "effort": "Effort", "gain": "Effect on people", "low": "low", "middle": "middle", "high": "high", "first": "Do first", "expand": "Open all", "light": "Light", "dark": "Dark", "theme": "Appearance", "rows": "rows", "reading": "How to read it", "later": "Later", "plan": "Plan it",
      "read_bars": "Each bar is one group. The longer the bar, the higher the number beside it.", "read_stack": "Each bar is one group; its length is the total. The colours split the total; what they mean stands beside the dots.",
      "read_share": "The whole bar is everything that was counted. Each part shows how much of it belongs to one group.", "read_line": "From left to right: time. The higher the line, the higher the value.",
      "read_heat": "One field for each pair of row and column. The darker the field, the higher the number.", "read_change": "Grey dot: before. Coloured dot: now. The line between them is the change.",
      "read_priority": "Each card is one change. The higher it stands, the more it helps people; the further right, the more work it is. Top left comes first."}
LEVELS = {"critical": "#c0324b", "major": "#dd7f2a", "minor": "#3f74c9", "best": "#a3aebd"}
NIGHT = {"critical": "#e2657a", "major": "#e59a55", "minor": "#7ba6ec", "best": "#7f8b9b", "done": "#35ad92", "helped": "#e59a55", "failed": "#e2657a"}
RESULTS = {"done": "#0f8a70", "helped": "#dd7f2a", "failed": "#c0324b"}
SERIES = ("#2b5fd9", "#d97b2f", "#0e9c8a", "#8a5cd0", "#c99a1a", "#d2557e")
SERIES_NIGHT = ("#5b8af0", "#cf7a34", "#2aa794", "#a078e0", "#b8902c", "#dd6c93")
CHARTS = ("bars", "stack", "share", "line", "heat", "change")
KINDS = ("text", "picture", "compare", "flow", "cards", "quote", "table", "decisions", "note", "stats", "charts", "issues", "findings", "facts", "outcomes", "priority") + CHARTS
DEVICES = ("phone", "tablet", "laptop", "monitor", "browser", "display")                  # what a screen runs on; display: built in, such as in a vehicle or a kiosk
SEEN = ("picture", "compare", "flow", "stats", "charts", "outcomes", "priority") + CHARTS
FIGURES = ("charts", "outcomes") + CHARTS
TYPES = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif", ".woff2": "font/woff2"}
BRAND = {"accent": "#1857c9", "ink": "#12151c", "paper": "#ffffff", "band": "#12151c", "on_band": "#ffffff"}
LOOK_UP = re.compile(r"[(\[](?:[^()\[\]]*\W)?(?:nos?\.?|nr\.?|#|findings?|issues?|errors?|defects?|lỗi|mục|befunde?|fehler)\s*#?\d+(?:\s*(?:,|–|-|and|và|und)\s*\d+)*[^()\[\]]*[)\]]", re.I)
TODO = re.compile(r"\b(?:TODO|lorem ipsum|TBD)\b", re.I)
GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.4 5 12.6 0 18M12 3c-5 5.4-5 12.6 0 18"/></svg>'
ICON = {"light": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M18.5 5.5l-1.7 1.7M7.2 16.8l-1.7 1.7"/></svg>',
        "dark": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.2A8.2 8.2 0 0 1 9.8 4a8.2 8.2 0 1 0 10.2 10.2z"/></svg>'}
COMMA = {"vi", "de", "fr", "es", "it", "pt", "nl", "ru", "pl", "cs", "da", "sv", "nb", "fi", "tr", "id", "uk", "el", "hu", "ro"}

# The order of each kind of report: overview, figures, problems in short, then the detail. (id, name in the menu, group, what belongs there, blocks)
FRONT = [("overview", "Overview", "", "the answer in one sentence", ["stats", "picture"]), ("figures", "Figures", "", "what the figures show, as a sentence", ["charts"]), ("problems", "Problems in short", "", "what lies behind most of it", ["issues", "priority"])]
BACK = [("next", "What next", "Decide", "what has to be decided, and by whom", ["decisions"]), ("all", "All findings", "Appendix", "every finding", ["findings"]), ("method", "How it was done", "Appendix", "what was looked at, how, and what could not be judged", ["facts"])]
OUTLINES = {
    "review": ("a design review", FRONT + [("detail-1", "First problem", "Detail", "the first large problem, as a sentence", ["compare"])] + BACK),
    "audit": ("a check against rules, item by item", FRONT + [("detail-1", "First problem", "Detail", "the first large problem, as a sentence", ["picture"])] + BACK),
    "study": ("results of a test, interviews or a survey", FRONT[:1] + [("figures", "Figures", "", "who managed what, as a sentence", ["outcomes", "charts"])] + FRONT[2:] + [("detail-1", "First insight", "Detail", "the first insight, as a sentence", ["quote", "picture"])] + BACK),
    "benchmark": ("a comparison with other products", [FRONT[0], ("figures", "Figures", "", "who does what, as a sentence", ["heat", "charts"]), ("problems", "What we learn", "", "patterns to take, to leave, and gaps", ["cards"]), ("detail-1", "First moment", "Detail", "the same moment in each product, as a sentence", ["flow"])] + BACK[:1] + [("all", "Matrix", "Appendix", "every product and criterion", ["table"]), BACK[2]]),
    "analysis": ("an analysis of data, a risk or a process", FRONT + [("detail-1", "First point", "Detail", "the first large point, as a sentence", ["bars"])] + BACK),
    "plan": ("a plan of a study, a roadmap, a strategy", [("overview", "Overview", "", "what is decided at the end, and why now", ["facts"]), ("figures", "At a glance", "", "what is known today", ["charts"]), ("problems", "Questions", "", "what we do not know yet", ["cards"]), ("detail-1", "How", "Detail", "the way, step by step", ["facts"])] + BACK[:1] + BACK[2:]),
    "status": ("where a project stands", FRONT + [("detail-1", "First blocker", "Detail", "what holds the most up, as a sentence", ["text"])] + BACK),
}
MARK = 'body::after{content:"XNM";content:"XNM" / "";position:fixed;right:6px;bottom:2px;z-index:40;font:9px/1 system-ui,sans-serif;letter-spacing:.1em;color:#6b7280;opacity:.28;pointer-events:none}'     # small mark of the library in the corner; "watermark": false in the file leaves it out


class Wrong(Exception):
    pass


def many(x):
    return [] if x in (None, "") else x if isinstance(x, list) else [x]


def load(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))


def light(c):
    return sum(k * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for k, v in zip((.2126, .7152, .0722), (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))))


def contrast(a, b):
    x, y = sorted((light(a), light(b)), reverse=True)
    return (x + .05) / (y + .05)


e = lambda x: html.escape(str(x), quote=True)


def initials(name):
    w = re.sub(r"\(.*?\)", "", name).split() or ["?"]
    return (w[0][0] + (w[-1][0] if len(w) > 1 else "")).upper()


def mark(name):
    """No logo given: the first letter of the name, folded from three planes. It stands for the paper and is never shown as the logo of a company."""
    i = initials(name)[0]
    head = '<svg class="logo" viewBox="0 0 48 48" role="img" aria-label="%s">' % e(i)
    if i in "Xx":
        return head + '<path d="M3 5h15l12 19-12 19H3l12-19z" fill="var(--mark-1)"/><path d="M46.200 4.400H32.700l-8 12.600 6.200 9.900z" fill="var(--mark-2)"/><path d="M46.200 43.600H32.700l-8-12.600 6.200-9.900z" fill="var(--mark-3)"/></svg>'
    wide = ' textLength="46" lengthAdjust="spacingAndGlyphs"' if i in "MW" else ""
    return head + ('<defs><clipPath id="glyph"><text x="24" y="41" text-anchor="middle" font-size="49" font-weight="900"%s font-family="Inter,-apple-system,Segoe UI,Roboto,Noto Sans,sans-serif">%s</text></clipPath></defs><g clip-path="url(#glyph)">'
                   '<path d="M0 0h48v48H0z" fill="var(--mark-1)"/><path d="M25 24 34 0H50V24z" fill="var(--mark-2)"/><path d="M25 24H50V50H34z" fill="var(--mark-3)"/></g></svg>') % (wide, e(i))


class Report:
    def __init__(self, path, brand=None):
        self.dir, self.d = pathlib.Path(path).resolve().parent, load(path)
        if not isinstance(self.d, dict) or not self.d.get("title"):
            raise Wrong('the report needs "title"')
        self.langs = self.d.get("languages") or ["en"]
        if not isinstance(self.langs, list) or not all(isinstance(x, str) and re.fullmatch(r"[a-z]{2,3}(-[A-Za-z0-9]+)*", x) for x in self.langs):
            raise Wrong('"languages" is a list of codes such as ["vi", "en"]; the first one is that of the reader')
        b = pathlib.Path(brand).resolve() if brand else self.dir / self.d.get("brand", "brand.json")
        if brand and not b.exists():
            raise Wrong("no brand file at %s" % b)
        self.brand_dir, self.b = b.parent, load(b) if b.exists() else {}
        self.colours = dict(BRAND, **self.b.get("colours", {}))
        for k, v in self.colours.items():
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v)):
                raise Wrong('brand: colour "%s" must be written like #2447d8' % k)
        self.words, self.missing = {x: [] for x in self.langs}, []
        self.found = many(self.d.get("findings"))
        for i, f in enumerate(self.found, 1):
            if not isinstance(f, dict) or not f.get("id") or not f.get("title"):
                raise Wrong('finding number %d needs "id" and "title"' % i)
            if f.get("level") not in LEVELS:
                raise Wrong('finding "%s": level is one of %s' % (f["id"], ", ".join(LEVELS)))
        self.parts = many(self.d.get("sections"))
        if not self.parts:
            raise Wrong('the report needs "sections"')
        for i, s in enumerate(self.parts, 1):
            if not isinstance(s, dict) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", str(s.get("id", ""))) or not s.get("title"):
                raise Wrong('section %d needs "title" and an "id" of small letters, digits and hyphens' % i)
            for b in blocks(s):
                if not isinstance(b, dict) or b.get("kind") not in KINDS:
                    raise Wrong('section "%s": kind must be one of %s' % (s["id"], ", ".join(KINDS)))

    # texts: the page carries the reader's language; the others lie in a list and are put in by script
    def text(self, x, where=""):
        if x is None:
            x = ""
        if not isinstance(x, dict):
            return [str(x)] * len(self.langs)
        for lang in self.langs:
            if not x.get(lang) and (lang, where) not in self.missing:
                self.missing.append((lang, where))
        first = next((x[k] for k in self.langs if x.get(k)), "")
        return [str(x.get(k) or first) for k in self.langs]

    def keep(self, v):
        for k, lang in enumerate(self.langs):
            self.words[lang].append(v[k])
        return len(self.words[self.langs[0]]) - 1

    def t(self, x, tag="span", cls="", where=""):
        v = x if isinstance(x, tuple) else self.text(x, where)
        attr = ' class="%s"' % cls if cls else ""
        if len(set(v)) > 1:
            attr += ' data-t="%d"' % self.keep(v)
        return "<%s%s>%s</%s>" % (tag, attr, e(v[0]), tag)

    def ui(self, key):
        mine = self.d.get("labels", {})
        return {x: mine.get(x, {}).get(key) or UI[key] for x in self.langs}

    def u(self, key, tag="span", cls=""):
        return self.t(self.ui(key), tag, cls)

    def num(self, v, unit=""):
        """A number as people of each language write it."""
        out = []
        for lang in self.langs:
            s = "{:,.10g}".format(v) if isinstance(v, (int, float)) else str(v)
            if lang.split("-")[0] in COMMA:
                s = s.replace(",", "\u2009").replace(".", ",")
            out.append(s + unit)
        return tuple(out)

    def join(self, *parts, sep=" "):
        """Parts in every language, put together; each a text, a number from num(), or a plain string."""
        rows = [p if isinstance(p, tuple) else self.text(p) for p in parts]
        return tuple(sep.join(r[i] for r in rows if r[i]) for i in range(len(self.langs)))


def blocks(s):
    return many(s.get("blocks"))


def inner(b):
    """A block and the charts inside it."""
    return [b] + (many(b.get("items")) if b["kind"] == "charts" else [])


def shots(b):
    k = b["kind"]
    return [b] if k == "picture" else [b["before"], b["after"]] if k == "compare" else many(b.get("items")) if k in ("flow", "cards") else []


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False) if isinstance(x, dict) else str(x)


def counted(r, by="area", split=True):
    """Problems counted by one of their fields, most serious first: [(name, {level: number})]."""
    names, n = {}, collections.defaultdict(collections.Counter)
    for f in r.found:
        x = f.get(by) or r.ui("other")
        names[key(x)] = x
        n[key(x)][f["level"]] += 1
    order = sorted(n, key=lambda k: tuple(-n[k][lv] for lv in LEVELS))
    return [(names[k], n[k]) for k in order]


def behind(r, issue):
    """The findings of an issue."""
    ids = {str(x) for x in many(issue.get("findings"))}
    return [f for f in r.found if str(f["id"]) in ids]


def findings(r):
    out, d = [], r.d
    say = lambda c, l, w, t: out.append({"code": c, "level": l, "where": str(w), "finding": t})
    if not d.get("purpose"):
        say("RPT-01", "M", "report", '"purpose" is missing: who reads this, and what do they know or decide afterwards')
    for k in ("author", "version", "released", "company", "department"):
        if not d.get(k):
            say("RPT-02", "M", "footer", '"%s" is missing' % k)
    if not r.b.get("logo") and not r.d.get("company"):
        say("RPT-02", "m", "brand", "no logo and no company: a mark from the initials of the author stands in its place")
    ids = [s["id"] for s in r.parts]
    for x in sorted({i for i in ids if ids.count(i) > 1}):
        say("RPT-03", "C", x, "this id is there twice")
    main = [s for s in r.parts if not s.get("appendix")]
    kinds = lambda s: [b["kind"] for b in blocks(s)]
    if main and not set(kinds(main[0])) & set(SEEN + ("facts",)):
        say("RPT-04", "M", main[0]["id"], "the overview shows no figure and no picture")
    bare = [s["id"] for s in main if not set(kinds(s)) & set(SEEN + ("issues", "decisions", "facts", "findings"))]
    if len(bare) * 2 > len(main):
        say("RPT-04", "M", "report", "%d of %d sections show nothing to look at: %s" % (len(bare), len(main), ", ".join(bare)))
    tables = [s["id"] for s in main if "table" in kinds(s)]
    if len(tables) > 1 and len(tables) * 5 > len(main):
        say("RPT-05", "M", ", ".join(tables), "tables in %d of %d sections; full lists belong in the appendix" % (len(tables), len(main)))
    if d.get("about") == "review" and not any("compare" in kinds(s) for s in main):
        say("RPT-06", "M", "report", "a review without a screen before and after")
    for s in r.parts:
        if len(r.text(s["title"])[0].split()) > 16:
            say("RPT-07", "m", s["id"], "a title of more than 16 words")
        for b in blocks(s):
            for x in shots(b):
                if b["kind"] != "cards" and not x.get("file"):
                    say("RPT-06", "M", s["id"], "a picture is missing: %s" % r.text(x.get("caption") or x.get("title"))[0])
                if x.get("file") and not (r.dir / x["file"]).is_file():
                    say("RPT-06", "C", s["id"], "%s is not there" % x["file"])
                if x.get("file") and not (x.get("alt") or x.get("caption") or x.get("title")):
                    say("RPT-06", "M", s["id"], "%s has no words that say what it shows" % x["file"])
            for c in inner(b):
                if (c.get("kind") in CHARTS + ("quote", "outcomes") or c.get("kind") == "stats") and c.get("from") != "findings" and not (c.get("source") or b.get("source")):
                    say("RPT-08", "M", s["id"], "figures or a quote without a source")
                if c.get("kind") in CHARTS and not c.get("title") and b["kind"] == "charts":
                    say("RPT-08", "M", s["id"], "a chart without a title that says what it shows")
                if c.get("from") == "findings" and not r.found:
                    say("RPT-12", "M", s["id"], 'counts "findings", and there are none')
            if b["kind"] not in ("table", "findings") and not s.get("appendix"):
                hit = LOOK_UP.search(json.dumps({k: v for k, v in b.items() if k != "items" or b["kind"] != "issues"}, ensure_ascii=False))
                if hit:
                    say("RPT-09", "M", s["id"], "'%s' has to be looked up; say and show the thing itself" % hit.group(0))
    left = len(TODO.findall(json.dumps(d, ensure_ascii=False)))
    if left:
        say("RPT-10", "C", "report", "%d places are still to be written (TODO)" % left)
    # overview, figures, problems in short, detail
    pos = lambda want: next((i for i, s in enumerate(main) if set(kinds(s)) & set(want)), None)
    figures, short, full = pos(FIGURES), pos(("issues",)), pos(("findings",))
    if figures is None and not d.get("no_figures"):
        say("RPT-11", "M", "report", 'no figures as charts; if there is nothing to count, say why in "no_figures"')
    elif figures is not None and figures > 2:
        say("RPT-11", "M", main[figures]["id"], "the figures come after the detail; they belong right after the overview")
    if r.found:
        if short is None:
            say("RPT-11", "M", "report", '%d findings and no "issues" block that says in short what lies behind them' % len(r.found))
        elif short > 3 or full is not None and full < short:
            say("RPT-11", "M", main[short]["id"], "the problems in short belong before the detail")
        if not any("findings" in kinds(s) for s in r.parts):
            say("RPT-12", "M", "report", "the list of findings is shown nowhere")
        known = {str(f["id"]) for f in r.found}
        seen = [str(f["id"]) for f in r.found]
        for x in sorted({i for i in seen if seen.count(i) > 1}):
            say("RPT-12", "C", x, "this finding is there twice")
        told = set()
        for s in r.parts:
            for b in blocks(s):
                for i in many(b.get("items")) if b["kind"] == "issues" else []:
                    mine = {str(x) for x in many(i.get("findings"))}
                    told |= mine
                    for x in sorted(mine - known):
                        say("RPT-12", "C", s["id"], 'names the finding "%s", which is not in the list' % x)
                    if i.get("section") and i["section"] not in ids:
                        say("RPT-12", "C", s["id"], 'leads to the section "%s", which is not there' % i["section"])
        for f in r.found:
            lacks = [k for k in ("where", "evidence", "fix") if not f.get(k)]
            if lacks:
                say("RPT-12", "M", f["id"], "not said: " + ", ".join(lacks))
            if short is not None and f["level"] in ("critical", "major") and str(f["id"]) not in told:
                say("RPT-12", "M", f["id"], "a %s finding that no problem in short names" % f["level"])
    page(r, lambda f: "")
    for lang, where in r.missing:
        say("RPT-07", "M", where or "text", "no text in '%s'" % lang)
    for x in r.langs:
        gap = [k for k in UI if x != "en" and not d.get("labels", {}).get(x, {}).get(k)]
        if gap:
            say("RPT-07", "m", "labels", "%s: still in English: %s" % (x, ", ".join(gap)))
    for a, b in (("accent", "paper"), ("ink", "paper")):
        c = contrast(r.colours[a], r.colours[b])
        if c < 4.5:
            say("RPT-02", "M", "brand", "%s on %s: contrast %.1f to 1, below 4.5" % (a, b, c))
    return sorted(out, key=lambda x: "CMm".index(x["level"]))


# ---- figures. Bars and tables are HTML, so that they can be read, printed and scaled; only a line is a drawing
def tip(r, *parts):
    """Words shown when a mark is pointed at."""
    return ' data-tip="%d"' % r.keep(r.join(*parts, sep="\n"))


def legend(r, names, colours, w):
    return '<ul class="legend">%s</ul>' % "".join('<li><i style="background:%s"></i>%s</li>' % (c, r.t(n, where=w)) for n, c in zip(names, colours)) if len(names) > 1 else ""


def as_table(r, head, rows, w):
    cell = lambda x, tag: r.t(x, tag, where=w) if not isinstance(x, (int, float)) else r.t(r.num(x), tag)
    return '<details class="astable"><summary>%s</summary><div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></details>' % (
        r.u("table"), "".join(cell(x, "th") for x in head), "".join("<tr>%s</tr>" % "".join(cell(x, "td") for x in row) for row in rows))


def data_of(r, c):
    """Rows and series of a chart: given, or counted from the findings by area, theme or level."""
    if c.get("from") != "findings":
        return many(c.get("items")), many(c.get("series")), many(c.get("colours"))
    if c["kind"] in ("share",) or c.get("by") == "level":
        n = collections.Counter(f["level"] for f in r.found)
        return [{"label": r.ui(k), "value": n[k], "colour": "var(--%s)" % k, "plain": LEVELS[k]} for k in LEVELS if n[k]], [], []
    rows, used = counted(r, c.get("by", "area")), [k for k in LEVELS if any(f["level"] == k for f in r.found)]
    if c["kind"] == "bars":
        return sorted(({"label": a, "value": sum(n.values())} for a, n in rows), key=lambda x: -x["value"]), [], []
    return [{"label": a, "values": [n[k] for k in used]} for a, n in rows], [r.ui(k) for k in used], ["var(--%s)" % k for k in used]


def chart(r, c, w):
    k, unit = c["kind"], str(c.get("unit", ""))
    items, series, colours = data_of(r, c)
    colours = colours or ["var(--s%d)" % i for i in range(len(SERIES))]
    if len(series) > len(colours):
        raise Wrong('section "%s": a chart takes at most %d series; put the rest together as "other" or make several charts' % (w, len(colours)))
    val = lambda v: r.num(v, unit)
    if k == "bars":
        top = c.get("top") or max([x.get("high", x["value"]) for x in items] + [0]) or 1
        any_on = any(x.get("mark") for x in items)
        row = lambda x: '<li%s tabindex="0"%s>%s<span class="track"><i style="width:%.2f%%%s"></i>%s</span>%s</li>' % (
            ' class="on"' if x.get("mark") or not any_on else "", tip(r, x["label"], val(x["value"]), x.get("note", "")), r.t(x["label"], "span", "lbl", w), 100 * x["value"] / top, ";background:" + x["colour"] if x.get("colour") else "",
            '<u style="left:%.2f%%;width:%.2f%%"></u>' % (100 * x["low"] / top, 100 * (x["high"] - x["low"]) / top) if "low" in x and "high" in x else "", r.t(val(x["value"]), "b"))
        goal = '<p class="goal">%s</p>' % r.t(r.join(c["goal"].get("label", ""), val(c["goal"]["value"]))) if c.get("goal") else ""
        line = ' style="--goal:%.4f"' % (c["goal"]["value"] / top) if c.get("goal") else ""
        body = '<ul class="bars%s"%s>%s</ul>%s' % (" aim" if c.get("goal") else "", line, "".join(row(x) for x in items), goal)
        table = as_table(r, [c.get("name", ""), c.get("measure", unit)], [[x["label"], val(x["value"])] for x in items], w)
    elif k == "stack":
        full = max([sum(x["values"]) for x in items] + [0]) or 1
        body = legend(r, series, colours, w) + '<ul class="bars stack">%s</ul>' % "".join('<li>%s<span class="track">%s</span>%s</li>' % (r.t(x["label"], "span", "lbl", w), "".join(
            '<i tabindex="0" style="width:%.2f%%;background:%s"%s></i>' % (100 * v / full, colours[i], tip(r, x["label"], r.join(series[i], val(v)))) for i, v in enumerate(x["values"]) if v), r.t(val(sum(x["values"])), "b")) for x in items)
        table = as_table(r, [c.get("name", "")] + series, [[x["label"]] + [val(v) for v in x["values"]] for x in items], w)
    elif k == "share":
        total = sum(x["value"] for x in items) or 1
        tone = lambda i, x: x.get("colour") or colours[i % len(colours)]
        known = {"var(--%s)" % q: v for q, v in {**LEVELS, **RESULTS}.items()}
        ground = lambda i, x: x.get("plain") or known.get(x.get("colour")) or x.get("colour") or SERIES[i % len(SERIES)]
        ink = lambda q: "#fff" if q.startswith("#") and contrast(q, "#ffffff") >= 3.6 else "#12151c"
        body = '<div class="share">%s</div><ul class="legend wide">%s</ul>' % ("".join('<i tabindex="0" style="flex:%s;background:%s;color:%s"%s>%s</i>' % (x["value"], tone(i, x), ink(ground(i, x)), tip(r, x["label"], r.join(val(x["value"]), r.num(round(100 * x["value"] / total), "%"), sep=" · ")),
            r.t(r.num(round(100 * x["value"] / total), "%")) if x["value"] / total > .08 else "") for i, x in enumerate(items) if x["value"]),
            "".join('<li><i style="background:%s"></i>%s<b>%s</b></li>' % (tone(i, x), r.t(x["label"], where=w), r.t(val(x["value"]))) for i, x in enumerate(items)))
        table = ""
    elif k == "heat":
        low, high = 0, max([v for x in items for v in x["values"] if isinstance(v, (int, float))] + [0]) or 1
        high = c.get("top") or high
        cell = lambda x, i, v: '<td tabindex="0"%s style="%s">%s</td>' % (tip(r, x["label"], r.join(series[i], val(v) if isinstance(v, (int, float)) else v)), "--p:%d%%;color:%s" % (round(8 + 84 * v / high), "#fff" if v / high > .55 else "var(--ink)") if isinstance(v, (int, float)) else "--p:0%", r.t(val(v) if isinstance(v, (int, float)) else v or "–"))
        body = '<div class="scroll"><table class="heat"><thead><tr><th></th>%s</tr></thead><tbody>%s</tbody></table></div>' % ("".join(r.t(s, "th", where=w) for s in series), "".join("<tr%s>%s%s</tr>" % (' class="on"' if x.get("mark") else "", r.t(x["label"], "th", where=w), "".join(cell(x, i, v) for i, v in enumerate(x["values"]))) for x in items))
        table = ""
    elif k == "change":
        top = c.get("top") or max([max(x["before"], x["after"]) for x in items] + [0]) or 1
        body = legend(r, [c.get("was") or r.ui("before"), c.get("now") or r.ui("after")], ["var(--was)", "var(--fill)"], w) + '<ul class="bars dumb">%s</ul>' % "".join(
            '<li tabindex="0"%s>%s<span class="track"><s style="left:%.2f%%;width:%.2f%%"></s><em style="left:%.2f%%"></em><em class="now" style="left:%.2f%%"></em></span>%s</li>' % (tip(r, x["label"], r.join(val(x["before"]), "→", val(x["after"]))), r.t(x["label"], "span", "lbl", w),
            100 * min(x["before"], x["after"]) / top, 100 * abs(x["after"] - x["before"]) / top, 100 * x["before"] / top, 100 * x["after"] / top, r.t(val(x["after"]), "b")) for x in items)
        table = as_table(r, [c.get("name", ""), c.get("was") or r.ui("before"), c.get("now") or r.ui("after")], [[x["label"], val(x["before"]), val(x["after"])] for x in items], w)
    else:                                                                   # line: items are the points in time, series the lines
        if not series:
            series, items = [c.get("title", "")], [dict(x, values=[x["value"]]) for x in items]
        nums = [v for x in items for v in x["values"] if v is not None]
        top, W, H, L, R, B = nice(max(nums + [0]) or 1), 1000 if c.get("wide") else 480, 260, 40, 48, 28
        X = lambda i: L + (W - L - R) * (i / max(1, len(items) - 1))
        Y = lambda v: 12 + (H - 12 - B) * (1 - v / top)
        tint = ["var(--accent)"] if len(series) == 1 else colours
        grid = "".join('<path d="M%d %.1fH%d" class="grid"/>%s' % (L, Y(top * q / 4), W - R, svg(r, r.num(round(top * q / 4, 6), unit), L - 8, Y(top * q / 4) + 4, "end")) for q in range(0, 5, 2 if top < 4 else 1))
        step = max(1, -(-len(items) // 7))
        names = "".join(svg(r, x["label"], X(i), H - 6, "middle") for i, x in enumerate(items) if i % step == 0 or i == len(items) - 1)
        lines = ""
        for s in range(len(series)):
            at = [(X(i), Y(x["values"][s]), x["values"][s]) for i, x in enumerate(items) if x["values"][s] is not None]
            if at:
                lines += '<path d="M%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="%.1f" cy="%.1f" r="4.5" fill="%s" stroke="var(--paper)" stroke-width="2"/>' % ("L".join("%.1f %.1f" % p[:2] for p in at), tint[s], at[-1][0], at[-1][1], tint[s])
                lines += svg(r, val(at[-1][2]), at[-1][0] + 10, at[-1][1] + 4, "start", "end") if len(series) == 1 else ""
        half = (W - L - R) / max(1, len(items) - 1) / 2
        hits = "".join('<g class="hit" tabindex="0"%s><rect x="%.1f" y="0" width="%.1f" height="%d"/><path d="M%.1f 12V%d"/></g>' % (tip(r, x["label"], *[r.join(n if len(series) > 1 else "", val(x["values"][s])) for s, n in enumerate(series) if x["values"][s] is not None]), X(i) - half, 2 * half, H - B, X(i), H - B) for i, x in enumerate(items))
        body = legend(r, series, tint, w) + '<div class="scroll"><svg class="line" viewBox="0 0 %d %d" role="img" aria-label="%s">%s%s%s%s</svg></div>' % (W, H, e(r.text(c.get("title", ""))[0]), grid, names, lines, hits)
        table = as_table(r, [c.get("name", "")] + series, [[x["label"]] + ["–" if v is None else val(v) for v in x["values"]] for x in items], w)
    said = r.join(c["source"]) if c.get("source") else r.join(r.ui("counted")) if c.get("from") == "findings" else None
    return '<figure class="chart%s">%s%s%s%s%s%s</figure>' % (" full" if c.get("wide") else "", r.t(c["title"], "h3", where=w) if c.get("title") else "", r.t(c["note"], "p", "sub", w) if c.get("note") else "", explained(r, c, w), body, table, '<p class="src">%s: %s</p>' % (r.u("source"), r.t(said)) if said else "")


def nice(v):
    """The next round number above, for an axis."""
    p = 10 ** (len(str(int(v))) - 1) if v >= 1 else 1
    return next(q * p for q in (1, 2, 4, 5, 8, 10, 20) if q * p >= v)


def svg(r, x, X, Y, anchor, cls=""):
    v = x if isinstance(x, tuple) else r.text(x)
    return '<text x="%.1f" y="%.1f" text-anchor="%s"%s%s>%s</text>' % (X, Y, anchor, ' class="%s"' % cls if cls else "", ' data-t="%d"' % r.keep(v) if len(set(v)) > 1 else "", e(v[0]))


def tag(r, level):
    return '<span class="tag %s"><i></i>%s</span>' % (level, r.u(level))


def explained(r, c, w):
    """What a reader who has never seen such a chart needs: how to read it, and what the things in it are."""
    own = c.get("read")
    return '<p class="read"><b>%s</b> %s%s</p>' % (r.u("reading"), r.u("read_" + c["kind"]), " " + r.t(own, where=w) if own else "")


def stats(r, b, w):
    if b.get("from") == "findings":
        n = collections.Counter(f["level"] for f in r.found)
        items = [{"value": len(r.found), "label": r.ui("findings")}] + [{"value": n[k], "label": r.ui(k), "level": k} for k in LEVELS if n[k] or k in ("critical", "major")] + many(b.get("items"))
    else:
        items = many(b["items"])
    one = lambda i, x: '<div class="%s%s">%s%s%s</div>' % (x["level"] if x.get("level") in LEVELS or x.get("level") == "done" else "sum" if not i else "", " none" if x["value"] == 0 else "", r.t(x["value"] if isinstance(x["value"], (str, dict)) else r.num(x["value"], str(x.get("unit", ""))), "b"), '<p class="label">%s%s</p>' % ('<i class="dot %s"></i>' % x["level"] if x.get("level") in LEVELS else "", r.t(x["label"], where=w)), (r.t(x["note"], "p", "sub", w) if x.get("note") else "") + ('<span class="meter"><i style="width:%d%%"></i></span>' % max(0, min(100, x["value"])) if not i and x.get("unit") == "%" and isinstance(x["value"], (int, float)) else ""))
    src = '<p class="src">%s: %s</p>' % (r.u("source"), r.t(b["source"], where=w)) if b.get("source") else ""
    return '<div class="stats">%s</div>%s' % ("".join(one(i, x) for i, x in enumerate(items)), src)


def issues(r, b, w):
    """The problems in short: what it is, how serious, how many findings stand behind it, and the way to the detail."""
    out = []
    for x in many(b["items"]):
        mine = behind(r, x)
        level = x.get("level") or next((k for k in LEVELS if any(f["level"] == k for f in mine)), None)
        size = r.join(r.num(len(mine)), r.ui("findings"), sep=" ") if mine else None
        out.append('<li>%s<div>%s%s</div><p class="meta">%s%s%s</p></li>' % (tag(r, level) if level else "<span></span>", r.t(x["title"], "h3", where=w), r.t(x.get("text", ""), "p", where=w), r.t(size, "span") if size else "", " · " if size and x.get("section") else "", '<a href="#%s">%s</a>' % (e(x["section"]), r.u("detail")) if x.get("section") else ""))
    return '<ol class="issues">%s</ol>' % "".join(out)


def listed(r, b, w, shot):
    """Every finding, closed, with a choice of level and place, a search and a table to take away."""
    want = {str(x) for x in many(b.get("only"))}
    items = sorted((f for f in r.found if not want or str(f["id"]) in want), key=lambda f: list(LEVELS).index(f["level"]))
    used = [k for k in LEVELS if any(f["level"] == k for f in items)]
    places = [a for a, _ in counted(r, "area")] if any(f.get("area") for f in items) else []
    rows = ""
    for f in items:
        facts = "".join('<div>%s%s</div>' % (r.u(k, "dt"), r.t(f[k], "dd", where=f["id"])) for k in ("problem", "evidence", "effect", "fix", "confidence", "code") if f.get(k))
        rows += '<details class="finding" data-level="%s" data-area="%d"><summary>%s<span class="what">%s</span>%s</summary><div class="body">%s<dl>%s</dl></div></details>' % (f["level"], [key(a) for a in places].index(key(f.get("area") or r.ui("other"))) if places else 0, tag(r, f["level"]), r.t(f["title"], where=f["id"]), r.t(f.get("where", ""), "span", "at", f["id"]), shot(f, "") if f.get("file") else "", facts)
    chips = '<div class="chips" role="group"><button data-level="" aria-pressed="true">%s <b>%d</b></button>%s</div>' % (r.u("all"), len(items), "".join('<button data-level="%s" aria-pressed="false"><i class="dot %s"></i>%s <b>%d</b></button>' % (k, k, r.u(k), sum(f["level"] == k for f in items)) for k in used))
    pick = '<label>%s<select><option value="">–</option>%s</select></label>' % (r.u("where"), "".join('<option value="%d"%s>%s</option>' % (i, ' data-t="%d"' % r.keep(r.join(a)) if len(set(r.join(a))) > 1 else "", e(r.join(a)[0])) for i, a in enumerate(places))) if len(places) > 1 else ""
    sheet = [[r.join(r.ui(k)) for k in ("level", "where", "problem", "evidence", "effect", "fix", "confidence", "code")]] + [[r.join(r.ui(f["level"])), r.join(f.get("where", "")), r.join(f["title"], f.get("problem", ""), sep=". ")] + [r.join(f.get(k, "")) for k in ("evidence", "effect", "fix", "confidence", "code")] for f in items]
    csv = [[[c[i] for c in row] for row in sheet] for i in range(len(r.langs))]
    return '<div class="filter">%s%s<label>%s<input type="search"></label><button class="plain" data-open>%s</button><button class="plain" data-csv>%s</button></div><div class="list">%s</div><p class="empty" hidden>%s</p><script type="application/json" class="sheet">%s</script>' % (
        chips, pick, r.u("search"), r.u("expand"), r.u("download"), rows, r.u("none"), json.dumps(csv, ensure_ascii=False).replace("<", "\\u003c"))


def outcomes(r, b, w):
    """Who managed what: one mark for each person, so that a small number is never shown as a percentage."""
    rows = ""
    for x in many(b["items"]):
        got = [v if isinstance(v, dict) else {"result": v} for v in x["results"]]
        ok = sum(v["result"] == "done" for v in got)
        rows += '<li>%s<span class="marks">%s</span><b>%s</b>%s</li>' % (r.t(x["label"], "span", "lbl", w), "".join('<i tabindex="0" class="%s"%s></i>' % (v["result"], tip(r, v.get("who", ""), r.ui(v["result"]), v.get("note", ""))) for v in got), r.t(r.join(r.num(ok), r.ui("of"), r.num(len(got)))), r.t(x["note"], "p", "sub", w) if x.get("note") else "")
    return '<figure class="chart full">%s%s<ul class="outcomes">%s</ul>%s</figure>' % (r.t(b["title"], "h3", where=w) if b.get("title") else "", legend(r, [r.ui(k) for k in RESULTS], ["var(--%s)" % k for k in RESULTS], w), rows, '<p class="src">%s: %s</p>' % (r.u("source"), r.t(b["source"], where=w)) if b.get("source") else "")


def priority(r, b, w):
    """Effect against effort in nine fields; what to do first stands at the top left."""
    names, cells = ("low", "middle", "high"), collections.defaultdict(list)
    for x in many(b["items"]):
        cells[(x["effect"], x["effort"])].append(x)
    rank = lambda a, q: names.index(a) + 2 - names.index(q)                                      # 0 to 4: much help for little work is 4
    zone = {("high", "low"): "first", ("high", "high"): "plan", ("low", "high"): "later"}
    field = lambda a, q: '<div class="cell z%d%s">%s%s</div>' % (rank(a, q), " best" if rank(a, q) == 4 else "", r.u(zone[(a, q)], "p", "hint") if (a, q) in zone else "", "".join(r.t(x["label"], "span", "chip", w) for x in cells[(a, q)]))
    grid = "".join('<div class="axis">%s</div>%s' % (r.u(a), "".join(field(a, q) for q in names)) for a in reversed(names))
    return '<figure class="chart full">%s%s<div class="prio"><p class="up">%s \u2192</p><div class="nine">%s<div></div>%s</div><p class="right">%s \u2192</p></div></figure>' % (r.t(b["title"], "h3", where=w) if b.get("title") else "", explained(r, b, w), r.u("gain"), grid, "".join('<div class="axis x">%s</div>' % r.u(q) for q in names), r.u("effort"))


def page(r, src):
    d, t, u = r.d, r.t, r.u
    r.words = {x: [] for x in r.langs}
    pic = lambda f, cls: '<img class="logo%s" src="%s" alt="%s">' % (cls, e(src(r.brand_dir / f)), e(r.b.get("name", "")))
    day, night_ = r.b.get("logo"), r.b.get("logo_on_band")                  # the second one is for dark ground
    logo = (pic(day, " day") + pic(night_, " night") if day and night_ else pic(day or night_, " plate" if day else "")) if day or night_ else mark(r.text(d.get("company") or d.get("author") or d["title"])[0]) + (t(d["company"], "span", "firm", "company") if d.get("company") else "")

    def shot(x, w, cls=""):
        words = r.text(x.get("alt") or x.get("caption") or x.get("title"))[0]
        marks = "".join('<i style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%"></i>' % tuple(100 * float(m[k]) for k in "xywh") for m in many(x.get("marks")))
        on = x.get("device", d.get("device", "")) if x.get("file") else ""
        if on and on not in DEVICES:
            raise Wrong('device "%s": it is one of %s' % (on, ", ".join(DEVICES)))
        case = ('<span class="device %s"><span class="screen"><span class="strip"></span>' % on, '<span class="strip end"></span><span class="edge"><span></span></span></span></span>') if on else ("", "")
        inside = '<button class="shot%s" title="%s">%s<span class="pic"><img src="%s" alt="%s">%s</span>%s</button>' % (" on" if on else "", UI["larger"], case[0], e(src(r.dir / x["file"])), e(words), marks, case[1]) if x.get("file") else '<div class="shot none">%s</div>' % e(words)
        return '<figure class="%s">%s%s</figure>' % (cls, inside, w)

    def data_table(head, rows, w, cls="", sift=(), levels=None):
        """A table people can read and use: head that stays, stripes, sorted by a press on its head, a search where it is long, and a choice for the columns named in sift."""
        pick = ""
        for i in sift:
            words = {}
            for row in rows:
                words.setdefault(r.text(row[i], w)[0], row[i])
            if len(words) > 1:
                pick += '<label>%s<select data-col="%d"><option value="">–</option>%s</select></label>' % (t(head[i], where=w), i, "".join('<option value="%s"%s>%s</option>' % (e(k), (lambda v: ' data-t="%d"' % r.keep(v) if len(set(v)) > 1 else "")(r.text(x, w)), e(k)) for k, x in sorted(words.items())))
        search = '<div class="find">%s<label>%s<input type="search"></label><span><b>%d</b> %s</span></div>' % (pick, u("search"), len(rows), u("rows")) if len(rows) > 8 or pick else ""
        shown = lambda x: '<td><span class="lvl %s">%s</span></td>' % (levels[x], t(x, where=w)) if levels and isinstance(x, str) and levels.get(x) in LEVELS else t(x, "td", "nb" if all(len(v) < 13 for v in r.text(x, w)) else "", w)
        return '<div class="data">%s<div class="scroll"><table class="grid-lines"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></div>' % (search, "".join('<th aria-sort="none"><button>%s</button></th>' % t(x, where=w) for x in head), "".join("<tr>%s</tr>" % "".join(shown(x) for x in row) for row in rows))

    def source(b, w):
        return '<p class="src">%s: %s</p>' % (u("source"), t(b["source"], where=w)) if b.get("source") else ""

    def block(b, w):
        k = b["kind"]
        points = lambda: '<ul class="points">%s</ul>' % "".join(t(x, "li", where=w) for x in many(b.get("points"))) if b.get("points") else ""
        if k in CHARTS:
            return chart(r, b, w)
        if k == "charts":
            return '<div class="grid">%s</div>' % "".join(chart(r, c, w) for c in many(b["items"]))
        if k in ("stats", "issues", "outcomes", "priority"):
            return {"stats": stats, "issues": issues, "outcomes": outcomes, "priority": priority}[k](r, b, w)
        if k == "findings":
            return listed(r, b, w, shot)
        if k == "facts":
            return '<div class="facts">%s</div>' % "".join('<div%s>%s%s%s</div>' % (' class="full"' if x.get("wide") else "", t(x["title"], "h3", where=w), "".join(t(y, "p", where=w) for y in many(x.get("text"))), '<ul class="points">%s</ul>' % "".join(t(y, "li", where=w) for y in many(x["points"])) if x.get("points") else "") for x in many(b["items"]))
        if k == "text":
            return '<div class="text">%s%s</div>' % ("".join(t(x, "p", where=w) for x in many(b.get("text"))), points())
        if k == "note":
            return '<aside class="note%s">%s%s</aside>' % (" danger" if b.get("tone") == "danger" else "", t(b["title"], "h3", where=w) if b.get("title") else "", "".join(t(x, "p", where=w) for x in many(b["text"])))
        if k == "picture":
            return '<div class="one">%s<div>%s%s</div></div>' % (shot(b, ""), t(b.get("caption", ""), "p", "cap", w), points()) if b.get("points") else shot(b, t(b.get("caption", ""), "figcaption", where=w), "full")
        if k == "compare":
            half = lambda x: '<div class="half %s"><p class="flag"><i></i>%s</p>%s%s</div>' % (x, u(x), t(b[x].get("caption", ""), "p", "cap", w), shot(b[x], ""))
            return '<div class="versus">%s<span class="turn" aria-hidden="true"></span>%s</div>%s' % (half("before"), half("after"), points())
        if k == "flow":
            return '<ol class="flow">%s</ol>' % "".join("<li>%s</li>" % shot(x, "<figcaption>%s %s</figcaption>" % (t(x.get("title", ""), "b", where=w), t(x.get("text", ""), where=w))) for x in many(b["items"]))
        if k == "cards":
            return '<div class="cards">%s</div>' % "".join("<div>%s%s%s</div>" % (shot(x, "") if x.get("file") else "", t(x["title"], "h3", where=w), t(x.get("text", ""), "p", where=w)) for x in many(b["items"]))
        if k == "quote":
            return '<blockquote>%s<footer>%s</footer></blockquote>%s' % (t(b["text"], "p", where=w), t(b.get("who", ""), where=w), source(b, w))
        if k == "decisions":
            return '<div class="decide">%s</div>' % "".join('<div>%s<dl>%s</dl></div>' % (t(x["what"], "h3", where=w), "".join("<div>%s%s</div>" % (u(a, "dt"), t(x[a], "dd", where=w)) for a in ("advice", "who", "by") if x.get(a))) for x in many(b["items"]))
        return data_table(b["head"], b["rows"], w, sift=many(b.get("filter")), levels=b.get("levels")) + source(b, w)

    menu, body, late, group = [], [], False, None
    for i, s in enumerate(r.parts):
        if s.get("appendix") and not late:
            late = True
            menu.append(u("appendix", "p", "group"))
        elif s.get("group") and key(s["group"]) != group:
            menu.append(t(s["group"], "p", "group", s["id"]))
        group = key(s["group"]) if s.get("group") else group
        menu.append('<a href="#%s">%s</a>' % (s["id"], t(s.get("menu") or s["title"], where=s["id"])))
        lead = t(s["lead"], "p", "lead", s["id"]) if s.get("lead") else ""
        if i:
            head = "<header>%s%s</header>" % (t(s["title"], "h2", where=s["id"]), lead)
        else:
            head = '<header class="open">%s%s%s</header>' % (t(d["status"], "p", "status", "status") if d.get("status") else "", t(s["title"], "h1", where=s["id"]), lead or t(d.get("purpose", ""), "p", "lead", "purpose"))
        body.append('<section id="%s"%s>%s%s</section>' % (s["id"], "" if i else ' class="first"', head, "".join(block(b, s["id"]) for b in blocks(s))))
    langs = '<label class="tongue">%s<select aria-label="%s">%s</select></label>' % (GLOBE, UI["language"], "".join('<option value="%d" data-lang="%d" lang="%s">%s</option>' % (i, i, x, x.upper()) for i, x in enumerate(r.langs))) if len(r.langs) > 1 else ""  # the script writes the names out
    pair = '<div class="theme" role="group" aria-label="%s">%s</div>' % (UI["theme"], "".join('<button data-theme-to="%s" aria-label="%s" title="%s" aria-pressed="%s">%s</button>' % (k, UI[k], UI[k], "true" if k == "light" else "false", ICON[k]) for k in ("light", "dark")))
    LOCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="1.500"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
    who = ", ".join(x for x in (t(d["company"], "b", where="company") if d.get("company") else "", t(d["department"], where="department") if d.get("department") else "") if x)
    facts = ("<span>%s</span>" % who if who else "") + ("<span>%s <b>%s</b></span>" % (u("author"), t(d["author"], where="author")) if d.get("author") else "")
    facts += "<span>%s <b>%s</b>%s</span>" % (u("version"), t(d.get("version", ""), where="version"), ", " + t(d["released"], where="released") if d.get("released") else "")
    face = "".join('@font-face{font-family:"%s";src:url("%s") format("woff2");font-weight:%s}' % (e(f.get("family", r.b.get("font", "Brand"))), src(r.brand_dir / f["file"]), e(f.get("weight", "100 900"))) for f in many(r.b.get("font_files")))
    night = "[data-theme=dark]{" + "".join("--%s:%s;" % x for x in list(NIGHT.items()) + [("s%d" % i, c) for i, c in enumerate(SERIES_NIGHT)]) + "}"
    look = face + ":root{" + "".join("--%s:%s;" % (k.replace("_", "-"), v) for k, v in r.colours.items()) + "--accent0:%s;" % r.colours["accent"] + "".join("--%s:%s;" % x for x in list(LEVELS.items()) + list(RESULTS.items()) + [("s%d" % i, c) for i, c in enumerate(SERIES)]) + '--font:%svar(--sans);--head:%svar(--font)}' % tuple('"%s",' % re.sub(r'["<>;{}]', "", r.b[k]) if r.b.get(k) else "" for k in ("font", "font_head"))
    near = '<div class="near"><button data-near="-1">%s</button><button data-near="1">%s</button></div>' % (u("previous"), u("following"))
    cut = [re.split(r"[,:\uff1a\u3001\u060c]\s*", x, maxsplit=1) for x in r.text(d["title"], "title")]                  # "Name, what it is": the name large, the rest small below
    title = t(tuple(x[0] for x in cut), "b") + t(tuple(x[1] for x in cut), "small") if all(len(x) == 2 and x[0] and x[1] for x in cut) else t(d["title"], "b", where="title")
    name, more, notice, close = '<span class="name">%s</span>' % title, u("menu"), LOCK + (t(d["classification"], "b", where="classification") if d.get("classification") else u("confidential", "b")), u("close")
    data = json.dumps({"langs": r.langs, "words": r.words, "title": r.text(d["title"])}, ensure_ascii=False).replace("<", "\\u003c")
    # the list of words is complete only now: nothing that calls t() may stand below
    return ('<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>%s\n%s</style></head><body>'
            '<header id="bar"><button id="menu" aria-expanded="false" aria-controls="side">%s</button><a class="home" href="#%s">%s</a>%s%s%s</header><nav id="side" aria-label="%s">%s</nav><main>%s%s</main>'
            '<footer id="foot">%s<span class="last">%s</span></footer><dialog id="big"><button>%s</button><div></div></dialog><div id="tip" hidden></div><script type="application/json" id="data">%s</script><script>%s</script></body></html>') % (
        r.langs[0], "rtl" if re.match(r"(ar|he|fa|ur|yi|ps|ckb|dv)(-|$)", r.langs[0], re.I) else "ltr", e(r.text(d["title"])[0]), look + night, CSS + (MARK if d.get("watermark", True) else ""), more, r.parts[0]["id"], logo, name, langs, pair, UI["menu"], "".join(menu), "".join(body), near, facts, notice, close, data, JS)


def content(f):
    """The file. A drawing that names no size of its own gets one from its viewBox; without it a browser shows it with no width."""
    raw = f.read_bytes()
    if f.suffix.lower() == ".svg":
        s = raw.decode("utf-8", errors="replace")
        head, box = re.search(r"<svg\b[^>]*>", s), re.search(r'viewBox="[\d.+-]+[ ,]+[\d.+-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', s)
        if head and box and not re.search(r"\swidth=", head.group(0)):
            raw = (s[:head.start()] + head.group(0).replace("<svg", '<svg width="%s" height="%s"' % box.groups(), 1) + s[head.end():]).encode("utf-8")
    return raw


def build(r, out, one):
    if one:
        one = pathlib.Path(one)
        one.parent.mkdir(parents=True, exist_ok=True)

        def inside(f):
            f = pathlib.Path(f)
            return "data:%s;base64,%s" % (TYPES.get(f.suffix.lower(), "application/octet-stream"), base64.b64encode(content(f)).decode()) if f.is_file() else ""
        one.write_text(page(r, inside), encoding="utf-8")
        return one
    out, taken = pathlib.Path(out), {}
    (out / "media").mkdir(parents=True, exist_ok=True)

    def put(f):
        f = pathlib.Path(f).resolve()
        if f.is_file() and f not in taken:
            name = f.name
            while name in taken.values():
                name = "x-" + name
            (out / "media" / name).write_bytes(content(f))
            taken[f] = name
        return "media/" + taken[f] if f in taken else ""
    (out / "index.html").write_text(page(r, put), encoding="utf-8")
    return out / "index.html"


def start(kind, langs):
    """A report.json with the order of its kind. Everything that has to be written says TODO, and the check does not let it pass."""
    say = lambda x: "TODO " + x if len(langs) == 1 else {k: "TODO " + x for k in langs}
    name = lambda x: x if langs == ["en"] else {k: x if k == "en" else "TODO " + x for k in langs}
    body = {"stats": {"from": "findings"}, "picture": {"file": "TODO.png", "caption": say("what it shows")}, "charts": {"items": [{"kind": "stack", "title": say("where the problems are, as a sentence"), "from": "findings", "by": "area", "wide": True}, {"kind": "share", "title": say("how serious they are, as a sentence"), "from": "findings"}, {"kind": "bars", "title": say("what they are about, as a sentence"), "from": "findings", "by": "theme"}]},
            "issues": {"items": [{"title": say("one problem, as a sentence"), "text": say("whom it hits and why"), "findings": ["1"], "section": "detail-1"}]}, "priority": {"items": [{"label": say("a change"), "effect": "high", "effort": "low"}]},
            "compare": {"before": {"file": "TODO.png", "caption": say("what is wrong here")}, "after": {"file": "TODO.png", "caption": say("what is better")}}, "decisions": {"items": [{"what": say("what has to be decided"), "advice": say("our advice"), "who": say("who decides"), "by": "TODO"}]},
            "findings": {}, "facts": {"items": [{"title": say("a question of the plan or the method"), "text": say("the answer; what nobody decided is called open")}]}, "outcomes": {"items": [{"label": say("a task"), "results": ["done", "helped", "failed"]}], "source": say("test, date, number of people")},
            "quote": {"text": say("what somebody said, word by word"), "who": "P01", "source": say("session, date")}, "heat": {"title": say("who does what, as a sentence"), "series": [say("a criterion")], "items": [{"label": say("a product"), "values": [0]}], "source": say("where it was seen, and when")},
            "cards": {"items": [{"title": say("one point"), "text": say("in two sentences")}]}, "flow": {"items": [{"file": "TODO.png", "title": say("a product"), "text": say("what it does here")}]}, "table": {"head": [say("a column")], "rows": [[say("a value")]]},
            "bars": {"title": say("the figure, as a sentence"), "items": [{"label": say("a group"), "value": 0}], "source": say("where the figures come from")}, "text": {"text": [say("what is known, and what it rests on")]}}
    parts = []
    for i, menu, group, point, kinds in OUTLINES[kind][1]:
        s = {"id": i, "menu": name(menu), "title": say(point), "lead": say("one or two sentences")}
        s.update({"appendix": True} if group == "Appendix" else {"group": name(group)} if group else {})
        parts.append(dict(s, blocks=[dict({"kind": k}, **json.loads(json.dumps(body[k]))) for k in kinds]))
    listed_too = any(k in ("issues", "findings") for p in parts for k in (b["kind"] for b in p["blocks"]))
    d = {"about": kind, "languages": langs, "title": say("name of the report"), "status": say("draft, or for decision"), "purpose": say("who reads this, and what they decide afterwards"), "author": "TODO", "version": "0.1", "released": "TODO", "company": "TODO", "department": "TODO", "labels": {k: {x: "TODO " + UI[x] for x in UI} for k in langs if k != "en"}, "sections": parts}
    if listed_too:
        d["findings"] = [{"id": "1", "level": "major", "title": say("the problem, as a sentence"), "area": say("screen or part"), "theme": say("what it is about"), "where": say("the exact place"), "evidence": say("what was seen or measured"), "effect": say("whom it hits, and how"), "fix": say("the change"), "confidence": say("measured, or judged")}]
    elif any(b.get("from") == "findings" or any(c.get("from") == "findings" for c in b.get("items", []) if isinstance(c, dict)) for p in parts for b in p["blocks"]):
        for p in parts:
            for b in p["blocks"]:
                if b["kind"] == "stats":
                    b.pop("from", None)
                    b.update(items=[{"value": 0, "label": say("a figure that matters")}], source=say("where the figures come from"))
                if b["kind"] == "charts":
                    b["items"] = [dict({"kind": "bars"}, **json.loads(json.dumps(body["bars"])))]
    return d


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("kinds", "start", "example", "check", "build"))
    ap.add_argument("path", nargs="?")
    for x in ("--brand", "--out", "--one-file", "--kind"):
        ap.add_argument(x)
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()
    try:
        if a.job == "kinds":
            for k, (what, parts) in OUTLINES.items():
                print("%-10s %s: %s" % (k, what, " > ".join(p[1] for p in parts)))
            return 0
        if not a.path:
            raise Wrong("say which folder or file")
        if a.job in ("example", "start"):
            to = pathlib.Path(a.path)
            if to.exists():
                raise Wrong("%s is there already; nothing is replaced" % to)
            if a.job == "example":
                if not (HERE / "example-report").is_dir():
                    raise Wrong('no example lies beside this script; use "start"')
                shutil.copytree(HERE / "example-report", to)
            else:
                if a.kind not in OUTLINES:
                    raise Wrong("--kind is one of %s" % ", ".join(OUTLINES))
                to.mkdir(parents=True)
                (to / "report.json").write_text(json.dumps(start(a.kind, a.lang.split(",")), ensure_ascii=False, indent=1), encoding="utf-8")
            print("Wrote %s" % to)
            return 0
        r = Report(a.path, a.brand)
        found = findings(r)
        for x in found:
            print("%s  %s  %s: %s" % (x["level"], x["code"], x["where"], x["finding"]))
        print("%d sections, %d findings listed, languages %s: %s" % (len(r.parts), len(r.found), ", ".join(r.langs), "%d faults in the report" % len(found) if found else "no fault in the report"))
        if a.job == "build":
            if not a.out and not a.one_file:
                raise Wrong("say where to: --out FOLDER or --one-file FILE")
            made = build(r, a.out, a.one_file)
            print("Wrote %s (%.1f MB)" % (made, made.stat().st_size / 1e6))
        return 1 if found else 0
    except (Wrong, OSError, KeyError, TypeError, AttributeError, ValueError, IndexError) as x:
        print("Stopped: %s" % (x if isinstance(x, (Wrong, OSError)) else "the file does not have the expected form (%s: %s); see references/report.md" % (type(x).__name__, x)), file=sys.stderr)
        return 2


# ---- the look and the behaviour of the page. Colours, font and logo come from the brand file; nothing of a brand stands here
CSS = r"""/* A report as a website. Colours, font and logo come from the brand file; nothing of a brand stands here. */
/* one typeface for everything: the one of the device, which knows its scripts; the language of the page chooses the forms for its own script */
:root{--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,system-ui,sans-serif}:root:lang(ja){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Hiragino Sans","Yu Gothic UI","Yu Gothic",Meiryo,"Noto Sans JP","Noto Sans CJK JP",system-ui,sans-serif}:root:lang(ko){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif}:root:lang(zh){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei UI","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC",system-ui,sans-serif}:root:lang(zh-TW),:root:lang(zh-Hant),:root:lang(zh-HK){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang TC","Microsoft JhengHei UI","Microsoft JhengHei","Noto Sans TC","Noto Sans CJK TC",system-ui,sans-serif}:root:lang(th){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Leelawadee UI",Thonburi,"Noto Sans Thai",system-ui,sans-serif}:root:lang(ar),:root:lang(fa),:root:lang(ur){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Geeza Pro","Noto Sans Arabic",Tahoma,system-ui,sans-serif}:root:lang(he){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Arial Hebrew","Noto Sans Hebrew",system-ui,sans-serif}:root:lang(hi),:root:lang(mr),:root:lang(ne){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Nirmala UI","Kohinoor Devanagari","Noto Sans Devanagari",system-ui,sans-serif}:root:is(:lang(th),:lang(ar),:lang(fa),:lang(ur),:lang(hi),:lang(mr),:lang(ne)) body{line-height:1.8}:root:is(:lang(ja),:lang(zh),:lang(ko)) body{line-height:1.7}:root:lang(ko) body{word-break:keep-all}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}body{--soft:color-mix(in srgb,var(--ink) 78%,var(--paper));--line:color-mix(in srgb,var(--ink) 13%,var(--paper));--wash:color-mix(in srgb,var(--ink) 4%,var(--paper));--tint:color-mix(in srgb,var(--accent) 8%,var(--paper));--edge:color-mix(in srgb,var(--accent) 14%,#fff);--edge-line:color-mix(in srgb,var(--accent) 34%,#fff);--on:color-mix(in srgb,var(--accent) 50%,#0b1622);--fill:var(--accent);--was:#a9b3be;margin:0;height:100vh;height:100dvh;overflow:hidden;display:grid;grid-template:56px minmax(0,1fr) 34px / 264px minmax(0,1fr);background:var(--paper);color:var(--ink);font:15px/1.6 var(--font)}
h1,h2,h3,p,ul,ol,dl,dd,figure,blockquote{margin:0;padding:0}h1{font-family:var(--head);font-size:clamp(24px,2.3vw,32px);line-height:1.25;font-weight:700;text-wrap:balance}h2{font-family:var(--head);font-size:22px;line-height:1.35;font-weight:700;text-wrap:balance}h3{font-size:16px;line-height:1.45;font-weight:600}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#bar{grid-column:1/-1;display:flex;align-items:center;gap:20px;padding:0 28px;border-bottom:1px solid var(--edge-line);background:var(--edge)}.home{flex:none;width:236px;margin-inline-end:36px;min-height:36px;display:flex;align-items:center;color:inherit;text-decoration:none}.logo{height:28px;width:auto;max-width:180px;display:block}.name{font-family:var(--head);font-weight:700;font-size:17px;padding-inline-start:0;margin-inline-end:auto;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tongue,.theme button{height:36px;border:1px solid transparent;border-radius:18px;color:var(--ink);background:none}.tongue:hover,.theme button:hover{background:color-mix(in srgb,var(--paper) 70%,transparent);border-color:var(--edge-line)}.tongue{flex:none;position:relative;display:flex;align-items:center;font-size:14px}.tongue svg,.theme svg{width:18px;height:18px;flex:none;display:block;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.tongue svg{position:absolute;inset-inline-start:11px;pointer-events:none}.tongue::after{content:"";position:absolute;inset-inline-end:14px;width:6px;height:6px;border:solid currentColor;border-width:0 1.5px 1.5px 0;transform:translateY(-2px) rotate(45deg);pointer-events:none}.tongue select{appearance:none;-webkit-appearance:none;border:0;background:none;font:inherit;font-weight:500;color:inherit;height:34px;padding:0 30px;padding-inline-start:36px;border-radius:18px;cursor:pointer}.tongue option{background:var(--paper);color:var(--ink)}.theme{flex:none;display:flex}.theme button{width:36px;padding:0;display:grid;place-items:center}.theme [aria-pressed=true]{display:none}
#menu{display:none;flex:none;border:1px solid var(--line);background:none;border-radius:4px;min-height:40px;padding:0 14px;font-size:14px}
#side{overflow:auto;padding:24px 0;border-inline-end:1px solid var(--line);font-size:14px;line-height:1.4}#side a{display:block;padding:9px 20px;padding-inline-start:28px;color:color-mix(in srgb,var(--ink) 90%,var(--paper));font-weight:500;text-decoration:none;border-inline-start:3px solid transparent}#side a:hover{color:var(--ink);background:var(--wash)}#side [aria-current]{color:var(--accent);font-weight:700;border-inline-start-color:var(--accent);background:var(--tint)}.group{margin:16px 0 4px;padding:18px 28px 6px;border-top:1px solid var(--line);font-size:12px;line-height:1.35;font-weight:700;letter-spacing:.02em;color:var(--accent);cursor:default;user-select:none}.group~a{padding-inline-start:40px}.group:first-child{margin-top:0;padding-top:0;border:0}
main{overflow:auto;position:relative}section{display:none;padding:44px 56px 40px;max-width:1240px}section.now{display:block}section>header{margin-bottom:32px}.lead{margin-top:10px;font-size:16px;line-height:1.55;color:var(--soft);max-width:44em}.status{font-size:14px;color:var(--soft);margin-bottom:14px}section.first{max-width:none;padding-top:0}.open{margin:0 -56px 36px!important;padding:40px 56px 32px;border-bottom:1px solid var(--line)}.open>*{max-width:30em}.open .lead{max-width:40em}
section>*+*{margin-top:32px}.text p+p{margin-top:12px}.text,.note{max-width:44em}.points{padding-inline-start:18px;max-width:46em}.points li+li{margin-top:6px}.note{padding:16px 20px;background:var(--wash);border-radius:4px}figcaption,.cap{font-size:14px;line-height:1.5;margin-top:12px}figcaption b{display:block}.before>figcaption .before{color:var(--critical)}.after>figcaption .after{color:var(--done)}
.shot{position:relative;display:block;width:100%;padding:0;border:1px solid var(--line);border-radius:6px;background:var(--wash);overflow:hidden;cursor:zoom-in}.pic{position:relative;display:table;margin:0 auto}.shot img{display:block;max-width:100%;width:auto;height:auto;max-height:min(560px,62vh)}.one ul{margin-top:12px}.shot i{position:absolute;border:3px solid var(--accent);border-radius:6px}.shot.none{display:grid;place-items:center;min-height:240px;color:var(--soft);border-style:dashed;cursor:default}.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px}.one{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:36px;align-items:start}
.flow{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:28px;counter-reset:s}.flow li{counter-increment:s}.flow figcaption b::before{content:counter(s) ". "}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:32px}.cards h3{margin:14px 0 4px}.cards p{color:var(--soft);font-size:14px}
.src{font-size:13px;color:var(--soft);margin-top:12px!important}blockquote p{font-size:16px;line-height:1.45;max-width:34em}blockquote footer{margin-top:8px;color:var(--soft);font-size:14px}
.decide{display:grid;gap:0;border-top:1px solid var(--line)}.decide>div{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:8px 40px;padding:20px 0;border-bottom:1px solid var(--line)}.decide dl{display:grid;gap:8px;font-size:14px}.decide dl div{display:grid;grid-template-columns:110px minmax(0,1fr);gap:12px}dt{color:var(--soft)}.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.5}th{text-align:start;font-weight:500;font-size:13px;color:var(--soft);padding:0 18px 8px 0}td{padding:12px 18px 12px 0;border-top:1px solid var(--line);vertical-align:top}
.near{display:flex;justify-content:space-between;gap:12px;padding:8px 56px 48px;max-width:1240px}.near button{min-height:44px;padding:0 20px;border-radius:4px;border:1px solid var(--line);background:none;font-size:14px}.near button:last-child{background:var(--fill);border-color:var(--fill);color:#fff;font-weight:600;margin-inline-start:auto}.near button[hidden]{display:none}
#foot{grid-column:1/-1;display:flex;align-items:center;gap:28px;padding:0 28px;border-top:1px solid var(--edge-line);background:var(--edge);font-size:13px;color:var(--soft);white-space:nowrap;overflow-x:auto;scrollbar-width:none}#foot span{flex:none}#foot b{font-weight:500;color:var(--ink)}.last{margin-inline-start:auto}
#big{border:0;padding:0;width:100vw;height:100vh;max-width:none;max-height:none;background:rgba(12,16,22,.92)}#big>div{width:100%;height:100%;display:grid;place-items:center;padding:56px 24px 24px}#big img{max-width:100%;max-height:calc(100vh - 80px);display:block}#big button{position:absolute;right:20px;top:12px;min-height:40px;padding:0 16px;border-radius:4px;border:1px solid #fff;background:none;color:#fff;z-index:1}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(126px,1fr));gap:24px 0;border:1px solid var(--line);border-radius:8px;padding:22px 0}.stats>div{padding:0 24px;border-inline-start:1px solid var(--line)}.stats>div:first-child{border-inline-start:0}.stats b{display:block;font-family:var(--head);font-size:30px;line-height:1.1;font-weight:700;}.stats .label{margin-top:6px;font-size:14px;line-height:1.4}.sub{font-size:14px;line-height:1.5;color:var(--soft)}
.dot,.legend i,.tag i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-inline-end:8px;flex:none}.critical.dot,.critical>i{background:var(--critical)}.major.dot,.major>i{background:var(--major)}.minor.dot,.minor>i{background:var(--minor)}.best.dot,.best>i{background:var(--best)}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}.chart{border:1px solid var(--line);border-radius:8px;padding:22px 24px 18px}.chart.full{grid-column:1/-1}.chart>.sub{margin-top:4px}.chart>h3+*,.chart>.sub+*{margin-top:18px}.chart>h3+.sub{margin-top:4px}
.legend{list-style:none;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:var(--soft)}.legend li{display:flex;align-items:center}.legend+*{margin-top:16px}.legend.wide{margin-top:16px;display:grid;gap:8px;font-size:14px}.legend.wide b{margin-inline-start:auto;color:var(--ink);font-weight:600;font-variant-numeric:tabular-nums}
.bars{list-style:none;display:grid;gap:12px;position:relative}.bars li{display:grid;grid-template-columns:minmax(90px,32%) minmax(0,1fr) minmax(36px,auto);align-items:center;gap:14px;font-size:14px;line-height:1.35}.bars b{font-weight:600;font-variant-numeric:tabular-nums}.track{position:relative;display:flex;gap:2px;height:20px}.track i{display:block;height:100%;background:color-mix(in srgb,var(--ink) 22%,var(--paper));border-radius:0 4px 4px 0}.bars .on .track i{background:var(--fill)}.stack .track i{border-radius:0}.stack .track i:last-child{border-radius:0 4px 4px 0}.track u{position:absolute;top:50%;height:2px;background:var(--ink);transform:translateY(-1px)}.track u::before,.track u::after{content:"";position:absolute;top:-4px;height:10px;width:2px;background:var(--ink)}.track u::before{left:0}.track u::after{right:0}
.aim .track::after{content:"";position:absolute;left:calc(var(--goal)*100%);top:-6px;bottom:-6px;border-inline-start:1.5px dashed var(--soft)}.goal{font-size:13px;color:var(--soft);margin-top:10px!important}.goal::before{content:"";display:inline-block;width:18px;border-top:1.5px dashed var(--soft);margin-inline-end:8px;vertical-align:middle}
.dumb .track{align-items:center;background:linear-gradient(var(--line),var(--line)) center/100% 1px no-repeat}.dumb s{position:absolute;height:4px;background:color-mix(in srgb,var(--accent) 35%,var(--paper))}.dumb em{position:absolute;width:14px;height:14px;margin-inline-start:-7px;border-radius:50%;background:var(--was);border:2px solid var(--paper)}.dumb em.now{background:var(--fill)}
.share{display:flex;gap:2px;height:36px}.share i{display:flex;align-items:center;padding:0 10px;font:600 14px/1 var(--font);border-radius:4px;min-width:4px;overflow:hidden}
.heat{font-size:14px;table-layout:fixed}.heat thead th:first-child{width:24%}.heat thead th{text-align:center}.heat th{color:var(--ink);font-size:13px;vertical-align:bottom;padding:0 8px 8px}.heat tbody th{font-size:14px;text-align:start;vertical-align:middle;padding:0 14px 0 0}.heat td{border:2px solid var(--paper);border-radius:6px;padding:10px 8px;text-align:center;font-variant-numeric:tabular-nums;background:color-mix(in srgb,var(--fill) var(--p),var(--paper))}.heat .on th{font-weight:700}
.line{display:block;width:100%;height:auto;overflow:visible}.line text{font:12px var(--font);fill:var(--soft)}.line .end{font-weight:600;font-size:13px;fill:var(--ink)}.line .grid{display:inline;stroke:var(--line);fill:none}.hit rect{fill:transparent}.hit path{stroke:var(--soft);opacity:0}.hit:hover path,.hit:focus path{opacity:.6}.hit{outline:0}
.astable{margin-top:16px;font-size:13px}.astable summary{cursor:pointer;color:var(--soft);width:max-content}.astable .scroll{margin-top:10px}.astable table{font-size:14px}.astable th,.astable td{padding:7px 12px;border-inline-end:1px solid var(--line)}.astable table{border:1px solid var(--line)}.astable tr:nth-child(even) td{background:var(--wash)}.chart .src{margin-top:10px!important}
.issues{list-style:none;border-top:1px solid var(--line)}.issues li{display:grid;grid-template-columns:112px minmax(0,1fr) auto;gap:6px 24px;padding:18px 0;border-bottom:1px solid var(--line);align-items:baseline}.issues p{color:var(--soft);font-size:14px;max-width:46em;margin-top:3px}.issues .meta{font-size:14px;white-space:nowrap;margin:0}.issues a{color:var(--accent);font-weight:600;text-decoration:none}.issues a:hover{text-decoration:underline}.tag{display:inline-flex;align-items:center;font-size:13px;font-weight:600;white-space:nowrap}
.filter{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;font-size:14px}.chips{display:flex;flex-wrap:wrap;gap:6px}.chips button,.plain{display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border:1px solid var(--line);border-radius:5px;background:none;font-size:14px}.chips b{margin-inline-start:6px;font-weight:600}.chips [aria-pressed=true]{border-color:var(--accent);background:var(--tint);font-weight:600}.filter label{display:flex;align-items:center;gap:8px;color:var(--soft)}.filter input,.filter select{font:inherit;color:var(--ink);min-height:36px;border:1px solid var(--line);border-radius:5px;padding:0 10px;background:var(--paper);max-width:220px}.filter .chips{flex-basis:100%}.filter [data-open]{margin-inline-start:auto}.filter{gap:12px 12px}.filter+.list{margin-top:18px}
.list{border-top:1px solid var(--line)}.finding.even{background:var(--wash)}.finding{border-bottom:1px solid var(--line)}.finding summary{display:grid;grid-template-columns:112px minmax(0,1fr) minmax(0,240px) 16px;gap:4px 24px;align-items:baseline;padding:13px 12px;cursor:pointer;list-style:none;font-size:14px}.finding summary::-webkit-details-marker{display:none}.finding summary::after{content:"+";color:var(--soft);font-size:16px;line-height:1}.finding[open] summary::after{content:"–"}.finding summary:hover{background:var(--wash)}.what{font-weight:600}.at{color:var(--soft);font-size:14px}.finding .body{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:24px;padding:4px 12px 24px 148px}.finding dl{display:grid;gap:10px;align-content:start;font-size:14px}.finding dl div{display:grid;grid-template-columns:128px minmax(0,1fr);gap:12px}.empty{color:var(--soft)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:28px 56px}.facts .full{grid-column:1/-1}.facts p,.facts ul{margin-top:4px;color:color-mix(in srgb,var(--ink) 86%,var(--paper));font-size:14px}
.outcomes{list-style:none;display:grid;gap:0}.outcomes li{display:grid;grid-template-columns:minmax(120px,34%) minmax(0,1fr) auto;gap:4px 16px;align-items:center;padding:12px 0;border-top:1px solid var(--line);font-size:14px}.outcomes li:first-child{border-top:0}.outcomes .sub{grid-column:2/-1}.marks{display:flex;flex-wrap:wrap;gap:6px}.marks i{width:20px;height:20px;border-radius:50%;background:var(--done)}.marks .helped{background:linear-gradient(90deg,var(--helped) 50%,color-mix(in srgb,var(--helped) 28%,var(--paper)) 50%)}.marks .failed{background:none;border:3px solid var(--failed)}
.prio{display:grid;grid-template-columns:24px minmax(0,1fr);gap:6px 10px}.up{writing-mode:vertical-rl;transform:rotate(180deg);text-align:center;font-size:13px;color:var(--soft)}.right{grid-column:2;text-align:center;font-size:13px;color:var(--soft)}.nine{display:grid;grid-template-columns:auto repeat(3,minmax(0,1fr));gap:4px}.axis{font-size:13px;color:var(--soft);align-self:center;padding-inline-end:8px}.axis.x{text-align:center;padding:4px 0 0}.cell{min-height:84px;background:var(--wash);border-radius:5px;padding:10px;display:flex;flex-wrap:wrap;gap:6px;align-content:flex-start}.cell.best{background:var(--tint);box-shadow:inset 0 0 0 1.5px var(--accent)}.hint{width:100%;font-size:13px;font-weight:600;color:var(--accent)}.chip{background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:4px 9px;font-size:14px;line-height:1.35}
#tip{position:fixed;z-index:20;max-width:300px;padding:8px 12px;border-radius:6px;background:var(--ink);color:var(--paper);font-size:13px;line-height:1.5;white-space:pre-line;pointer-events:none}#tip[hidden]{display:none}
@media(max-width:1000px){body{grid-template-columns:minmax(0,1fr)}#menu{display:block}#side{display:none;position:fixed;z-index:9;inset-inline-start:0;top:56px;bottom:34px;width:min(320px,88vw);background:var(--paper);box-shadow:16px 0 40px rgba(0,0,0,.18)}#side.on{display:block}section{padding:36px 32px 28px}.open{margin:0 -32px 32px!important;padding:40px 32px}.near{padding:8px 32px 40px}}
.grid-lines{border:1px solid var(--line)}.data .scroll{max-height:70vh;overflow:auto;border-radius:8px}.grid-lines th{position:sticky;top:0;z-index:1;background:var(--tint);text-align:start;padding:0;border-bottom:1px solid var(--line);border-inline-end:1px solid var(--line)}.grid-lines th button{width:100%;border:0;background:none;text-align:start;font-size:14px;font-weight:600;padding:11px 26px 11px 14px;position:relative}.grid-lines th button::after{content:"";position:absolute;right:11px;top:50%;width:7px;height:7px;border:solid var(--soft);border-width:0 1.5px 1.5px 0;transform:translateY(-70%) rotate(45deg);opacity:.4}.grid-lines [aria-sort=ascending] button::after{transform:translateY(-20%) rotate(225deg);opacity:1}.grid-lines [aria-sort=descending] button::after{opacity:1}.grid-lines td{padding:11px 14px;vertical-align:top;border-inline-end:1px solid var(--line)}.grid-lines .even{background:var(--wash)}.find{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:12px;font-size:14px;color:var(--soft)}.find label{display:flex;align-items:center;gap:10px}
/* dark: the same page on another ground; the brand's accent is lifted so that it can be read */
html{color-scheme:light}html[data-theme=dark]{color-scheme:dark;--paper:#161b21;--ink:#e7ebef;--accent:color-mix(in srgb,var(--accent0) 50%,#fff)}[data-theme=dark] body{--fill:color-mix(in srgb,var(--accent0) 82%,#fff);--was:#6b7682;--tint:color-mix(in srgb,var(--accent) 13%,var(--paper));--edge:color-mix(in srgb,var(--accent) 9%,#29333d);--edge-line:#4a5866;--on:color-mix(in srgb,var(--accent) 30%,#fff)}.night{display:none}[data-theme=dark] .day{display:none}[data-theme=dark] .night{display:block}[data-theme=dark] .plate{background:#fff;border-radius:4px;padding:3px 7px}
input[type=search]{font:inherit;color:var(--ink);min-height:36px;border:1px solid var(--line);border-radius:5px;padding:0 10px;background:var(--paper)}
[dir=rtl] .track{direction:ltr;transform:scaleX(-1)}[dir=rtl] .line{direction:ltr}
#bar,#foot,#foot b,.tongue,.theme button,#menu{color:var(--on)}#foot b{font-weight:600}#menu{border-color:var(--edge-line)}
.home{gap:10px}.firm{font-size:16px;font-weight:700;color:var(--on);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#foot svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;vertical-align:-2px;margin-inline-end:6px}
.tongue,.theme button{border-radius:6px}.tongue select{border-radius:6px;outline-offset:-2px}.tongue:has(:focus-visible){background:var(--paper)}
.stats{border:0;padding:0;gap:14px;grid-template-columns:repeat(auto-fit,minmax(136px,1fr))}.stats>div,.stats>div:first-child{position:relative;overflow:hidden;border:1px solid var(--line);border-radius:12px;padding:22px 20px 18px;--c:var(--fill);background:var(--paper);box-shadow:0 1px 2px rgba(12,22,40,.05),0 10px 24px -18px rgba(12,22,40,.35)}.stats>div::before{content:"";position:absolute;inset-inline-start:20px;top:0;width:32px;height:4px;border-radius:0 0 4px 4px;background:var(--c)}.stats b{font-size:36px;line-height:1;font-weight:700;letter-spacing:-.02em;color:var(--ink)}.stats .label{margin-top:12px;font-weight:600;color:var(--ink)}.stats .dot{display:none}
.stats .critical{--c:var(--critical)}.stats .major{--c:var(--major)}.stats .minor{--c:var(--minor)}.stats .best{--c:var(--best)}.stats .done{--c:var(--done)}.stats>div.sum.sum{border-color:transparent;background:linear-gradient(135deg,color-mix(in srgb,var(--accent0) 62%,#0a1430),#0a1430 130%);color:#fff;box-shadow:0 16px 32px -20px color-mix(in srgb,var(--accent0) 70%,#0a1430)}.stats>.sum::before{display:none}.stats>.sum b,.stats>.sum .label{color:#fff}.stats>.sum .sub{color:#d3dcee}.meter{display:block;height:4px;margin-top:14px;border-radius:4px;background:rgba(255,255,255,.22);overflow:hidden}.meter i{display:block;height:100%;border-radius:4px;background:#fff}.stats>div.none:not(.sum){box-shadow:none;--c:var(--line)}.stats>.none:not(.sum) b,.stats>.none:not(.sum) .label{color:var(--soft)}
.read{font-size:13px;line-height:1.55;color:var(--soft);max-width:60em;margin-top:6px!important}.read b{color:var(--ink);font-weight:600;margin-inline-end:4px}.chart>.read+*{margin-top:18px}
.cell{--k:6%;background:color-mix(in srgb,var(--accent) var(--k),var(--paper));min-height:92px;border-radius:8px}.z0{--k:5%}.z1{--k:10%}.z2{--k:18%}.z3{--k:32%}.cell.best{background:var(--fill);box-shadow:none}.hint{color:var(--soft)}.best .hint{color:#fff}.z3 .hint,.z2 .hint{color:var(--ink)}.chip{border-color:transparent;font-weight:500;box-shadow:0 1px 3px rgba(12,22,40,.16)}.up,.right{font-weight:600;color:var(--ink)}
.shot{width:fit-content;max-width:100%;margin-inline:auto;background:var(--paper)}.shot.none{width:100%}.shot>.pic{margin:0}.one{grid-template-columns:auto minmax(0,1fr)}.one>figure{max-width:min(560px,58vw)}
.versus{display:grid;grid-template-columns:minmax(0,1fr) 44px minmax(0,1fr);align-items:stretch}.half{--c:var(--critical);border-radius:12px;padding:20px 24px 28px;background:color-mix(in srgb,var(--c) 7%,var(--paper));display:flex;flex-direction:column}.half.after{--c:var(--done)}.half figure{margin-top:20px}.half .shot{border:0;box-shadow:0 0 0 1px color-mix(in srgb,var(--c) 30%,var(--paper)),0 14px 34px -16px rgba(12,22,40,.38)}.half .shot i{border-color:var(--c);box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 22%,transparent)}
.flag{display:flex;align-items:center;gap:10px;font:700 18px/1.3 var(--head);color:color-mix(in srgb,var(--c) 82%,var(--ink))}.flag i{width:26px;height:26px;border-radius:50%;background:var(--c);position:relative;flex:none}.flag i::before,.flag i::after{content:"";position:absolute;left:12px;top:7px;width:2px;height:12px;background:#fff;transform:rotate(45deg)}.flag i::after{transform:rotate(-45deg)}.after .flag i::before{left:10px;top:6px;width:5px;height:10px;background:none;border:solid #fff;border-width:0 2px 2px 0}.after .flag i::after{display:none}.half .cap{margin-top:8px;font-size:15px}
.turn{align-self:center;justify-self:center;z-index:1;width:44px;height:44px;margin-inline:-2px;border-radius:50%;background:var(--paper);box-shadow:0 0 0 1px var(--line),0 6px 18px -8px rgba(12,22,40,.4);position:relative}.turn::before{content:"";position:absolute;left:14px;top:16px;width:10px;height:10px;border:solid var(--ink);border-width:2px 2px 0 0;transform:rotate(45deg)}[dir=rtl] .turn{transform:scaleX(-1)}
.shot.on,.half .shot.on{border:0;overflow:visible;background:none;border-radius:0;box-shadow:none;color:inherit}
td.nb{white-space:nowrap}.lvl{display:inline-block;padding:2px 9px;border-radius:6px;font-weight:600;white-space:nowrap;--c:var(--minor);background:color-mix(in srgb,var(--c) 16%,var(--paper));color:color-mix(in srgb,var(--c) 70%,var(--ink))}.lvl.critical{--c:var(--critical)}.lvl.major{--c:var(--major)}.lvl.best{--c:var(--best)}.find{flex-wrap:wrap;gap:12px 20px}.find select{font:inherit;color:var(--ink);min-height:36px;max-width:220px;margin-inline-start:8px;border:1px solid var(--line);border-radius:5px;padding:0 8px;background:var(--paper)}.note.danger{border-inline-start:5px solid var(--critical);background:color-mix(in srgb,var(--critical) 9%,var(--paper));max-width:none}.note h3{margin:0 0 6px}.note p+p{margin-top:8px}@media(max-width:1000px){.find select{min-height:44px}}@media print{.find{display:none!important}.data .scroll{max-height:none!important;overflow:visible!important}.facts,.facts>div,.issues li{break-inside:avoid}thead{display:table-header-group}.shot img{max-height:380px}}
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
@media(min-width:1001px){.near{display:none}section.now{padding-bottom:64px}}
@media(max-width:760px){.stats{gap:10px}.stats>div,.stats>div:first-child,.stats>div:nth-child(odd){padding:20px 18px 14px}.stats b{font-size:32px}.stats>.sum{grid-column:1/-1}.versus{grid-template-columns:minmax(0,1fr)}.turn{margin-block:-8px;transform:rotate(90deg)!important}.one{grid-template-columns:minmax(0,1fr)}.one>figure{max-width:none}.half{padding:16px 14px 20px}}
html{--mark-1:var(--accent0);--mark-2:color-mix(in srgb,var(--accent0) 48%,#7fe0ff);--mark-3:color-mix(in srgb,var(--accent0) 78%,#04122a)}html[data-theme=dark]{--mark-1:color-mix(in srgb,var(--accent0) 62%,#bfe4ff);--mark-2:color-mix(in srgb,var(--accent0) 22%,#c9f0ff);--mark-3:color-mix(in srgb,var(--accent0) 80%,#9fd0ff)}
.name{padding-block:2px;display:flex;align-items:center}.name b{font:800 19px/1.25 var(--head);overflow:hidden;text-overflow:ellipsis}.name small{font:500 14px/1.35 var(--font);overflow:hidden;text-overflow:ellipsis;margin-inline-start:14px;padding-inline-start:14px;border-inline-start:1px solid color-mix(in srgb,var(--on) 35%,transparent)}@media(max-width:860px){.name{display:block}.name b{display:block}.name small{display:block;margin:0;padding:0;border:0;font-size:12.5px}}.logo:not(img){height:32px}
@media(max-width:1180px){.grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:640px){.line text{font-size:17px}.line .end{font-size:18px}#bar .logo{max-width:112px}.issues li,.finding summary{grid-template-columns:minmax(0,1fr) auto}.issues li>div,.issues .meta,.finding .what,.finding .at{grid-column:1/-1}.finding summary::after{grid-row:1;grid-column:2}.finding .body{padding-inline-start:0}.finding dl div{grid-template-columns:minmax(0,1fr);gap:0}.chart{padding:18px 16px 14px}.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.outcomes li{grid-template-columns:minmax(0,1fr) auto}.outcomes .marks{grid-column:1/-1;grid-row:2}.outcomes .sub{grid-column:1/-1}.axis{font-size:12px;padding-inline-end:2px}.cell{padding:6px}.chip{font-size:12px;padding:3px 6px}#bar{padding:0 14px;gap:10px}.name{visibility:hidden;width:0;flex:1}section{padding:28px 18px 24px}.open{margin:0 -18px 28px!important;padding:32px 18px}.two,.one,.decide>div{grid-template-columns:minmax(0,1fr)}.near{padding:8px 18px 32px}#foot{padding:0 14px;gap:18px}h2{font-size:21px}}
[data-csv],[data-open],[data-near],#menu{display:inline-flex;align-items:center;justify-content:center;gap:8px}#menu{display:none}[data-csv]::before,[data-open]::before,[data-near="-1"]::before,[data-near="1"]::after,#menu::before{content:"";flex:none;width:16px;height:16px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}:root{--i-csv:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M12 3v12M7 10l5 5 5-5M4 20h16%22/%3E%3C/svg%3E")}[data-csv]{--i:var(--i-csv)}[data-open]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M7 10l5 5 5-5%22/%3E%3C/svg%3E")}[data-near="-1"]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M19 12H5M11 6l-6 6 6 6%22/%3E%3C/svg%3E")}[data-near="1"]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M5 12h14M13 6l6 6-6 6%22/%3E%3C/svg%3E")}#menu{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 7h16M4 12h16M4 17h16%22/%3E%3C/svg%3E")}[dir=rtl] [data-near]::before,[dir=rtl] [data-near]::after{transform:scaleX(-1)}th,td{overflow-wrap:break-word;hyphens:auto}@media(max-width:760px){table.many,table.many tbody,table.many tr{display:block;border:0;min-width:0}table.many thead{display:none}table.many tr{border:1px solid var(--line);border-radius:8px;padding:8px 14px;margin-bottom:10px}table.many td{display:grid;grid-template-columns:minmax(90px,34%) minmax(0,1fr);gap:12px;padding:6px 0;border:0;white-space:normal;min-width:0;background:none}table.many td::before{content:attr(data-h);color:var(--soft);font-size:13px}table.many td:empty{display:none}}
@media(max-width:1000px){#menu{display:inline-flex;width:44px;height:44px;min-height:0;padding:0;margin-inline:-10px 0;border:0}#menu::before{width:20px;height:20px}#menu span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#bar{gap:8px;padding-inline:16px}}
@media(max-width:1000px){.home{width:auto;margin-inline-end:0}.tongue{width:44px;height:44px}.tongue select{position:absolute;inset:0;width:100%;height:100%;padding:0;color:transparent}.tongue svg{position:static;margin:auto}.tongue::after{display:none}.theme button{width:44px;height:44px}.name{font-size:16px}#bar{gap:14px}#side a{padding-block:12px}.issues a{display:inline-block;padding:8px 0}.chips button,.plain,.filter select,.filter input{min-height:44px}}
@media(max-width:350px){.firm{display:none}#bar .logo{max-width:84px}}
@media(max-width:640px){#bar{gap:4px}.stats b{font-size:26px}}
@media(max-height:500px){body{grid-template-rows:46px minmax(0,1fr) 26px}#side{top:46px!important;bottom:26px!important}.logo{height:24px}section{padding-top:24px}.open{padding-top:24px!important}}
@media(min-width:1800px){main{padding-inline:max(0px,calc((100% - 1500px)/2))}section,.near{max-width:1500px}.open{border-bottom-color:var(--line)}}
/* small windows: everything is still there, only arranged another way */
@media(max-width:1000px){body{grid-template-rows:56px minmax(0,1fr) auto!important}#foot{flex-wrap:wrap;white-space:normal;gap:0 16px;padding:6px 16px;overflow:visible;font-size:12px;line-height:1.55}#side{bottom:0!important;z-index:9}}
@media(max-width:640px){.name{visibility:visible!important;width:auto!important;flex:1;min-width:0}.name b{font-size:16px}#bar .home{flex:none}.firm{display:none}}
@media(max-height:500px){body{grid-template-rows:46px minmax(0,1fr) auto!important}#foot{padding-block:2px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}@media print{.filter,.astable{display:none!important}.chart,.issues li,.finding{break-inside:avoid}@page{size:A4 landscape;margin:12mm}body{display:block;height:auto;overflow:visible}#side,.near,#menu,.tongue,.theme,#big{display:none!important}main{overflow:visible}section{display:block;break-before:page;padding:0}section.first{break-before:auto}.open{margin:0!important}figure,.decide>div,tr{break-inside:avoid}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""
JS = r"""// One section at a time with its own address, two languages, pictures that open large.
{
  const D = JSON.parse(document.getElementById('data').textContent), all = s => [...document.querySelectorAll(s)], side = document.getElementById('side'), main = document.querySelector('main'), big = document.getElementById('big'), menu = document.getElementById('menu'), parts = all('section');
  let lang = 0; const store = {get() { try { return localStorage.getItem('report-lang'); } catch { return null; } }, set(v) { try { localStorage.setItem('report-lang', v); } catch { /* private window */ } }};
  const at = () => Math.max(0, parts.findIndex(p => p.id === location.hash.slice(1))), shut = () => { side.classList.remove('on'); menu.setAttribute('aria-expanded', 'false'); };
  function show() { const i = at(); parts.forEach((p, k) => p.classList.toggle('now', k === i)); all('#side a').forEach(a => { if (a.hash.slice(1) === parts[i].id) { a.setAttribute('aria-current', 'page'); a.scrollIntoView({block: 'nearest'}); } else a.removeAttribute('aria-current'); }); all('[data-near]').forEach(b => { b.hidden = !parts[i + +b.dataset.near]; }); main.scrollTo({top: 0, behavior: 'instant'}); shut(); }
  const tongue = document.querySelector('.tongue select');
  if (tongue) { all('option', tongue).forEach(o => { try { const x = new Intl.DisplayNames([o.lang], {type: 'language'}).of(o.lang); o.textContent = x[0].toLocaleUpperCase(o.lang) + x.slice(1); } catch { /* the code stays */ } }); tongue.addEventListener('change', () => { speak(+tongue.value); show(); }); }
  function heads(root) { root.querySelectorAll('table').forEach(t => { const h = [...t.querySelectorAll('thead th')].map(x => x.textContent.trim()); if (h.length < 4 || t.matches('.heat')) return; t.classList.add('many'); t.querySelectorAll('tbody tr').forEach(r => [...r.cells].forEach((c, i) => { c.dataset.h = h[i] || ''; })); }); }
  function speak(n) { lang = n; store.set(D.langs[n]); document.documentElement.lang = D.langs[n]; document.documentElement.dir = /^(ar|he|fa|ur|yi|ps|ckb|dv)(-|$)/i.test(D.langs[n]) ? 'rtl' : 'ltr'; document.title = D.title[n]; hide(); const w = D.words[D.langs[n]]; all('[data-t]').forEach(x => { x.textContent = w[+x.dataset.t]; }); tongue.value = n; heads(document); }
  const root = document.documentElement, paint = k => { root.dataset.theme = k; all('[data-theme-to]').forEach(b => b.setAttribute('aria-pressed', b.dataset.themeTo === k)); };
  const tint = rows => { let n = 0; rows.forEach(x => { if (!x.hidden) x.classList.toggle('even', n++ % 2 === 1); }); };
  addEventListener('hashchange', show);
  document.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) { if (!side.contains(e.target)) shut(); return; } if (b.dataset.themeTo) { paint(b.dataset.themeTo); document.querySelector('[data-theme-to][aria-pressed=false]').focus(); try { localStorage.setItem('report-theme', b.dataset.themeTo); } catch { /* private window */ } } else if (b.dataset.near) location.hash = parts[at() + +b.dataset.near].id; else if (b === menu) menu.setAttribute('aria-expanded', side.classList.toggle('on')); else if (b.matches('.shot')) { big.querySelector('div').replaceChildren(b.querySelector('img').cloneNode()); big.showModal(); } else if (big.contains(b)) big.close(); });
  // the bar of a phone takes the colour of the picture under it; a picture that is a whole screen already keeps its own bar
  for (const d of all('.device')) { const im = d.querySelector('.pic img'), go = () => { const w = im.naturalWidth, h = im.naturalHeight; if (d.matches('.phone') && h / w > 1.95) d.classList.add('full'); try { const c = document.createElement('canvas').getContext('2d'); c.canvas.width = c.canvas.height = 40; c.drawImage(im, 0, 0, 40, 40); const [r, g, b, a] = c.getImageData(20, 0, 1, 1).data; if (a > 250) { d.style.setProperty('--bar', `rgb(${r},${g},${b})`); d.style.setProperty('--bar-ink', r * .3 + g * .59 + b * .11 < 130 ? '#fff' : '#1b222b'); } } catch { /* a picture from another place cannot be read */ } }; if (im) im.complete && im.naturalWidth ? go() : im.addEventListener('load', go); }
  big.addEventListener('click', e => { if (e.target.tagName !== 'IMG') big.close(); });
  addEventListener('keydown', e => { if (e.target.closest('input,textarea,select') || big.open || e.ctrlKey || e.metaKey || e.altKey) return; const s = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (s && parts[at() + s]) location.hash = parts[at() + s].id; });
  // a word on every mark that is pointed at or reached with the keyboard
  const tip = document.getElementById('tip'); function hide() { tip.hidden = true; }
  const point = (x, X, Y) => { tip.textContent = D.words[D.langs[lang]][+x.dataset.tip]; tip.hidden = false; const b = tip.getBoundingClientRect(); tip.style.left = Math.max(8, Math.min(innerWidth - b.width - 8, X + 14)) + 'px'; tip.style.top = (Y + 18 + b.height > innerHeight ? Y - b.height - 12 : Y + 18) + 'px'; };
  addEventListener('pointermove', e => { const x = e.target.closest && e.target.closest('[data-tip]'); if (x) point(x, e.clientX, e.clientY); else hide(); });
  addEventListener('focusin', e => { const x = e.target.closest('[data-tip]'); if (x && x.matches(':focus-visible')) { const b = x.getBoundingClientRect(); point(x, b.left + b.width / 2, b.bottom - 8); } else hide(); }); main.addEventListener('scroll', hide);
  // the list of findings: level, place, search, open all, take away
  all('.filter').forEach(f => { const list = f.nextElementSibling, rows = [...list.children], chips = [...f.querySelectorAll('[data-level]')], area = f.querySelector('select'), find = f.querySelector('input'); let level = '';
    const sift = () => { const w = find.value.trim().toLowerCase(); let n = 0; rows.forEach(r => { const on = (!level || r.dataset.level === level) && (!area || !area.value || r.dataset.area === area.value) && (!w || r.textContent.toLowerCase().includes(w)); r.hidden = !on; n += on; }); tint(rows); list.nextElementSibling.hidden = n > 0; };
    f.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if ('level' in b.dataset) { level = b.dataset.level; chips.forEach(c => c.setAttribute('aria-pressed', c === b)); sift(); } else if ('open' in b.dataset) { const some = rows.some(r => !r.hidden && !r.open); rows.forEach(r => { if (!r.hidden) r.open = some; }); } else if ('csv' in b.dataset) { const s = JSON.parse(f.parentNode.querySelector('.sheet').textContent)[lang], a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + s.map(r => r.map(c => '"' + c.replace(/^([=+@-])/, "'$1").replace(/"/g, '""') + '"').join(',')).join('\r\n')], {type: 'text/csv'})); a.download = 'findings.csv'; a.click(); } });
    tint(rows); find.addEventListener('input', sift); if (area) area.addEventListener('change', sift); });
  // tables: stripes that hold while somebody searches, order by a press on the head
  all('.data').forEach(d => { const body = d.querySelector('tbody'), rows = [...body.rows], heads = [...d.querySelectorAll('th')], find = d.querySelector('input'), many = d.querySelector('.find b'), picks = [...d.querySelectorAll('.find select')]; for (const s of picks) for (const o of s.options) if (o.value) o.keep = new Set(rows.filter(x => x.cells[+s.dataset.col].textContent.trim() === o.textContent.trim())); tint(rows); const value = (x, i) => { const s = x.cells[i].textContent.trim(), n = parseFloat(s.replace(/[\s\u2009]/g, '').replace(',', '.')); return /^[-+]?[\d.,\s\u2009]+\D{0,4}$/.test(s) && !isNaN(n) ? n : s; };
    heads.forEach((h, i) => h.firstChild.addEventListener('click', () => { const up = h.getAttribute('aria-sort') !== 'ascending'; heads.forEach(x => x.setAttribute('aria-sort', 'none')); h.setAttribute('aria-sort', up ? 'ascending' : 'descending'); rows.sort((a, b) => { const x = value(a, i), y = value(b, i); return (typeof x === 'number' && typeof y === 'number' ? x - y : String(x).localeCompare(String(y), D.langs[lang], {numeric: true})) * (up ? 1 : -1); }); body.append(...rows); tint(rows); }));
    const sift = () => { const w = find.value.trim().toLowerCase(); let n = 0; rows.forEach(x => { x.hidden = !!(w && !x.textContent.toLowerCase().includes(w)) || picks.some(s => s.value && !s.selectedOptions[0].keep.has(x)); n += !x.hidden; }); many.textContent = n; tint(rows); }; if (find) { find.addEventListener('input', sift); picks.forEach(s => s.addEventListener('change', sift)); } });
  let old = null; try { old = localStorage.getItem('report-theme'); } catch { /* private window */ } paint(old === 'dark' ? 'dark' : 'light');
  addEventListener('beforeprint', () => paint('light')); addEventListener('beforeprint', () => all('.finding').forEach(x => { x.open = true; }));
  const wish = D.langs.indexOf(store.get()); if (wish > 0) speak(wish); else heads(document); show();
}
"""


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/site.css`

/* Neutral ground for a presentation website. Colours, font, corner radius and logo come from the brand file as variables; nothing of a brand stands here. */
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 var(--font);--soft:color-mix(in srgb,var(--ink) 68%,var(--paper));--line:color-mix(in srgb,var(--ink) 16%,var(--paper));--tint:color-mix(in srgb,var(--accent) 8%,var(--paper));--wash:color-mix(in srgb,var(--ink) 4%,var(--paper));overflow-x:clip;min-height:100vh;display:flex;flex-direction:column}main{flex:1}
.in{max-width:1280px;width:100%;margin:0 auto;padding-left:32px;padding-right:32px}h1,h2,h3,h4,p,ol,ul,dl,dd,figure{margin:0;padding:0}ol{list-style:none}h1{font-size:clamp(34px,4.6vw,64px);line-height:1.05;letter-spacing:-.02em;text-wrap:balance}h2{font-size:clamp(30px,3.4vw,46px);line-height:1.1;letter-spacing:-.015em;text-wrap:balance}h3{font-size:21px;line-height:1.3;margin-bottom:12px}h4{font-size:17px;margin-bottom:8px}
.soft{color:var(--soft)}code{font:600 .82em/1.4 ui-monospace,"SF Mono",Consolas,monospace;color:var(--accent);white-space:nowrap}a{color:inherit}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--accent) 8%,var(--paper));border-bottom:1px solid var(--line)}.top .in{display:flex;align-items:center;gap:20px;min-height:68px}.home-link{display:flex;align-items:center;text-decoration:none;margin-right:auto}.logo{height:30px;width:auto;max-width:190px;object-fit:contain;display:block;font-size:20px}b.logo{height:auto}
nav{display:flex;gap:4px}nav a{text-decoration:none;padding:10px 12px;border-radius:8px;font-weight:600;font-size:16px;white-space:nowrap}nav a:hover{background:var(--wash)}nav a[aria-current]{color:var(--accent);box-shadow:inset 0 -3px 0 var(--accent);border-radius:8px 8px 0 0}
.langs{display:flex;border:1px solid var(--line);border-radius:999px;padding:3px}.langs button{border:0;background:none;border-radius:999px;min-width:44px;min-height:38px;font-weight:700;font-size:14px}.langs button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
.present,.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;border-radius:999px;border:0;background:var(--accent);color:var(--paper);font-weight:700;text-decoration:none}.band .btn:not(.line){background:var(--on-band);color:var(--band)}.btn.line{background:none;color:inherit;box-shadow:inset 0 0 0 2px currentColor}
.view{display:none}.view.now{display:block;animation:in .45s cubic-bezier(.2,.7,.2,1)}@keyframes in{from{opacity:0;transform:translateY(14px)}}.nojs .view{display:block}.view:not(.home)>.in{padding-top:56px;padding-bottom:88px}
.band{background:var(--band);color:var(--on-band)}.band .in{padding-top:clamp(40px,6vw,88px);padding-bottom:clamp(40px,6vw,88px)}.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,80px);align-items:center}.two:has(.wide,.desktop,.film){grid-template-columns:minmax(0,5fr) minmax(0,7fr)}
.promise{font-size:clamp(18px,1.7vw,23px);line-height:1.45;margin-top:18px;max-width:38em}.status{margin-top:16px;font-size:15px;opacity:.8;max-width:44em}.go{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}.facts{display:flex;flex-wrap:wrap;gap:10px 32px;margin-top:34px;font-size:15px}.facts dt{opacity:.72}.facts dd{font-weight:600}
.say{padding-top:64px;padding-bottom:88px}.big{font-size:clamp(24px,2.9vw,38px);line-height:1.25;font-weight:650;max-width:26em;text-wrap:balance}.say .soft{margin-top:18px;font-size:19px;max-width:40em}
.turn{display:grid;grid-template-columns:5fr 7fr;margin:34px 0 56px;border-radius:var(--radius);overflow:hidden}.turn>div{padding:32px;background:var(--wash)}.turn .to{background:var(--accent);color:var(--paper)}.turn p{font-size:20px;line-height:1.45}.turn .to p{font-size:25px;line-height:1.35;font-weight:650}
.rules{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 32px;margin-bottom:52px}.rules>div{border-top:3px solid var(--accent);padding:16px 0 22px}.rules b{font-size:19px;line-height:1.3;display:block;margin-bottom:6px}
.measures{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:34px 48px;margin-bottom:52px}.bar{display:flex;align-items:center;gap:10px;margin:7px 0}.bar span{flex:0 0 76px;font-size:15px;color:var(--soft)}.bar i{height:30px;border-radius:0 6px 6px 0;background:color-mix(in srgb,var(--ink) 26%,var(--paper))}.bar.aim i{background:var(--accent)}.bar b{font-size:19px;font-variant-numeric:tabular-nums}.measure .soft{font-size:15px;margin-top:8px}
.nots{background:var(--wash);border-radius:var(--radius);padding:26px 32px}ul{padding-left:1.15em}li+li{margin-top:6px}
.cases{margin-top:30px;border-top:1px solid var(--line)}.cases li{margin:0;border-bottom:1px solid var(--line)}.cases a{display:grid;grid-template-columns:150px minmax(0,1fr) 170px 110px;gap:8px 24px;align-items:center;text-decoration:none;padding:20px 12px}.cases a:hover{background:var(--tint)}.cases b{font-size:21px;line-height:1.3}.cases p{color:var(--soft)}.who{font-weight:600;font-size:16px}
.prio{justify-self:end;font-size:14px;font-weight:700;border-radius:999px;padding:4px 12px;background:var(--tint);color:var(--accent);white-space:nowrap}.prio:empty{display:none}
.case header p code{font-size:18px;margin-right:14px}.back{display:inline-block;margin-bottom:22px;font-weight:600;color:var(--soft)}.case h2{margin-top:10px}
.pair{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,400px);gap:clamp(28px,5vw,72px);margin-top:36px;align-items:start}.pair.wide,.pair.desktop,.pair.film-side{grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:36px}.pair.tablet{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.alone{margin-top:36px;max-width:820px}.see{position:sticky;top:92px}.pair.phone,.pair.tablet{margin-top:0}.how>header{margin-bottom:34px}
.brief{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px 28px;margin-bottom:34px}.brief dt{font-size:15px;color:var(--soft)}.brief dd{font-weight:600;line-height:1.4}.pair.wide .brief,.pair.desktop .brief,.pair.film-side .brief{grid-template-columns:1fr;gap:12px}
.flow li{position:relative;margin:0;padding-bottom:8px}.flow li:not(:last-child)::before{content:"";position:absolute;left:25px;top:20px;bottom:-20px;width:2px;background:var(--line)}.flow button,.st{position:relative;display:grid;grid-template-columns:32px minmax(0,1fr);gap:0 14px;width:100%;text-align:left;background:none;border:0;border-radius:10px;padding:10px}.flow button:hover{background:var(--tint)}.flow i{grid-row:span 2;font-style:normal;font-weight:700;font-size:15px;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--paper);border:2px solid var(--ink)}.flow .system i{border-radius:8px;background:var(--ink);color:var(--paper)}.by{font-size:14px;color:var(--soft);line-height:1.2}.do{font-size:18px;line-height:1.4;font-weight:550}
.flow li.on button{background:var(--tint)}.flow li.on i{background:var(--accent);border-color:var(--accent);color:var(--paper)}.turnoff{margin:2px 0 8px 56px;padding:8px 14px;border-left:3px solid var(--line);font-size:16px;line-height:1.45}.turnoff em{font-style:normal;font-weight:600}.turnoff b{color:var(--accent)}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px 56px;margin-top:56px;padding-top:44px;border-top:1px solid var(--line)}.why .wide{grid-column:1/-1}.decide{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}.decide>div{background:var(--wash);border-radius:var(--radius);padding:22px 24px}.decide b{font-size:19px;line-height:1.3;display:block;margin-bottom:8px}.decide .soft{margin-top:10px;font-size:16px}.know p{font-size:20px;line-height:1.45}.tag{display:inline-block;margin-top:12px;font-size:14px;font-weight:700;padding:4px 12px;border-radius:999px;background:var(--tint);color:var(--accent)}.tag.assumed{background:none;color:var(--soft);box-shadow:inset 0 0 0 1.5px var(--soft)}
.near{display:flex;justify-content:space-between;gap:12px;margin-top:56px;flex-wrap:wrap}.films{margin-top:48px}
.stage{position:relative;width:100%;margin:0 auto;overflow:hidden;background:#0b0e13;color:#fff}.stage iframe{position:absolute;left:0;top:0;border:0;transform-origin:0 0;background:#fff}.stage.phone,.stage.tablet{border:10px solid #0b0e13;border-radius:44px;max-width:410px;box-shadow:0 0 0 1px #3a4250,0 26px 60px -20px rgba(10,16,28,.45)}.stage.tablet{border-radius:28px;max-width:620px}.stage.desktop,.stage.wide{border-radius:var(--radius);box-shadow:0 0 0 1px var(--line),0 26px 60px -26px rgba(10,16,28,.5);width:100%}.band .stage.phone{max-width:330px}
.film video,.film img{width:100%;border-radius:var(--radius);display:block;background:#0b0e13}.film figcaption{padding-top:12px}summary{cursor:pointer;padding:8px 0;font-weight:600}
.proto{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,430px);gap:48px;margin-top:36px;align-items:start}.proto.wide,.proto.desktop{grid-template-columns:1fr;gap:20px}.starts{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.starts button{min-height:44px;padding:8px 16px;border-radius:10px;border:1px solid var(--line);background:none;text-align:left}.starts button[aria-pressed=true]{background:var(--tint);border-color:var(--accent)}
.lane{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:28px;margin:44px 0 52px}.lane li{margin:0;border-top:3px solid var(--accent);padding-top:18px;position:relative}.lane li::before{content:"";position:absolute;top:-10px;left:0;width:17px;height:17px;border-radius:50%;background:var(--accent)}.lane b{display:block;font-size:20px;line-height:1.3;margin:4px 0 6px}.when{color:var(--soft);font-weight:600}
footer{background:var(--band);color:var(--on-band)}footer .in{display:grid;grid-template-columns:1fr 1fr auto;gap:28px 48px;padding-top:44px;padding-bottom:44px;font-size:15px}footer .facts{margin:0}footer .logo{margin-bottom:14px}.chip{display:inline-block;background:var(--paper);border-radius:8px;padding:10px 14px;margin-bottom:12px}.chip .logo{margin:0}
.bar-present{display:none}.presenting .top,.presenting footer,.presenting .back,.presenting .near,.presenting .go{display:none}.presenting .bar-present{display:flex;position:fixed;z-index:30;left:50%;bottom:16px;transform:translateX(-50%);align-items:center;gap:8px;background:var(--ink);color:var(--paper);border-radius:999px;padding:6px 8px;box-shadow:0 10px 30px rgba(0,0,0,.3);max-width:calc(100vw - 20px);opacity:.35;transition:opacity .2s}.presenting .bar-present:hover,.presenting .bar-present:focus-within,.bar-present.awake{opacity:1!important}.bar-present>button{border:0;background:none;min-width:44px;min-height:44px;border-radius:999px;font-weight:700;font-size:16px}.bar-present .where{font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:46vw}.bar-present .langs{border-color:color-mix(in srgb,var(--paper) 40%,var(--ink))}.bar-present .langs button[aria-pressed=true]{background:var(--paper);color:var(--ink)}
.presenting .in{max-width:1560px}.presenting{font-size:19px}.presenting .view:not(.home)>.in{padding-top:36px}.presenting .home{min-height:100vh;background:var(--band)}.presenting .home .say{display:none}.presenting .home .band{min-height:100vh;display:grid;align-items:center}.presenting .see{top:20px}
@media(max-width:980px){.two,.two:has(.wide,.desktop,.film),.pair,.pair.wide,.pair.desktop,.pair.tablet,.pair.film-side,.proto,.turn{grid-template-columns:minmax(0,1fr)}.see{position:static;order:-1}.pair>.how{display:contents}.how>header{order:-2;margin-bottom:0}.top .in{flex-wrap:wrap;gap:8px 12px;padding-top:10px;padding-bottom:0}nav{order:9;width:100%;overflow-x:auto;scrollbar-width:none}nav a{flex:none}footer .in{grid-template-columns:1fr}}
@media(max-width:640px){body{font-size:16px}.in{padding-left:18px;padding-right:18px}.present{display:none}.cases a{grid-template-columns:minmax(0,1fr) auto;padding:16px 4px}.cases a>div{grid-column:1/-1;grid-row:2}.who{grid-row:3}.turn>div{padding:22px}.turn .to p{font-size:21px}.view:not(.home)>.in{padding-top:32px;padding-bottom:56px}html{scroll-padding-top:124px}.turnoff{margin-left:26px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
@media print{.stage:empty{display:none}@page{size:A3 landscape;margin:12mm}.top,.bar-present,.near,.back,.go{display:none!important}.view{display:block!important;break-before:page;animation:none}.view.home{break-before:auto}.see{position:static}.decide>div,.measure,.flow li,.cases li{break-inside:avoid}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}

---

## File: `scripts/site.js`

// One view at a time, two languages, prototypes that follow the steps, and a way to present with the arrow keys.
// Prototype and page talk by message: the page sends {go, lang}, the prototype answers {at}. The snippet for the prototype stands in references/files.md.
{
  const D = JSON.parse(document.getElementById('data').textContent), all = (s, r = document) => [...r.querySelectorAll(s)], one = (s, r = document) => r.querySelector(s), body = document.body, store = {get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* private window */ } }};
  let lang = 0, now = 0, step = -1; const frames = new Map();
  // frames are made when their view opens and taken away when it closes, so that only one prototype runs
  function size(stage) { const f = one('iframe', stage), w = +stage.dataset.w, h = +stage.dataset.h; let W = stage.clientWidth; const room = innerHeight - (body.classList.contains('presenting') ? 60 : 130), side = stage.offsetWidth - W; stage.style.width = ''; W = stage.clientWidth;
    if (innerWidth > 980 && W * h / w > room) { W = Math.max(240, room * w / h); stage.style.width = W + side + 'px'; }
    stage.style.height = W * h / w + stage.offsetHeight - stage.clientHeight + 'px'; if (f) { const free = stage.matches('.wide') && W < w, real = free ? Math.max(W, 390) : w; f.style.width = real + 'px'; f.style.height = real * h / w + 'px'; f.style.transform = `scale(${W / real})`; } }
  const watch = new ResizeObserver(x => x.forEach(e => size(e.target)));
  function put(stage) { const p = D.frames[stage.dataset.p]; if (!p) return; const f = document.createElement('iframe'); f.title = stage.dataset.title; f.allow = 'autoplay; fullscreen'; if (p.file) f.src = p.file[lang] + '#embed'; else f.srcdoc = p.text[p.which[lang]].replace(/<html/i, '<html data-embed'); stage.replaceChildren(f); size(stage); frames.set(stage, f); f.addEventListener('load', () => tell(stage, {lang: D.langs[lang], go: stage.dataset.go || undefined})); watch.observe(stage); }
  const take = stage => { watch.unobserve(stage); stage.replaceChildren(); frames.delete(stage); }, tell = (stage, m) => frames.get(stage)?.contentWindow?.postMessage(m, '*');
  const two = stage => { const p = D.frames[stage.dataset.p]; return p && new Set(p.file || p.which).size > 1; };
  function speak(n) { lang = n; store.set('lang', D.langs[n]); document.documentElement.lang = D.langs[n]; document.title = D.title[n]; const w = D.words[D.langs[n]]; all('[data-t]').forEach(e => { e.textContent = w[+e.dataset.t]; }); all('[data-lang]').forEach(b => b.setAttribute('aria-pressed', b.dataset.lang === D.langs[n])); frames.forEach((f, s) => two(s) ? put(s) : tell(s, {lang: D.langs[n]})); say(); }
  const view = () => document.getElementById(D.views[now][0]), steps = () => all('[data-step]', view());
  function say() { const s = steps(), all = [...view().querySelectorAll('.flow li')]; one('.where').textContent = D.views[now][1][lang] + (step >= 0 ? `  (${D.step[lang]} ${all.indexOf(s[step].closest('li')) + 1}/${all.length})` : `  ${now + 1}/${D.views.length}`); }
  function mark(i) { step = i; steps().forEach((b, k) => { b.closest('li').classList.toggle('on', k === i); b.toggleAttribute('aria-current', k === i); }); say(); }
  function open(i, last) { all('.stage', view()).forEach(take); all('video', view()).forEach(v => v.pause()); view().classList.remove('now'); mark(-1); now = i; const v = view(); v.classList.add('now'); all('.stage', v).forEach(put); const id = D.views[i][0]; all('nav a').forEach(a => { const h = a.hash.slice(1); if (h === id || h === 'use-cases' && v.matches('.case')) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }); step = -1; if (last && steps().length) run(steps().length - 1); say(); scrollTo({top: 0, behavior: 'instant'}); }
  const from = () => Math.max(0, D.views.findIndex(v => v[0] === location.hash.slice(1)));
  const go = (i, last) => { i = Math.max(0, Math.min(D.views.length - 1, i)); if (i === now) return; history.pushState(null, '', '#' + D.views[i][0]); open(i, last); };
  function run(i) { const b = steps()[i]; if (!b) return; mark(i); const s = one('.stage', view()); if (s) { s.dataset.go = b.dataset.step; tell(s, {go: b.dataset.step}); } if (innerWidth <= 980 && s) s.scrollIntoView({block: 'center', behavior: 'smooth'}); else if (body.classList.contains('presenting')) b.scrollIntoView({block: 'nearest', behavior: 'smooth'}); }
  const on = d => { const n = steps().length; if (d > 0 ? step + 1 < n : step > 0) run(step + d); else go(now + d, d < 0); };
  addEventListener('hashchange', () => { const i = from(); if (i !== now) open(i); }); addEventListener('popstate', () => { const i = from(); if (i !== now) open(i); });
  addEventListener('message', e => { for (const [s, f] of frames) if (f.contentWindow === e.source && e.data && e.data.at) { const i = steps().findIndex((b, k) => b.dataset.step === e.data.at && k >= Math.max(0, step)), j = i < 0 ? steps().findIndex(b => b.dataset.step === e.data.at) : i; if (j >= 0) mark(j); all('[data-start]', s.closest('.proto') || document.createElement('i')).forEach(b => b.setAttribute('aria-pressed', b.dataset.start === e.data.at)); } if (e.data && e.data.key) press(e.data.key); });
  document.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.lang) speak(D.langs.indexOf(b.dataset.lang)); else if (b.dataset.step) run(steps().indexOf(b)); else if (b.dataset.start) { const s = one('.stage', b.closest('.proto')); tell(s, {go: b.dataset.start}); all('[data-start]', b.closest('.proto')).forEach(x => x.setAttribute('aria-pressed', x === b)); } else if (b.matches('.present')) present(true); else if (b.matches('.stop')) present(false); else if (b.matches('.prev')) on(-1); else if (b.matches('.fwd')) on(1); });
  function present(yes) { body.classList.toggle('presenting', yes); if (yes) document.documentElement.requestFullscreen?.().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen(); all('.stage', view()).forEach(size); say(); wake(); }
  document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && body.classList.contains('presenting')) present(false); });
  let rest; function wake() { const b = one('.bar-present'); b.classList.add('awake'); clearTimeout(rest); rest = setTimeout(() => b.classList.remove('awake'), 2500); } addEventListener('pointermove', wake);
  function press(k) { if (k === 'ArrowRight' || k === 'PageDown') on(1); else if (k === 'ArrowLeft' || k === 'PageUp') on(-1); else if (k === 'Escape') present(false); else return false; return true; }
  addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest('input,textarea,select,video')) return; if (body.classList.contains('presenting') ? press(e.key) : e.key === 'p' && (present(true), true)) e.preventDefault(); });
  const wish = D.langs.indexOf(store.get('lang')); now = from(); open(now); if (wish > 0) speak(wish); say();
}

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
