# Looking through a whole system: debt and health

For "find our design debt", "audit the system", "health report". One Figma file against its system: `xnm-design-system-lint`.

## First: what can be seen
Write down before the first finding: which files, pages, products, code; which not, and why. Each statement has one of four grounds:

| Ground | Means | May say |
|---|---|---|
| read | from the file, variables, code | is, has, count |
| seen | from a picture | looks like; no names, bindings, detached parts |
| not reached | could not be opened, or was not given | not checked. Never "missing", never "fine" |
| not known | who else uses it, why it is so | a question with a name |

Part of a library read is part of an audit, and is called that in the first line.

## The inventory
Only as wide as the question. For each thing: ID that stays · name · kind (token, component, pattern) · where from · status · what it hangs on · platforms, themes · where used (seen) · documentation · ground of the row. In a table of the team, or CSV.

## Where debt sits
| Kind | Look for | Tool | Easily wrong |
|---|---|---|---|
| Tokens | doubles, broken or circular references, missing themes, typed values, skipped layers, old ones still in use | `token_tool.py check`, `inventory` | two roles with one value are two decisions |
| Use | the same change by hand, detached parts, roles used against their purpose, frames built like a part; on running pages colours, sizes, distances outside the scale | `system_map.py find`: `analysis.md`; on a running page `xnm-browser-check`, as far as it has checks for the project's scales | a repetition is a question, not a fault |
| Components | two for one purpose, variants nobody needs, missing states, own copies | `component_tool.py variants`, `similar` in `xnm-component-spec` | alike in look is not alike in purpose |
| Look | nearly equal sizes, distances, colours, icons | counting, then eyes | an exception with a reason |
| Behaviour | the same act behaves in two ways; focus, errors, undo | walk the main tasks | platforms may differ |
| Accessibility, languages | contrast, keyboard, names, enlarged and long text, right to left, letters of the script | measured where possible | contrast on pictures |
| Documentation | older than the part, dead links, nobody named | dates | |
| Code | design only, code only, other names, values, defaults | `token_bridge.py compare`, `component_tool.py compare` | same thing with two names |

**No fault:** values of logos, pictures, maps, content that is itself a colour; something agreed with a reason and an end (note it, with the end); a platform's own way; few uses. Nothing found is a result.

## What kind of fault, and where it began
A symptom on a screen is repaired on the screen for one user, at its source for all. Ask upwards until the answer no longer changes:

| Pattern of the places | Usually began in | Repair there |
|---|---|---|
| all uses of one role, in one theme | value or pair of a token | token |
| all uses of one part, in every product | the part | part, then its users take the version |
| same change by hand, several teams | a need the part does not meet | `analysis.md`, group GAP |
| one product only | how it was built, an old version, an own copy | product |
| one screen | slip | screen |
| parts are right, the whole is wrong | composition: no pattern, or not known | pattern, example |
| same fault comes back after repair | process: nothing stops it | see below |

**System, build, or allowed?**
| | Shown by | Goes to |
|---|---|---|
| Fault of the system | rightly used, still wrong | keeper of the system |
| Fault of the use | the system can do it, documentation says so, it was not done | product. **Many teams make it: treat it as a fault of the system** |
| Allowed exception | recorded, reason still holds, no floor broken | listed apart, with its day |
| Expired exception | recorded, reason or day is gone | back to who agreed |
| Not decidable | reason unknown | a question with a name, no finding |

**Severity = harm × reach × growth,** in words, not multiplied: who is stopped or misled (C, M, m) · how many places and products hang on it · does it spread with each new screen. A small fault in a much used token goes before a large one on a page nobody opens; a fault that shuts people out of a main task goes before both, also at one place.

## Accessibility that got worse
Look after each release, theme and large repair; parts that were right stay unlooked at.

1. **What changed, and what hangs on it:** a role → all its pairs in all modes; a part → keys, focus, name, announcement in each state; a shell (dialog, menu) → everything opened in it.
2. **Against the last good state,** not only against the standard: something still passing may have lost a name or a way.
3. **Three levels:** the part alone · the part in its usual neighbourhood (order of headings, two of them on a page, focus on closing) · one main task by keyboard and with a screen reader. Good parts make bad wholes.
4. **What a script finds is a part of it.** "No faults found" names what was looked at by hand.
5. A new barrier in something released: C or M by who is stopped, to its keeper the same day; the former version is offered until it is mended.

## So that it does not come back
For each cause the cheapest step that would have caught it: the right way is the easiest (default, example) → cannot be written wrongly (types, required name) → found while building (`token_tool.py check`, a check for raw values) → seen at review → counted in the next audit. One repair, one step. A rule in a document is the weakest: it only helps people who read it at that moment.

## A finding
`ID | level | certain or likely | what, where, evidence | hits which parts and whom | repair | hangs on | what has to move | how to see that it is right`

Order: people shut out or misled → grows with each new screen → blocks planned work → costs work again and again → looks untidy. Paying debt while its source still runs, and debt from moving: `living-system.md`. How often it occurs is counted or "not counted". Fit it to the time the team has; the rest is a list, not a plan.

## Health in numbers
Only what somebody will act on; three to five questions. For each: why, what counts, out of what, what is left out, date.

| Question | Yes means | Out of |
|---|---|---|
| Fully built from the system (stricter than adoption in `adoption.md`) | every part of the screen comes from it, or is listed as an exception | screens in use |
| Bound to values | colour, distance, type hang on tokens | places looked at |
| States complete | the states this part needs exist | parts |
| Documented | purpose, properties, accessibility, newer than the last change | parts |
| Design equals code | compared, no open difference | parts that have both |
| Off the old one | no longer uses it | places that used it at the start |

`python scripts/system_health.py table.csv` counts a table with yes, no, unknown, not applicable: the share of what was looked at, and the range in which the true one lies while something is unknown. **The share of the part you could open is not the share of the whole.** Two shares over different things are no trend.

**Targets** come from the project: where we are, what hurts, what a quarter can change. There is no number that holds for all, and none is quoted without its source. A share can rise while people are worse off (all bound to the wrong token): put a question about the products beside it.

For managers: three lines. How it stands with its ground, what it costs, what we ask for.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
