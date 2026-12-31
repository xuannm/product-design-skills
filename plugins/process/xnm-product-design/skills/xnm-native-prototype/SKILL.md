---
name: xnm-native-prototype
description: "Write a prototype as a real Android app (Kotlin, Compose) or iPhone app (Swift, SwiftUI) with simulated data, from an agreed flow, screens or an HTML prototype, and bring it onto a phone. Use when a test needs what only a native app gives: the platform's own controls, gestures, keyboard, screen reader, haptics or sensors. Not for a prototype in the browser (xnm-figma-to-prototype), putting an HTML prototype on phones (xnm-prototype-device-packaging) or code for a release."
user-invocable: false
---

# Native Prototype

Use when people should hold the feature in their hand as an app of their platform, and the answer of a server can be simulated. The code answers a question of the design. It is no first version of the product, and it says so.

## First ask whether it has to be native
| What the test needs | Enough |
|---|---|
| Order, words, decisions, layout | HTML prototype by a link |
| Full screen, an icon, works without a network | HTML prototype, installed as a web app |
| One device function that a wrapper has a plugin for (camera, vibration, notification) | HTML prototype, wrapped |
| The platform's own controls, back gesture, keyboard, large letters or screen reader as in the real app; sensors; long lists under the thumb; a small widget or a live status | Native |

The first three belong to `xnm-prototype-device-packaging`. Native costs the same screens a second time for each platform. One platform first, the one most participants use; the second only when the question differs there.

## Inputs
- The agreed flow and screens, or the HTML prototype, with their states. Not agreed yet: go back to `xnm-figma-to-prototype`, where a change costs minutes.
- The question the test has to answer, and the tasks (`xnm-prototype-plan`).
- What is known about the technology, and the open questions `TQ-` with what is assumed (`xnm-technical-input-to-design`).
- The platform, the oldest system version and the devices of the test; whose they are.
- What is there to build with: a computer with Android Studio; a Mac with Xcode; an Apple account, paid or not. Or a build service.

## Process
1. **Cut it down.** Only the screens of the tasks, plus one wrong turn for each. Everything else is a visible "not part of this prototype".
2. **Start from the starter.** `scripts/native_start.py both <new folder> --name "…" --id com.example.…` writes small projects that hold an invented feature: a list, a detail, one request and its five answers, a page for the moderator, a log. Read `references/android.md` or `references/ios.md` for the platform in question. There is a project of the team: work on a branch of it, in its architecture and with its components, not in the starter.
3. **Put the data into one file,** `Simulated`. Screens ask it and know nothing about time, chance or servers. Invented names, believable lengths, one very long value, an empty list. No real people, no copied customer data.
4. **Build the screens from the platform's controls** (Material 3, SwiftUI) with the team's colours and type on top. Where the product may be itself and where the platform goes first: `references/platform-look.md`. Every state in the state list gets its screen; every state can be opened directly by its name.
5. **Simulate honestly.** Each request has the answers ok, slow, failed, refused, and none at all. "Done" stands on the screen only after the answer. A waiting time or limit nobody confirmed is an assumption with its `TQ-` in a comment beside the number.
6. **Moderator's page:** build label, the next answer, start again from the beginning, give out the log. The participant does not need it.
7. **Build it, start it, walk the tasks.** Where that is possible here, do it, and take the pictures through part 3 of `visual-gate.md` of `xnm-visual-design-review`. Where it is not, say which command the user runs, and write "not built" at the top.
8. **Bring it to the device** as the reference of the platform says, then the device list in `xnm-prototype-device-packaging`, then `xnm-prototype-test-readiness`.
9. **Say what it proves.** That people understand and manage it: yes, after a test. That it can be built, is fast enough or the server answers like this: no. List what is simulated beside what engineering has to confirm.

## What each platform asks for
Looked up on 30 December 2026. Look it up again before a date is promised.

| | Android | iPhone and iPad |
|---|---|---|
| Computer | Windows, macOS or Linux with Android Studio | A Mac with Xcode. Without a Mac: a build service that has one |
| Account | None for your own devices | An Apple account. Without paid membership the app runs on your own registered devices and **ends after 7 days**; then it is built and installed again |
| Onto the phone | By cable (`adb`), or by handing over the APK | By cable from Xcode; for people elsewhere TestFlight, with paid membership |
| Can stop you | On certified devices in Brazil, Indonesia, Singapore and Thailand, since 30 September 2026, an app of an unregistered developer goes on only by `adb` or the longer way in the settings; other countries are to follow from 2027 | A build for the simulator does not run on a phone. A signature needs a person's account: never ask for the password or a key |

## Rules
| Code | Rule |
|---|---|
| NTP-01 | Native only when the test needs something the lighter ways cannot give; the reason is written down |
| NTP-02 | Everything simulated stands in one place, and the app has no permission or code to reach a network |
| NTP-03 | No success is shown before the simulated answer; no answer is a state of its own |
| NTP-04 | Every state can be opened directly, and one action brings the app back to the beginning |
| NTP-05 | Letters grow with the system setting, targets keep the platform's size, every control has a name for the screen reader |
| NTP-06 | "Built", "started", "runs on the simulator" and "runs on this phone" are four statements. Each is made only after it happened, with version and device |
| NTP-07 | Versions of tools and libraries are looked up, never written from memory |
| NTP-08 | Signing, accounts and installing on somebody's phone are done by the person. No password, key or certificate goes into the project or the chat |
| NTP-09 | The code is marked as a prototype. What would have to be new for a release is listed: data, security, tests, analytics |

## Output
```
# Native prototype – <feature> – <build label>
## State: built / started / on which device · or: not built, and the command to run
## Why native, and on which platform first
## Tasks and screens; what is not part of it
## Files: where the screens are, where the simulated data is
## Simulated: what · behaves how · assumed or given (source) · TQ-ID · who confirms
## Onto the device: steps, account, when it stops working
## How to open each state, change the answer, start again, get the log
## What it does not prove
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
