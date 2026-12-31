# A change that feels natural

For a state that changes correctly and still feels abrupt, sluggish or made of parts, and for what happens when it is broken off. Durations, curves and tokens: `xnm-motion-design-spec`. How each state looks: `how-states-look.md` of `xnm-states-and-feedback-design`.

## From one state to the next
- **It stays the same thing.** What is the same before and after keeps its place, height and edge, and only the rest changes. "Save", "Saving", "Saved": one width, set by the longest word, also in the longest language.
- **The cause answers first,** where the finger or pointer is, then what follows from it, outwards. A total that changes before the switch has moved looks like an accident.
- **One main means for one change:** place, or size, or colour. The others follow or stay still.
- **Replaced or moved?** Another thing: a short cross-fade. The same thing elsewhere: it travels. A fade for something that travels loses the eye.
- **Numbers and short words** change at once, or roll if the direction matters; figures of one width, so that nothing shakes.
- **No flash.** An answer that comes at once shows no waiting sign; one that has appeared stays long enough to be seen. Both limits are tried with real times.
- **Done very often:** no movement beyond the press itself.

## When it is broken off
Settle these for every change that lasts longer than a blink:

| Meanwhile | Natural |
|---|---|
| turned back half-way | goes back from where it stands, in less time than the whole way |
| another target is chosen | goes on from place and speed to the new target; no stop, no jump to the end first |
| pressed again, quickly, many times | the last choice wins; steps are not queued up and played one after the other |
| released from a drag | keeps the speed of the hand, then settles; let go short of the threshold, it returns |
| the answer refuses it | returns the same way, and the reason stands at the control; other changes made meanwhile stay |
| new data arrives under the finger | waits, or enters without moving what is about to be pressed |
| the screen is left | the state is settled; the movement is not finished later |

**State and picture are two things.** The state, and what assistive technology is told, changes at once and once; the picture catches up. While it moves, the control already answers. With less motion wanted, the same table holds without the way between.

## For who builds it
- CSS transitions go on from the present value, and turned back they are shortened by the browser. Keyframes begin at their first frame again: for what can be interrupted take transitions or a spring.
- A fixed curve starts anew without the speed it had; a spring takes the speed over. So springs for what is dragged or changes its target often, curves for the rest.

## Look
Running, not as a still: at real speed, then ten times slower. Turn it back at a third, press five times fast, answer after 0, 300 and 3000 ms, let it fail. Nobody has seen it run: "not seen".

**Weak:** the drawer finishes opening before it listens, then closes. **Strong:** it turns round where it is and is shut in half the time.

**Sources:** W3C, CSS Transitions, part 3 (start from the present value, shorter way back), https://www.w3.org/TR/css-transitions; Apple, "Animate with springs", 2023 (speed is kept when the target changes; a curve cannot hold a starting speed), https://developer.apple.com/wwdc23/10158; Apple, Motion (let people cancel; little motion for what is frequent), https://developer.apple.com/design/human-interface-guidelines/motion. The rest is our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
