# Which skills a review calls

Read this once the forms of `review-intake.md` are answered: it says which skills look. Load them straight from here, each before the first finding on its aspect; `xnm-review-orchestrator` comes last and joins what they found.

## How many
- **One aspect named:** straight to its skill, no chain.
- **Quick:** at most three skills, by the risk the request names: first the skill for the stated concern (`xnm-accessibility-review` for an accessibility worry, `xnm-translation-check` before a language release, the industry plugin's own skill where it covers the concern), then the channel audit, then `xnm-abnormal-case-finder` if a flow or use case is there. No concern stated: `xnm-design-system-lint` (ScreenID and StringID only), the channel audit, `xnm-abnormal-case-finder`. A tool people work in all day: `xnm-web-audit` with its `work-applications.md` first. `xnm-translation-check` not installed: look for cut and untranslated text yourself and say "translations not checked". Say what was left out and why.
- **Standard or deep:** the chain of the stage, and the topics by what is seen on the screens (below).
- **Channel audit:** app `xnm-mobile-app-audit`; web and tools people work in `xnm-web-audit`; any other the audit the pack names.
- Drop a skill whose input is missing, and every aspect the user ruled out.

## By stage
| Stage | Default chain |
|---|---|
| Exploration | xnm-persona-jtbd → xnm-design-benchmark-research (Table depth) → xnm-design-critique-session |
| Fixing the flow | xnm-use-case-writer → xnm-abnormal-case-finder → xnm-cognitive-walkthrough-goms → xnm-heuristic-evaluation → xnm-spec-traceability |
| Finishing the UI | xnm-design-system-lint → xnm-ui-pixel-qa → with several languages xnm-translation-check (→ xnm-rtl-ltr-bidi-review) → xnm-accessibility-review → the channel audit |
| Before handover | the whole UI-finishing group + relevant topics + xnm-spec-traceability → xnm-review-publisher |
| After release | xnm-ux-metrics-heart → xnm-usability-test-plan for flags still open |

The chain is the full set of a deep review. In a standard one take the main audit of the channel and those steps and topics whose subject is really in the material, usually two to four skills.

## By channel (main audit)
App → `xnm-mobile-app-audit`; web → `xnm-web-audit`; any other channel → the audit the industry pack names. Pass the industry to every skill you run so it applies the pack.

## Topics triggered by what the inventory finds
Any industry:
| Seen in the design | Add skill |
|---|---|
| RTL languages | xnm-rtl-ltr-bidi-review |
| Multi-step flows | xnm-cognitive-walkthrough-goms |
| A lot of text / messages / errors | xnm-writing-review |
| A build already exists | xnm-design-build-parity |
| Accessibility is a stated goal, the product must meet an accessibility law, or the stage is finishing the UI or before handover | xnm-accessibility-review (the audits then skip their own accessibility checks: `A11Y` and WFM-02 in `xnm-web-audit`; PLAT-01, -02, -03, -05, -06 and FRM-01 in `xnm-mobile-app-audit`) |
| The screens are hard to scan, crowded or flat, or could belong to any product | xnm-visual-design-review |
| Sign-up, pricing, checkout, upsell, retention or cancellation | xnm-persuasive-design-review |
| The goal is more completed sign-ups or purchases on a landing page, pricing page or checkout | xnm-conversion-review |
| The product has a chatbot, assistant, generative feature or agent | xnm-ai-experience-review |
| A tool people work in: records, roles, lists, approvals, administration | xnm-web-audit with its `work-applications.md`, first in the chain also in Quick mode; its two matrices go on to the other skills |
| One list or form in an ordinary product | `questions.md` in the references of xnm-abnormal-case-finder, only the lines whose thing is on the screen |
| Search is a main route to content | xnm-search-ux-review |
| Menus and wayfinding | xnm-navigation-review |
| Emails are part of the journey | xnm-email-review |
| An intranet or employee portal | xnm-intranet-review |
| Social channels are part of the service | xnm-social-content-review |
| Users under 18 | xnm-young-users-review |
| Users cannot find things; a new or restructured navigation | xnm-information-architecture · xnm-tree-testing |

`xnm-translation-check` belongs to the plugin `xnm-globalization`, which can be added. When it is not installed, look for cut and untranslated text on the screens given, and list "translations not checked" under what was not looked at.

An industry pack adds the industry's own channel audit and topic skills; when a pack is loaded, read its file for this skill and add those to the chain.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
