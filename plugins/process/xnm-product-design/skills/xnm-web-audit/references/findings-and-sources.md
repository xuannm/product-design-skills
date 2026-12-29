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