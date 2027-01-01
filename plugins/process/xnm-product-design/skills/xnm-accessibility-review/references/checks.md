# The 39 checks

For every review, before going through the screens.

The 39 checks cover the level A and AA criteria that a design or a rendered page can show. Criteria that need the code or assistive technology to judge are listed under "What a design review cannot settle".
Level: C blocks a task for some users, M makes it hard, m is a lesser barrier. Best practice: a problem that breaks no level A or AA criterion; name the related criterion, or write "none". WCAG criterion in brackets.

## Perceivable
| Code | Check | Level |
|---|---|---|
| AX-01 | Text contrast at least 4.5:1, large text 3:1 (1.4.3) | M |
| AX-02 | Interface components, focus indicators and meaningful graphics at least 3:1 against adjacent colours (1.4.11) | M |
| AX-03 | Information is never carried by colour alone: errors, status, links in text, charts (1.4.1) | M |
| AX-04 | Every meaningful image, icon and chart has a text alternative specified; decorative ones are marked as such (1.1.1) | M |
| AX-05 | Video has captions, and audio description for what only the picture shows; audio has a transcript; nothing plays sound automatically without a control (1.2.1 to 1.2.5, 1.4.2) | M |
| AX-06 | Headings, lists, tables and regions are identified so that structure does not depend on appearance (1.3.1) | M |
| AX-07 | The reading and focus order is specified and matches the visual order (1.3.2, 2.4.3) | M |
| AX-08 | Text can grow to 200% and the layout reflows at 320 CSS px without loss or two-way scrolling (1.4.4, 1.4.10) | M |
| AX-09 | Content works in both orientations unless one is essential (1.3.4) | m |
| AX-28 | Fields that collect personal data are specified with their purpose (name, email, address, payment), so that browsers and assistive technology can fill them (1.3.5) | M |
| AX-29 | Text is real text, not a picture of text, except logos (1.4.5) | M |
| AX-30 | Nothing is lost or clipped when users raise line height to 1.5, paragraph spacing to 2 times the font size, letter spacing to 0.12 and word spacing to 0.16 times the font size (1.4.12) | M |
| AX-31 | Content that appears on hover or focus (tooltips, menus) can be dismissed, can be hovered itself, and stays until dismissed (1.4.13) | M |
| AX-37 | Instructions do not rest on shape, colour, size, place or sound alone ("press the round button on the right"): the name of the control is there too (1.3.3) | M |

## Operable
| Code | Check | Level |
|---|---|---|
| AX-10 | Everything can be done with a keyboard or equivalent; no trap (2.1.1, 2.1.2) | C |
| AX-11 | A visible focus indicator on every interactive element, not hidden by sticky headers or banners (2.4.7, 2.4.11) | M |
| AX-12 | Targets at least 24 × 24 CSS px, or the platform's larger minimum on touch (2.5.8) | M |
| AX-13 | Any action done by dragging or by a multi-point or path gesture has a single-pointer alternative (2.5.7, 2.5.1) | M |
| AX-14 | Time limits can be extended or turned off; moving content can be paused (2.2.1, 2.2.2) | M |
| AX-15 | Nothing flashes more than three times a second (2.3.1). Recommended beyond level AA: motion triggered by interaction can be reduced (2.3.3, level AAA) | C for flashing |
| AX-16 | Pages have titles, links say where they go, and there is a way to skip repeated blocks (2.4.1, 2.4.2, 2.4.4) | M |
| AX-32 | More than one way to reach a page: navigation plus search, a site map or links, except for steps of a process (2.4.5) | M |
| AX-33 | Headings and labels describe the topic or purpose of what follows (2.4.6) | M |
| AX-34 | The visible text of a control is contained in its accessible name, so that speech users can say what they see (2.5.3) | M |
| AX-35 | Anything triggered by moving or shaking the device also has an on-screen control, and the motion trigger can be turned off (2.5.4) | M |
| AX-38 | A shortcut of one letter, digit, punctuation mark or symbol can be turned off or changed to a combination with a key such as Ctrl, or works only while its component has the focus (2.1.4) | M |
| AX-39 | A press with one pointer acts on release, so that moving away cancels it, or the action can be undone; acting on the press itself only where that is essential (2.5.2) | M |

## Understandable
| Code | Check | Level |
|---|---|---|
| AX-17 | Every input has a visible, persistent label; placeholder text is not the label (3.3.2) | M |
| AX-18 | Errors are identified in text, next to the field, with how to fix them (3.3.1, 3.3.3) | M |
| AX-19 | Information already given is not asked for again in the same process (3.3.7) | m |
| AX-20 | Sign-in does not depend on a memory or puzzle test; paste and password managers work (3.3.8) | M |
| AX-21 | Navigation and help appear in the same place and order across screens (3.2.3, 3.2.6) | m |
| AX-22 | Nothing changes context unexpectedly on focus or input (3.2.1, 3.2.2) | M |
| AX-36 | Components with the same function are identified the same way everywhere: same label, same icon, same text alternative (3.2.4) | M |
| AX-23 | Legal, financial or data-changing submissions can be reviewed, corrected or reversed (3.3.4) | M |
| AX-24 | The language is plain; the language of the page and of passages in another language is specified (3.1.1, 3.1.2) | m |

## Robust and specified for build
| Code | Check | Level |
|---|---|---|
| AX-25 | Each custom component has its name, role, states and keyboard behaviour specified for developers (4.1.2) | M |
| AX-26 | Status messages (saved, error, results loaded) are specified to be announced without moving focus (4.1.3) | M |
| AX-27 | The design system's components carry these specifications once, so screens inherit them | m |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
