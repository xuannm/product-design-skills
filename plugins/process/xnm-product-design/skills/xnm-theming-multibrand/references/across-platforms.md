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
