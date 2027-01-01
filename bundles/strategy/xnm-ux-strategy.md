# xnm-ux-strategy

> Set or review the direction of a product and its experience: why it exists, which customers first, competitive advantage, value proposition, business model, pricing and unit economics, product-market fit, first customers and going to market, principles, and what not to do. Use for a product or UX strategy, positioning, market size and whether it is worth it, a choice between business directions, or when design work is a list of unrelated requests. Not for scheduling work (xnm-ux-roadmap), ranking items (xnm-prioritization), rivals' screens (xnm-design-benchmark-research) or finding out something nobody knows yet (xnm-discovery-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Strategy

Use when the team needs to say where the experience should be in one to three years and how it will get there. A strategy is a set of choices: what to focus on, and what not to do.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ux-strategy.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `plan`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## How much
| Asked | Answer |
|---|---|
| One question: which customers, what sets us apart, is this proposition good, does this idea fit the business, what to charge, do we have fit | That answer on one page, from the material, with what is not known. Read the reference for it |
| "What should we design and measure for this goal?" | One line from goal to measure: `metric-record.md` in the references of `xnm-ux-metrics-heart` |
| A strategy, or the review of one | The process below |

| Read | For |
|---|---|
| `references/market-and-position.md` | customer groups, size of a market, value proposition, position, what to take away, keep or add, opportunities |
| `references/advantage.md` | who earns in this field; whether a difference is an advantage rivals cannot or will not copy; what is given up; "disruptive" |
| `references/strategic-choice.md` | two or more directions; what would have to be true; evidence or assumption; what to test first, when to stop; attacking a strategy |
| `references/business-model.md` | who pays, decides and uses; plans, trials, platforms, organisations; choosing a model; whether an idea fits the business |
| `references/price-and-unit.md` | what one customer brings and costs, payback, price, what it is counted by, packages |
| `references/product-market-fit.md` | whether it fits, for whom, and what follows |
| `references/first-customers.md` | going to market: whom to win first, how to reach them, what brings the next one |

