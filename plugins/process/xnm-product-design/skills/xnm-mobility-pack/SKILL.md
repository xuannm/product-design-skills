---
name: xnm-mobility-pack
description: "Mobility and delivery industry pack: what ride booking, taxi, driver and courier apps, parcel and food delivery, and fleet dispatch add to each general skill. Loaded on top of a general skill when the request says --mobility or --delivery. Not a skill to run alone. Not for displays built into a vehicle, for the machine in robot delivery (xnm-robotics-pack), nor for flights, stays and packages (xnm-travel-pack)."
user-invocable: false
---

# Mobility and delivery pack

The general skills of this library are written for any industry. This pack holds what mobility and delivery add to them: apps and websites with which people book a ride, drive or deliver for work, send and receive goods, and dispatch vehicles. It is not a skill to run on its own. Displays built into a vehicle, and the behaviour of machines that drive themselves, are not covered. Scope is global: where law differs by market, the files name laws of the EU, UK, US, India, Singapore, Vietnam and China as starting points; in this field cities often have rules of their own.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (list below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`MOB-FARE-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the mobility and delivery pack was applied.

Name the role first (rider, driver or courier, sender or recipient, dispatcher, fleet manager): each file says which checks belong to whom. A shop with delivery also takes the e-commerce pack, a consumer payment inside the app the fintech pack.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
Named after the skill they add to: `references/xnm-cognitive-walkthrough-goms.md`, `references/xnm-design-benchmark-research.md`, `references/xnm-persona-jtbd.md`, `references/xnm-usability-test-plan.md`, `references/xnm-ux-metrics-heart.md`, `references/xnm-design-build-parity.md`, `references/xnm-design-critique-session.md`, `references/xnm-design-system-lint.md`, `references/xnm-heuristic-evaluation.md`, `references/xnm-mobile-app-audit.md`, `references/xnm-review-orchestrator.md`, `references/xnm-review-publisher.md`, `references/xnm-rtl-ltr-bidi-review.md`, `references/xnm-translation-check.md` (plugin `xnm-globalization`), `references/xnm-ui-pixel-qa.md`, `references/xnm-web-audit.md`, `references/xnm-abnormal-case-finder.md`, `references/xnm-spec-traceability.md`, `references/xnm-spec-writer.md`, `references/xnm-use-case-writer.md`, `references/xnm-accessibility-review.md`, `references/xnm-persuasive-design-review.md`.

| Other skills | Pack file |
| --- | --- |
| `xnm` (choosing a skill) | `references/xnm.md` |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
