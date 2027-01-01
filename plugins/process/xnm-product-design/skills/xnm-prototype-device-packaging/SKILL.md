---
name: xnm-prototype-device-packaging
description: "Put an HTML prototype on the phones and tablets of a user test: choose between a link, an installed web app and a wrapped native app, then prepare the files, the devices and the session setup. Use after the prototype is built. Not for building it (xnm-figma-to-prototype), an app written in Kotlin or Swift (xnm-native-prototype) or for releasing a product."
user-invocable: false
---

# Prototype Device Packaging

Use when a prototype works in a desktop browser and must now run in a participant's hand, full screen, without a browser bar, a lost connection or an update dialog spoiling the session. Choose the lightest way of delivery that removes those risks.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-prototype-device-packaging.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The prototype (one HTML file, or a small folder).
- The devices: whose they are (the lab's or the participants' own), models, operating system versions, how many.
- Where the test happens: lab, on site, remote; and whether a network connection can be relied on.
- What the test needs from the device: full screen, orientation, camera, location, notifications, hardware keys.
- The accounts and tools the team has: a place to host files, developer accounts for the app stores, a computer that can build apps.

## Process
1. **Choose the level of delivery** by the first row that fits:
   | Level | What the participant gets | Choose when | Costs |
   |---|---|---|---|
   | 1 · Link | A page in the browser | Remote unmoderated tests; participants' own devices; a quick first round | Browser bars visible; needs a connection unless the file is on the device |
   | 2 · Installed web app | An icon on the home screen that opens full screen and works offline | Lab or field tests on the team's devices; the prototype should feel like an app | A hosted HTTPS address for installation; a manifest and a service worker |
   | 3 · Wrapped native app | A real installed app that shows the web files | The test needs a device function, hardware keys, a kiosk, or distribution through a testing channel | A build computer, signing, for some ways a paid account, more time |
   | Native code | An app of the platform | Its own controls, gestures or screen reader are part of the question | The screens once more for each platform: `xnm-native-prototype` |
   Do not go a level higher than the test needs: each level adds days and ways to fail.
2. **Level 1, link.** Host the file at an address that is not indexed and can be withdrawn; or copy the file onto the device and open it locally. Check it in the exact browser the participants will use. For remote tests, give a short address and a fallback.
3. **Level 2, installed web app.** Follow `references/web-app-install.md`: add a web app manifest (name, icons, `display` set to `standalone` or `fullscreen`, orientation, colours), a service worker that caches every file so that the prototype starts offline, serve over HTTPS, then install on each device from the browser's "Add to Home Screen" or "Install app". Start it once with the network off to prove that it works offline.
4. **Level 3, wrapped native app.** Put the same web files in a native shell with a wrapper tool (Capacitor is the common choice; commands and checks: `references/wrapped-app.md`), then:
   | Platform | Ways to get it onto test devices | Needs |
   |---|---|---|
   | Android | Install the APK file directly; or the store's internal testing channel | For a direct install, the device setting that allows installing from this source |
   | iOS and iPadOS | TestFlight; or an ad hoc build for registered devices; or a direct install from the build computer by cable | A Mac to build, always. By cable to your own devices an Apple account without paid membership is enough, but the app ends after 7 days. TestFlight and ad hoc builds: a paid account; device registration for ad hoc |
   Store rules, tester limits and build expiry change: check the store's current documentation before promising a date. Build early; a first signing takes longer than expected.
5. **Prepare each device** with the list in `references/device-setup.md`: charge, updates and notifications off, do-not-disturb on, brightness fixed, auto-lock long, orientation as tested, text size and language as the study needs, other apps closed, the prototype pinned to the screen (Guided Access on iOS, screen pinning on Android) when participants should not leave it.
6. **Plan the recording:** screen recording on the device, or mirroring to a computer, plus the prototype's own log; where the files go after each session and who deletes them from the device.
7. **Label the build.** The build name on the info screen matches the name in the session notes, so that findings can be tied to the version tested.
8. **Do a dry run** on the real device, in the real place, with the recording running; then run `xnm-prototype-test-readiness`.
9. **Plan the end:** remove the prototype, the recordings and any accounts from the devices; withdraw the hosted address; expire the test build.

## Rules
| Code | Rule |
|---|---|
| PDP-01 | The level of delivery is the lowest that meets the test's needs, and the reason is written down |
| PDP-02 | The prototype starts and completes every task with the network off, unless the test is about the network |
| PDP-03 | It is tried on the exact device model, operating system version and browser of the test |
| PDP-04 | The participant sees no browser bar, system dialog or notification that is not part of the test |
| PDP-05 | A hosted prototype is at an address that is not indexed, shows unreleased design only to invited people, and is withdrawn after the study |
| PDP-06 | Every device shows the same build, and the build name is recorded in the session notes |
| PDP-07 | On participants' own devices nothing is installed without their agreement, and removal is explained |
| PDP-08 | Recordings and logs leave the device after each session and are deleted from it |
| PDP-09 | Store and signing steps start early enough to fail once before the first session |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Level | A wrapped native app for a five-person hallway test | A link, or the file on the lab's tablet |
| Network | Hosted page; the venue's network drops in session 2 | Installed web app, proven with the network off |
| Chrome | Address bar and tabs visible; participant navigates away | Full-screen installed app, pinned to the screen |
| Interruptions | A calendar reminder appears mid-task | Do-not-disturb on, notifications off, updates postponed |
| Version | "The latest one" | "Build refund-test-b, 14 Jan", shown on the info screen and in the notes |
| iOS timing | Signing started the evening before | Test build installed on two devices a week ahead |
| After | Prototype and recordings left on a shared tablet | Removed the same day; hosted address withdrawn |

## Output
```
# Device packaging – <prototype build> – <date>
## Test needs and the level chosen, with the reason
## Delivery steps for this level (files, hosting or build, installation)
## Device list: model · system version · browser · owner · build installed · checked offline
## Device setup checklist, per device
## Recording and log: method, storage, deletion
## Dry run: date, place, result, problems fixed
## Clean-up plan and date
## Risks and fallbacks (spare device, link as fallback)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
