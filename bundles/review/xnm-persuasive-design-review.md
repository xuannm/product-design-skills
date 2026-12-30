# xnm-persuasive-design-review

> Review how a design uses psychology to influence decisions, and flag deceptive patterns with a fair alternative. Use on sign-up, pricing, checkout, upsell and cancellation flows, or when asked whether something is a dark pattern. Not for finding what stops visitors from completing a purchase (use xnm-conversion-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Persuasive Design Review

Use when a design is meant to change what people do and the team needs to know where persuasion ends and manipulation begins. Persuasion that helps people do what they already want is legitimate. A deceptive pattern pushes people into an action that is not in their interest, and works best on those with the least time, literacy or power.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-persuasive-design-review.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- Figma links with `node-id` or screenshots of the flow, including the decline and exit paths.
- The business goal of the flow and the user's goal.
- The data behind any claim shown (stock, timers, counts, reviews, "most popular").

## Step 1: Find the techniques
| Technique | In an interface |
|---|---|
| Social proof | Ratings, reviews, "people also bought", usage counts |
| Scarcity | Limited stock, limited time, limited access |
| Authority | Expert endorsements, certifications, badges |
| Reciprocity | Something given before something is asked |
| Commitment and consistency | Small first steps, progress indicators, streaks |
| Liking | Friendly tone, attractive presentation, similarity to the user |
| Defaults | Pre-selected options, opt-out instead of opt-in |
| Anchoring | A struck-through price, a decoy plan, the order of options |
| Framing and loss aversion | "Don't lose your discount" against "Get a discount" |
| Friction | Steps added to or removed from one path |

What research says about these effects, and under which conditions: `how-people-decide.md` in the references of `xnm-interaction-flow-design`. That an effect is known is no argument for using it.

## Step 2: Judge each one
Ask four questions:
1. **True?** Is the claim backed by real, current data?
2. **Aligned?** Does it help the user reach their own goal, or only the business's?
3. **Free?** Can the user see the alternatives and choose them as easily?
4. **Would they mind?** If the user understood exactly how this works, would they feel informed or tricked?

One "no" makes it a finding; a false claim or a blocked exit is Critical.

## Deceptive patterns to check
| Code | Pattern | Level |
|---|---|---|
| PD-01 | False urgency or scarcity: timers that reset, stock counts that are not real | C |
| PD-02 | Fake or selective social proof: invented activity, filtered reviews | C |
| PD-03 | Sneaking: items, fees or subscriptions added without a clear choice | C |
| PD-04 | Hidden costs revealed at the last step | C |
| PD-05 | Hard to cancel or leave: more steps out than in, a phone call required, the option hidden | C |
| PD-06 | Confirm-shaming: the decline option worded to induce guilt | M |
| PD-07 | Visual interference: the option the business prefers is prominent and the other is faint or looks disabled | M |
| PD-08 | Pre-selection that serves the business against the user's likely wish | M |
| PD-09 | Trick wording: double negatives, toggles whose effect is unclear | M |
| PD-10 | Nagging: the same request repeated after a refusal | M |
| PD-11 | Forced action: an unrelated demand (account, data, contacts) before the user can proceed | M |
| PD-12 | Disguised advertising: ads styled as content, results or system messages | M |
| PD-13 | Bait and switch: an action leads to a different result than the label promised | C |
| PD-14 | Engagement traps: streak pressure, endless feeds or autoplay with no natural stopping point, where the product's users are vulnerable to them | M |

## Rules
- Each finding states the technique, the evidence, which of the four questions it fails, the likely harm (money, time, privacy, wellbeing), and a fair alternative that still serves the business goal.
- Honest persuasion is listed too, as what to keep.
- Where a claim's data was not provided, the item is "to verify", not a pass.
- Pay particular attention to users who are young, hurried, less literate or in a weak position.
- Whether a pattern is unlawful is for counsel; this review reports the design and its risk. Combine with `--legal`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Label | "This is a dark pattern." | "The countdown restarts on reload, so the deadline is not real: false urgency (PD-01)." |
| Evidence | "Feels manipulative." | "Declining takes four screens; accepting takes one tap (PD-05)." |
| Honest persuasion flagged | "Showing reviews is manipulation." | Kept: real reviews, with how they are collected, help the choice |
| Unverified claim | "'Only 2 left' is fake." | "No data was provided for 'Only 2 left': to verify against stock before judging." |
| Law | "This is illegal." | "Risk under unfair-practice rules in the EU market: for counsel to confirm." |
| Alternative | "Remove it." | "Show real stock when it is under five, with the time it was last checked." |

## Output
```
# Persuasive design review – <flow> – <date>
Business goal · User goal · Claims verified against data: <n> of <n>
## Techniques found (technique, where, true?, aligned?, free?, would they mind?)
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Harm | Proposed fix | Confidence |
## Honest persuasion to keep
## To verify (claims without data)
## Risks to pass to legal
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
