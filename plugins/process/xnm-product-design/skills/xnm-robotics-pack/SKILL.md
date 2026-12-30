---
name: xnm-robotics-pack
description: "Robotics industry pack: what robots of every kind (home, companion, warehouse, delivery and service, industrial, medical and care, drones, field, humanoid) add to each general skill. Covers apps, consoles, remote control and signals to people nearby, not mechanics or certification. Loaded on top of a general skill when the request says --robotics. Not for orders, couriers and tracking (use xnm-mobility-pack), nor for lights, locks and routines of a home (use xnm-smart-home-pack). Not a skill to run alone."
user-invocable: false
---

# Robotics pack

The general skills of this library are written for any industry. This pack holds what robots add to them: machines that move in the same world as people, and the screens, lights, sounds and voices with which people use, supervise, teach, repair and meet them. It is not a skill to run on its own. It does not cover mechanics, control software, risk assessment, certification, vehicles on public roads, or software "robots" without a body.

## How to use it
1. Run the general skill the task calls for.
2. Read `references/robot-core.md`: what is true for every robot.
3. Read the one file for the type of robot, at most two. Do not load the others.

| Type | File |
|---|---|
| Home: vacuum, mop, lawn, pool, window | `references/type-home.md` |
| Companion, pet, learning, telepresence | `references/type-companion.md` |
| Warehouse, transport in works, picking | `references/type-logistics.md` |
| Delivery and service in public places | `references/type-public.md` |
| Industrial and collaborative arms | `references/type-industrial.md` |
| Surgery, rehabilitation, exoskeleton, care: with `xnm-health-pack` | `references/type-medical-care.md` |
| Drones | `references/type-drones.md` |
| Farming, building, inspection, rescue, under water | `references/type-field.md` |
| Humanoid, legged, balancing: with the file for the place where it works | `references/type-humanoid.md` |

4. Open the file of this pack named after the general skill (table below); if there is none, `references/domain-brief.md`. Apply it on top of the skill. Where they differ, the stricter one applies. Codes: a code with this pack's tag (`ROBO-STOP-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
5. Markets, standards, conformity: `references/law-and-standards.md`, only when the task touches them.
6. In the report, state that the robotics pack was applied and for which type.

A review with this pack is no safety assessment. It never says that a robot, a stop or a distance is safe: it says what was seen in the design and what the safety engineer has to confirm. Look up every law, edition and number in the current source before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
| `xnm` | `references/xnm.md` |
| `xnm-review-orchestrator` | `references/xnm-review-orchestrator.md` |
| `xnm-heuristic-evaluation` | `references/xnm-heuristic-evaluation.md` |
| `xnm-mobile-app-audit` | `references/xnm-mobile-app-audit.md` |
| `xnm-web-audit` | `references/xnm-web-audit.md` |
| `xnm-accessibility-review` | `references/xnm-accessibility-review.md` |
| `xnm-ai-experience-review` | `references/xnm-ai-experience-review.md` |
| `xnm-cognitive-walkthrough-goms` | `references/xnm-cognitive-walkthrough-goms.md` |
| `xnm-abnormal-case-finder` | `references/xnm-abnormal-case-finder.md` |
| `xnm-states-and-feedback-design` | `references/xnm-states-and-feedback-design.md` |
| `xnm-state-machine-model` | `references/xnm-state-machine-model.md` |
| `xnm-notification-design` | `references/xnm-notification-design.md` |
| `xnm-prototype-plan` | `references/xnm-prototype-plan.md` |
| `xnm-usability-test-plan` | `references/xnm-usability-test-plan.md` |
| `xnm-design-benchmark-research` | `references/xnm-design-benchmark-research.md` |
| `xnm-persona-jtbd` | `references/xnm-persona-jtbd.md` |
| `xnm-ux-metrics-heart` | `references/xnm-ux-metrics-heart.md` |
| `xnm-spec-writer` | `references/xnm-spec-writer.md` |
| `xnm-use-case-writer` | `references/xnm-use-case-writer.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |
| any other general skill | `references/domain-brief.md` |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
