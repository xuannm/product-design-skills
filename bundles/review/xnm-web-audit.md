# xnm-web-audit

> Checklist audit of a website or web app from Figma or a live URL. Use to review web pages of any kind before handover or release, and admin panels, back offices and internal tools: records, permissions, tables, bulk actions, approvals, data integrity, exceptions, speed of work. Not for mobile apps (xnm-mobile-app-audit), a principle-based review (xnm-heuristic-evaluation) a full accessibility review (xnm-accessibility-review) or designing a form (xnm-form-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Web Audit

Use when reviewing a **web** design: marketing pages, product pages, commerce, booking, signed-in account areas, web apps, admin applications. For mobile apps use `xnm-mobile-app-audit`.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-web-audit.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `audit`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Principles
1. Each finding has evidence (Figma node-id or URL + selector, measured value, REQ-ID).
2. Record `Measured` / `Inferred`. Performance figures are "measured" only with a live URL (Lighthouse / PageSpeed); from Figma only the risk is assessed.
3. Legal matters (EAA, pricing and consumer law, sector disclosure rules) are stated only as risks for legal to confirm.
4. Do not write to Figma before approval.

## Inputs
- Figma UX/UI links with `node-id` (desktop, tablet, mobile); or a staging URL if already built.
- Translation Excel, Word specs (REQ-IDs).
- Market (EU, US, China…), industry, and the design system's breakpoints.

## Process
1. Figma inventory (`get_metadata`, `get_screenshot`, `get_variable_defs`); group by page and breakpoint. With a URL: use a browser to capture, read the DOM, and run accessibility/performance checks where permitted.
2. Read the Excel/Word.
3. **People work in it with records, roles, lists or approvals** (admin panel, back office, internal tool, console): read `references/work-applications.md` and follow it. It adds two matrices, three walked tasks and the groups CRUD, PERM, GRID, MASS, APPR, DATA, EXCP and EFFI. One such part inside another site: only the groups whose thing is there. Read `references/work-matrices.md` when the matrices are drawn, `references/controls-and-data.md` when there are approvals, shared data or exceptions, `references/daily-work.md` when speed is judged, `references/work-sources.md` when somebody asks what a check rests on.
4. Check against the rule set: the groups for navigation, the home page, content, trust, forms, states, accessibility, performance and consistency apply to every site; commerce and booking only where the site has them. Then the industry pack's groups; measurements by script.
5. Merge, rate, report; ask before writing annotations / creating tickets.

## Rule set
C = Critical, M = Major, m = Minor. Groups and codes not listed here are defined by industry packs.

### A11Y – WCAG 2.2 AA
| Code | Check | Threshold | Level |
|---|---|---|---|
| A11Y-01 | Text / UI component contrast | ≥4.5:1, large text ≥3:1, UI ≥3:1 | M |
| A11Y-02 | Touch targets | ≥24×24 CSS px (2.5.8); ≥44 recommended on mobile | M |
| A11Y-03 | Focus visible and not hidden by a header/cookie banner | 2.4.7, 2.4.11 | M |
| A11Y-04 | Sliders, carousels, image viewers and maps operable without dragging | 2.5.7 | M |
| A11Y-05 | Images and colour options have a text name (not only a swatch) | 1.1.1, 1.4.1 | M |
| A11Y-06 | Forms: labels, errors giving cause + remedy, no re-entry of information already given | 3.3.1, 3.3.3, 3.3.7 | M |
| A11Y-07 | Sign-in without a puzzle / memory test; allow password paste, passkeys | 3.3.8 | M |
| A11Y-08 | Help (chat, hotline, contact) in a consistent position | 3.2.6 | m |
| A11Y-09 | Video has captions and a stop control; no autoplay with sound | 1.2.2, 1.4.2, 2.2.2 | M |
| A11Y-10 | Reflow at 320 CSS px without horizontal scrolling; 200% zoom | 1.4.10, 1.4.4 | M |

This group is a short accessibility screen, enough for a general audit. For a full review against WCAG 2.2 use `xnm-accessibility-review`. When both run on the same pages, skip this group and report accessibility problems once, under that skill's `AX` codes.

EU market: the European Accessibility Act has applied since 28 June 2025 to e-commerce services → checkout and online purchase pages carry high risk if they fall short (legal to confirm).

### WNV – Navigation and finding things
| Code | Check | Level |
|---|---|---|
| WNV-01 | The main navigation is visible on large screens and reachable in one action on small ones; labels are in users' words | M |
| WNV-02 | Every page shows where the visitor is: a title that matches the link followed, the current section marked, breadcrumbs on deep pages | M |
| WNV-03 | A visitor who lands on a deep page from a search engine can tell what the site is and move up or across | M |
| WNV-04 | Search exists where the content is large, keeps the query, and has a useful no-results page | m |
| WNV-05 | Links look like links and say where they go; no "click here" | m |
| WNV-06 | No dead ends: every page has a way onward or back, and error pages (not found, no access, server error) say what happened and offer routes onward | M |
| WNV-07 | The site can be recognised and returned to: the logo is in the same place on every page and leads home, each page has its own title that starts with what the page is, and the site has an icon for tabs and bookmarks | m |

### WHP – Home page
| Code | Check | Level |
|---|---|---|
| WHP-01 | A first-time visitor can tell within a few seconds what the organisation or product is and who it is for: a plain statement, not a slogan | M |
| WHP-02 | The few most wanted tasks start on the home page, in users' words, above secondary content and promotions | M |
| WHP-03 | The home page shows the real content of the site (examples, current items, categories), not only an invitation to go further | m |
| WHP-04 | Rotating banners and moving content do not carry anything a visitor needs, can be paused, and do not push the main tasks down | m |
| WHP-05 | The home page looks like the home page: it is distinct from inner pages, and the same core navigation continues from it | m |

### WTR – Trust and credibility
| Code | Check | Level |
|---|---|---|
| WTR-01 | It is clear who is behind the site: a real organisation with a name, an address or registration, and a way to reach a person | M |
| WTR-02 | Before giving money or personal data, the visitor sees what it costs, what will be done with the data, and how to get help or undo | C |
| WTR-03 | Claims are supported where they are made: sources for figures, real names or verifiable origins for reviews and endorsements, dates on content that ages | M |
| WTR-04 | The site is free of signs of neglect: broken links, placeholder text, out-of-date notices, spelling errors, images that fail to load | m |
| WTR-05 | Advertising and sponsored content are marked as such and are not styled as content or navigation | M |
| WTR-06 | Security and policy information is where people look for it (footer, checkout, sign-up) and is written to be read | m |

### WCT – Content
| Code | Check | Level |
|---|---|---|
| WCT-01 | The page says in its first screen what it is for and what the visitor can do here | M |
| WCT-02 | Text is written to be scanned: descriptive headings, short paragraphs, lists, the important point first | m |
| WCT-03 | The primary action of the page is clear and there is one; secondary actions look secondary | M |
| WCT-04 | Dates, prices, availability and contact details are current, and pages that age carry a date | m |
| WCT-05 | Tables and long content work on a small screen without losing columns or meaning | M |
| WCT-06 | Nothing essential is only in an image, a video or a download | M |

### WFM – Forms
| Code | Check | Level |
|---|---|---|
| WFM-01 | Only what is needed is asked; optional fields are marked, and the reason for a sensitive question is given | M |
| WFM-02 | Labels stay visible above or beside each field; format hints are outside the field | M |
| WFM-03 | Input types, autocomplete and sensible defaults are specified; paste is allowed | m |
| WFM-04 | Validation is next to the field, after the visitor has finished with it; a summary heads long forms; what was typed is kept | M |
| WFM-05 | Long forms are split into steps with progress shown, can be saved or resumed, and say what will be needed before starting | m |
| WFM-06 | After submitting, a confirmation says what happened, what happens next and when, with a reference | M |

### WST – Page states and accounts
| Code | Check | Level |
|---|---|---|
| WST-01 | Lists, dashboards and search results have an empty state that explains and offers a next step | M |
| WST-02 | Loading states reserve their space; content that arrives late does not move what the visitor is reading or about to click | m |
| WST-03 | A failed load or a lost connection keeps what was already shown and offers Retry | M |
| WST-04 | Sign-up asks for an account only when the task needs one; sign-in, password reset and sign-out are easy to find | M |
| WST-05 | A session that is about to expire warns, can be extended, and keeps unsaved work | M |
| WST-06 | A new user of a web app is led to a first result, not to an empty screen or a long tour | m |

### PERF – Performance
| Code | Check | "Good" threshold | Level |
|---|---|---|---|
| PERF-01 | LCP (usually the hero image) | ≤2.5 s | M |
| PERF-02 | INP (the page's main interaction) | ≤200 ms | M |
| PERF-03 | CLS (banner, late-loading price, cookie notice) | ≤0.1 | M |
| PERF-04 | The design has fixed-size placeholders for images and embedded media, and a static fallback when an interactive viewer does not run | — | m |

### COM – Commerce (only where the site sells something)
| Code | Check | Level |
|---|---|---|
| COM-01 | Price clearly shows what is / is not included (tax, fees, delivery); the total updates at once when an option changes | C |
| COM-02 | Option conflicts (required bundles, mutually exclusive options) are explained, and the user sees the change before accepting | M |
| COM-03 | Save / share a selection (link, code), continue on another device | m |
| COM-04 | Payment: refund terms, confirmation step, confirmation email | C |
| COM-05 | Comparison: same units, same order of figures, differences marked | m |
| COM-06 | Stock status / expected delivery time | m |

### BOOK – Booking and locations (only where the site takes bookings or lists places)
| Code | Check | Level |
|---|---|---|
| BOOK-01 | Choosing a location: map + list (not map only), filter by distance, opening hours | M |
| BOOK-02 | Choosing a slot: time zone shown, free slots, confirmation and add-to-calendar | M |

### CHAN – Consistency across channels
| Code | Check | Level |
|---|---|---|
| CHAN-01 | The signed-in area is consistent in data and terminology with the mobile app and the product's other channels | M |

### TRACE and L10N
Every REQ-ID has a screen; UX ↔ UI match; all breakpoints (mobile, tablet, desktop); all states (loading, empty, error, out of stock); strings in every language, no overflow at the narrowest breakpoint, price/currency/date formatted per locale. In depth: `xnm-spec-traceability`, and `xnm-translation-check` where `xnm-globalization` is installed.

What only happens in browsers (address opened directly, back and reload, two tabs, storage refused, printing, part of the page fails): `platforms.md` in the references of `xnm-abnormal-case-finder`. Take the lines that fit this kind of product; what the material cannot show is `TO VERIFY`, not a finding.

## Writing a finding
A finding names one page, one breakpoint and one element, states what the user meets, gives the evidence, and points to a fix.

| | Weak | Strong |
|---|---|---|
| No location | "Contrast fails (A11Y-01)." | "Ticket page, mobile 375: the Add to basket label, #FFFFFF on #F2A33A, 2.1:1; needs 4.5:1 (node 22:108)." |
| Measured without a source | "LCP is 4 s." (from a Figma file) | "PERF-01 could not be measured: no URL. Risk: the hero is a 2400 px image with no placeholder size (PERF-04)." |
| Code without consequence | "COM-01 violated." | "Basket, all breakpoints: the booking fee first appears at payment. A visitor who compared ticket prices on the listing sees a higher total at the last step (COM-01)." |
| One breakpoint assumed for all | "The menu is hidden." | "Desktop 1440 shows the full menu; at tablet 768 it collapses to an icon with no label (node 30:12)." |
| Law stated as fact | "This breaks the accessibility act." | "Checkout form errors are shown by colour only (A11Y-06). For the EU market this is a risk under the accessibility law for online shops: legal to confirm." |
| A fix with no problem | "Make the button bigger." | The problem and its measurement first; the fix as a direction |

What can be judged depends on the source. From Figma: layout, contrast, sizes, states, content. Only from a live URL: performance, focus order, keyboard operation, reflow, screen-reader output. `references/findings-and-sources.md` lists what each source supports, the cases that are not findings, and a worked example per group.

## Output template
```
# Web Audit – <page/flow> – <date>
Market · Industry (pack applied, or none) · Breakpoints · Source (Figma / URL)
Summary: C · M · m
## Top 5 to fix
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
In "Where", always name the breakpoint, or "all breakpoints".
## Legal risks for legal to confirm
## Rules that could not be checked (e.g. PERF without a URL)
```

## Scorecard (optional)
When the team wants a number to follow from one release to the next, add a scorecard to the findings; it never replaces them. For each rule that could be checked, give +1 (met), 0 (partly met) or −1 (not met); leave a rule that does not apply, or could not be checked, blank. The score of a group is the sum over the rules answered, rescaled to 0–100%: (sum + number answered) ÷ (2 × number answered). Report the score per group with the number of rules answered, and no single figure for the whole site unless the user asks for one: an average hides a group that fails. Compare two scorecards only when the same rules were answered in both.

Asked to repair or build it afterwards: new work, its owner is in the table of `xnm`.

---

## File: `references/controls-and-data.md`

# Controls, approvals, data and exceptions

## What a control protects
Read this before calling a step needless. A control costs time every day and pays on the day something goes wrong, so nobody at the desk can say what it is for. Ask its owner.

| Control | Guards against | May go, or become lighter, when | Never replaced by |
|---|---|---|---|
| Approval by another person | fraud, a slip with heavy effect, spending without cover | the effect is small and can be taken back; a limit lets small cases through and samples are checked | the same person pressing twice |
| Two persons, two duties | one person beginning and finishing a harmful act alone | never by design alone; the owner of the risk decides | a notice sent afterwards, unless the owner accepts it |
| Reason in words | acts nobody can explain later | nobody ever reads it | a list whose first entry is always taken |
| Entry in the history | dispute, a mistake found late, misuse | hardly ever; it costs the person nothing if the system writes it | a note somebody has to remember |
| Question before the act | a slip | it can be undone, or it comes so often that it is no longer read | – |
| Check of the value | false data that travel on | the source is safer than the entry | a check at the end of the month |
| Wait before it takes effect | a mistake or misuse noticed at once | nothing leaves the house | – |

**Is it still a control?** Signs that it is only a habit: nearly everything is approved within seconds; what is approved is not on the screen; approvers share one account; people split a case to stay under the limit; there is a list "to be approved later". Say it as a finding with its evidence (APPR-08), and propose: fewer and better cases, the difference put first, limits by risk, samples. Do not propose to strike it out without its owner.

## Approval, case by case
| Case | Decide |
|---|---|
| Several approvers | one after the other or at the same time; all, a number, or the first; what one refusal does |
| Changed after the first yes | which changes make the yes void (amount, receiver) and which do not (a typing error) |
| Approver away | a stand-in named beforehand, for a time, seen as such ("for M. Berg"); the stand-in may not be the one who asked |
| Nobody answers | reminder, then to whom, after how long. Never approved by silence without a rule that says so |
| Sent back | what is missing, to whom, and whether the yes of others still holds |
| Handed on | with all that was said and entered; who holds it now |
| Withdrawn while it is being read | the approver learns it at once and cannot decide on it any more |
| Approved many at once | only what was shown with its difference; the unusual ones fall out and are decided alone |
| On the phone | the same facts as at the desk, or "please decide at the desk" with a link |
| Taken back | until when, by whom, and what has already happened |

## Data that stay true
| Danger | Look for | Good |
|---|---|---|
| two at once | is there any sign that somebody else is in it, and what happens on saving? | "Changed by R. Osei at 10:42. Yours: 14. Theirs: 12." Take mine, take theirs, look at both. The service has to know the version: ask |
| half saved | a form that writes to several records | all or nothing, or "Address saved, contract not" |
| one fact in two places | the same value to be typed on two screens | one place, shown in the other |
| from elsewhere | a field that can be edited and is overwritten at night | locked, with source and time, and where to change it |
| calculated | a sum somebody may type over | the calculated value stays visible beside the one entered, with a reason |
| from a date | a price, a rate, a role "as of" | from when, what applies until then, what happens to open cases |
| doubles | search before creating | close matches first; joining shows which value wins |
| reference lists | an entry is renamed or taken away while in use | old records keep the old one, new ones do not offer it |
| false stops | a rule that refuses true cases | people type anything that passes. A hard stop only for what can never be right |

**Hard or soft?** Can it never be right: stop. Is it unusual: warn, let it pass with a reason, and let somebody see it later. Hard stops for the merely unusual make false data; warnings at every step are not read.

## Exceptions
One operating process with many exceptions was studied in depth (Strong and Miller 1995). Some came from a system that did not fit the work, others from goals of departments that conflict; for several kinds, people and system together did better than trying to remove them all or to automate them. So first ask which kind it is:

| Kind | Sign | Goes to |
|---|---|---|
| the system does not fit the work | the same exception every day | change the form or the rule; not a better exception screen |
| two departments want different things | it is sent back and forth | a decision by people; name it, do not draw it away |
| something really unusual | seldom, each one different | a good place to handle it: cause, context, freedom, a trace |
| a fault of a system | comes in waves, with one cause | one message for the cause, not 400 for the cases; try again for all |

A place for exceptions shows for each: what, why in plain words, since when, what depends on it, who has it, what one can do. It groups by cause, can assign, and gets empty. A list that only grows is not read.

**Put right, not wiped out.** Not yet passed on: change it. Passed on, booked, sent or reported: counter-entry or new version, linked with the first, with the reason. Period closed: into the open one, or opened again by whoever may, seen by all.

**Past the rule.** Who may, for which case, with which reason, who sees it afterwards. An override that everybody has is a rule that nobody needs.

---

## File: `references/daily-work.md`

# Judging how fast the work goes

A public page is used once by many. A work tool is used by few, all day. What is a trifle there costs hours here, and what helps a newcomer can hold up the practised.

## First: the shape of the work
| Shape | Example | What counts |
|---|---|---|
| one after the other | returns, applications, tickets | from case to case without the list; all facts in one place; keyboard |
| looking up | somebody is on the phone | search from everywhere; the answer in the first lines |
| watching | jobs, stock, faults | what departs from normal; quiet otherwise |
| entering | lists, counts, records of the day | rhythm, focus, repeat the last values, paste many |
| settling once | roles, rules, settings | understanding and preview before speed |

A tool has several of them. Judge each role by its own. A screen that tries to serve watching and entering at once serves neither.

Watching several things under pressure, or interrupted all the time: `demanding-work.md` in the references of `xnm-cognitive-walkthrough-goms`.

## Walk it like the hundredth time
Take the most frequent task with real-looking values. For each step write: looks where · decides what · types what · remembers what · waits · changes screen or program. Then mark:
- **carried over by head or paper** from one screen to another: the first thing to repair;
- **looked up elsewhere** each time: bring that one fact here;
- **the same answer nearly always:** set it beforehand, seen and changeable (not for what must be decided each time);
- **a question always answered with yes:** undo instead;
- **hand from keyboard to mouse and back** in every case;
- **back to the list** after every case, and whether the place is kept;
- **waiting** that could go on in the background.

Then the same for the tool beside the tool: spreadsheet, notes, chat, a second window. Each is a function that is missing here, or one that people do not trust.

## Say it with numbers only if they are real
Time lost in all = more time per case × cases per day × people. Two of the three have to be **given** or **measured**. The first may be **predicted** by adding up steps (`effort.md` of `xnm-interaction-flow-design`; `xnm-cognitive-walkthrough-goms`), and is then called predicted, for practised people without errors. Without the numbers: describe the detour and ask for the frequency. Never write "saves 30 %".

## What not to trade away
- **Fast and wrong is slow.** A quicker way that raises the number of cases done again is a loss. Look at both.
- **Dense is not crowded.** Practised people want much on one screen, in fixed places. Taking things away for calm can cost a change of screen in every case. Group, align, keep the order.
- **What people find by place does not move.** A new arrangement costs every trained person something: say it, and propose how to change over.
- **The new and the occasional ones** exist too: deputies, new staff, auditors. The quick way is added to the plain one and does not replace it.
- **Controls** cost time on purpose: `controls-and-data.md`.
- **Numbers about persons.** Time per case and errors, shown by name, are surveillance to those concerned and may need the consent of their representatives: to be settled by the organisation. Show them by task.

## What to measure afterwards
| Question | Measure |
|---|---|
| Does it go faster? | time per case, from opening to done, by kind of case; middle value and the slow tenth |
| Does it stay right? | cases opened again, corrected, sent back; imports with faults |
| Does work pile up? | age of the oldest waiting case, not only their number |
| Do controls work? | share refused or sent back; time from opening to approving |
| Are rights right? | requests for access, refusals by role, rights never used |
| Do people go round it? | exports followed by imports; free text "see note"; entries such as "999" |

Which to choose, and the value before the change: `xnm-ux-metrics-heart`. What people really do: watch them at work, `xnm-user-interviews`.

---

## File: `references/findings-and-sources.md`

# Web audit: what each source supports, non-findings and worked examples

Read with `xnm-web-audit`. Examples use an invented website selling museum tickets.

## What can be judged from what

| Check | From a Figma file | From a live URL |
|---|---|---|
| Contrast, target size, text size | Yes, measured from layer values | Yes, measured from computed styles |
| Missing states (error, empty, loading) | Yes, as "not drawn" | Yes, by triggering them where safe |
| Focus visible | Only whether a focus style is designed | Yes: tab through the page |
| Keyboard operation, focus order | No | Yes |
| Reflow at 320 px, zoom to 200% | Only whether a narrow breakpoint exists | Yes |
| LCP, INP, CLS | No. Report the design risks instead (PERF-04) | Yes, with a tool; name the tool, the device profile and the date |
| Alternative text, labels, headings | Only if annotated | Yes, from the markup |
| Price and cost logic | As drawn | As it behaves, without completing a real purchase |

A check that the source does not support goes under "Rules that could not be checked", with what would be needed. It is never reported as passed.

## Breakpoints

Audit each breakpoint the design system defines, and name it in every finding. A problem at one width is one finding with that width; the same problem at every width is one finding marked "all breakpoints". If only desktop frames exist, say so at the top: the mobile experience was not audited.

## Not findings

- Contrast of logos, of disabled controls and of purely decorative images.
- A 24 × 24 px target that meets the minimum: recommend a larger size on touch screens, but do not fail it.
- Performance numbers quoted from someone else's test of a different page or date.
- Placeholder copy in a draft, unless it hides a length or state problem.
- A cookie banner's legal sufficiency: report what it does to the page (covers focus, shifts layout); consent itself belongs to the privacy pack.
- Preference in layout or style: pass to `xnm-visual-design-review` with a principle, or drop.

## Setting the level

| Level | Use when | Example |
|---|---|---|
| Critical | The visitor is misled about cost or commitment, cannot complete a purchase or booking, or a group cannot use a main flow at all | A fee revealed at payment; a form that cannot be submitted by keyboard |
| Major | A main task is slowed or error-prone; a failure against a stated threshold | Button text at 2.1:1; errors shown by colour only |
| Minor | Friction outside the main flows | No way to save a basket for later |

## One worked finding per group

| Code | Finding |
|---|---|
| A11Y-01 | Ticket page, mobile 375 (node 22:108): "Add to basket", #FFFFFF on #F2A33A = 2.1:1 at 16 px bold; needs 4.5:1. Level M |
| A11Y-06 | Visitor details, all breakpoints (node 24:040): an invalid email gets a red border and no text. The cause and the fix are not stated. Level M |
| A11Y-04 | Date picker, mobile (node 23:011): the month can be changed only by swiping; no previous or next control. Level M |
| PERF-04 | Home, hero (node 20:002): a full-width image with no reserved height; the heading below will shift when it loads. Performance itself could not be measured (no URL). Level m |
| COM-01 | Basket to payment: the listing shows 18 per ticket; a booking fee of 2.50 per ticket appears only on the payment step. Evidence: nodes 22:100 and 26:010. Level C |
| COM-02 | Ticket options: choosing "Guided tour" silently removes "Audio guide" from the basket. The change is not announced. Level M |
| BOOK-02 | Time slot: slots are shown without a time zone on a site sold internationally; the confirmation has no add-to-calendar. Level M |
| CHAN-01 | "My tickets" on the site lists "Orders"; the app calls them "Bookings" and shows a different reference format. Level M |

## Reporting a legal risk

State the design fact, then the risk, then who confirms: "Fact: … Risk: for market X this may fall under … To confirm: legal." Never write that a page complies or does not comply.

---

## File: `references/work-applications.md`

# Applications people work in: admin panels, back offices, internal tools

Read this instead of the groups for the home page, trust, commerce and booking when people work in the product for hours, on records that others depend on. The other groups of the skill still hold.

Faults here are seldom seen on one screen. They lie between screens: a record nobody can correct, a right that holds in the list and not in the export, an approval of something that has changed since. So the review begins with two matrices, not with the pictures.

## Contents
Ask for · Process · Which skill goes deeper · Checks · Level by harm and frequency · Weak and strong · In the report

## Ask for
- Screens, a prototype, a specification or access to a test system. With access: only test data, and nothing is saved, sent or deleted without a yes.
- Roles, and what each may do. Records and their states. Rules for approval.
- How often each task is done, by how many people, on how many records. Nobody knows: write "frequency not known" and ask; do not invent it.

What is missing does not stop the review: read roles and records from the screens, mark them as assumed, and say what stays open.

## Process
1. **Frame it** in a few lines: who works here, on which records, what is done daily, what would do the most harm if it went wrong.
2. **Draw two matrices** from the material: records × operations, and roles × rights (`work-matrices.md`). Every empty cell is a question: not needed, forbidden, or forgotten? Most missing screens and rights are found here.
3. **Choose the groups** of checks below whose thing exists in the product. Name those left out.
4. **Walk three tasks** from beginning to end, each in the role that does it: the most frequent; the one with the heaviest effect; one that goes wrong half-way. With approvals, also as the person who approves. Note for each step what is seen, decided, typed and remembered.
5. **Bring in the skills** that go deeper (table below), only where the material calls for them. Give them the matrices, so that nothing is asked twice.
6. **Try to refute** every critical and major finding at its place: is it there, would somebody meet it, is it a rule of the organisation? Then one table, in the order below.

**Quick:** steps 1 and 2 in short, one task, and the three groups with the greatest possible harm. Say which groups were left out.

**What a picture cannot prove.** That a button is hidden says nothing about whether the service refuses the action. Enforcement of rights, two people saving at once, speed with real amounts and completeness of the log are `To verify` with engineering, unless a test system, a specification or a log shows them.

## Which skill goes deeper
| Seen | Skill or reference |
|---|---|
| Table, filter, selection | `data-tables.md` of `xnm-data-visualization-design` |
| Key figures | `dashboards.md` there |
| Where one lands, undo or confirm, two people at once | `after-the-action.md`, `behaviour.md` of `xnm-interaction-flow-design` |
| Schedules, jobs, queues, log | `scheduled-work.md` of `xnm-interaction-flow-design` |
| Entry forms | `xnm-form-design`, its `form-cases.md` |
| Record to scan | `dense-screens.md` of `xnm-visual-hierarchy-design` |
| Empty, partial, refused, long jobs | `data-and-recovery.md` of `xnm-states-and-feedback-design` |
| A record with many states | `xnm-state-machine-model` |
| Rules for approval, validity | `xnm-business-rules-decision-model` |
| Unclear how work runs across people | `xnm-business-process-model` |
| A frequent task is slow | `xnm-cognitive-walkthrough-goms`, `effort.md` of `xnm-interaction-flow-design` |
| Keyboard, screen reader, dense grids | `xnm-accessibility-review` |
| Cases nobody drew | `xnm-abnormal-case-finder` |
| Is this step or this solution needed at all? | `solution-critique.md` in the references of `xnm-review-summary`. What a control protects: `controls-and-data.md` |

A skill that is not installed: do its part with the checks here and say so.

## Checks
C = critical, M = major, m = minor. The level is a starting point: see "Level by harm and frequency".

### CRUD – Records and what can be done with them
| Code | Check | Level |
|---|---|---|
| CRUD-01 | Every record can be created, found, opened, changed and ended by somebody, or the reason why not is known; no record gets stuck without a way on | M |
| CRUD-02 | What cannot be changed any more (sent, booked, closed) says so before the attempt and offers the right way: correct, reverse, new version | M |
| CRUD-03 | Delete, deactivate, archive and cancel are different words with different effects, and each says which one it is | M |
| CRUD-04 | Before something is ended, one sees what hangs on it: linked records, people, planned jobs. What happens to them is decided, not left to chance | C |
| CRUD-05 | What was deleted by mistake can be brought back, or it says before that it cannot and why | C |
| CRUD-06 | After every operation the person sees the record with its confirmed state and gets back to the same place in the list | M |
| CRUD-07 | Copying says what is taken over and what is not: state, owner, dates, rights | m |

### PERM – Roles and permissions
| Code | Check | Level |
|---|---|---|
| PERM-01 | For every role it is settled what it sees, does and administers; each role has a view of its own, not the administrator's with grey parts | M |
| PERM-02 | A right holds in the same way everywhere: list, detail, search, export, message, link opened directly, action on many | C |
| PERM-03 | Rights are given in terms of work ("may refund up to a limit"), with their effect shown before saving; one can see what a person may do in the end, and through which role | M |
| PERM-04 | Not allowed: it is clear why, and who can help, without telling that something secret exists | M |
| PERM-05 | Duties that must not meet in one person are named, and the conflict is shown when the role is given, not found later | C |
| PERM-06 | Nobody can lock out the last administrator, or raise their own rights, without a second person or a way back | C |
| PERM-07 | Rights for a time (holiday, project, emergency) end by themselves and are seen as such | M |
| PERM-08 | A right taken away, or a change of role, during the work is told, and entries are not lost in silence | M |

### GRID – Data tables
| Code | Check | Level |
|---|---|---|
| GRID-01 | The columns answer the question with which people come; the first says which record it is | M |
| GRID-02 | Sorting, filters, search, sums and "all" hold for all records, or say that they do not | C |
| GRID-03 | What is filtered is always seen, and a view used daily can be kept | M |
| GRID-04 | It is designed for nothing, one, many and very many records, long values and slow answers | M |
| GRID-05 | Values can be trusted at a glance: unit, currency, time zone, how old; zero, empty, not known and not allowed look different | M |
| GRID-06 | The table can be worked by keyboard, and row actions do not depend on hover | M |

### MASS – Actions on many
| Code | Check | Level |
|---|---|---|
| MASS-01 | Before it runs: how many, which set (seen, page, all that match), and what changes | C |
| MASS-02 | Records that cannot take part are named before, with the reason, and the rest can go on | M |
| MASS-03 | The result is told record by record: done, not done and why; only those that failed are tried again | C |
| MASS-04 | A heavy one can be tried on a few or previewed, and there is a way back, or it says that there is none | C |
| MASS-05 | It runs on while people work elsewhere; the end and the result are found later, also by the one who takes over | M |
| MASS-06 | Import: checked before anything is written, faults by row and column, doubles are decided (skip, replace, both), and one import can be undone as a whole or found again | C |

### APPR – Approval
| Code | Check | Level |
|---|---|---|
| APPR-01 | Who approves sees what is decided: what, how much, for whom, what is different from before or from usual, and the evidence, in one place | C |
| APPR-02 | What is approved is what was seen. Changed since then: the change is shown and the decision is asked anew | C |
| APPR-03 | Nobody approves their own request where a second person is demanded, also not through a stand-in or an action on many | C |
| APPR-04 | The one who asked sees where it is, with whom, since when, and can withdraw or remind | M |
| APPR-05 | Nobody there, term over, refused, sent back for more: each has a next step and an owner | M |
| APPR-06 | Refusing and sending back are two things; the reason is asked for, and it is said who reads it | M |
| APPR-07 | The queue is in order of what is urgent and at risk, and leads from one case to the next | M |
| APPR-08 | The number of approvals fits the risk. If nearly all are waved through, the control protects nobody: say so | M |

### DATA – Integrity
| Code | Check | Level |
|---|---|---|
| DATA-01 | Two people change the same record: nobody's work is overwritten in silence; the difference is shown and one can choose | C |
| DATA-02 | Wrong values are stopped at the entry, with the reason; doubtful ones warn and let pass with a reason. The two look different | M |
| DATA-03 | A possible double is shown before a record is created; joining two shows what stays, and can be undone or is confirmed | M |
| DATA-04 | Where a value comes from is seen: typed, calculated, taken from another system; one that comes from elsewhere is not changed here in vain | M |
| DATA-05 | A change that counts from a date shows from when it holds and what it does to what already exists | C |
| DATA-06 | Several records that belong together are saved all or not at all, or it is told what is only half done | C |
| DATA-07 | The history of a record tells who, what, before and after, when, by hand or by the system, and why, where a reason was asked | M |
| DATA-08 | Test and real data cannot be confused on any screen | C |

### EXCP – Exceptions
| Code | Check | Level |
|---|---|---|
| EXCP-01 | Cases that do not go through land in a place where somebody looks, with cause, age and owner; none disappears | C |
| EXCP-02 | From an exception one gets to the cause and the repair, not only to a message | M |
| EXCP-03 | Going past a rule is a way of its own: who may, with a reason, seen by others, for this case only | C |
| EXCP-04 | A mistake found late can be put right without wiping out what happened: counter-entry or correction, linked with the first | C |
| EXCP-05 | The case the form does not know can be recorded without false values ("999", "n/a", a full stop) | M |
| EXCP-06 | When another system is away, it is said what still works, what waits, and how one sees that it caught up | M |

### EFFI – How fast the daily work goes
| Code | Check | Level |
|---|---|---|
| EFFI-01 | The first screen of a role is its work: what waits, in order, not a welcome | M |
| EFFI-02 | The most frequent task needs no change of screen for something that could stand beside it, and nothing is carried over from memory or typed twice | M |
| EFFI-03 | One gets from case to case without going back to the list each time | M |
| EFFI-04 | The usual case is filled in and quick; only the unusual one costs more | M |
| EFFI-05 | It can be done by keyboard; shortcuts are shown where the action stands | m |
| EFFI-06 | Broken off by a call or a colleague, one finds the case, the entries and the place again | M |
| EFFI-07 | What people keep in a spreadsheet or on paper beside the tool is known, and it is said what is missing here | M |

How to judge and compare: `daily-work.md`.

## Level by harm and frequency
| The fault | Occurs often | Occurs rarely |
|---|---|---|
| loses, exposes or falsifies data, money or access | C | C |
| touches many records or people at once, or is found only later | C | C, or M if it is easily put right |
| leads to a wrong decision or work done again | M | M |
| only slows down | M in a task done all day, else m | m |

Frequency comes from the material or from somebody who knows. Without it give the lower of the two levels, add "M if done daily", and ask.

**Order of the report:** loss, exposure or false data → rights and approvals that do not hold → work that stops → work that is slow, by time lost in all → polish.

**A rule of the organisation is not a fault.** A second signature costs time on purpose. Say what it costs and what it protects (`controls-and-data.md`), and let its owner decide.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Records | "Editing is missing." | "A supplier can be created and archived, but nobody can change its bank details; the buyer role has only 'Archive' (CRUD-01, supplier page). People will create it a second time." |
| Rights | "Permissions are unclear." | "'Salary' is hidden in the staff list for team leads, but the export dialog of the same list offers it as a column (PERM-02). To verify: does the file contain it?" |
| Many | "Bulk delete is dangerous." | "'Delete all' after filtering 40 of 3,200 rooms does not say which set is meant (MASS-01)." |
| Approval | "Add more information." | "The approver sees the new total, not that it was raised after the first approval (APPR-02)." |
| Speed | "Too many clicks." | "Each of about 150 daily returns, a number given by the team lead, needs the order page opened to read one date; show it in the row (EFFI-02)." |

## In the report
The template of the skill, with these additions: roles and records under the title; a column "Role" in the findings; the gaps of the two matrices before the findings; for each task walked its role, its frequency and who gave it, and where it holds people up; at the end, apart, what engineering has to verify and what the owner of a rule has to decide.

What the checks rest on: `work-sources.md`.

---

## File: `references/work-matrices.md`

# Two matrices that show the gaps

Make them from what the screens, the specification or the system show. A small product needs ten minutes and half a page. For a large one take the module under review and the records it touches.

## Records × operations
One row for each kind of record people speak of ("supplier", "return"), not for each table of the database. Cells hold where it is done, or one of the signs.

| Record | Create | Find | Open | Change | Change many | End | Bring back | Copy | Take out | History |
|---|---|---|---|---|---|---|---|---|---|---|

| Sign | Means |
|---|---|
| name of the screen | seen there |
| – | not needed, and why in a few words |
| x | forbidden on purpose, by which rule |
| ? | not in the material: ask before calling it missing |
| ! | needed for a task and nobody can do it: a finding |

Then look at it three ways:
- **By row:** can the record live its whole life? Who corrects a typing error in it a year later?
- **By column:** is the same operation called the same, and found in the same place, for each record?
- **By state:** what may be done changes with the state. For a record with more than three states, add a line for each: draft, waiting, approved, booked, closed. Large ones: `xnm-state-machine-model`.

Forgotten most often: changing a thing after it was used elsewhere; ending what others point to; the record that was created by an import; reference lists (reasons, categories, units) that somebody has to maintain; bringing back.

## Roles × rights
One row for each act that matters, not for each button.

| Act | Role A | Role B | Role C | Limit | Not allowed: sees |
|---|---|---|---|---|---|

In the cells: **no** · **sees** · **does** · **asks** (another approves) · **approves** · **administers**. "Limit" holds what a yes depends on: own records only, own department, up to an amount, only in this state, until a date.

Ask of it:
1. **Same right, every door.** Take one thing a role must not see or do, and go through: list, detail, search and its suggestions, export, printed page, message by mail, address opened directly, action on many, history, sums that give it away.
2. **Two halves of one harmful act.** Which two acts must not be with one person: create a payee and release the payment; change a price and approve the refund; give rights and read the log of it? Mark each pair, and look whether one role, or two roles of one person, holds both.
3. **In the end.** A person with three roles: what holds, the widest or the narrowest? Where can one see it?
4. **Coming and going.** New person, other department, away for a month, left the firm: what do they get, keep, lose, and who takes over what they own?
5. **The last one.** Who can still get in when the only administrator is gone?

## Example (invented): returns in a warehouse tool
| Record | Create | Find | Open | Change | Change many | End | Bring back | Take out | History |
|---|---|---|---|---|---|---|---|---|---|
| Return | Desk form | Returns list | Return page | Return page, until approved | List: assign only | Close | ! | List export | Return page |
| Reason for a return | ! | ? | – | ? | – | ? | – | – | – |

| Act | Desk clerk | Shift lead | Bookkeeping | Limit | Not allowed: sees |
|---|---|---|---|---|---|
| Record a return | does | does | sees | – | – |
| Refund | asks | approves | sees | above 200, bookkeeping approves | button absent, no reason given |
| Approve one's own | no | **does** | – | – | – |

What comes out of it, before any screen is judged:
- A return closed by mistake cannot be opened again, by anybody (CRUD-05, C).
- A shift lead can record a return and approve its refund alone (APPR-03, PERM-05, C). To decide by the owner of the rule: is that meant for small amounts?
- Nobody is seen who maintains the list of reasons: ask whether that screen exists elsewhere (CRUD-01, to verify).

---

## File: `references/work-sources.md`

# Where this comes from
| Used for | Source | Label |
|---|---|---|
| Expert work: free paths, notes on the work, secondary information close by | Kaplan, [8 design guidelines for complex applications](https://www.nngroup.com/articles/complex-application-design/), NN/g 2020, and [10 heuristics applied to complex applications](https://www.nngroup.com/articles/usability-heuristics-complex-applications/), 2021 | Judgement of experts |
| Staff tools: repetition, one place, no training as a cure | DWP Digital, [Designing services for colleagues](https://dwpdigital.blog.gov.uk/2018/03/13/eight-things-ive-learnt-from-designing-services-for-colleagues), 2018 | Judgement of experts |
| Confirming only what is heavy, naming the result | Nielsen, [Confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/), NN/g 2018 | Judgement of experts |
| Actions on many, partly done | SAP Fiori, [Processing multiple items](https://www.sap.com/design-system/fiori-design-web/v1-136/foundations/best-practices/global-patterns/messaging/processing-multiple-items); PatternFly, [Bulk selection](https://www.patternfly.org/patterns/bulk-selection/) | Platform, read 30 December 2026 |
| Rights checked by the service at every request, refused unless granted | OWASP, [Authorization cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Judgement of experts |
| Duties kept apart; two persons for heavy acts | NIST SP 800-53 Rev. 5, AC-5 and AC-3(2); read in its public draft, not in the final text | Standard, for the systems it applies to |
| Handing on, stand-in, escalation, two different people | Russell, ter Hofstede, Edmond, van der Aalst, [Workflow resource patterns](https://www.vdaalst.com/publications/p250.pdf) | Research |
| Exceptions: some to remove at the cause, others for people and system together | Strong, Miller 1995, ACM Transactions on Information Systems 13(2), [206–233](https://doi.org/10.1145/201040.201049); abstract read | Research, one operating process |
| Overwriting somebody's change | [If-Match and "412 Precondition Failed"](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/headers/If-Match), MDN | Platform |

The checks and their levels are judgement built on these. None of them proves conformity with a standard or a law.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
