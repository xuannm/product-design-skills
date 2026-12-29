# Design: Meter reading 1.3

Synthetic example: product, people, documents and values are invented.

Web app for phones of Aldervik Water, page "Meter reading". Seven frames, each 390 × 844. State of 9 April 2026. Drawn screens: [screens.svg](screens.svg), without the empty lower part. The same list as data: [inventory.json](inventory.json). There is no Figma file behind this example; the node IDs are invented as well.

## 40:100 · MTR-010 Overview / reading due

Leads to: 40:200

| Node | Text | StringID | Component | Tokens | Size |
|---|---|---|---|---|---|
| 40:101 | Water meter | STR-MTR-001 | – | color/text/primary, text/title | 358 × 32 |
| 40:102 | Last reading, 4 October 2025 | STR-MTR-002 | – | color/text/secondary, text/body | 358 × 24 |
| 40:103 | 1284 m³ | value | – | color/text/primary, text/reading | 358 × 40 |
| 40:104 | Send your reading between 1 and 15 April. | STR-MTR-003 | – | color/text/primary, text/body | 358 × 24 |
| 40:105 | Enter reading | STR-MTR-004 | Button/primary | color/action/primary, text/button, radius/8 | 358 × 48 |

## 40:140 · MTR-010 Overview / reading sent

Leads to: 40:200

| Node | Text | StringID | Component | Tokens | Size |
|---|---|---|---|---|---|
| 40:141 | Water meter | STR-MTR-001 | – | color/text/primary, text/title | 358 × 32 |
| 40:142 | Sent on 9 April 2026 | STR-MTR-005 | – | color/text/secondary, text/body | 358 × 24 |
| 40:143 | 1342 m³ | value | – | color/text/primary, text/reading | 358 × 40 |
| 40:144 | You can correct it until 15 April. | STR-MTR-006 | – | color/text/primary, text/body | 358 × 24 |
| 40:145 | Correct reading | STR-MTR-007 | Button/secondary | color/border/default, text/button, radius/8 | 358 × 48 |

## 40:200 · MTR-020 Enter reading / default

Leads to: 40:300

| Node | Text | StringID | Component | Tokens | Size |
|---|---|---|---|---|---|
| 40:201 | Enter your reading | STR-MTR-010 | – | color/text/primary, text/title | 358 × 32 |
| 40:202 | Where do I find my meter? | STR-MTR-014 | Link | color/action/primary, text/body | 196 × 20 |
| 40:203 | Reading in m³ | STR-MTR-011 | Text field | color/border/default, text/body, radius/8 | 358 × 56 |
| 40:204 | Only the black digits | STR-MTR-012 | – | color/text/secondary, text/body | 358 × 24 |
| 40:205 | Add a photo (optional) | STR-MTR-015 | Button/secondary, icon/camera | color/border/default, text/button, radius/8 | 358 × 48 |
| 40:206 | Continue | STR-MTR-016 | Button/primary | color/action/primary, text/button, radius/8 | 358 × 48 |

## 40:240 · MTR-020 Enter reading / lower than last

Leads to: 40:300

| Node | Text | StringID | Component | Tokens | Size |
|---|---|---|---|---|---|
| 40:241 | Enter your reading | STR-MTR-010 | – | color/text/primary, text/title | 358 × 32 |
| 40:242 | Where do I find my meter? | STR-MTR-014 | Link | color/action/primary, text/body | 196 × 20 |
| 40:243 | Reading in m³: 1184 | STR-MTR-011 | Text field, state error | color/text/error, text/body, radius/8 | 358 × 56 |
| 40:246 | This is lower than your last reading (1284). Check the digits. | STR-MTR-013 | – | **fill #B3261E, no token**, text/body | 358 × 48 |
| 40:247 | Add a photo (optional) | STR-MTR-015 | Button/secondary, icon/camera | color/border/default, text/button, radius/8 | 358 × 48 |
| 40:248 | Continue | STR-MTR-016 | Button/primary | color/action/primary, text/button, radius/8 | 358 × 48 |

## 40:300 · MTR-030 Check reading / default

Leads to: 40:400, 40:200

| Node | Text | StringID | Component | Tokens | Size |
|---|---|---|---|---|---|
| 40:301 | Is this right? | STR-MTR-020 | – | color/text/primary, text/title | 358 × 32 |
| 40:302 | 1342 m³ | value | – | color/text/primary, text/reading | 358 × 40 |
| 40:303 | 58 m³ since 4 October 2025 | STR-MTR-022 | – | color/text/primary, text/body | 358 × 24 |
| 40:304 | Send reading | STR-MTR-023 | Button/primary | color/action/primary, text/button, radius/8 | 358 × 48 |
| 40:305 | Change | STR-MTR-025 | Button/secondary | color/border/default, text/button, radius/8 | 358 × 48 |

## 40:340 · MTR-030 Check reading / unusually high

Leads to: 40:400, 40:200

| Node | Text | StringID | Component | Tokens | Size |
|---|---|---|---|---|---|
| 40:341 | Is this right? | STR-MTR-020 | – | color/text/primary, text/title | 358 × 32 |
| 40:342 | 1696 m³ | value | – | color/text/primary, text/reading | 358 × 40 |
| 40:343 | 412 m³ since 4 October 2025 | STR-MTR-022 | – | color/text/primary, text/body | 358 × 24 |
| 40:344 | This is much more than usual. A photo of the meter helps us to check it. | STR-MTR-021 | Banner/warning, icon/warning | color/surface/warning, color/text/primary, text/body | 358 × 104 |
| 40:345 | Add a photo | STR-MTR-026 | Button/primary, icon/camera | color/action/primary, text/button, radius/8 | 358 × 48 |
| 40:346 | Send without photo | STR-MTR-024 | **Button/secondary, detached** | color/border/default, text/button, radius/8 | 358 × 48 |
| 40:347 | Change | STR-MTR-025 | Button/secondary | color/border/default, text/button, radius/8 | 358 × 48 |

## 40:400 · MTR-040 Reading sent

Leads to: 40:140

| Node | Text | StringID | Component | Tokens | Size |
|---|---|---|---|---|---|
| 40:401 | (check mark) | – | icon/check-circle | color/action/primary | 48 × 48 |
| 40:402 | Reading sent | STR-MTR-030 | – | color/text/primary, text/title | 358 × 32 |
| 40:403 | 1342 m³. We use it for your bill in May. You will get a confirmation by email. | STR-MTR-031 | – | color/text/primary, text/body | 358 × 72 |
| 40:404 | Done | STR-MTR-032 | Button/primary | color/action/primary, text/button, radius/8 | 358 × 48 |

## Tokens used

| Token | Value, light mode |
|---|---|
| color/text/primary | #1A1A1A |
| color/text/secondary | #8A8A8A |
| color/text/error | #B3261E |
| color/text/on-action | #FFFFFF |
| color/action/primary | #0A5C6B |
| color/surface/default | #FFFFFF |
| color/surface/warning | #FFF4D6 |
| color/border/default | #767676 |
| space/16 | 16 |
| radius/8 | 8 |
| text/title | 24/32 semibold |
| text/body | 16/24 regular |
| text/button | 16/24 semibold |
| text/reading | 32/40 semibold |

Text size as size/line height. The library has no dark mode.

## Components used

`Button/primary` and `Button/secondary` (default, pressed, focused, disabled), `Text field` (default, focused, error), `Link` (default, focused), `Banner/warning`, icons `camera`, `warning`, `check-circle`.
