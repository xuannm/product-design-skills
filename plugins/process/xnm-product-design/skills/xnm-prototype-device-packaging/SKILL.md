---
name: xnm-prototype-device-packaging
description: "Put an HTML prototype on the phones and tablets of a user test: choose between a link, an installed web app and a wrapped native app, then prepare the files, the devices and the session setup. Use after the prototype is built. Not for building it (use xnm-figma-to-prototype), an app written in Kotlin or Swift (use xnm-native-prototype) or for releasing a product."
user-invocable: false
---

# Prototype Device Packaging

Use when a prototype works in a desktop browser and must now run in a participant's hand, full screen, without a browser bar, a lost connection or an update dialog spoiling the session. Choose the lightest way of delivery that removes those risks.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-prototype-device-packaging.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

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
