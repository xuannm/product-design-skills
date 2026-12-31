# xnm-persuasive-design-review

> Review how a design uses psychology to influence decisions, and flag deceptive patterns with a fair alternative. Use on sign-up, pricing, checkout, upsell and cancellation flows, or when asked whether something is a dark pattern. Not for finding what stops visitors from completing a purchase (xnm-conversion-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Persuasive Design Review

Use when a design is meant to change what people do and the team needs to know where persuasion ends and manipulation begins. Persuasion that helps people do what they already want is legitimate. A deceptive pattern pushes people into an action that is not in their interest, and works best on those with the least time, literacy or power.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-persuasive-design-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `review`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
