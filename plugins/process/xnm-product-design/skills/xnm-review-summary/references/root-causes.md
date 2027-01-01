# From what is seen to what causes it

A list of twenty faults leads to twenty repairs. Often three or four causes stand behind them, and a repair on the surface lets the fault come back somewhere else. This page leads from the faults to the causes, and from there to improvements.

**Use it** when several findings look related, a fault has come back after a repair, or somebody asks why something does not work or how to improve it. **Not** for a plain fault with a plain repair: a missing label needs a label. A finding without a common cause stays as it is; do not force it into a group.

## 1. Symptoms first
Take the findings that stood the second look (`deep-review.md`). Each is something seen at a place, with its effect on somebody. "The structure is confusing" is no symptom, it is already an explanation. Add what other sources show, if there are any: analytics, support tickets, tests, reviews.

## 2. Look from several sides
A symptom shows on the surface; its cause can lie on any layer. Go through the layers and note only those where something points to a cause.

| Layer | The cause may lie here when | Look at |
|---|---|---|
| **Purpose and people** | screens serve two aims at once; nobody can say what comes first; the wording speaks to somebody else | goal, main users and task in the brief; what the business wants from this screen |
| **Content and functions** | something people need to decide is missing; much is there that no task needs; one thing has two names | list of what the task needs against what is shown |
| **Structure and flow** | people come at the wrong moment, go back, enter things twice; the order follows the database or the departments | the order of steps against the order in which people think; ways in and out |
| **Arrangement and interaction** | the right things are there and in the right order, but are not found, not understood or pressed by mistake | position, grouping, signs that something can be operated, feedback, states |
| **Look and words** | the arrangement is right, but the eye goes elsewhere or the text is not understood | size, contrast, distances, wording |
| **System and technology** | the same fault on many screens; a state that the service does not report; a part that lacks a variant | components, tokens, data and answers of the service, limits on record |
| **Organisation** | breaks where one team's area ends; a step only a rule or a department needs; the fault comes back | who owns which part, rules, how changes get in |

The first five follow Garrett's five planes: what is decided on a lower one limits all above it. So a fault of the look can be made by the purpose, and no colour repairs it. But do not look for the deepest layer on principle: many causes do lie on the surface.

## 3. Rival causes
For each large problem write down **two or three possible causes from different layers** before choosing one. Then for each:
- **What speaks for it, what against it?** A sign that fits all of them decides nothing. Look for the sign that fits only one.
- **What else would have to be seen if it were true?** Look there. If the component is the cause, the fault shows wherever the component stands; if it does not, the component is not the cause.
- **If it were gone, would the symptom be gone?** If only partly, there is a second cause: name both.

Asking "why" again and again is a good way to get deeper, but it follows one line, ends where the person asking wants it to, and finds one cause where there are several. Use it inside a rival cause, not instead of rivals. Stop at the point where somebody in this project can change something. "The company does not care about users" is no cause to work with.

A principle can explain the step from cause to symptom (`principles.md` in the references of `xnm-heuristic-evaluation`). It does not prove that the cause is there.

## 4. How sure
| Word | Means |
|---|---|
| **confirmed** | seen directly: in the file, the component, the specification, the data, a test, or said by those who decided it |
| **likely** | explains the symptoms better than its rivals, and a sign that it predicts was found |
| **guess** | fits, but so do others, or nothing was looked up |

Pictures alone rarely give more than "likely", and for purpose, technology and organisation rarely more than "guess". That is no reason to be silent: name **the cheapest check** that would tell the rivals apart, such as one question to the developer, one look at the component, one number from analytics, five people with one task. If the project keeps research, look there first. A question the user can answer in one sentence is asked, not guessed at.

## 5. Improve at the cause
For each cause:
- **the change**, at the layer of the cause, concrete enough to begin with;
- **what it resolves**: the numbers of the findings, and those that remain;
- **what it costs and what it could break**, and for whom;
- **a quick repair**, if the cause cannot be changed now, called that, with what stays unresolved.

**What first:** harm, loss and blocked tasks at once, by a quick repair if need be. Then the cause that resolves most for people in the main task at a bearable cost. A large change that rests on a guess gets its check first. How impact and effort are set: `deep-review.md`, part 6.

## Example (invented)
A booking page for a hairdresser. Findings: #2 people choose a time and learn only then that their stylist is away; #5 "Any stylist" stands below the fold; #7 three different error texts for "not available"; #9 the back button loses the service chosen.

| Possible cause | Layer | For | Against | How sure |
|---|---|---|---|---|
| The order asks for the time before the stylist | Structure | #2, #9: people have to go back to change the stylist | does not explain #7 | likely |
| The service gives free times without the stylist | System | #2, #7: three places find out late and each says it its own way | – | guess. Ask the developer: does the answer hold the stylist? |
| The choice of stylist is easy to miss | Arrangement | #5 | those who found it also met #2 | explains #5 only |

**Improvement:** ask for service and stylist first, then show only times that are really free. Resolves #2 and #5; #9 is met less often but stays a fault of its own. Whether it also resolves #7 depends on the answer of the developer. **Quick repair for this week:** name the stylist who is away above the times.

## In the report
```
## What lies behind it
| Cause | Layer | Findings | For · against | Rival causes | How sure | Cheapest check |
## Improvements, in order
| # | Change at the cause | Resolves | Remains | Impact | Effort | Costs, could break | Quick repair |
```
Causes get letters (A, B, C); findings keep their numbers and their rows in the findings table. A short answer needs two or three sentences: this lies behind most of it, this shows it, this I would change first, this I would check before.

**Sources:** the five planes: Jesse James Garrett, *The Elements of User Experience* (2nd edition 2010); the layers "system" and "organisation" are added. Limits of asking "why" five times: Alan J. Card, "The problem with '5 whys'", BMJ Quality & Safety 26 (2017), written about health care. Rival explanations and looking for what speaks against them: Richards J. Heuer, *Psychology of Intelligence Analysis* (1999). In a test the full method showed mixed results against bias (Dhami, Belton and Mandel, Applied Cognitive Psychology, 2019), so only its questions are used here, without scores.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
