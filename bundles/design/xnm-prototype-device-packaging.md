# xnm-prototype-device-packaging

> Put an HTML prototype on the phones and tablets of a user test: choose between a link, an installed web app and a wrapped native app, then prepare the files, the devices and the session setup. Use after the prototype is built. Not for building it (xnm-figma-to-prototype), an app written in Kotlin or Swift (xnm-native-prototype) or for releasing a product.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/device-setup.md`

# Device setup for a test session

Before the first session (once per device):
- [ ] System and browser at the versions agreed for the study; automatic updates postponed.
- [ ] The prototype installed; the build name on its info screen matches the session plan.
- [ ] The prototype started once with the network off and one task completed.
- [ ] Language, region, text size, dark or light mode, and accessibility settings as the study needs; note them.
- [ ] Do-not-disturb on; notifications off for mail, chat and calendar; no personal accounts signed in.
- [ ] Auto-lock set long enough for a session; brightness fixed; orientation lock as tested.
- [ ] Screen recording or mirroring tried, with sound if the study records voice; storage has room for every session of the day.
- [ ] Charged; charger and a spare device at hand.
- [ ] Pinning tried: Guided Access (iOS, iPadOS) or screen pinning (Android), and the way out of it known to the moderator.

Before each session:
- [ ] Other apps closed; the prototype reset to its start state.
- [ ] Recording started; the participant's code (not name) spoken or noted at the start.
- [ ] Clean screen and case; volume as needed.

After each session:
- [ ] Export the prototype's log; stop and save the recording; name both with the participant code and the build.
- [ ] Move the files to the study's storage and delete them from the device.
- [ ] Reset the prototype.

After the study:
- [ ] Remove the prototype, recordings and test accounts from every device; turn updates and notifications back on.
- [ ] Withdraw the hosted address or expire the test build.

---

## File: `references/web-app-install.md`

# Installing a prototype as a web app

Three small files next to the prototype turn it into something that installs from the browser, opens full screen and starts without a network. Serve the folder over HTTPS; installation and service workers do not work from a file opened directly or over plain HTTP (except on `localhost`).

Folder:
```
index.html            the prototype
manifest.webmanifest
sw.js
icon-192.png
icon-512.png
```

`manifest.webmanifest`:
```json
{
  "name": "Refund prototype B",
  "short_name": "Prototype",
  "start_url": "./index.html",
  "scope": "./",
  "display": "standalone",
  "orientation": "portrait",
  "background_color": "#ffffff",
  "theme_color": "#ffffff",
  "icons": [
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
```
Use `"display": "fullscreen"` to hide the status bar as well, where the platform supports it.

In the `<head>` of `index.html`:
```html
<link rel="manifest" href="manifest.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes">
<link rel="apple-touch-icon" href="icon-192.png">
<meta name="robots" content="noindex">
```
and before `</body>`:
```html
<script>if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');</script>
```

`sw.js`, which stores every file at installation and then answers from that store:
```
const CACHE = 'prototype-refund-b';            // change this name for every build
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener('fetch', e => { e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request))); });
```

Install and prove it:
1. Open the HTTPS address on the device. On iPhone and iPad use Safari and choose Share, then Add to Home Screen. On Android use Chrome and choose Install app or Add to Home screen.
2. Open the prototype from its icon once while online.
3. Turn on aeroplane mode, close the prototype fully, open it from its icon and complete one task.
4. For a new build, change the `CACHE` name, publish, open the prototype online once, close it and open it again; check the build name on the info screen.

What to expect:
- Data kept by the page (the log, if you store it) belongs to the installed app on that device; export it before removing the app.
- An installed web app cannot use every native feature. If the test needs one that is missing on the target system, go to the wrapped native app.

---

## File: `references/wrapped-app.md`

# Wrap an HTML prototype as an app

Capacitor puts the web files into a native shell. The prototype stays HTML; a change is copied over, not written again. The controls are still those of a web page.

## Needed
Node (Capacitor 9 asks for 24 or newer, 8 for 22). Android: Android Studio. iPhone: a Mac with Xcode and an Apple account. Which versions belong together stands in Capacitor's "Environment setup"; look there first (looked up on 30 December 2026).

## Steps
```
mkdir wrapped && cd wrapped && npm init -y
mkdir www                                   the prototype goes in here, its first page is index.html
npm install @capacitor/core @capacitor/android @capacitor/ios
npm install -D @capacitor/cli
npx cap init "Tool library" com.example.toollibrary --web-dir www
npx cap add android
npx cap add ios
```
After each change of the prototype: `npx cap sync`. Then `npx cap open android` or `npx cap open ios`, and build and install as in `references/android.md` and `references/ios.md` of `xnm-native-prototype`: cable, developer mode, signature and the 7 days are the same there.

## Before the first session
- [ ] All fonts, pictures and scripts lie in `www`; nothing is loaded from an address.
- [ ] Nothing important lies under the camera, the rounded corners or the home bar: `viewport-fit=cover` and `env(safe-area-inset-…)`.
- [ ] The back gesture of Android goes one screen back in the prototype and does not close the app.
- [ ] The keyboard does not cover the field.
- [ ] Links, zoom and the long press of the browser are off where the real app would not have them.
- [ ] Network off, app closed, opened again: it starts and one task can be completed.

A device function (camera, vibration, notification) needs a plugin of its own, and iOS a sentence that says why. Leave out what the test does not need.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
