# xnm-conversion-review

> Review a landing page, sign-up, pricing page or checkout for what keeps visitors from completing its action; every fix is a hypothesis to test. Use when people do not sign up, buy or finish. Not for judging whether an influence technique is honest (use xnm-persuasive-design-review) or planning the experiment (use xnm-ab-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Conversion Review

Use when a page or flow has one action it exists for (sign up, start a trial, buy, book, request a quote) and the team wants more of the people who arrive to complete it. The review looks for what stops a willing visitor. It does not look for ways to push an unwilling one: that boundary is drawn in the last section.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-conversion-review.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project research
If the project keeps research (this conversation, its instructions, its files), look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. No research: go on, without a question and without a word about it. How to look it up and word it: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- The page or flow (Figma link, screenshots, or a URL), and the one action it is meant to produce.
- The funnel, if the team has it: how many people reach each step, and where they leave. Ask for it; do not estimate it.
- Who arrives and from where (an advertisement, a search, an email), since the page must continue what they were promised.

## Method
1. **Name the conversion and the funnel.** One action, and the steps to it, for example: view the product → add to basket → checkout → pay; or: land → choose a plan → create an account → first use.
2. **Find the step to work on.** With funnel data, start at the step that loses the most people (`xnm-behavior-analytics-review`). Without data, review every step and say that the order of priority is a judgement.
3. **Review each step** against the checks below. For each problem, record what a visitor sees and what it is likely to cost them: a doubt, an effort, or a distraction.
4. **Write each proposal as a hypothesis**: "Because <observation>, we expect <change> to raise <measure> at <step> for <who>." Give its evidence (data, a usability finding, a general principle) and how confident that makes it.
5. **Check each proposal against the honesty boundary** below. A proposal that crosses it is dropped or reworked, and the risk is stated.
6. **Rank** by expected effect, confidence and effort, and say how each will be tested: an experiment where traffic allows (`xnm-ab-test-plan`), otherwise a usability test (`xnm-usability-test-plan`) or a before-and-after comparison with its limits stated.

Look past the sale: with every measure of the step goes one of what follows (returned, cancelled, complained, still using it), because trust is lost later than the click is won. People who want to leave are not held by steps; what they name as their reason (a pause, less, cheaper) may stand beside an equally easy way out.

A tactic that worked on another site is a reason to test, not a result. Never state an expected uplift as a number unless it comes from the team's own experiment.

## Checks
C = Critical, M = Major, m = Minor.

### The call to action
| Code | Check | Level |
|---|---|---|
| CRO-01 | The page has one primary action, and it is the most prominent thing on it: clear contrast with its surroundings, space around it, and a shape that reads as a button | M |
| CRO-02 | The label says what happens next in the visitor's words ("Start free trial", "Get the quote"), and what follows the click matches it | M |
| CRO-03 | On a long page the action is repeated where a visitor is ready to act: after the offer, after the proof, at the end | m |
| CRO-04 | The control responds: a visible hover and pressed state, and a sign that the action was received | m |
| CRO-05 | The label and the text near it do not promise more than the next step delivers | M |

### The offer and the page
| Code | Check | Level |
|---|---|---|
| CRO-06 | The headline says what the visitor gets, in plain words, and continues the promise of the advertisement or link that brought them | M |
| CRO-07 | Benefits come before features: what changes for the visitor, then how the product does it | m |
| CRO-08 | The page loads fast and works on the devices visitors use, the small screen first where most arrive on one (see PERF in `xnm-web-audit`) | M |
| CRO-09 | The layout shows that there is more below, and nothing looks like the end of the page before the action | m |
| CRO-10 | Nothing competes with the action: no unrelated links, navigation that leads away, decorative motion or boxes that draw the eye from the content | M |

### Forms and account creation
| Code | Check | Level |
|---|---|---|
| CRO-11 | Only what is needed now is asked; everything else waits until the visitor has got value | M |
| CRO-12 | The visitor can look, choose and configure before being asked to create an account | M |
| CRO-13 | A free trial does not ask for payment details, or says plainly why it does and what will be charged when | M |
| CRO-14 | A flow of several steps shows which step this is and how many remain; a first step that asks little comes before the ones that ask more | m |
| CRO-15 | Optional choices come with a sensible default that serves the visitor, and can be changed | m |
| CRO-16 | Completion is confirmed, with what happens next and a first thing to do | m |

### Plans and prices
| Code | Check | Level |
|---|---|---|
| CRO-17 | Plans can be compared at a glance: same order of features, same units, differences marked, the price of each complete | M |
| CRO-18 | A recommended plan is marked as recommended, with the reason (who it suits); the others stay just as easy to choose | m |
| CRO-19 | A reference price or a saving is shown only when it is real and the comparison is like for like | C |
| CRO-20 | The visitor can try or see the product before committing: a demo, a sample, a preview with their own data | m |

### Completing the purchase
| Code | Check | Level |
|---|---|---|
| CRO-21 | Reassurance is given where the doubt arises: security, returns, guarantee, support and delivery next to the payment step, in words, not badges alone | M |
| CRO-22 | The total, with every fee and tax, is shown before the payment step, and does not change after it | C |
| CRO-23 | The checkout holds only what is needed to finish: no promotions or links that lead away, and a discount-code field that does not send visitors off to hunt for a code | m |
| CRO-24 | An interrupted visitor can come back: the basket and the form keep their content | M |

### Proof and sharing
| Code | Check | Level |
|---|---|---|
| CRO-25 | Proof comes from others and can be checked: named customers, real figures with their source, reviews that include critical ones | M |
| CRO-26 | An invitation to share or refer comes after the visitor has had value, and any reward is stated in full | m |

## The honesty boundary
A change that helps a visitor do what they came to do is optimisation. A change that gets a decision the visitor would not make with full information is manipulation, and it is out of scope here whatever it does to the numbers. Before proposing, test each idea against these, and hand doubtful cases to `xnm-persuasive-design-review`:

| Technique | Acceptable when | Not acceptable when |
|---|---|---|
| Urgency and limited quantity | The deadline or the stock is real and stated exactly | The timer resets, or the scarcity is invented |
| Reference price, discount | The earlier price was really charged | The "was" price never applied |
| Recommended or pre-selected option | It serves most visitors and is as easy to change as to keep | It is the costliest option, or declining is harder than accepting |
| Removing exits from a checkout | Help, the basket and going back remain | Cancelling or leaving is hidden |
| Hiding the discount-code field | It is still reachable by those who have a code | It makes a promised discount hard to use |
| Social proof | It is real and representative | It is invented, selected to mislead, or presented as live activity that is not |

Laws on pricing, consumer rights and consent differ by market: list such points for legal review (add the legal and privacy packs); do not conclude compliance.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Finding | "The CTA is weak." | "Step 2, pricing page: three buttons of equal weight ('Learn more', 'Contact us', 'Start trial'); the page's action is the trial (CRO-01)." |
| Proposal | "Make the button orange; orange converts better." | "Because the trial button has the same style as two other links, we expect making it the only filled button to raise clicks to sign-up from the pricing page. Evidence: a general principle; confidence low. Test: experiment on the pricing page." |
| Promise | "This will lift conversion by 20%." | "No estimate of the size: the team has no earlier experiment on this page." |
| Priority | Ten tactics listed in no order | "Start at checkout: 61% of baskets are abandoned there (analytics, last 30 days); the sign-up form comes second." |
| Boundary | "Add a countdown to create urgency." | "The offer has no deadline, so a countdown would be false urgency (PD-01 in `xnm-persuasive-design-review`): not proposed." |

## Output
```
# Conversion review – <page or flow> – <date>
Conversion: <the one action> · Funnel: <steps> · Data: <source and period, or none> · Packs applied: <list or none>

## Where people leave
| Step | Reach | Leave | Source |

## Findings
| # | Code | Level | Where (screen, node-id or URL) | Step | Problem | Evidence | Proposed fix | Confidence |

## Hypotheses to test, in order
| # | Because | Change | Expected effect on | For whom | Evidence and confidence | Effort | How to test |

## Not proposed, and why
<ideas that cross the honesty boundary or need legal review>

## Open questions
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
