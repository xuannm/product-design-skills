---
name: xnm-legal-pack
description: "Legal topic pack: legal risks in consumer-facing digital products (terms, pricing, subscriptions, dark patterns, accessibility law, AI transparency) for each general skill to flag. Risks for counsel, never legal advice. Loaded when the request says --legal. Not a skill to run alone."
user-invocable: false
---

# Legal pack

The general skills of this library are written for any industry. This pack holds what legal adds to them, for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, Vietnam, China, India and others as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (list below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`LGL-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. Designing, writing or specifying, not only reviewing: also `references/design-by-market.md` (what to settle first, one base with few variants, the moments and their states). Markets, laws, dates and sources: `references/law-and-standards.md`, the rows of the target market only. Open them when the task touches them. No market named: work with the strict base, say so, and ask for the markets once if they change the result.
4. In the report, state that the legal pack was applied.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
Named after the skill they add to: `references/xnm-cognitive-walkthrough-goms.md`, `references/xnm-design-benchmark-research.md`, `references/xnm-persona-jtbd.md`, `references/xnm-usability-test-plan.md`, `references/xnm-ux-metrics-heart.md`, `references/xnm-design-build-parity.md`, `references/xnm-design-critique-session.md`, `references/xnm-design-system-lint.md`, `references/xnm-heuristic-evaluation.md`, `references/xnm-mobile-app-audit.md`, `references/xnm-review-orchestrator.md`, `references/xnm-review-publisher.md`, `references/xnm-rtl-ltr-bidi-review.md`, `references/xnm-translation-check.md` (plugin `xnm-globalization`), `references/xnm-ui-pixel-qa.md`, `references/xnm-web-audit.md`, `references/xnm-abnormal-case-finder.md`, `references/xnm-spec-traceability.md`, `references/xnm-spec-writer.md`, `references/xnm-use-case-writer.md`, `references/xnm-accessibility-review.md`, `references/xnm-ai-experience-review.md`, `references/xnm-persuasive-design-review.md`.

| Other skills | Pack file |
| --- | --- |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
