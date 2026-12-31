# xnm-theming-multibrand

> Design how one design system serves several brands, products or modes: what is shared, what a theme may change, the theme contract, and how a new theme is created and tested. Use for multi-brand, white-label, dark mode or density needs. Not for the token tiers themselves (xnm-design-tokens) or adding dark mode to one product (xnm-concept-to-system).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Theming and Multi-brand

Use when one system must look like several products, brands or modes without becoming several systems. Theming works when the parts that vary are few, named and tested, and everything else is shared.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-theming-multibrand.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Inputs
- The brands, products or customers to serve, and how different they must look and behave.
- The modes needed: light and dark, high contrast, density, large text.
- The current token set and components.
- Who creates a theme (the system team, a brand team, a customer) and with what tools.

## Process
1. **List the dimensions of variation** and keep them independent:
   | Dimension | Typical values | Changes |
   |---|---|---|
   | Brand | A, B, customer-defined | Colours, typefaces, radius, some imagery |
   | Colour mode | Light, dark, high contrast | Colour roles, elevation |
   | Density | Comfortable, compact | Spacing and size tokens |
   | Platform | Web, iOS, Android | Platform conventions, type, units |
   A component's look is the combination of one value per dimension, resolved through tokens.
   One collection for each reason to change; how to keep the modes from multiplying, and limits of the plan: `formats-and-figma.md` in the references of `xnm-design-tokens`. A look for a season or a campaign is a few values and pictures for a stated time, no library.
2. **Decide what is shared and what may vary.**
   | Level | Shared across themes | May vary |
   |---|---|---|
   | Structure | Anatomy, properties, behaviour, accessibility, layout logic | Nothing |
   | Semantic token names | All | Nothing |
   | Semantic token values | Status meanings, minimum contrast, spacing logic | Colour, typeface, radius, shadow, motion character |
   | Components | The set | A brand-only component, by exception with a named owner |
   The more is shared, the cheaper each brand; allow variation where a brand is truly recognised (colour, type, shape, imagery, voice).
3. **Write the theme contract:** the list of semantic tokens a theme must define, the type and allowed range of each, and the constraints that every theme must satisfy (contrast pairs, minimum sizes, focus visibility). A theme that meets the contract works with every component.
4. **Design the reference themes** (at least two that differ strongly) alongside the components, so that hidden assumptions (white backgrounds, a single radius, text on brand colour being white) surface early.
5. **Define how a theme is made:** start from a small set of inputs (brand colours, typeface, radius, density) and derive scales and roles by rule; then adjust by hand where the rule fails; then run the checks.
6. **Define the checks for every theme:** all contract tokens present; contrast pairs pass in every mode; every component renders in every state without clipping with the theme's typeface; focus ring visible on every surface; status colours distinguishable from brand colours; visual comparison of all components against the reference.
7. **Decide switching:** when the theme is chosen (build time or run time), how the user's system setting for dark mode and contrast is followed, how a preference is stored, and that no flash of the wrong theme appears on load.
8. **Set limits for customer-made themes:** which inputs they may set, automatic contrast correction or refusal, a preview, and what stays under the system's control.
9. **Plan upkeep:** a new token or component must be supplied for every theme before release; themes are versioned with the system.

## Rules
| Code | Rule |
|---|---|
| THM-01 | Dimensions of variation are independent and combine through tokens |
| THM-02 | Themes change token values only; structure, behaviour and accessibility of components are shared |
| THM-03 | A written theme contract lists required tokens and the constraints every theme must meet |
| THM-04 | Every theme passes the contrast pairs in every colour mode |
| THM-05 | At least two strongly different themes are maintained as references and tested with every component |
| THM-06 | Status colours keep their meaning and stay distinguishable from brand colours in every theme |
| THM-07 | The user's system preference for dark mode and contrast is followed unless the user chooses otherwise |
| THM-08 | A new token or component ships with values for every supported theme |
| THM-10 | Where the brand's colour comes near a status colour, the status keeps its meaning and the two are told apart by more than colour |
| THM-09 | Customer-made themes are limited to stated inputs and cannot break contrast minimums |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Approach | A copy of the component library per brand | One library; four themes as token value sets |
| Variation | Brand B changes button anatomy and keyboard behaviour | Brand B changes colour, typeface and radius |
| Contract | "Override whatever you need" | 64 required semantic tokens, each with type and constraints |
| Hidden assumption | Text on the primary colour is always white; fails for a yellow brand | `color.text.on-action` defined per theme and checked for contrast |
| Dark mode | Added per screen by hand | A colour-mode dimension; every component inherits it |
| Customer theme | Free hex input; unreadable buttons | Two colour inputs; roles derived by rule; contrast corrected or refused; preview |
| Status | Brand red and danger red look alike | Danger shifted in hue and always paired with an icon and text |

## Output
```
# Theming – <system> – <date>
## Dimensions of variation and their values
## Shared and variable, per level
## Theme contract: token · type · constraint
## Reference themes and what each stresses
## How to create a theme: inputs → derivation rules → manual adjustments
## Checks per theme and how they are run
## Switching: when, system preferences, storage, loading
## Limits for customer-made themes
## Upkeep and versioning
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
