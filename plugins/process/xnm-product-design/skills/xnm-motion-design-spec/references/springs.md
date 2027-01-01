# Springs

For movements a finger can hold, or whose target can change on the way. A spring has no duration: how stiff it is and how much it is damped decide how long it takes, and a longer way does not take longer. So write stiffness and damping ratio, and add the time to rest as a reckoned figure for whoever plans around it.

## Values of Material 3
Two schemes with the same six names. **Spatial** moves place, size, corners. **Effects** changes colour and opacity and never overshoots.

| Token | For | Standard: stiffness, damping ratio | Expressive |
|---|---|---|---|
| fast spatial | switch, button, chip | 1400, 0.9 | 800, 0.6 |
| default spatial | part of the screen: sheet, drawer, card | 700, 0.9 | 380, 0.8 |
| slow spatial | the whole screen | 300, 0.9 | 200, 0.8 |
| fast · default · slow effects | colour and opacity beside the movement of the same row | 3800, 1 · 1600, 1 · 800, 1 | the same |

Standard for tools and for what happens often, expressive for few, prominent moments. A product takes one scheme and not a mixture by taste. Time to within 1 % of the target, reckoned by us: standard spatial about 0.14, 0.20 and 0.30 s; expressive about 0.22, 0.32 and 0.45 s, and the fast one shoots over by about 9 %: not for text, nor where the edge would show or cover something.

## The same spring elsewhere
| Where | How | Default spatial, standard |
|---|---|---|
| Android, Compose | `MaterialTheme.motionScheme.defaultSpatialSpec()`, or `spring(dampingRatio, stiffness)` | 0.9, 700 |
| iOS, SwiftUI | `.spring(duration:bounce:)`: duration = 2π / √stiffness, bounce = 1 − damping ratio | 0.24, 0.1 |
| A library that wants mass and damping | mass 1, damping = 2 × ratio × √stiffness | 1, 700, 47.6 |
| Web, CSS only | `linear()` with points reckoned from the spring, and a duration; before it a curve for old browsers | below |

A system has its own feel: on iOS the system's spring (`.smooth`, `.snappy`) comes before values carried over from Material, unless the product wants one feel everywhere and says so. Apple advises bounce 0 when in doubt, and care above about 0.4.

```css
/* default spatial, standard: 700 / 0.9 */
transition: transform 220ms cubic-bezier(0.2, 0, 0, 1);
transition: transform 220ms linear(0, 0.088, 0.265, 0.452, 0.615, 0.742, 0.835, 0.899, 0.941, 0.968, 0.984, 0.993, 1);
/* slow spatial, standard: 300 / 0.9 */
transition: transform 340ms linear(0, 0.09, 0.27, 0.459, 0.622, 0.748, 0.84, 0.903, 0.944, 0.97, 0.985, 0.994, 1);
```

`linear()` only looks like a spring: it starts without the speed it had. For what is dragged or often turned round on the web, a spring that runs in script (the Web Animations of the project's motion library), or a plain curve and the knowledge that it stops for a moment.

## Held by a finger
1. **While held:** one to one with the finger, no spring. At a limit it follows less and less, and returns.
2. **Letting go decides** by distance or speed, whichever says more: for instance past half the way, or faster than a stated speed in that direction. The thresholds are tried on a device; take the platform's own where a system part has one (a bottom sheet).
3. **The spring starts with the speed of the finger.** Limit that speed, so that a hard throw does not shoot over the edge.
4. **Caught again** while it runs: it stays under the finger where it is.
5. **Without the gesture** the same is reached: a button, Escape, the back action.

**Sources, read January 2027:** AndroidX, `StandardMotionTokens` and `ExpressiveMotionTokens` of Compose Material 3, https://github.com/androidx/androidx/tree/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens, and `MotionScheme`, https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme; which token for which size: Material Components for Android, Motion, https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md; Apple, `Spring`, https://developer.apple.com/documentation/swiftui/spring, and "Animate with springs", 2023, https://developer.apple.com/wwdc23/10158; `linear()` in all main browsers since December 2023, https://web-platform-dx.github.io/web-features-explorer/features/linear-easing. Times to rest, overshoot and the points for CSS are our own reckoning from the two values. Values may change: check the version the project uses.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
