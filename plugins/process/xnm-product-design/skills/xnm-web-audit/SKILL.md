---
name: xnm-web-audit
description: "Checklist audit of a website or web app from Figma or a live URL. Use to review web pages of any kind before handover or release, and admin panels, back offices and internal tools: records, permissions, tables, bulk actions, approvals, data integrity, exceptions, speed of work. Not for mobile apps (xnm-mobile-app-audit), a principle-based review (xnm-heuristic-evaluation) a full accessibility review (xnm-accessibility-review) or designing a form (xnm-form-design)."
user-invocable: false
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
