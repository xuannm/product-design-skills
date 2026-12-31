# Design systems: make, use, look after

A system made from one agreed look, the smallest addition to the one you have, or a clear picture of what is wrong with it.

## What to say
| You have | You say |
| --- | --- |
| A finished screen | "Make a design system from this screen, only what we need." |
| A brief | "We start from zero. Look, tokens, components, shown on real screens." |
| A picture | "This screenshot is all we have. What can you take from it, and what is a guess?" |
| A system | "Does our system have something for this? If not, what is the smallest addition?" |
| A token file | "Is anything broken in here, and what happens if we change this green?" |
| A light product | "We need dark mode. What do we have to change first?" |
| A system that has grown wild | "What is wrong with our system, and what do we mend first?" |
| Screens that use it | "Which variants are missing, and where did we build by hand what exists?" |
| A list of proposals | "What does each of these touch, and which one first?" |
| Parts that look alike | "Are these two the same? Which one stays?" |
| A component with too many variants | "120 variants. Which ones do we really need?" |
| Tokens in Figma and in code | "Where do the two differ?" |
| A change | "We want to rename this. Who is touched, and in which order?" |
| Two products | "One library or two?" |
| A wish for a new component | "Do we need this, or does something we have do it?" |
| Two teams that disagree | "Both want another default for the table. How do we decide?" |
| A request for an exception | "May this team depart from the rule, and until when?" |
| Several platforms | "What has to be the same on web, iOS and Android, and what not?" |
| Teams that stay away | "Why does nobody use our system, and what helps?" |

**Vietnamese:** "Từ màn hình này làm cho mình một design system, chỉ những gì cần thôi."
**Vietnamese:** "Hệ thống của mình có sẵn cái nào dùng được cho chỗ này không, thiếu thì thêm ít nhất có thể."
**Vietnamese:** "Đổi màu xanh này thì ảnh hưởng những chỗ nào?"
**Vietnamese:** "Component nào đang bị trùng, còn thiếu variant nào, và sửa từng cái thì động tới đâu?"
**Vietnamese:** "Hai team đòi hai kiểu mặc định khác nhau cho cùng cái bảng, quyết sao đây?"
**Vietnamese:** "Hệ thống của mình đang hỏng chỗ nào nặng nhất, sửa gì trước?"

## Three ways
```mermaid
flowchart TD
  Q{"Is there a system in use"} -- "yes, it covers the need" --> A["Use it, change nothing"]
  Q -- "yes, with a gap" --> B["Smallest addition,<br/>what it touches, who decides"]
  Q -- "no" --> C["Decisions from the look,<br/>each with a reason"]
  B --> T["Tokens and components"]
  C --> T
  T --> S["Five real screens"]
  S -- "a screen needs an exception" --> T
  S -- "it holds" --> O["CSS, JavaScript, plain values,<br/>plan for Figma"]
```
An approved system is not replaced. A wish for another look becomes a proposal to its owner.

In words: with a system that covers the need, nothing is changed. With a gap, the smallest addition is made, with what it touches and who decides. Without a system, decisions are taken from the look, become tokens and components, and are proved on five real screens; if a screen needs an exception, the tokens are looked at again.

**In everyday design you need not mention it.** When a component list, a token file or a handbook is in the conversation, new screens use what is there first, then its variants, then an extension, and something new only with a reason. What could not be opened is said.

## Tell it once
Where the library is, which side leads, who decides, what was agreed: in a workbook, if it stands nowhere else. [Empty](../templates/design-system/Design-System-Config.xlsx) · [example with an invented system](../templates/design-system/Design-System-Config.example.xlsx) · [how to fill it in](../templates/design-system/README.md). You do not need it when a handbook and token files can be read.

## Looking after it
| Question | What you get |
| --- | --- |
| How is it? | what was looked at and what not, shares with their uncertainty, the few things that cost most, no grade |
| Doubles | candidates with what speaks for and against; a person decides, nothing is merged |
| Variants | what the properties multiply to, what is really used, what can become a property, a slot or a part of its own |
| Use | the same change by hand, detached copies, tokens against their role, frames built like a part: each with its places and how sure it is |
| Proposals | for each: what it solves, places, parts and screens it touches, in which mode the look changes, what could not be counted |
| Design against code | same, different on purpose, different by mistake, only on one side; which side is right is not guessed |
| A new part or not | reuse, compose, extend, replace, fork or new, with the cost for those who did not ask |
| Good aims against each other | which are floors that are not weighed, what turned the choice, what is given up and by whom, how to undo it |
| Exceptions and disagreement | who decides, what is never an exception, when an exception means that the rule has to change |
| A large replacement | the way that fits, how long both exist, what to do with teams that do not move |
| Use | why teams stay away, whether use is good use, what a figure does not show |
| A change | what it touches as far as the files show, who decides, steps, a time in which both exist, the way back |

Nothing is published, replaced or deleted without a yes to exactly that.

## What the scripts measure
`scripts/token_tool.py` in `xnm-design-tokens` needs Python 3.9 or newer and nothing else.
```
python token_tool.py check tokens.json --pages index.html
python token_tool.py inventory index.html style.css --tokens tokens.json
python token_tool.py diff old.json new.json --pages index.html
python token_tool.py export tokens.json --to css --out tokens.css
```
In the CSS a mode is a mark on any element: `<html data-theme="dark">` for the page, `<section data-theme="light" data-brand="b">` for a part of it. Parts may lie in each other in any order.

| Code | Finds |
| --- | --- |
| TKN-01, 02 | A key that stands twice, a token outside the tiers |
| TKN-03 | Names: form, looks in a name of purpose, two tokens with one name in code |
| TKN-04 | References to nothing, circles, in every mode |
| TKN-05 | A theme without a value, unknown modes, a token that changes in two dimensions |
| TKN-06 | Tiers that are skipped or turned round, raw values above the lowest tier |
| TKN-07 | Missing or different types, values it cannot read |
| TKN-08, 09, 10 | No description, two tokens for one purpose, primitives nobody uses |
| TKN-11 | Contrast of the pairs you name, in every theme. No pairs: not checked |
| TKN-12 | Colours and sizes written into pages, names that are no token |
| TKN-13 | A way of writing it cannot follow (`$ref`, `$extends`, resolver files): said, and not exported half |
| TKN-14 | Tokens marked as deprecated, and who still points to them |

Read are the [Design Tokens format](https://www.designtokens.org/) of October 2025, its shorter earlier forms, variables of Figma as JSON and custom properties of CSS.

| Script | Does |
| --- | --- |
| `token_bridge.py` in `xnm-design-tokens` | brings Figma variables or CSS into a token file; lays design beside code |
| `component_tool.py` in `xnm-component-spec` | counts variants, offers possible doubles, lays components of design beside those of code |
| `system_map.js` and `system_map.py` in `xnm-design-system-governance` | read how parts and variables are used in Figma, without changing anything; find candidates; count what each proposal touches |
| `system_health.py` in `xnm-design-system-governance` | shares from a table you filled in, with the range that the unknown leaves open |

`scripts/system_check.py` in `xnm-concept-to-system` compares the described components with those on the screens: described and never used, used and never described, variants and states without a description, screens that are missing from the proof.

None of them says whether the system is good or looks good.

## Figma
The export for Figma is a plan: collections, modes, variables, aliases, styles. Written into Figma only with a connection that may write, in a file you named. "In Figma" is said after it was read back.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
