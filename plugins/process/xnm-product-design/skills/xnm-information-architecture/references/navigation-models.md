# Navigation models

Choose after the structure is settled. The structure decides what exists; this file decides which part of it is always visible, and where.

## Inputs
Number of destinations at the first level · depth below them · devices and window sizes · how often people switch between destinations · one main task or many.

## Choice
| Model | Fits when | Does not fit when |
|---|---|---|
| **Tab bar** (bottom of a phone screen) | Few destinations of equal rank, switched often, on a phone | More destinations than the platform shows without a "More" entry; steps of one task; actions |
| **Side rail or sidebar** | Tablet and desktop; many destinations, or two levels that people switch between all day | Narrow windows; reading pages that need the full width |
| **Top bar** | Websites and tools on wide screens; short labels; a first level that rarely grows | Labels that grow in translation; more destinations than fit in one row at the smallest wide window |
| **Drawer** (behind an icon) | Destinations used rarely; the second place for what does not fit the tab bar | The main destinations: what is hidden is used less and says nothing about the content |
| **Hub** (start page with entries, back to the hub to change) | One task at a time, no switching; kiosks, set-up, settings | Work that moves between areas |
| **Local navigation** (inside a section) | A section with its own pages that people compare or read one after another | As a replacement for the global level |

Combine at most one global model with one local model per window size. The same destinations, in the same order, appear in every model a product uses (tab bar on the phone, rail on the tablet).

## Steps
1. Count the destinations of the first level per role. Use the role with the most.
2. Take the row by device and frequency.
3. Compare the count with the platform's number below. Too many: merge at the structure level, or move rarely used destinations to a drawer or a "More" entry. Do not shrink labels.
4. Check depth: from the third level on, add local navigation or breadcrumbs; the global model does not show it.
5. Check growth: which destinations are planned, and does the model still hold with them?
6. Record the rejected model and the reason.

## Numbers
| Number | Label | Source |
|---|---|---|
| Tab bar: 3 to 5 destinations on Android | Platform | Android Developers, Layouts and navigation patterns, https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns (extract read, December 2026) |
| Tab bar on iPhone: no fixed number; tabs that do not fit go behind "More" | Platform | Apple, Tab bars, https://developer.apple.com/design/human-interface-guidelines/tab-bars (extract read, December 2026) |
| Navigation rail: 3 to 7 destinations | Platform | Material Design 2, Navigation rail, https://m2.material.io/components/navigation-rail (extract read, December 2026; confirm for the current version) |
| Sidebar: no more than 2 levels | Platform | Apple, Sidebars, https://developer.apple.com/design/human-interface-guidelines/sidebars (extract read, December 2026) |
| Local navigation or breadcrumbs from level 3 | Judgement | Adjust to the product |
| One global and one local model per window size | Judgement | Adjust to the product |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Reason | "Tab bar, because apps have one." | "Four destinations, switched several times a day in the diary study, phone first: tab bar. The drawer lost because it hides Messages, the second top task." |
| Too many | Seven tabs with 9 pt labels | Two merged after the card sort; Settings moved to the profile |
| Devices | Another order on the desktop | Same five destinations and order in tab bar, rail and sidebar |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
