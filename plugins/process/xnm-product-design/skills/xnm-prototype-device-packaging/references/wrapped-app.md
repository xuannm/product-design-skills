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
