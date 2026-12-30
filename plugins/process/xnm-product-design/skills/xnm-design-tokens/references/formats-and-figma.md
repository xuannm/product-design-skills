# Forms of token files, variables in Figma, design beside code

## The format of the Design Tokens Community Group
Stable since 2025.10 (28 October 2025; https://www.designtokens.org/TR/2025.10/). A report of a community group, no W3C standard. Look whether a newer one exists before you claim a match.

| Point | In 2025.10 | Older files often have |
|---|---|---|
| colour | object: `colorSpace`, `components`, optional `alpha`, `hex` | `"#0066ff"` |
| dimension | object: `value` and `unit`, **px or rem only**, also for 0 | `"16px"` |
| duration | object, ms or s | `"200ms"` |
| curve | four numbers, first and third from 0 to 1 | a word |
| names | no `{ } .` inside, not beginning with `$`; small and large letters differ | `text.small` as one name |
| value of a group itself | `$root` | |
| put out of use | `$deprecated`: true or a text | a word in the description |
| reference | `{group.token}`; also `$ref`, and `$extends` for groups | |
| modes | in a resolver file of its own | own extensions, one file for each theme |
| own data | `$extensions`: whoever changes the file keeps what they do not know | |

`token_tool.py` reads the new and the short forms, `$root` and `$deprecated`. `$ref`, `$extends` and resolver files it does not follow, and says so (TKN-13). "Fits the format" is said only for what was checked, with the version.

## Bringing in and laying side by side
| Call | Does |
|---|---|
| `token_bridge.py read variables.json --out t.json` | variables as the REST interface of Figma gives them (`variables/local`), or a plugin in the same shape: names, aliases, modes, scopes, names for code. `scripts/figma_variables.js` reads them in the file, where a tool runs code there; several answers: name all files |
| `token_bridge.py read theme.css --out t.json` | custom properties; `:root`, `[data-theme=…]`, `.dark` |
| `token_bridge.py compare design.json code.css --map names.json` | same · other value · same value but other reference · mode on one side only · only here, only there |

Read the lines NOT CARRIED OVER to the user: aliases into another file, texts and switches without a type, figures that may be lengths. **Nothing lost** is said only when there are none. Then the round: read, export, compare with where it came from.

The same value under two names is offered as "perhaps", never joined by itself. Same value without the reference is a difference: the next change will part them. A table of names (design, code, who leads) is kept once, not twice.

## Variables in Figma
| Take | For |
|---|---|
| a collection of raw values | one mode; not published for use |
| a collection of roles | modes for what changes **together**, such as light and dark |
| another collection | what changes for another reason: density, brand, platform |
| scopes | a colour for text is offered for text only |
| name for code | the name the code really has |
| styles | type and shadows: what variables do not hold as one |

**Do not multiply.** Brand, light and dark, density, platform in one collection need a mode for each combination. Cut by the reason for the change: 3 brands, 2 themes and 2 densities are 7 modes in three collections, not 12 in one. Where two reasons meet in one value (brand and dark both change the ground), chain them: role → colour of the brand → raw value; or take modes for the pairs of these two only.

**Limits of the plan** decide with. In December 2026 the page of Figma that compares plans names up to 10 modes for each collection in Professional, 20 in Organization, no limit with extended collections in Enterprise (https://help.figma.com/hc/en-us/articles/360040328273); such numbers change, look before planning. The REST interface for variables is tied to plan and rights as well. What cannot be read is "not checked".

**Contrast comes with the pairs.** Figma does not say which colour of text stands on which ground. After reading, write the pairs into the token file (`xnm.pairs`) and run the check for every mode: a pair that holds in light can fail in dark. Without pairs contrast is "not checked".

**From styles by look to roles:** list the styles with their uses; for each use ask what it is for; style → role; what has no role is a mistake or a missing role; bind by area, compare pictures; then put the old styles out of use.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
