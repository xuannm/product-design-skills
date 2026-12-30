---
name: xnm-property-pack
description: "Property industry pack: what finding, buying, selling and renting a home, and living in a managed building (charges, repairs, visitors, access) add to each general skill. Loaded on top of a general skill when the request says --property. Not for hotels and holiday stays (xnm-travel-pack), nor for controlling devices in a home (xnm-smart-home-pack). Not a skill to run alone."
user-invocable: false
---

# Property pack

The general skills of this library are written for any industry. This pack holds what property adds to them: property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps with charges, repairs, visitors and access). It is not a skill to run on its own. A resident app that also controls devices inside the home, or a door of the home, takes `xnm-smart-home-pack` as well. Scope is global: where law differs by market, the domain brief names laws and regulators of the US, EU, UK, China, India and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (list below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-02`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`PROP-BILL-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the property pack was applied.

Law stands in one place, the domain brief; the other files point to it. Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
Named after the skill they add to: `references/xnm-mobile-app-audit.md`, `references/xnm-web-audit.md`, `references/xnm-search-ux-review.md`, `references/xnm-form-design.md`, `references/xnm-heuristic-evaluation.md`, `references/xnm-abnormal-case-finder.md`, `references/xnm-persona-jtbd.md`, `references/xnm-use-case-writer.md`, `references/xnm-spec-writer.md`, `references/xnm-spec-traceability.md`, `references/xnm-usability-test-plan.md`, `references/xnm-ux-metrics-heart.md`, `references/xnm-design-benchmark-research.md`, `references/xnm-cognitive-walkthrough-goms.md`, `references/xnm-design-critique-session.md`, `references/xnm-design-system-lint.md`, `references/xnm-ui-pixel-qa.md`, `references/xnm-design-build-parity.md`, `references/xnm-review-orchestrator.md`, `references/xnm-review-publisher.md`, `references/xnm-accessibility-review.md`, `references/xnm-persuasive-design-review.md`, `references/xnm-rtl-ltr-bidi-review.md`, `references/xnm-translation-check.md` (plugin `xnm-globalization`).

| Other skills | Pack file |
| --- | --- |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |
| any other general skill | `references/domain-brief.md` |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
