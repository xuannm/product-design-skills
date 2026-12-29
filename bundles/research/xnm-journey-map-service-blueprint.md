# xnm-journey-map-service-blueprint

> Build a customer journey map (one actor, one scenario, across channels and time) and a service blueprint on top of it. Use when an experience spans several touchpoints or teams. Not for who the users are (use xnm-persona-jtbd) or how work flows across roles and systems with decisions and exceptions (use xnm-business-process-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Journey Map and Service Blueprint

Use when the problem is not one screen but the whole experience, or when a fix needs several teams. The journey map shows the experience from the person's side; the blueprint shows what the organisation does to produce it.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-journey-map-service-blueprint.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The actor (persona or segment) and the scenario with its goal and expectations.
- Research to base it on: interviews, diary entries, support data, analytics. Without research, the map is a hypothesis map and is labelled so.
- For a blueprint: people who know the internal work (support, operations, engineering).

## Part 1: Journey map
1. **Actor and scenario.** One actor, one scenario, one goal, with the expectations the actor brings.
2. **Phases.** The high-level stages of the journey, in the actor's terms.
3. **Per phase:** actions, thoughts and questions, emotions (a line that rises and falls), touchpoints and channels.
4. **Opportunities:** pain points and gaps, each with an owner and a way to measure improvement.
5. Mark each cell as researched or assumed.

## Part 2: Service blueprint
Draw it under the same phases, in four lanes:
| Lane | Content |
|---|---|
| Customer actions | What the person does, taken from the journey map |
| Frontstage actions | What the person sees and interacts with: staff, screens, messages |
| Backstage actions | What staff and systems do out of sight to make the frontstage happen |
| Support processes | Internal steps, systems and third parties everything depends on |

Three lines separate the lanes: the line of interaction (customer and organisation meet), the line of visibility (what the customer can see), and the line of internal interaction (contact staff and those who support them). Add evidence (the physical or digital things at each step), time taken, rules and policies, and metrics where known.

Then mark: steps where a failure reaches the customer, waits, hand-offs between teams, duplicated work, and steps with no owner.

## Rules
| Code | Rule |
|---|---|
| MAP-01 | One actor and one scenario per map; a second actor gets a second map |
| MAP-02 | Every cell is labelled researched or assumed |
| MAP-03 | The map ends in opportunities with owners, not in a picture |
| MAP-04 | The blueprint describes how work is really done, checked with the people who do it, not how the process document says it is done |
| MAP-05 | Emotions come from what participants said or did, not from the team's guess |
| MAP-06 | Where people went different ways, the map shows both ways or names the exception; it does not draw an average person |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Scope | "The customer journey" for everyone | One actor, one scenario: "A first-time customer returns an item bought online" |
| Step | "Customer is happy with delivery." | "Opens the parcel, cannot find the return label, searches the confirmation email." (an action, with its evidence) |
| Emotion curve | Drawn by the team from belief | Each high and low tied to a quote, a rating or a support contact; the rest marked as assumed |
| Pain point | "Returns are hard." | "The label is only in an email sent three days earlier; 4 of 7 interviewees could not find it." |
| Blueprint lane | Backstage left empty | What staff and systems do at that step, including the hand-over that fails and who owns it |
| Opportunity | "Make returns delightful." | "Put the return label in the order page; owner: fulfilment; measure: contacts about returns." |

## Output
A table per map (phases as columns, lanes as rows) and, where a FigJam or Figma connection exists and the user agrees, the same drawn as a board. Then:
```
## Opportunities (ranked): pain point, phase, evidence, owner, measure
## Assumptions to validate, and with which method
## Failure points and hand-offs (blueprint)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
