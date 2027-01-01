# xnm-theming-multibrand

> Design how one design system serves several brands, products, platforms or modes: what is shared, what a theme may change, the theme contract, and how a new theme is created and tested. Use for multi-brand, white-label, dark mode, density, or web with iOS and Android. Not for the token tiers themselves (xnm-design-tokens) or adding dark mode to one product (xnm-concept-to-system).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Theming and Multi-brand

Use when one system must look like several products, brands or modes without becoming several systems. Theming works when the parts that vary are few, named and tested, and everything else is shared.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-theming-multibrand.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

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
   | Colour mode | Light, dark | Colour roles, elevation |
   | Contrast | Standard, increased | Text, line and focus roles, in light **and** dark |
   | Density | Comfortable, compact | Spacing and size tokens |
   | Platform | Web, iOS, Android | Values: units, type sizes. Behaviour differs too, so a platform is more than a theme: `references/across-platforms.md` |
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
   A theme inside another on one page, and brand and mode on the same token: `roles-and-dependencies.md` in the references of `xnm-design-tokens`.
7. **Decide switching:** when the theme is chosen (build time or run time), how the user's system setting for dark mode and contrast is followed, how a preference is stored, and that no flash of the wrong theme appears on load.
8. **Set limits for customer-made themes:** which inputs they may set, automatic contrast correction or refusal, a preview, and what stays under the system's control.
9. **Plan upkeep:** a new token or component must be supplied for every theme before release; themes are versioned with the system.

## Rules
| Code | Rule |
|---|---|
| THM-01 | Dimensions of variation are independent and combine through tokens |
| THM-02 | Themes change token values only; structure, behaviour and accessibility of components are shared. Platforms keep their own habits, by `across-platforms.md` |
| THM-03 | A written theme contract lists required tokens and the constraints every theme must meet |
| THM-04 | Every theme passes the contrast pairs in every colour mode and contrast setting |
| THM-05 | At least two strongly different themes are maintained as references and tested with every component |
| THM-06 | Status colours keep their meaning and stay distinguishable from brand colours in every theme |
| THM-07 | The user's system preference for dark mode and contrast is followed unless the user chooses otherwise |
| THM-08 | A new token or component ships with values for every supported theme |
| THM-10 | Where the brand's colour comes near a status colour, the status keeps its meaning and the two are told apart by more than colour |
| THM-11 | Differences between platforms are listed with their reason; meaning, words, order and rights are the same on all |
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

## File: `references/across-platforms.md`

# One system on several platforms

Read for web with iOS or Android, desktop with touch, several kinds of device, or "must it look the same everywhere". One page in many windows: `xnm-responsive-adaptive-design`.

**A platform is not a theme.** A theme changes values and leaves behaviour alone (THM-02). A platform brings behaviour people already know from everything else on that device.

## 1. Same, equivalent, or its own
| | Keep | Because |
|---|---|---|
| **Same everywhere** | names of things and actions, meaning of colours and signs, order of a task, what is stored and what can be undone, rights, roles of tokens, level of accessibility | people carry it from device to device; differing here makes errors |
| **Equivalent** | hierarchy, states, feedback, density by input, type roles, brand in colour, letter, picture, voice | same purpose, value set for the platform |
| **The platform's own** | going back, system bars, permission, sharing, choosing a date or file, text editing, keyboard, text size setting, reading aloud, alerts of the system | learned elsewhere, kept up by the platform, already works with assistive technology |

**When it is not clear, ask in this order:**
1. Does the platform have a firm habit for it, and does the wrong form cause an error (back, dismiss, delete by swipe)? → the platform's.
2. Does one person do the same task on both within days? → same words, order and signs; the form may differ.
3. Is it what the product is known for, and does it cost no learning? → its own, everywhere.
4. None of these → the cheaper one that passes the accessibility check.

**Own part or native?** Native unless it cannot do the job. Whoever draws it anew also takes over reading aloud, text size, right to left, keyboard, and every new version of the system. Brand it by what the platform offers for that; an imitation of its look by hand ages with the next release.

