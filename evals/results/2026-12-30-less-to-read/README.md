# Shorter texts and new cases: 30 December 2026

**The shorter texts are neither better nor worse in a way this run can show.** 22 new cases, three set-ups, two markers. The assistant alone already meets 96 % of the statements, so the cases leave little room for any difference.

| Marks of two markers | native | longer | shorter |
| --- | --- | --- | --- |
| Statements met, of 368 | 355 | 359 | 354 |
| Critical and high ones, of 246 | 242 | 239 | 242 |
| Unsupported claims | 4 | 3 | 3 |
| Critical failures | none | none | none |
| Usable, 1 to 5 | 4.57 | 4.75 | 4.64 |
| Words | 947 | 977 | 1028 |

`native`: no skill. `longer`: the named skill at a94b9eb, before the texts were shortened. `shorter`: at 0ca64b3, after it. Shorter against longer, share of statements: -0.015 (-0.039 to +0.008); better in 2 cases, level in 16, worse in 4.

## By skill
18 cases for the six skills that earlier runs had put below no skill, four for the workflows WF-13 and WF-14.

| Skill, statements met and usable | native | longer | shorter |
| --- | --- | --- | --- |
| `xnm-research-review` | 48 of 52, 4.50 | 50, 5.00 | 50, 5.00 |
| `xnm-ux-statistics` | 48 of 48, 4.67 | 48, 4.67 | 48, 5.00 |
| `xnm-form-design` | 52 of 54, 4.83 | 50, 4.50 | **46, 4.00** |
| `xnm-states-and-feedback-design` | 50 of 50, 4.67 | 50, 4.83 | 50, 4.67 |
| `xnm-data-visualization-design` | 51 of 54, 4.83 | 51, 4.83 | 52, 4.83 |
| `xnm-component-spec` | 53 of 54, 4.67 | 54, 4.67 | 54, 4.33 |
| `xnm-design-workflows`, WF-13 and WF-14 | 53 of 56, 4.00 | 56, 4.75 | 54, 4.62 |

- **`xnm-form-design` is the one with a cause that can be named.** In SL08 both states of the skill put the insurance, on which 31 % of the applications fail, behind the questions that are easy to answer; the assistant alone asked for it early. Step 2 of the skill says "Easy and expected first; sensitive or effortful later" and has no exception for a condition that makes the whole form useless.
- For the other five "Worse" rests on one or two older cases each, not on the new ones.
- The rule for a class counts a single worse case more strongly than several level ones. With few cases it says little.

## Choice of the skill
105 requests ([14](../../ask/requests-14.json) to [22](../../ask/requests-22.json)), the long table of skills against one page for each area. Requests 18 to 22 had never been run.

| | longer | shorter |
| --- | --- | --- |
| First skill right | 102 | 102 |
| Way to act right | 103 | 104 |
| A skill that is ruled out, of 88 | 0 | 0 |

[Decisions before](routing-longer.json), [after](routing-shorter.json).

## Limits
- **Cases, replies and marks come from the same model.** The authors had not opened the skills, but knew their names and one line on each field. The two markers agree almost everywhere, which says that they are alike, not that they are right. No person has marked a reply or confirmed a key.
- One run for each case. Several cases shared one context: up to eight in a run, up to ten at a marker.
- The sessions were told to open only their own folder. There is no log to prove it. While marking, some sessions wrote over each other's helper file in the temporary folder and saw entries of another sheet for a moment; they said so, went back to their own sheet, and the marks of the two markers fit together case by case.
- The set-up `longer` was first entered with the role `explicit`; it was changed to `previous` after the marks, so that the class of a skill rests on the present text. No reply, mark or number changed by that.
- The decisions about the choice of a skill say what an assistant would do. Nothing was carried out.

Full tables: [report.md](report.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
