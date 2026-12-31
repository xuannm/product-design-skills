# Reuse, compose, extend, replace, fork, or new

Read when a team says "the system does not have this", for a proposal, or when two parts compete. The steps of the smallest addition stand in `existing-system.md` of `xnm-concept-to-system`; this page says how to judge each.

## 1. Hear the need, not the part
"We need a compact select" is an answer. Ask: who does what with which content, how often, what goes wrong with the existing part, seen where? Many requests end here: the part can do it, or the content was the problem. A picture from another product is no need.

## 2. Which way
| Way | Right when | Wrong when | Later cost |
|---|---|---|---|
| **Reuse** | purpose and behaviour fit; looks differ only by habit | people must learn that it means something else here | none |
| **Compose** existing parts | the need is an arrangement for one business object | the pieces have to share state or one keyboard order: then it is a part | the product keeps it |
| **Extend** | same purpose; the default stays; others can use it; it can be said in one line without a product's name | the new behaviour contradicts the old, or a property would only be true for one user | every user reads one more choice |
| **New** | another purpose, behaviour or role for screen readers | it differs in look only | design, code, accessibility, documentation, for ever |
| **Replace** | the old one cannot be repaired within its contract | it is only unfashionable | both exist until the last use is gone |
| **Fork** | law, contract, a sale or a deadline parts the ways, and somebody answers for the copy | "the core team is slow": then that is the problem | repairs and themes no longer arrive, those for accessibility neither |

**Three tests between extend and new:** would a change to one always be right for the other? · can the name stay? · does the existing text "when to use" still hold? Three yes: extend. One no: new, perhaps sharing base parts beneath.

**A fork has an end or an owner.** Write: from which version, why, what is changed, who brings repairs over, on what day it is looked at again. Without that it is not a fork but a loss.

## 3. Special, or for all?
| Points to shared | Points to special |
|---|---|
| the need can be said without the product's words | it names an object only this product has |
| other teams have built it, or have it on their plans | "others will surely want it" |
| it would change for the same reasons everywhere | it changes with this product's business |
| wrong use costs people money or privacy, or shuts them out | |

**How many uses?** Variant or new value of a property: two places, or a reason. New shared component: three, or a reason. **Both are signs, not laws.** They protect from guessing at a shared form too early. Do not wait when it is hard to get right and harmful when wrong (date entry, consent, payment, an overlay), when law or platform requires it everywhere, or when others would be built on it. Even three are **not enough** when they are alike by chance or belong to one team and one plan.

Undecided: build it in the product, from tokens and with the names a shared part would have; register it; look again when a second one turns up. That is a decision, not a refusal.

## 4. A proposal: yes, not yet, no
| Has to be there | |
|---|---|
| Useful | the need with real cases, more than the asking team or a reason from part 3 |
| Unique | what was tried from the system and where it fails; better than what it would replace, and by what |
| Usable | accessible as agreed, and tried with people, some with disabilities; or said openly that it was not, and it starts as `experimental` |
| Consistent | made of existing tokens and parts; same words for the same thing |
| Versatile | holds with other content, languages, widths, themes than the first case |
| Carried | who keeps it in design and in code, after the first team has moved on |

- **Yes:** what, from whom, in which release, with which status.
- **Not yet:** the one thing that is missing, and what the team does until then.
- **No,** with a reason that helps: exists already (show it filled in) · solves it at the wrong level (needs a token, content, a pattern) · would let users do something harmful · costs more than the need. A no names the way that is open.

Say no **to the form, not to the need.** The same need refused twice and built by hand twice was judged wrongly.

**Two teams want opposite things** of one part: first look for the hidden difference (rare or daily use, touch or mouse, few or thousands). If it is real, it is a property or two parts, with "when which". If it is taste, the evidence decides, else the owner. A property added only to keep both quiet makes everybody else choose.

**Same behaviours, only the default is in dispute:** the property exists once. The core keeps the default that fails more gently (loses nothing, hides nothing); the other product sets its own in **one** place, a thin recipe or its configuration, not on every use. No default is harmless: make the property required. Changing the default of the core is a breaking change, also when most would like it.

## 5. Out again
A part is a candidate for retiring when its purpose is gone, another does it better, or nobody can keep it. Little use alone is no reason: a part for a rare, serious case is used rarely. The way: `living-system.md` of `xnm-design-system-governance`.

## Good when
The need stands there without a component's name · the ways that were refused have a reason · the cost for those who did not ask is said · somebody can come back in a year and see why.

**Example (invented).** Support wants a select with search, 4,000 customers. The shared `Select` holds up to about 50 fixed choices. Extend with `searchable`? Keys change (typing filters instead of jumping), data load late, "nothing found" appears, and "when to use" no longer holds: **new part** `Combobox`, sharing the list and overlay beneath. Only support needs it now, but keyboard and announcements are hard to get right: not left to the product, built together as `experimental`. Refused: `Select searchable`, since twelve teams would inherit late loading.

Sources, read on 31 December 2026: useful, unique, usable, consistent, versatile: [GOV.UK Design System, contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria). Parts, recipes, one-offs and who carries them: [Brad Frost](https://bradfrost.com/blog/post/a-design-system-governance-process/). "Carried", the tests and the number of uses: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
