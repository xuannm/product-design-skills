# Looking through a whole system: debt and health

For "find our design debt", "audit the system", "health report". One Figma file against its system: `xnm-design-system-lint`.

## First: what can be seen
Write down before the first finding: which files, pages, products, code; which not, and why. Each statement has one of four grounds:

| Ground | Means | May say |
|---|---|---|
| read | from the file, variables, code | is, has, count |
| seen | from a picture | looks like; no names, bindings, detached parts |
| not reached | no access, not given | not checked. Never "missing", never "fine" |
| not known | who else uses it, why it is so | a question with a name |

Part of a library read is part of an audit, and is called that in the first line.

## The inventory
Only as wide as the question. For each thing: ID that stays · name · kind (token, component, pattern) · where from · status · what it hangs on · platforms, themes · where used (seen) · documentation · ground of the row. In a table of the team, or CSV.

## Where debt sits
| Kind | Look for | Tool | Easily wrong |
|---|---|---|---|
| Tokens | doubles, broken or circular references, missing themes, typed values, skipped layers, old ones still in use | `token_tool.py check`, `inventory` | two roles with one value are two decisions |
| Use | the same change by hand, detached parts, roles used against their purpose, frames built like a part | `system_map.py find`: `analysis.md` | a repetition is a question, not a fault |
| Components | two for one purpose, variants nobody needs, missing states, own copies | `component_tool.py variants`, `similar` in `xnm-component-spec` | alike in look is not alike in purpose |
| Look | nearly equal sizes, distances, colours, icons | counting, then eyes | an exception with a reason |
| Behaviour | the same act behaves in two ways; focus, errors, undo | walk the main tasks | platforms may differ |
| Access, languages | contrast, keyboard, names, enlarged and long text, right to left, letters of the script | measured where possible | contrast on pictures |
| Documentation | older than the part, dead links, nobody named | dates | |
| Code | design only, code only, other names, values, defaults | `token_bridge.py compare`, `component_tool.py compare` | same thing with two names |

**No fault:** values of logos, pictures, maps, content that is itself a colour; something agreed with a reason and an end (note it, with the end); a platform's own way; few uses. Nothing found is a result.

## A finding
`ID | level | certain or likely | what, where, evidence | hits which parts and whom | repair | hangs on | what has to move | how to see that it is right`

Order: people shut out or misled → grows with each new screen → costs work again and again → looks untidy. How often it occurs is counted or "not counted". Fit it to the time the team has; the rest is a list, not a plan.

## Health in numbers
Only what somebody will act on; three to five questions. For each: why, what counts, out of what, what is left out, date.

| Question | Yes means | Out of |
|---|---|---|
| Built from the system | every part of the screen comes from it, or is listed as an exception | screens in use |
| Bound to values | colour, distance, type hang on tokens | places looked at |
| States complete | the states this part needs exist | parts |
| Documented | purpose, properties, access, newer than the last change | parts |
| Design equals code | compared, no open difference | parts that have both |
| Off the old one | no longer uses it | places that used it at the start |

`python scripts/system_health.py table.csv` counts a table with yes, no, unknown, not applicable: the share of what was looked at, and the range in which the true one lies while something is unknown. **The share of the part you could open is not the share of the whole.** Two shares over different things are no trend.

**Targets** come from the project: where we are, what hurts, what a quarter can change. There is no number that holds for all, and none is quoted without its source. A share can rise while people are worse off (all bound to the wrong token): put a question about the products beside it.

For managers: three lines. How it stands with its ground, what it costs, what we ask for.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
