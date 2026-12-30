# xnm-presentation-website

> Present a UX strategy as a website to show in a meeting: the direction, the list of use cases with IDs, a deep analysis of each one, prototypes that move with the steps, video, two languages, the team's logo, author, date and copyright, on desktop and phone. Use for a demo to management, a client or another department. Not for slides or a report of study results (use xnm-findings-presentation), the strategy itself (use xnm-ux-strategy), use cases as a specification (use xnm-use-case-writer) or only a prototype (use xnm-figma-to-prototype).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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
        s.langs[0], alt(d["title"]), alt(d.get("promise", "")), alt(d.get("author", "")), look, (HERE / "site.css").read_text(encoding="utf-8"), top, "\n".join(o), foot, bar, safe(data), (HERE / "site.js").read_text(encoding="utf-8"))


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

## File: `scripts/site.css`

/* Neutral ground for a presentation website. Colours, font, corner radius and logo come from the brand file as variables; nothing of a brand stands here. */
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 var(--font);--soft:color-mix(in srgb,var(--ink) 68%,var(--paper));--line:color-mix(in srgb,var(--ink) 16%,var(--paper));--tint:color-mix(in srgb,var(--accent) 8%,var(--paper));--wash:color-mix(in srgb,var(--ink) 4%,var(--paper));overflow-x:clip;min-height:100vh;display:flex;flex-direction:column}main{flex:1}
.in{max-width:1280px;width:100%;margin:0 auto;padding-left:32px;padding-right:32px}h1,h2,h3,h4,p,ol,ul,dl,dd,figure{margin:0;padding:0}ol{list-style:none}h1{font-size:clamp(34px,4.6vw,64px);line-height:1.05;letter-spacing:-.02em;text-wrap:balance}h2{font-size:clamp(30px,3.4vw,46px);line-height:1.1;letter-spacing:-.015em;text-wrap:balance}h3{font-size:21px;line-height:1.3;margin-bottom:12px}h4{font-size:17px;margin-bottom:8px}
.soft{color:var(--soft)}code{font:600 .82em/1.4 ui-monospace,"SF Mono",Consolas,monospace;color:var(--accent);white-space:nowrap}a{color:inherit}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.top{position:sticky;top:0;z-index:20;background:var(--paper);border-bottom:1px solid var(--line)}.top .in{display:flex;align-items:center;gap:20px;min-height:68px}.home-link{display:flex;align-items:center;text-decoration:none;margin-right:auto}.logo{height:30px;width:auto;max-width:190px;object-fit:contain;display:block;font-size:20px}b.logo{height:auto}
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
