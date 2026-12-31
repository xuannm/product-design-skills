# For design and for code

One file, `tokens.json`, is the source. Everything else is written from it and not edited by hand.

| For | How | Is it done here |
|---|---|---|
| CSS | `token_tool.py export tokens.json --to css` | yes, a file |
| JavaScript, frameworks | `--to js`: names that point to the CSS properties | yes, a file |
| Tools that want plain values | `--to flat`: every mode resolved | yes, a file |
| Figma | `--to figma`: collections, modes, variables, aliases, names for code, styles | **a plan only** |
| iOS, Android | from the flat file with the team's own tool; sizes become pt or dp, text sp on Android and scaling text styles on iOS | no |

## Into Figma
With a connection that may write, and after the user named the file: create collections and modes, then primitives, then semantic with aliases, then component tokens; text and effect styles; then components with properties of the same names as in `components.json`. Read back what is there and compare counts, modes and five values. Only then say it is in Figma, with the file and the numbers.

Without write access: hand over the plan and say that nothing in Figma was changed.

Variables do not hold everything. What the plan lists under `left_out` or `styles` is told, not dropped.

## Components
| | Figma | Code |
|---|---|---|
| Name | `Button` | `Button` |
| Property | variant property `variant` | prop `variant` |
| State | variant or interaction | attribute or pseudo-class |
| Words | text property | prop or slot |

A pair that has no other half is listed. Which side leads is decided for each kind of fact: `design-and-code.md` in the references of `xnm-design-system-governance`.

## Said and not said
"Exported", "written" for files made here. "Synchronised" only after both sides were read and compared. "Approved" only with the name of who approved.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
