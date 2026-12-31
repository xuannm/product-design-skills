# Personas and job stories: a worked example

Read with `xnm-persona-jtbd`. The product is an invented app that helps small teams plan their week. Sources named here are illustrative of how to cite; the skill never invents data for a real project.

## A one-page persona

**Anna, team lead who plans on the go** · Primary persona for the mobile app

*Based on: 8 interviews with team leads (May), 212 support tickets tagged "planning" (Q1), product analytics for the plan screen (April). Items marked (A) are assumptions.*

- **Context.** Leads six people in a company of forty. Plans the week on Sunday evening or early Monday, on her phone, in about twenty minutes (6 of 8 participants). Re-plans two or three times a week when something slips (analytics: median 2.4 edits of the plan per week).
- **Skill.** Comfortable with apps; does not read help pages; learns by trying (A).
- **Experience goals.** Feel in control on Monday morning. Not be the bottleneck.
- **End goals.** Everyone knows what they own this week. Nothing due this week is unassigned. Changes reach the people affected the same day.
- **Life goal.** Be seen as a lead who protects the team's time.
- **Pain points.** Cannot see who is overloaded without opening each person (5 of 8). Finds out about slips in chat, not in the tool (7 of 8). Re-planning means re-typing (tickets: 31 mention copy and paste).
- **In her words.** "By Wednesday the plan is fiction." (P3)
- **Typical scenario.** Tuesday 9:10, on the train. A teammate messages that they are ill. Anna needs to see what was due from them this week and move two items before the 9:30 stand-up.
- **Not her.** She does not configure workflows or build reports; that is the operations manager (secondary persona).

## Job stories for one feature, ranked

Rank by how often the situation occurs, how much it matters, and how poorly it is served today (1 low to 5 high).

| # | Job story | Frequency | Importance | Poorly served | Evidence |
|---|---|---|---|---|---|
| 1 | When I plan the week, I want to see each person's load at a glance, so that nobody starts the week overbooked | 5 | 4 | 4 | 5 of 8; tickets |
| 2 | When a teammate is suddenly unavailable, I want to see what they were due to finish this week, so that I can reassign before others are blocked | 3 | 5 | 5 | 7 of 8 participants |
| 3 | When I change the plan, I want the people affected to be told, so that I do not have to message each one | 4 | 4 | 3 | 4 of 8 |
| 4 | When Friday comes, I want to show what was done against the plan, so that my manager sees progress without a meeting | 2 | 3 | 2 | 2 of 8 (A: may be stronger for new leads) |

Related, emotional and social jobs sit beside the main job: "not look disorganised in front of the team" (emotional), "be trusted to run things without check-ins" (social). They explain choices; they are not features.

## Goals and tasks

| It is a task if | It is a goal if |
|---|---|
| It changes when the product changes ("filter the list") | It would still be true with a different product, or with paper |
| You can ask "why?" and get another answer | Asking "why?" leads to a life goal or stops |
| It is something the person does | It is a state the person wants to be in |

Design for goals; tasks are what the current design happens to require.

## How personas go wrong

- **Invented.** Written in a workshop from what the team believes. Call it provisional, list the assumptions, and say what data would confirm each.
- **Demographic.** Age, salary and hobbies with no behaviour. Remove anything that would not change a design decision.
- **Elastic.** One persona stretched to justify every feature. Write the second persona and choose a primary.
- **Too many.** More than about six cannot be held in mind. Merge those whose goals do not differ.
- **Flattering.** Only pleasant traits. Real pain points and workarounds are what designs are judged against.
- **Stale.** No date and no source. Put both on the page and a review date.
- **Stereotyped.** A photo and a name that carry bias. Choose names and images that do not imply traits the data does not support.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
