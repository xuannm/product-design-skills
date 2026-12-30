# From an outcome to the next thing to find out

Read with `xnm-discovery-plan` when somebody asks what to research next, when several needs and ideas compete, or for an opportunity solution tree. The tree is the one of Teresa Torres; the order of what to find out next is ours.

## The tree
| Level | Is | Is not | Comes from |
|---|---|---|---|
| **Outcome** (one) | something people do or feel in the product that the team can move: "more visits end with the tool in hand" | income or churn, too far away; the use of one feature, too narrow | the strategy; from a business goal to it: `xnm-ux-metrics-heart` |
| **Opportunity** | a need, a difficulty or a wish, in the words of the people: "I cannot be sure that the tool is there" | a feature. Test: is there more than one way to meet it? | stories about real cases. Tickets and data say where to ask |
| **Solution** | one way to meet this opportunity | an answer to the whole tree | `xnm-ideation` |
| **Assumption** | what has to be true for the solution to work, as a sentence that can be wrong: "volunteers note every return on the same day" | "users will like it" | see below |
| **Test** | the smallest look that can show the assumption wrong | a test of the whole idea | the method that fits: `method-choice.md` |

Needs that already have an ID (`ND-`) stand on the level of opportunities and keep it; they are not written again as `OP-`.

A child is a part of its parent: whoever solves it has solved a piece of the one above. Opportunities on one level do not overlap; the steps of what people go through are a good first level. Two parents fit: the wording is too wide.

## Build it from what is there
1. Take the outcome. Several: ask which one counts now, one tree for each. None: propose one from the material, marked as assumed.
2. Take opportunities from insights and needs that exist, with their IDs. Do not think any up: a branch nobody spoke about is an empty place and gets a question, not a text. **Three or four stories are enough for a rough first tree;** it changes with each further one.
3. Choose **one** opportunity to work on: how many have it and how often, how much it matters to them and how badly it is met today, what it means for the position and the aims of the business. Effort does not count yet. Side by side and in words; a rank with numbers: `xnm-prioritization`.
4. Look for about three solutions for this one, not for the others. "Is this idea good?" has no answer by itself; "which of these three?" has.
5. For each solution write the assumptions. Go through its steps and ask at each: do they **want** it, can they **use** it, can we **build** and run it, does it **pay**, could it **harm** somebody? Then imagine that it failed, and say why.

Existing requirements and features may be hung in afterwards. What finds no place serves another outcome or none, and that is worth saying.

## What to find out next
Not the longest list of questions but the place where an answer changes most. In this order:

| | Place in the tree | Why first | Smallest look |
|---|---|---|---|
| 1 | an assumption on which the chosen solution falls, or which could harm somebody, and nobody has looked | everything built on it would be lost | often an hour with what exists: data, tickets, a call; then a small prototype task, one question at the right moment, a trial by engineering |
| 2 | an opportunity without evidence, or from one voice, that much hangs on | perhaps the wrong problem | stories from three or four people who had the case lately |
| 3 | only one solution, or a solution whose assumptions nobody has named | nothing to compare, risk not seen | think, not research |
| 4 | an assumption nobody knows the weight of | | ask: what happens if this is wrong? |
| – | what is known well enough, or would change nothing | | leave it, and say so |

- **Say before looking what counts as yes**, such as "at least 7 of 10 lists complete the same day", and what is done in either case. If both lead to the same step, skip it.
- An assumption that several solutions share comes before one that only one has.
- A failed test ends an assumption, not the need. Change the solution or take the next.
- One look decides little that is costly. How sure it makes you: `xnm-research-review`.
- Then choose: go on with one, think of others, or take another opportunity. Stop looking when what remains is cheap to undo; the rest is learned with a prediction after the release (`prediction-and-result.md` in the references of `xnm-design-decision-record`).

## With files of the project
Kind `items` of `xnm-research-repository`: ID, type (outcome, opportunity, solution, assumption, test), statement, `Parent` (place in the tree), `Based on` (evidence, for opportunities), `Confidence`, `If wrong` (sinks it · hurts · little). `research_book.py tree <files>` prints the tree and the thin places in the order above; `--mermaid tree.md` draws it. It sees what is missing, not whether an opportunity is well worded or in the right place. IDs of the project stay; new ones `OC-`, `OP-`, `SO-`, `AS-`. Without files: an indented list in the answer.

## Answer
Asked what to research next: **one** thing, why this one, the smallest way, what counts as yes and what follows; then at most two that come after, and what need not be researched. The tree below, only the branch in question, the others by name. The whole tree when it is asked for.

**Example** (invented). "Find out first whether volunteers note returns on the same day (AS-01). The time stamp promises what the shelf holds; if the lists are filled in on Fridays, it makes things worse. An hour is enough: compare last week's list with the shelf. At least 9 of 10 right: try the time stamp with one shelf. Fewer: look at reserving (SO-02), which does not need it. You need not ask again whether people ring first; six of eight told you."
```
outcome      More visits end with the tool in hand
  opportunity  I cannot be sure that the tool is there   (IN-07, 6 of 8, moderate)
    solution     Show when a tool was last checked
      assumption   Volunteers note returns the same day   nobody has looked · sinks it   ← first
    solution     Reserve for two hours
      assumption   People come when they have reserved   nobody has looked · hurts
    solution     A photo of the shelf every morning
  opportunity  I do not know which tool I need   (one voice, P3)
```

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Outcome | "More revenue" · "80% use the filter" | "People find a tool that fits on the first visit" |
| Opportunity | "Add reminders" | "I forget when it has to be back" |
| Assumption | "Users want it" | "People who are late would have come if they had known the day" |
| Next research | "Interviews, a survey and a usability test" | "Look at last week's list. One hour" |
| Tree | forty boxes, filled in one afternoon by the team | six, each with an ID, and two empty places with a question |

## Where this comes from
Teresa Torres, producttalk.org: "Opportunity Solution Trees" (2023), "Assumption Testing" (2023), which names the five kinds of assumptions and uses the map of importance and evidence of David Bland, and "How Compare and Contrast Decisions Lead to Better Product Outcomes" (2017). She takes opportunities from interviews about real cases, works on one at a time and compares three solutions. The order of thin places, the words for "if wrong" and the link to a prediction are our own arrangement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
