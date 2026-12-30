# Opportunity score: which needs are important and badly served

Read with `xnm-persona-jtbd` when needs have to be ranked with numbers from many people (Tony Ulwick, Outcome-Driven Innovation). It needs a survey. With only a handful of interviews, rank by judgement and call it that; **never make up importance or satisfaction figures**.

## 1. Outcomes, not features
First find the steps of the job in interviews or by watching, then write for each step what people measure success by:

**direction + what is measured + object + situation**, for example "**Minimise** the **time it takes** to **see who is free** when **a colleague calls in sick**".

| Weak | Why | Better |
|---|---|---|
| "A calendar with filters" | A solution | "Minimise the time it takes to find a free slot that suits three people" |
| "Easy planning" | Nobody can say when it is reached | "Minimise the number of changes needed after the plan is sent out" |
| "Find and book quickly and without errors" | Three in one | Three outcomes |

An outcome names no product, would still hold in ten years, and comes from what people said or did, with its source.

## 2. The survey
Two questions for each outcome, to people who have done this job lately:
- "How **important** is it to you to …?" from 1 (not at all) to 5 (extremely)
- "How **satisfied** are you with how you can do that today?" from 1 to 5. Name the solution they use now, and ask which it is.

Offer "does not apply to me" and count it apart. Change the order of the outcomes from person to person. The full method uses long lists; tired people tick the same box all the way down. Ask only the outcomes a decision depends on, or give each person a part of the list. Wording, pilot and choice of people: `xnm-survey-design`; number of people for the margin needed: `xnm-ux-statistics`, counted **for each group** that is to be compared.

## 3. The calculation
Importance and satisfaction are each the share who answered 4 or 5, divided by ten, so that both run from 0 to 10.

**Opportunity = importance + max(importance − satisfaction, 0)** (0 to 20)

| Outcome (invented) | Important (4 or 5) | Satisfied (4 or 5) | Score |
|---|---|---|---|
| See who is free when somebody drops out | 81 % | 30 % | 8.1 + 5.1 = **13.2** |
| Send the plan to everybody | 90 % | 85 % | 9.0 + 0.5 = **9.5** |
| Change the colours of the plan | 20 % | 60 % | 2.0 + 0 = **2.0** |

Read it as: high importance and low satisfaction, **underserved**, look here first; both high, **keep it**, a must that wins nobody; low importance and high satisfaction, **overserved**, a place to simplify. Fixed limits such as "above 10" or "above 15" are quoted often; treat them as habit and compare the outcomes of the same survey with each other.

## 4. Before anybody decides by it
- **Always show both shares beside the score.** Importance counts twice, so different situations get the same number: importance 9 with satisfaction 6 gives 12, and so does importance 6 with satisfaction 0.
- **Show how sure it is.** With 50 answers a share of 80 % may lie between about 67 % and 89 %. Outcomes whose scores lie close together are a tie; do not rank by the decimal.
- **Look at groups.** An average of 5 can be one group at 9 and one at 1. Groups found afterwards in the same data are a guess to be checked.
- **Said importance is not behaviour.** People call nearly everything important. Set the first few against what they do: time lost, workarounds, money spent (`xnm-behavior-analytics-review`, a visit on site).
- **Cutting at 4 loses information.** If the order changes when the averages or only the 5s are taken, say so: then the ranking is not firm.
- **It is silent about** cost, feasibility, strategy, and harm to a few. A need that concerns safety, access or money of a small group is reported beside the list, whatever its score. The choice of what to build: `xnm-prioritization`.
- The success rates that are quoted for the method come from the firm that sells it.

## Hand over
The list of outcomes with their sources; for each both shares, the score, the number of answers and the interval; who was asked and who is missing; the groups; which places in the ranking are ties; what was set against behaviour.

**Sources:** formula and use of the two top answers: Strategyn, "Quantify your customers' unmet needs", and the article "Outcome-Driven Innovation" on Wikipedia, which gives the form with max. That importance counts twice, that the cut and the limits are arbitrary, and that the formula has not been shown to beat simpler ones: "The Problems with Traditional JTBD Quantification" (an online book on the method, author not named there). The scale of five and the checks in part 4 are our choice.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
