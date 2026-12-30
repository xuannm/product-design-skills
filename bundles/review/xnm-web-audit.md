# xnm-web-audit

> Checklist audit of a website or web app from Figma or a live URL. Use to review web pages of any kind before handover or release. Not for mobile apps (use xnm-mobile-app-audit), a principle-based review (use xnm-heuristic-evaluation) a full accessibility review (use xnm-accessibility-review) or designing a form (use xnm-form-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Web Audit

Use when reviewing a **web** design: marketing pages, product pages, commerce, booking, signed-in account areas, web apps. For mobile apps use `xnm-mobile-app-audit`.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-web-audit.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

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
3. Check against the rule set: the groups for navigation, the home page, content, trust, forms, states, accessibility, performance and consistency apply to every site; commerce and booking only where the site has them. Then the industry pack's groups; measurements by script.
4. Merge, rate, report; ask before writing annotations / creating tickets.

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
