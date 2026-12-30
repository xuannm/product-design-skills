# xnm-journey-map-service-blueprint

> Build a customer journey map (one actor, one scenario, across channels and time) and a service blueprint on top of it. Use when an experience spans several touchpoints or teams. Not for who the users are (use xnm-persona-jtbd) or how work flows across roles and systems with decisions and exceptions (use xnm-business-process-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Journey Map and Service Blueprint

Use when the problem is not one screen but the whole experience, or when a fix needs several teams. The journey map shows the experience from the person's side; the blueprint shows what the organisation does to produce it.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-journey-map-service-blueprint.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
A table per map (phases as columns, lanes as rows) and, where a Figma connection exists and the user agrees, the same drawn as pages: slides or A4, the feelings as a line, touches as icons, the lines of the blueprint between its lanes, letters that can be read. More than five phases go onto a further page. How: `document-pages.md` in the references of `xnm-figma-production`, kinds `journey` and `blueprint`. FigJam only for working on it together in a session. Then:
```
## Opportunities (ranked): pain point, phase, evidence, owner, measure
## Assumptions to validate, and with which method
## Failure points and hand-offs (blueprint)
```

**Sources:** the parts of a map and the lanes and lines of a blueprint: Nielsen Norman Group, "Journey Mapping 101" and "Service Blueprints: Definition". Marking each cell as researched or assumed is our own rule.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