## 2. One contract, several builds
| Shared once | For each platform |
|---|---|
| purpose, when not to use, variants, states, content rules, names, acceptance | control used, gesture and keys, sizes, motion, what is missing and why |

Name the part by its purpose (`Choice from a list`), and note what it is there: menu on the desktop, sheet on the phone. **A part missing on one platform** is listed as *not needed*, *planned* or *open*; an empty cell is read as "forgotten".

**Same features, or same result?** Same content and rights, always reachable; the way may be longer where the device suits it less. Something left out on purpose has a reason from use, not from the plan, and says where it can be done.

## 3. Tokens across platforms
| Point | Settle |
|---|---|
| Names | roles are the same; the spelling follows each language, made by rule, never by hand |
| Units | px, pt, dp are not one physical size and do not zoom alike. Text goes to the unit that follows the person's setting: rem on the web, sp on Android, scaling text styles on iOS |
| Type | roles shared; sizes and line heights set again for the platform's letters, tried with the real font, up to the largest text setting the platform offers |
| Colour | same role. A wide-gamut value needs its partner in sRGB; contrast is measured for what is shown |
| Height | role "raised" is shared; shadow, tint or material is the platform's means |
| Motion | purpose and order shared; duration, curve or spring of the platform |
| Targets | by input and platform: `xnm-input-and-gesture-design` |
| Forced colours (web) | the browser puts the person's own colours in place of the theme; backgrounds and shadows may vanish. Focus needs a real outline, a filled control a border (it may be transparent), "selected" more than a background. Do not theme it; use system colours only where a meaning would be lost |
| Differences | a platform's own value stands beside the shared one with a reason, not in a copied file |

If a large part of the roles has its own value on one platform, ask whether the "shared" ones were taken from one platform and called general.

## 4. Input, density, distance
Three separate questions, none answered by the width of the window: with what do they point (finger, mouse, keys, remote, voice, several at once), how dense may it be (skill, time, eyes), from how far do they look. A tablet with a mouse and a desktop with touch both exist: larger targets where a finger is *possible*, denser views as a choice of the person or the job.

**People's settings outrank everything here:** text size, contrast, less motion, forced colours, language and direction. Each is a condition the parts are tried in, not a version of the product.

**Languages** differ by platform too: fonts of the system, line breaks, plural forms, dates, mirrored icons. Shared: which texts exist and what they mean. Not shared: lengths and line heights "from the web".

## 5. Drift or difference
| Difference | Is |
|---|---|
| listed, with a reason from part 1 | intended |
| one platform ahead | normal; note the version of the contract each has reached |
| other words, order, meaning | fault, first to repair |
| other look, same role, no reason | small fault, or a missing line in the list |
| the platform changed its habits | look at own parts and imitations first; native ones mostly follow by themselves, and are looked at once |

Release each platform when it is ready; ask for the same **version of the contract**, not the same day. For changes of meaning (a sign, a word, the order of a payment): all platforms close together, as the same person sees both. Apps already installed cannot be called back: the old form lives as long as old versions do.

## Good when
Somebody who knows the product on one device does the task on another without asking · somebody who knows the device is not surprised · every difference is on the list · a new platform begins with contract and roles, not with a copy of screens.

**Example (invented).** Deleting a saved address. Same: "Delete address"; can be undone for 10 seconds; the one used by an open order cannot be deleted, and it says why. iOS: swipe on the row **and** delete in the detail. Android: detail, and a long press to choose several. Web: button in the row. Wrong: a dialog drawn in the manner of one platform on the other, or "Remove" in one app and "Delete" in the other.

Sources, read on 31 December 2026: one set of names, properties and values over surfaces that may keep their own design: [Shopify](https://shopify.dev/changelog/polaris-unified-and-for-the-web). Recognised as the same, not necessarily identical: [WCAG 2.2, Understanding 3.2.4](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html). Platforms may add tokens of their own: [Spectrum](https://spectrum.adobe.com/page/design-tokens). Habits and sizes of a platform change: look them up in its current guideline ([Apple](https://developer.apple.com/design/human-interface-guidelines/), [Android](https://developer.android.com/design/ui); not read again for this page). Questions and tables: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
