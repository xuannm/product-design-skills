---
name: xnm-smart-home-pack
description: "Smart home industry pack: what connected devices in a home (light, heating, locks, cameras, alarms, energy, automations, shared access) add to each general skill. Design checks only, no product safety approval. Loaded on top of a general skill when the request says --smart-home. Not for finding or renting a home or running a building (use xnm-property-pack), nor for robots that move (use xnm-robotics-pack). Not a skill to run alone."
user-invocable: false
---

# Smart home pack

The general skills of this library are written for any industry. This pack holds what the smart home adds to them: connected devices in a home (light, heating and cooling, appliances, locks, cameras, alarms, energy, automations) and the apps, panels and voice that control them. It is not a skill to run on its own. Where the devices belong to a landlord or a building, or the product opens shared doors, take `xnm-property-pack` as well. Scope is global: where law differs by market, the domain brief names laws and regulators of the US, EU, UK, China, India and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-02`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`SMH-HH-03`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the smart home pack was applied.

Law stands in one place, the domain brief; the other files point to it. Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
| `xnm-mobile-app-audit` | `references/xnm-mobile-app-audit.md` |
| `xnm-web-audit` | `references/xnm-web-audit.md` |
| `xnm-states-and-feedback-design` | `references/xnm-states-and-feedback-design.md` |
| `xnm-onboarding-design` | `references/xnm-onboarding-design.md` |
| `xnm-notification-design` | `references/xnm-notification-design.md` |
| `xnm-heuristic-evaluation` | `references/xnm-heuristic-evaluation.md` |
| `xnm-abnormal-case-finder` | `references/xnm-abnormal-case-finder.md` |
| `xnm-persona-jtbd` | `references/xnm-persona-jtbd.md` |
| `xnm-use-case-writer` | `references/xnm-use-case-writer.md` |
| `xnm-spec-writer` | `references/xnm-spec-writer.md` |
| `xnm-spec-traceability` | `references/xnm-spec-traceability.md` |
| `xnm-usability-test-plan` | `references/xnm-usability-test-plan.md` |
| `xnm-ux-metrics-heart` | `references/xnm-ux-metrics-heart.md` |
| `xnm-design-benchmark-research` | `references/xnm-design-benchmark-research.md` |
| `xnm-cognitive-walkthrough-goms` | `references/xnm-cognitive-walkthrough-goms.md` |
| `xnm-design-critique-session` | `references/xnm-design-critique-session.md` |
| `xnm-design-system-lint` | `references/xnm-design-system-lint.md` |
| `xnm-ui-pixel-qa` | `references/xnm-ui-pixel-qa.md` |
| `xnm-design-build-parity` | `references/xnm-design-build-parity.md` |
| `xnm-review-orchestrator` | `references/xnm-review-orchestrator.md` |
| `xnm-review-publisher` | `references/xnm-review-publisher.md` |
| `xnm-accessibility-review` | `references/xnm-accessibility-review.md` |
| `xnm-persuasive-design-review` | `references/xnm-persuasive-design-review.md` |
| `xnm-rtl-ltr-bidi-review` | `references/xnm-rtl-ltr-bidi-review.md` |
| `xnm-translation-check` of the plugin `xnm-globalization` | `references/xnm-translation-check.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |
| any other general skill | `references/domain-brief.md` |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
