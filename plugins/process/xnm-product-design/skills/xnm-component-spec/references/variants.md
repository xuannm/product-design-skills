# Which differences become a variant

For "too many variants", "one component or two", "what do we make properties of".

## Ask in this order, stop at the first yes
| Difference | Becomes | In Figma |
|---|---|---|
| light and dark, brand, density, size of the window | values of tokens | modes of variables, no variant |
| words, number, name | content | text property |
| this icon or that | exchange | instance swap |
| a part is there or not | on and off | boolean property |
| anything may stand in here | place for content | slot, where the version of the tool has it; else instance swap |
| wider or narrower with its place | layout | fill or hug, no variant |
| another picture for the same purpose (tone, size, state) | **variant** | variant property |
| another purpose, other behaviour, another role for screen readers | **another component** | may share tokens and inner parts |
| always the same parts together | made of several | nested instances |

A thing that goes somewhere is a link, whatever it looks like; a thing that does something is a button.

## Count
`python scripts/component_tool.py variants components.json` multiplies the properties, takes off what is not allowed and points at properties that are better solved above. A large number is a reason to look, not a fault: many variants are right when each has a picture of its own and somebody finds it. Properties that keep growing: `component-contract.md`.

- **Combinations that make no sense** are listed (`not_allowed`) and not drawn. A combination that is missing by accident is a gap.
- States are drawn once in the component. Do they look different in each tone? Then they are needed there; otherwise note the rule.
- Few in use is no proof against a variant; no purpose of its own is.

**A variant that is missing** shows in use: the same change by hand on many instances, detached copies, a hole beside filled neighbours. `system_map.py find` in `xnm-design-system-governance` lists them; the table above says what each becomes.

**Making it smaller without breaking:** keep names and values that remain; new properties with the former look as default; one test file with every use that exists today, before and after; take the old variants off only by the way of `change-and-migration.md` in the references of `xnm-design-system-governance`. Instances keep their settings only while names stay the same: try it on a copy.

## Which states
| It | Has |
|---|---|
| only shows | normal; what its data can be: nothing, not known, too long, out of date |
| can be pressed | normal, focus, pressed, not available; pointed at where there is a pointer; busy if it takes time |
| holds an entry | also filled, wrong, only to read |
| can be chosen | also chosen, partly chosen if it stands for several |
| opens | also open |

Each state: what starts it · how it looks · what one can still do · how one gets out · how it is said. States that cannot happen are not drawn for completeness.

## Two that look alike
`component_tool.py similar` offers candidates by name, parts, properties, purpose. One question decides: **would a change to one always be right for the other?** Yes: one component. No: two, perhaps with one inner part. Showing and entering the same thing (stars that show, stars to give) are two behaviours: say it in properties or make two.

## Documentation
Order as people ask: what for and what not · picture with parts named · properties with default · states · behaviour with keyboard · words · narrow, long, right to left · tokens · good and poor use · name in code · change log. **A part that holds nothing is left out**; owner, link and version that nobody gave stand as open questions. Showing it: page in Figma, HTML, Markdown, or beside the code, where the team already looks.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
