# People in the loop: approving, watching, taking over

Read when a person checks, approves or takes over what an AI does. How much the agent does by itself: `agents.md`. Whether a law asks for human oversight, and for which uses: the legal and industry packs, and counsel.

**Contents:** Does a person help here? · Where the person stands · A yes that is a check · When a yes is not enough · Handing over to a person · The work of those who check · Does it work? · Hand over · Sources

## Does a person help here?
"A human checks it" is a claim about people. It holds only if that person has all five: **time** before the harm, **what is needed to judge**, the **knowledge**, the **right to say no** without a disadvantage, and **another way** when they do. One is missing: design it in, or use a technical limit, a smaller reach, or leave the act out. Attention does not come from an order: people overlook the mistakes of a system that is mostly right, and neither practice nor instructions reliably prevent it (*Sources* 1).

## Where the person stands
| Place | Fits | Fails when |
|---|---|---|
| **before** the act: approves | few, weighty, hard to undo | there are many and nearly all are right |
| **during**: watches, steers | the person is there anyway and mistakes show at once | watching is the only task |
| **after**: looks through, corrects | undoable, frequent | the harm is done or nobody looks |
| **above**: sets rules, sees patterns | large numbers | single severe cases vanish in the average |

Usually a mix: limits for all, a yes for the weighty few, samples for the rest. Doubtful, new and unusual cases go up; so does **a random share of those that look fine**, else nobody learns what is missed.

## A yes that is a check
In one maker's coding tool 93 % of the requests were approved (2). That alone does not prove carelessness; the proposals may be good. But the tenth yes in a row is no longer a decision. So first **fewer requests** (other mode, limits, bundles), then better ones.

What the request shows, in this order:
1. **The act itself**, not a description of it: verb, object, recipient, amount, the real text. "Send the reminder to 214 customers", not "Continue with step 4".
2. **What is unusual**: new recipient, higher than normal, an assumption, something that could not be read. Nothing unusual: say that nothing was *found*, not that all is fine.
3. **What it rests on**, one step away: the passage, the rule, who asked. An instruction that comes from a mail or a page is shown as such.
4. **The way back**: until when, or none.

| Choice | |
|---|---|
| yes | named after the act ("Send 214 reminders"), not chosen beforehand |
| change | the amount or text in place |
| **differently** | in words; the agent goes on from there |
| no | what then happens to the rest |
| later | how long it waits |

"Differently" is no extra. When programmers refused and wrote why, 64 % wanted another way and 5 % named a danger; most said something the agent had not been told (3). A window with only yes and no loses that.

- **A yes holds for exactly what was shown.** Content, recipient or amount changes: ask again. It is used once.
- **Bundles** hold only like things, with total and exceptions; the weighty ones stand outside. "Approve all 40" must not carry one that is different.
- "Always allow" is a rule with a limit (`agents.md`), never a second button of the same weight.
- The same on the phone: what is needed to judge fits there, or it says "open on a larger screen".

## When a yes is not enough
For decisions about people, large sums, or what cannot be put right, take **one**, where it matters:

| Means | Price |
|---|---|
| the person judges first, then sees the AI's view | time |
| the person marks the reason or the passage that decides it | effort; becomes a ritual if frequent |
| the AI names what speaks against its proposal | text |
| a second person, who does not see the first one's answer | staff, delay |
| a wait before it takes hold, with taking back | speed |

The first was studied, together with waiting for the AI's view and having to call for it: people followed wrong advice less than with explanations alone, and what helped most was liked least (4). The others are practice. An explanation is not a check: it can convince of something wrong.

## Handing over to a person
**When:** the person asks for it (always, at once) · outside the task · twice not understood · rights, health, money in dispute · distress · the agent cannot tell whether something worked.

| Who | Gets |
|---|---|
| **takes over** | who and what about · what is wanted · what was done and has already taken effect · what was promised · why it comes now · what is open. Short, marked as written by AI, the original one step away |
| **was talking to the agent** | that a person comes, when, by which way, whether waiting here is needed; nothing has to be told twice |

Nobody there: say so with a time, keep everything, offer another way; no agent that pretends to be a person. During the handover it is clear who acts, and the agent does nothing more in the matter. Giving back: what the person decided counts, and the agent says from where it goes on. A reason for coming that returns often is work for the design of the agent.

## The work of those who check
A queue by harm and deadline, not by arrival. How many can one person judge *carefully* in an hour? Measure it; more cases than that means fewer requests, not faster clicks. Whoever checks sees what became of their decisions. They do some cases without AI, so that they can still judge. No figure rewards a quick yes. A decision that was only waved through is not recorded as "decided by a person".

## Does it work?
| Measure | With |
|---|---|
| **wrong proposals that were stopped**, from cases with a known mistake put in, on a test system and with the knowledge of those who take part | right ones that were refused |
| changed, refused, "differently" | what was meant |
| time to decide | time it takes just to read it |
| taken back later, complaints | how soon it was noticed |
| waiting for a person; expired | |

No fixed target from an article: published ones (such as 5 to 15 % handed over) are the author's orientation, not a finding. Set your own from the harm of a miss.

**Try it with people** (`xnm-usability-test-plan`): a right proposal, one that is wrong but plausible, one with something missing, an instruction hidden in a file, stop halfway, return the next day, nobody answers, partly failed. Ask afterwards: what has just happened, what can still be undone, who decided?

## Hand over
Each point where a person comes in: place · trigger · who, with which knowledge and right · what is shown · choices · how long it waits, then what · what is recorded. The package of the handover, field by field. Measures, with who looks at them and what then changes.

## Sources
Read in December 2026. What has no number is professional judgement: say so if asked.
1. Parasuraman and Manzey 2010, Complacency and Bias in Human Use of Automation, a review; from before language models. https://doi.org/10.1177/0018720810376055
2. Anthropic 2026, on the automatic mode of its coding tool; the maker's own figure. https://anthropic.com/engineering/claude-code-auto-mode
3. Chen, Zhu and Zheng 2026: 437 written refusals of programmers, observed, preprint. https://arxiv.org/abs/2612.36092
4. Buçinca and others 2021, To Trust or to Think, 199 people. https://arxiv.org/abs/2102.09692
5. Patterns in use, with the targets named above: Yocco 2026, Smashing Magazine. https://smashingmagazine.com/2026/02/designing-agentic-ai-practical-ux-patterns/

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
