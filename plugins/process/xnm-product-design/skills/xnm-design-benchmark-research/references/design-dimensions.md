# Design dimensions to review

A good design direction has to hold on every relevant dimension, not only on "what other brands do". Use these lists as a checklist: select the dimensions that apply to the topic, and list the ones you skip with a reason.

Standards named here are starting points for searching. Look up every numeric threshold (seconds, millimetres, degrees, contrast ratios…) in the current source before writing it in a report.

Platforms that an industry pack adds bring their own list in that pack.

## Mobile app

| # | Dimension | Questions to answer | Starting points |
| --- | --- | --- | --- |
| 1 | Hand ergonomics | Thumb zone, one-handed use, touch target size | Apple HIG, Material Design |
| 2 | Legibility | Dynamic type, contrast, dark mode | HIG, Material, WCAG 2.2 |
| 3 | Cognitive load | Decisions per screen, number of steps, information to remember | Hick, Miller, Nielsen principles |
| 4 | Errors and recovery | Error prevention, confirmation of sensitive actions, undo, feedback for actions with a delayed or remote result | Nielsen principles |
| 5 | Accessibility | VoiceOver / TalkBack, focus order, not relying on colour alone | WCAG 2.2, EAA |
| 6 | Context of use | On the move, weak network, interruptions, outdoors | — |
| 7 | Permissions and privacy | Which permissions, when, with what explanation | Store policies, data law |
| 8 | Platform conventions | iOS / Android differences, notifications, widgets | HIG, Material |
| 9 | Security | Authentication for sensitive actions, sessions | OWASP MASVS |
| 10 | Performance | Response time, battery, mobile data | — |
| 11 | Localisation | String length, RTL, formats | — |
| 12 | Life cycle of use | Onboarding, first use, return after a long gap | — |
| 13 | Brand and business | Positioning, revenue model | — |

## Web

| # | Dimension | Questions to answer | Starting points |
| --- | --- | --- | --- |
| 1 | Responsive behaviour and input | Behaviour on desktop / tablet / mobile; mouse, keyboard, touch | — |
| 2 | Legibility | Type size, line length, contrast | WCAG 2.2 |
| 3 | Structure and findability | Where the feature lives, navigation, search | Published usability research |
| 4 | Forms, errors and recovery | Number of fields, validation, saved progress | Baymard, Nielsen principles |
| 5 | Accessibility | Keyboard, focus, screen reader | WCAG 2.2, EAA, EN 301 549 |
| 6 | Performance | Load speed, layout stability | Core Web Vitals |
| 7 | Privacy and consent | Cookies, tracking, data collected | GDPR, ePrivacy, data law |
| 8 | Transparency and trust | Price, fees, conditions, no dark patterns | Consumer protection law |
| 9 | Discoverability from outside | SEO, link sharing | — |
| 10 | Localisation | Language, country version, formats | — |
| 11 | Brand and business | Positioning, conversion goal | — |

## How to use this in the report

Build one table: Dimension | Requirement or reference threshold (with source) | How the competitors handle it | What it means for our design.

A dimension that needs real measurement which desk research cannot give (for example the glance time of a specific flow, or reach in the real cabin) goes under open questions, with a proposed way to verify it (occlusion test, measurement on a buck, usability test…).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