A strategy for the experience joins four things: how the business wants to win, a value others do not give, research that has tested it, and an experience that keeps the promise (after Levy, *UX Strategy*, O'Reilly 2015). Where one is missing, say which.

## Inputs
- The business strategy and goals, as written by the business.
- What is known about users: research, `xnm-persona-jtbd`, `xnm-journey-map-service-blueprint`.
- The current state: audit results, metrics, competitor picture (`xnm-design-benchmark-research`).
- Constraints: technology, budget, regulation, team.

## Process
1. **Diagnosis.** In one page: who the users are, what they are trying to do, where the experience fails them today, what competitors do, and what the business needs. Who pays, who decides and who uses are kept apart, and so are what people use today instead and what they would give up. Every statement cites its evidence or is marked as an assumption. What rivals do, an opinion inside the company or one voice is no finding about customers. It ends with **the one difficulty** the strategy answers, and why it is not solved yet.
2. **Vision.** A short description of the experience the product should offer, from the user's side, concrete enough to say no to things. Test it: could a competitor claim the same sentence? Does it rule anything out?
3. **Goals and measures.** Three to five goals that connect user outcomes to business outcomes, each with a measure and a target (`xnm-ux-metrics-heart`).
4. **Principles.** Three to seven guiding principles that settle real trade-offs ("clarity over density"), each with an example of a decision it decides and what it costs. Test: could a sensible team choose the opposite? If not, it is no principle.
5. **Focus areas.** The few bets that will move the goals, each with the assumption that would sink it and how to find out; what is kept and protected; what is reduced or taken away; an explicit list of what will not be done. They help each other; two that work against each other are a fault. "Add nothing" and "leave it as it is" are valid results.
6. **Plan.** Hand the focus areas to `xnm-ux-roadmap`.
7. **Review points.** When the strategy is revisited and what evidence would change it.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Vision | "Be the easiest product to use." | "A team lead plans the week in ten minutes on a phone and trusts it on Wednesday." |
| Goal | "Improve usability." | "Half of new teams finish their first plan within a day (today: one in five)." |
| Principle | "Keep it simple." | "Speed for the weekly task over flexibility for the rare one", with a decision it settled |
| Focus | Eleven priorities | Three bets, and a written list of what will not be done this year |
| Evidence | "Users want…" | "In 9 of 12 interviews…; analytics for March show…"; the rest marked as assumed |

## Review checklist
| Code | Check |
|---|---|
| STR-01 | The diagnosis rests on evidence, with sources |
| STR-02 | The vision is specific to this product and excludes something |
| STR-03 | Each goal has a measure, a baseline or a plan to get one, and a target |
| STR-04 | Each goal traces to a business goal as the business wrote it |
| STR-05 | The strategy says what will not be done |
| STR-06 | Principles decide trade-offs; none is a platitude ("easy to use") |
| STR-07 | It fits the organisation's capacity and constraints |
| STR-08 | Payer, decider and user are told apart, and the one on whom the others' value hangs is served |
| STR-09 | No figure about market, revenue, cost or conversion without source; a calculated one shows its formula and its assumptions |
| STR-10 | A gap among rivals is called a need only with findings about people |
| STR-11 | Where goals pull apart, one goes first and the price is said |
| STR-12 | An advantage names the group it is worth something to and why rivals cannot or will not copy it; otherwise it is called a head start or a property |
| STR-13 | A costly choice was made between real possibilities; what would have to be true is listed as shown, signs, assumed or contradicted, and the one that brings it down is looked at first, with "holds if" and "stop if" set before |
| STR-14 | The strategy answers a named difficulty; a target is not passed off as the way |
| STR-15 | What a customer brings is counted after what one more costs, by group, and with those who leave; no lifetime beyond what was observed without saying so |
| STR-16 | Fit is claimed for a named group and rests on acts, not on sign-ups or praise |

## Output
**Asked for in Figma, as slides or PDF:** 10 to 15 pages, each with one statement and its picture: the ask, why customers leave, where we stand, what we give up, principles as trade-offs, goal to work, journey, do and leave, from today to the target. Rules, an example and the script: `document-pages.md` in the references of `xnm-figma-production`. As text, short:
```
# UX strategy – <product> – <period>
## Diagnosis (with evidence): who, need, what they use today, business · the one difficulty
## Value proposition and position · advantage, and what is given up for it · what is protected
## Vision
## Goals, measures and targets
## Principles, each with an example decision
## Focus areas · Not doing
## Risks and assumptions · what to find out first
## Review date and what would change the strategy
```

---

## File: `references/advantage.md`

# Is the field worth it, and what keeps others from doing the same?

Read for: should we go into this market, what is our competitive advantage, can a rival copy it, what do we give up, is this disruptive. Size and customer groups: `market-and-position.md`. What rivals offer today: `xnm-design-benchmark-research`. Take the section that is asked for.

## 1. Who keeps the money in this field?
Size and growth say how much is bought, not who earns by it. Say first what the field is: which offer, in which place, for whom; two fields with different rivals or buyers are looked at apart. Then five questions (Porter):

| Force | Strong when | Look for |
|---|---|---|
| Rivals among themselves | offers are alike, fixed costs high, leaving is hard | price wars, everybody's list of functions the same |
| Newcomers | little money, knowledge or permission is needed, customers change easily | how many started lately, what it took them |
| Substitutes | another way does the task well enough | what people use today, doing without included |
| Buyers | few and large, can compare, can do it themselves | who sets the terms, discounts, tenders |
| Suppliers and platforms | few, and we cannot leave | stores, data sources, model providers, their share and their right to change terms |

- **Growth, technology, the state and products that go with ours are no forces of their own.** Ask which of the five each one changes, and in which direction. A growing field with free entry can earn nobody anything.
- Judge over several years, not from one good one, and say what is shifting.
- Result in words: which one or two forces decide, for which group, with source; what we could do about them; what is not known. No points, no average.
- A good field is good for everybody in it. It is good **for us** only with section 2.

## 2. Is it an advantage, or only a difference?
Go down the line and stop at the first "no". The place where it stops is the finding.

1. **Different** from what these customers would really use otherwise?
2. **Worth something** to a group that can be named: they choose it, stay or pay for it?
3. **Seen in money:** can we ask more, or does it cost us less than others?
4. **Out of reach:** rivals **cannot** do the same, or **will not**, because they would lose something they value (margin, channel, partners, present customers)?
5. **Lasting:** what would end it, and what do we do every year to keep it?

"No" at 1: the same as others. At 2: a property. At 3: liked, and does not carry itself yet. At 4: a **head start**; say how long it may last and what is to be built in that time. "They have not done it" is no answer to 4.

What would hold a rival back? Look where it is said to lie; the place also says what has to be cared for.

| It lies | Claimed | Holds when | Often taken for it |
|---|---|---|---|
| **with the customers** | the name | people pay more, or decide faster, for the same thing | being known |
| | the cost of changing | customers would lose something of worth they built up here | obstacles to leaving. These are no advantage but a fault (`xnm-persuasive-design-review`) |
| | the network | each user makes it better **for the others**; say in which circle (city, team, trade) | many users |
| **with us** | something only we have | right, data, place, licence; others cannot get it, and its price does not eat the gain | data nobody has shown a use for; people who can leave |
| | a way of doing things | grown over years; others know of it and still cannot do it | "we are efficient" |
| | many choices that need each other | copying one brings nothing, copying all means giving up one's own way | a list of functions |
| | size | the cost of one more falls with it, and a rival would lose money catching up | being large |
| **with the rival** | harm to their own business | copying costs them present income | a rival who is slow |

- **Better at the same thing** (faster, fewer errors, easier) is necessary and gets copied. Good design lasts as an advantage where it rests on something rivals would have to give up: no advertising, one kind of customer, a process behind it.
- "First", "AI", "better experience", "our team" stop at 4 until somebody shows why others cannot or will not.
- **How sure:** shown (won and lost sales, a price that holds against a cheaper offer, a rival who tried and stopped) · plausible (the reasoning holds, nobody has looked) · claimed. Say which.
- **"No advantage yet" is an honest and frequent result.** Then: which one could grow out of what is there, what has to happen first, what earns the time.

## 3. What is given up
Without a price it is no choice, and nothing keeps rivals out. A trade-off is real because two ways need different equipment or skills, because one name cannot stand for both, or because the organisation cannot steer both (Porter).

Write it so: "We give up **<what, whose income or wish>** to be **<what>** for **<whom>**. **<Rival>** cannot follow without **<their loss>**. We would change our minds if **<sign>**."

- Would a sensible rival choose the opposite? If nobody would, it is a virtue, not a choice.
- **Both at once** ("simple for beginners and complete for experts", "cheapest and with personal service"): name the screen, the process or the cost where they collide, and who wins there.
- **Growth wears advantages away:** a new group, function or market is taken in when the same way of working serves it too. If it needs another one: a separate offer, or no.
- Legal duties, safety, privacy and access are not among the things that are given up.

## 4. "Disruptive"?
The word (Christensen) means one path, not "new" or "successful": it starts with people served too much and too dearly, or with those who had nothing; it is at first worse by the usual measure, and enough for them; those on top have good reasons to look away; it gets better until their customers come too. If one is missing, it is an improvement in the old game, and the strong ones will answer: plan for that (step 5 in `strategic-choice.md`). The theory warns, it does not forecast: asked about 77 cases that were quoted for it, experts found all its elements in 7.

**Sources:** five forces and what is none: Michael E. Porter with Jan W. Rivkin, "Understanding Industry Structure" (Harvard Business School, note 9-707-493, 2007). Better at the same against another position, trade-offs, choices that fit, the growth trap: Porter, "What Is Strategy?" (Harvard Business Review, 1996). Cannot or will not: Roger L. Martin, "How to Ace the Can't/Won't Test". That an advantage needs a gain and a barrier, and most of the kinds in the table: Hamilton Helmer, *7 Powers* (2016); wording and order by where it lies are ours. Disruption: Christensen, Raynor and McDonald, "What Is Disruptive Innovation?" (Harvard Business Review, 2015); 7 of 77: King and Baatartogtokh, "How Useful Is the Theory of Disruptive Innovation?" (MIT Sloan Management Review, 2015). The five questions in a line, the kinds of "no" and how sure are our arrangement.

---

## File: `references/business-model.md`

# What the business model does to the experience

Read when somebody asks who pays, which plan to offer, or whether an idea fits the business. Take the lines that hold here; do not fill in a canvas nobody asked for.

## Who is who
One person may hold several roles, or each role another person. Write down for each: what they want, what they see of the product, what makes them stop.

| Role | Asks | Forgotten when |
|---|---|---|
| Pays, renews | is it worth the money, can I show it | only the daily user is looked at |
| Decides or influences | is it safe, does it fit what we have | the trial is made for one person |
| Uses it daily | does it help me now | the buyer's list of functions decides |
| Sets it up, administers | how much work do I get | there is no way to do it for many at once |
| Is touched without having chosen it | why me, what is kept about me | nobody asked them |

**Who has to act so that the others get value?** If one group enters what the others read, that group is the bottleneck, whatever the ratings of the others say.

## What each model asks of the design
| Model | Design for | Look out for |
|---|---|---|
| one purchase | the decision, the first use, help years later | nothing pays for service afterwards: say how long it lasts |
| subscription | value in every period; pause, change, leave as easily as join | people who pay and do not use it are no success |
| free plan with a paid one | value before the limit; the limit is seen before it is met | what a free user costs, who moves down from paying |
| trial by time or by result | the first result inside the trial | a trial that ends before the task comes round once |
| marketplace, platform | both sides; which side is scarce | trust, disputes, what happens before there is enough of both |
| sold to organisations | roles, rights, many accounts, export, proof for the buyer | users never see who bought it, or why |
| sold through others to people | whose customer is it, whose name, who helps | two parties ask the same person the same thing |
| internal tool | time in the task, errors, training | "they have to use it" hides the cost |
| device with software | setting up, offline, shared use, handing on, the end of support | the app lives shorter than the thing |
| public service | everybody has to be able to, other ways beside it | no choice of customers: nobody may be left out |

Two questions that change much: **own or shared** (on a shared or rented thing: no accounts by default, nothing left behind for the next person) and **often or once a year** (what comes once a year is not learned: it has to explain itself every time).

## Choosing or changing the model
1. The value stays, the model varies: write two or three that would carry the same value, each in one line: who gets the value · who pays, for what, how often · how they hear of it and get it · what we must have and do · what costs most.
2. Do the parts carry each other? A low price with sale in person, a free plan with costly service, income from advertising with a promise of calm: name the pair that fights.
3. What does this model reward **us** for? If we earn more when people get less (forgotten subscriptions, more time spent, more errors), it will show in the design sooner or later.
4. Which part, if wrong, brings it down: that they want it, that we can do it, or that it pays? Check in this order unless another one is plainly the weakest (`strategic-choice.md`).
5. Changing a running one: who loses, what was promised to them, can both run side by side, and does the new one eat the old? If it does, better we than a rival, but say how much.

## Checking an idea against the business
1. What has to be done for it every day, by whom? (support, content, checking, delivery)
2. What does one more user cost, and what does one more bring? Unknown is a fine answer; a guess is not. Reckoning it, and prices: `price-and-unit.md`.
3. On whom does it hang? (a partner, a store, a data source) What if they change the terms?
4. Who earns less by it, inside or outside?

**Figures.** Revenue, cost, numbers of customers and shares that pay come from the user, with their date. What is missing is named with the question that would find it. A "usual" rate from other companies is not put in its place, not even as an example that looks like a forecast. "Does it pay?" without these figures is answered with: what it hangs on, how to find out, the smallest step that shows it.

A rival doing the same shows that they decided so. It does not show that it pays them.

---

## File: `references/first-customers.md`

# The first customers, and how to reach them

Read for going to market: whom to win first, how, and what makes one customer bring the next. It ends before campaigns, media plans and sales scripts. What the product stands for: `market-and-position.md`. Whether it is time to grow: `product-market-fit.md`.

## Whom first
Choose **one group narrow enough that its members know of each other,** not the largest. Two or three candidates side by side, with evidence or "assumed" in each cell:

| Ask | Falls out when |
|---|---|
| Have they a reason to act **now**? | it would be nice, some day |
| Can we solve the **whole** task soon, with what others must add? | half of it stays with them |
| Who decides and pays, and do we get to them? | nobody can name the person |
| What do they use today, and does that let them go? | nobody has beaten it for them |
| Do they talk to each other, and would one be a reference for the next? | each has to be won from the start |
| What comes after them: which neighbour has the same task? | a dead end, however nice |

A "no" to one of the first four is not made up for by the rest. Say who is **not** served now, and what is answered when they ask. The first who take everything new are easily won and are no proof for the careful ones.

## How
1. **Where are they already** when the difficulty strikes: a place, a tool, a person they ask? Start there. One or two ways, not eight.
2. **Does the way fit the price?** A visit by a person does not pay for a small sum; a large purchase with several deciders does not happen by a button. Contribution and payback: `price-and-unit.md`.
3. **The first ones by hand:** fetch them one by one, set it up with them, watch. It does not scale and is meant to teach. Note what was done by hand, or the result is taken for the product's.
4. **What has to be there on the day:** page that says the one thing, first use (`xnm-onboarding-design`), price, help, the way out, somebody who answers. Missing: smaller start.
5. **Say beforehand** what is seen by when if it works, what means stop, and what must not get worse.

## What brings the next one
Is there a circle: somebody uses it → by that something arises (an invitation, a shared result, a page that is found, money for the next step) → which brings somebody new who uses it too? Write it with the figure at each arrow, or "not known". **Look for the weakest arrow.** Most products have none at first; then growth is bought or worked for, and that is said. A circle is honest when the one who shares gains by it and the one who receives has asked or can refuse; no address books, no messages in somebody's name (`xnm-persuasive-design-review`).

## Answer
Whom first and why, whom not · what they hear in one sentence · the one or two ways · what is done by hand · signs, stop, date · the assumption that brings it down and its test. No figures about reach, share or cost of winning without a source.

**Sources:** one narrow group first, reason to act, the whole task, the next group: Geoffrey Moore, *Crossing the Chasm*; his checklist also judges competition, partners, ways of selling and price. By hand first: Paul Graham, "Do Things that Don't Scale" (2013). Circles: Balfour, Winters, Kwok and Chen, "Growth Loops are the New Funnels" (Reforge). The limits and the order are ours.

---

## File: `references/market-and-position.md`

# Market, position, being different

Read for: where is the opportunity, which customers first, how big is the market, how do we stand out, is this value proposition any good. Studies to find it out: `market-studies.md` in the references of `xnm-discovery-plan`. Looking at products of others: `xnm-design-benchmark-research`.

## Customers in groups
A group is worth having when it would get **another design, another message or another way to reach it**. Divide by what people try to do, how often, in which situation, and what they use today. Age, sex and income describe; they seldom divide. Test: put two people of one group side by side. Would the same screen serve both?

| Look for | Sign |
|---|---|
| underserved | they build their own way round, or give up, and have a reason to care |
| already served | small complaints, no wish to change |
| not yet a user | does without, by another means or not at all: ask what that costs them |

Which first: how heavy the difficulty is · whether we can solve it better than what they use now · whether we can reach them · what they bring. A small group is kept when the harm to it is heavy (access, safety, money).

**What holds people where they are** is part of the market: data and habits they would lose, others who would have to come along, contracts, fear of the change. A better product that ignores these loses to "nothing".

## How large is it?
Three numbers, each narrower: everybody with the task (TAM), those this product and its limits can serve (SAM), those that can be won in a stated time with stated means (SOM). Build them from below: number of people or firms × share with the task × share that could pay × price × times a year.

| Input | Value | Kind | Source, date, what if it is half |
|---|---|---|---|

Kind is **found** (source named), **calculated** (formula shown) or **assumed**. One assumed factor makes the result an assumption. Missing inputs stay as letters in the formula, with where they could be found; an invented number is worse on a slide than a gap. A pilot of a few dozen people carries no share of a market. Large is not yet worth it: who keeps the money in this field, `advantage.md`.

## Is the value proposition any good?
Say it in one line: for **whom**, in which **situation**, **what becomes better**, against **what they do today**, and **why one should believe it**. Then:
- Could a rival say the same sentence? Then it says nothing.
- Is it an outcome of the person or a property of the product ("smart", "integrated")?
- Which word is not proven? Numbers of customers, awards, "number one" have to be true.
- Does the product keep it in the first use? (`xnm-onboarding-design`)
- Which part rests on people's own words, which on our wish? Shown is a value only by acts: `product-market-fit.md` for a product in use, `concept-test.md` in the references of `xnm-discovery-plan` before.

## Standing somewhere
A place in people's minds rests on what they compare and choose by. Four decisions, and what each needs first:

| To decide | Needs | Take care |
|---|---|---|
| **Against what do we stand?** | what they would use if we did not exist, as they weigh it: doing nothing and a spreadsheet included | not firms that only we think of |
| **What do we promise?** | what we have and these have not, as facts, not praise; then what each of them makes possible, with proof | several that lead to the same value are one promise |
| **Whom do we speak to first?** | who cares about this promise much more than others | by what can one recognise them beforehand? |
| **What do we call ourselves?** | the three above | the category brings expectations, rivals and a price with it. A known one, or a corner of it, is understood at once; a new one has to be explained first, which takes time and money |

Beginning with the name or the slogan is the usual fault: it rests on the other three (the thought is April Dunford's, "A Quickstart Guide to Positioning"). When one changes, look again at those that need it. Whether rivals can take the place: `advantage.md`.

Before a map: do customers choose by these two things? A map is drawn only with a value for each product **measured or judged in the same way**, source beside it. Without values the axis stays open and the way to fill it is named. Own users' praise does not place us against others.

## What to do otherwise
Take the list of what everybody in this field offers and ask of each: **take away · reduce · make better · keep as it is · add**. (The questions eliminate, reduce, raise, create come from Kim and Mauborgne, Blue Ocean Strategy; "keep" is added here, because what already works is easily lost.) At least one line under "take away" or "reduce", or the plan only grows.

- **Protect first.** What do customers praise, what do nearly all use? A rival's strength is worth copying only if our people have that task.
- **Little used** can mean not wanted, not found, or needed by few who bring much. Look at who, how often and what they bring, before it goes. First hide it for new customers, then remove.
- **A convention of the field** is kept where people have learned it, and questioned where it serves the maker.
- **Another field** with the same difficulty gives a principle, not a screen.

## An opportunity has six fields
| Field | Holds |
|---|---|
| Seen at others | what, where, date |
| Known about people | finding with its source, or "nothing yet" |
| Assumed about the business | who pays, what it brings |
| Our bet | "For … when …, if we …, then …, because …" |
| Hangs on | technology, partner, law, people |
| To find out first | the assumption that would sink it, the cheapest honest test |

**Nobody offers it** may mean: nobody wants it, it was tried, it is not allowed, it costs too much, or nobody has seen it. It is never a proof of need. What rivals did, an article, a manager's workshop and one customer's sentence are four kinds of weak; together they are still not "customers want".

---

## File: `references/price-and-unit.md`

# What one customer brings, and what to charge

Read for unit economics, "does it pay per customer", pricing, plans and packages. All figures come from the user, with date; a missing one stays a letter with the question that finds it. The look of a page with plans: `xnm-conversion-review`. Counting who stays: `xnm-behavior-analytics-review`. Finance confirms the result.

## 1. What one brings
**Which one?** customer, order, seat, device, visit: the one that is won and that costs. Then for each customer group and each way of winning them apart; an average hides the group that loses money.

| Figure | Is | Usual fault |
|---|---|---|
| Income of one | what is really paid: after discounts, refunds, tax, the share of store or partner | the list price |
| Cost of one more | everything that rises with it: payment, delivery, hosting, model calls, support, returns | "software costs nothing" |
| **Contribution** | income minus cost of one more, per month or order | income taken for it |
| Cost of winning one | all of sales and marketing, wages too, ÷ new customers **won by it** | only the advertising; people who came by themselves counted in |
| **Payback** | cost of winning ÷ contribution per month | nobody leaves in the sum |
| Number needed | fixed costs ÷ contribution | forgotten altogether |

- **Contribution below zero is not healed by growth.** It is, only if a named cost falls with volume: say which, why, and from where on.
- **The next customer costs more than the average one,** because the easy ones come first. Before more is spent: what did the last ones cost?
- **What a customer brings over the years** is counted only as far as real groups have been followed; beyond that it is an assumption, with its horizon. "1 ÷ share that leaves" supposes that everybody leaves at the same rate for ever; in most groups many leave early and the rest stay. Rules such as "three times the cost of winning" are habit, no proof.
- **Few who use a lot:** where each use costs (model calls, delivery, support), look at the heaviest tenth under a flat price.
- **Which figure turns it?** Move one at a time to its bad end. Report the value at which it no longer pays: "holds while support stays below 4 a month".

**Example** (invented). Paid 17 a month, cost of one more 5: contribution 12. Winning one costs 90: 7.5 months on paper. Of 100 won in January there were, month by month, 100, 85, 76, 70, 66, 63, 61, 60, 60, 59, 59. Together they have brought 9,000 only in month 11. The gap is the early leaving; that is where to work, not at the advertising.

## 2. What to charge
1. **What would they do otherwise,** and what does that cost them, in money, time and trouble? Doing nothing counts.
2. **What is better with us, what is worse,** for this group, in their terms? Take off what the change itself costs them.
3. That gives the **ceiling** for this group; the cost of one more is the **floor**. Between them, leave the customer a reason to change. Cost plus a margin finds no price; the price of a rival is information, not an answer: their costs and aims are not known.
4. **By what is it counted?** Choose before the amount:

| By | Fits when | Trap |
|---|---|---|
| person | worth grows with each user | people share an account, or colleagues are left out |
| use | worth and cost rise with use | fear of the bill: show it as it grows, let them set a limit |
| result, share of a sale | the result can be counted and is ours | quarrel over whose it was |
| flat | few differences, a calm mind is worth something | the heavy users |
| thing, place | that is how the customer counts | many small ones |

   Good: it rises with what the customer gains, they can foresee and steer it, and it does not punish what we want them to do.
5. **Packages:** each for a group with another need, and one sentence for whom it is. What parts them is a **need** (approval, many places, volume), not an annoyance built in. What nearly all need is in every one; what few need much is an extra. Cannot say who takes the middle one? Then it is there for the table.
6. **Never sold as an extra:** safety, privacy, access for disabled people, taking out one's own data, leaving.
7. **A free plan has a job** (try, spread, fill the other side), a cost, and a limit that lies after the first value.

**Finding out**
| Way | Shows | Mind |
|---|---|---|
| what they pay now, lost and won offers, discounts given | real choices | only those who came |
| talk about the last purchase: who approved, from which budget, against what | how it is decided, words | not how many |
| "What would you pay?", steps of price, choice tasks (conjoint, with a specialist) | differences between groups and packages | too high: in 77 studies with consumer goods by about 21% on average, indirect ways more than direct ones. The spread is wide, so it is no figure to take off |
| four questions on too cheap and too dear | which prices seem odd | not how many buy |
| a real offer, new customers first | acts | needs numbers and time. Different prices for the same thing at the same time: law and trust first |

A discount that is needed to sell nearly every time is a finding about price, group or offer. **Raising a price:** who is touched, by how much, told how early, what they get, how they leave; count who left for some months. Prices set from personal data, changes of running contracts, reference prices: flag for legal review (`xnm-legal-pack`).

## Answer
Verdict (pays · pays on condition · does not · cannot be told), for which group; the calculation with formula and source of each figure; the figure that turns it; price, what it is counted by, packages with for whom; the assumption to test first and how. **Without figures:** the formula in letters, which one figure decides and where it stands in the user's own books. No example numbers in the user's case.

**Sources:** alternative first, then what is better, as the ground of a price: the school of value-based pricing (Thomas Nagle; Anderson and Narus). About 21%, and indirect ways higher: Schmidt and Bijmolt, "Accurately measuring willingness to pay for consumer goods: a meta-analysis of the hypothetical bias" (Journal of the Academy of Marketing Science, 2020). Doubts about lifetime value and its ratio, payback instead: Jason Cohen, longform.asmartbear.com/ltv. The tables, what is never an extra and the example are our own.

---

## File: `references/product-market-fit.md`

# Does it fit a market?

Read for "do we have product-market fit", "can we grow now", or why something liked does not carry itself. Counting who stays: `product-performance.md` in the references of `xnm-behavior-analytics-review`. This page puts the signs together and says what may be concluded.

**Fit is: one group that can be named, one need, and people who keep using it, pay for it (or whoever pays does) and bring others, without being pushed.** So the answer always says **for whom**. "We have fit" without a group is not an answer; for a second group or country the question starts again.

## Signs, and what they are mistaken for
| Sign | Strong when | Fooled by |
|---|---|---|
| They stay | the groups level off at their own rhythm, newer ones no worse | groups too young; use ordered by the employer; contracts that still run |
| They pay, and renew | full price, renewed at least once | pilots, large discounts, one big customer, grants |
| They bring others | new ones say who told them | a reward for inviting |
| They would miss it | they act when it fails or is taken away; they built their work round it | politeness |
| Real customers vouch for it | not friends, in real use, paid, tell others of their own accord. Cagan's measure: about six in one target market for business, ten to fifteen for consumers | logos on a page |
| It sells in the same way again | same group, same reason, without the founder | each sale a different promise |

**The question "How would you feel if you could no longer use it?"** (Sean Ellis; 40% "very disappointed") is one sign among these. It asks only those who are still there, and 40% comes from his experience with start-ups, no law. Ask people who have used it lately and more than once, show the number who answered and the range: 16 of 40 is 40%, and may be anything from 26 to 55. Better than the share is **who** says it and why.

**No signs of fit:** sign-ups, downloads, press, growth that stops with the advertising, a waiting list, praise in interviews, money from investors.

## What may be said
| Verdict | Needs |
|---|---|
| **Shown, for <group>** | staying **and** one more act that costs something (paying, renewing, bringing others), from two independent sources, and nothing strong against it |
| **Signs, for <group>** | one of them, or both with few people |
| **Not there** | enough time and people, and they leave |
| **Cannot be told** | too early, too few, mixed groups, or only words. Name what is missing and from when on it can be seen |

No score. Look for what speaks against it as hard as for what speaks for it: those who left, those who never came back, the group that is not in the table. And keep apart: **fit** (they want it and stay) and **pays** (`price-and-unit.md`). Loved and losing money on each one is not finished.

## What follows
| Seen | Then |
|---|---|
| a small group stays firmly, the others leave | build for that group and speak to it; what do they have in common that one can recognise beforehand? |
| many try, nobody stays | the need or the promise, before any screen; talk to those who left |
| they stay and do not pay | who has the gain, and who the money? the free plan; the price |
| they pay and do not use it | renewal is in danger: the daily user (`business-model.md`) |
| fit is shown and pays | now growth; watch that newer groups stay as well as earlier ones |
| fit in one group, wish for the next | a new choice (`strategic-choice.md`), not a roll-out |
| it was there and fades | what changed: the need, the alternative, or whom we let in |

**Before it is shown,** more advertising, more markets and more functions cover up what is missing. That is the advice to give even when nobody likes it.

**Other cases.** Rare need (once a year): first purchases, recommendations and coming back at the next occasion, not months. Two sides: each has its own answer, in one place first. Internal tool or public service: there is no market; ask whether the task gets done, by all who have it, and what they do beside it.

**Sources:** customers who vouch, and how many: Marty Cagan, "The Power of Reference Customers" (SVPG). The question and 40%: Sean Ellis, as told by Rahul Vohra, "How Superhuman Built an Engine to Find Product/Market Fit" (First Round Review), who also narrowed the group instead of asking everybody. The range for 16 of 40 is a Wilson interval, 95%. Verdicts and the table of what follows are our arrangement.

---

## File: `references/strategic-choice.md`

# Choosing a direction, and finding out whether it holds

Read when two or more directions compete, when a strategy is to be tested or attacked, or when much is staked on something nobody has checked. One solution for one need: `opportunity-tree.md` in the references of `xnm-discovery-plan`. One investment with its costs and benefits: `business-case.md` in the references of `xnm-requirements-analysis`.

## 1. The difficulty first
One or two sentences: **what stands in the way, and why it has not been solved yet**, with evidence. Of several, the one that can be moved and that loosens others. A strategy is an answer to it: a difficulty, one approach to it, actions that carry the approach (Rumelt).

| Sign of a weak one | Example | Repair |
|---|---|---|
| no difficulty named | "Become the leading platform" | ask what has kept us from it |
| a target instead of a way | "Grow 30%" | what do we do that others do not, so that it grows? |
| a wish list | 14 priorities, one for each department | which three need each other? |
| big words | "customer-centric ecosystem" | say it so that somebody could disagree |
| actions that work against each other | self-service for small firms, and a bonus only for large contracts | drop one, or change the approach |

## 2. Two to four real possibilities
Going on as now is one of them. Each in five lines: what we want to achieve · **where** (group, need, channel, place) · **how we win there** (`advantage.md`) · what we must be able to do · what we give up. They exclude each other; "A, but with more marketing" is no second one. Describe each so that its friends would sign it. Do not argue yet which is right.

## 3. What would have to be true?
For each possibility, not "is it true?" but "**what would have to be true for this to be a good choice?**" (Martin). Opponents help best here: what they doubt becomes a condition.

| About | For example |
|---|---|
| customers | this group has the need often enough, and values it above what they do today |
| those between us and them | store, partner, buyer let it through and earn by it |
| ourselves | we can build, run and staff it; at this price it brings more than it costs |
| rivals | they cannot or will not follow, or too late |
| law, harm | it is allowed, and nobody is hurt by it |

Strike out what would only be nice. If all the rest were true, would everybody choose it? If not, one is missing.

## 4. Evidence or assumption
| ID | Would have to be true | Status | Source, date, who | If wrong | Smallest test | Holds if | Who, until |
|---|---|---|---|---|---|---|---|

- **Status:** *shown* · *signs* · *assumed* · *contradicted*. A statement of the team, a plan, a market report by a seller and an answer of an AI are assumptions, whoever says them. Acts count more than words, words about the past more than plans: "What an answer proves" in `concept-test.md`, references of `xnm-discovery-plan`. How sure a finding is: `xnm-research-review`.
- A figure without source stays a letter or a blank. Never fill it with a usual value, also not "for illustration".
- **First the one that is least likely and brings the choice down.** One clear "no" there saves all the other tests.
- **"Holds if" is written before looking,** and by the one who doubts most: what would convince them? If no result could change the choice, do not test.
- The four risks of a product (Cagan) as a check for blank places: will they want it, can they use it, can we build it, does it work for the business (sales, cost, law, name). The one nobody in the room answers for is the one that is missing.
- **What cannot be known beforehand** (how a market will be in three years) is not proven by data about the past. Call it a bet: how much is lost if it fails, and what is seen first.

## 5. The other side moves too
For the possibility that leads: who loses by it? What is their cheapest answer (lower the price, give it away with something else, copy, block a channel, wait)? How soon? Does our choice still stand then? Then imagine that it failed after two years and write the three likeliest reasons; each becomes a line in the table or a sign to watch. With the team, or for a plan: `pre-mortem.md` in the references of `xnm-discovery-plan`.

## 6. Choose
- No totals. Side by side: which conditions hold, which are open, what is given up, what a mistake costs, whether one can go back.
- **Easy to undo:** choose soon and learn by doing. **Hard to undo** (a name, a price promise, moving customers, a long contract): the conditions that bring it down are shown first, or the step is made smaller.
- **Release in stages:** what is spent now, what must be seen by which day to go on, and **what makes us stop**, written while nobody is in love with it yet.
- Two are level: say so, and name the one fact that would part them.
- Then test the actions against each other: does each help another, does one undo another, which present work ends? If nothing ends, nothing was chosen, unless going on as now was the choice: then say which requests are refused.

The person with the authority decides; the choice is kept with `xnm-design-decision-record`.

## Answer
```
The choice, in two sentences: approach, and what we do not do
What stands in the way (evidence)
| Possibility | Where · how we win | What is given up | Conditions shown / open | A mistake costs |
What would have to be true: the three that decide, with status
First test: what, holds if, until when · stop if
Not known · who decides
```
**Example** (invented). "Serve small clinics only, and leave hospitals. It stands on three conditions: clinics choose without a tender (shown: 11 of 12 sales), the practice manager sets it up alone (signs: 3 of 5 did), and the maker of the billing software does not add it for nothing (assumed; this one brings it down). So first: ask two of its resellers what is announced, this week. Stop if it comes within a year. Given up: two hospital requests, about a fifth of enquiries."

**Sources:** difficulty, approach, coherent actions, and four of the signs: Richard Rumelt, "The perils of bad strategy" (McKinsey Quarterly, 2011). Possibilities, conditions, the least likely first, tests that convince the doubter: Lafley, Martin, Rivkin and Siggelkow, "Bringing Science to the Art of Strategy" (Harvard Business Review, 2012); where to play and how to win: Lafley and Martin, *Playing to Win* (2013). Four risks: Marty Cagan, "Product Risk Taxonomy" (SVPG, 2023). Looking back from an imagined failure: Gary Klein, "Performing a Project Premortem" (Harvard Business Review, 2007). The status words, the table and the stages are our arrangement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
