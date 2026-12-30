# Android: Kotlin and Compose

## What the starter holds
| File | Holds |
|---|---|
| `app/src/main/java/prototype/app/Simulated.kt` | The content, the answers, the log, the way back to the beginning |
| `app/src/main/java/prototype/app/MainActivity.kt` | The screens, the words of each state, the moderator's page |
| `app/src/main/AndroidManifest.xml` | Name of the app. No permission for the network |
| `build.gradle.kts`, `app/build.gradle.kts` | Versions and the ID |

Versions, looked up on 30 December 2026: Android Gradle plugin 9.5.0 (needs Gradle 9.6.0 or newer and JDK 17), Kotlin 2.4.21, Compose BOM 2026.12.00, activity-compose 1.13.1, API level 37.1 to compile, 37 as target. Since version 9 the Android plugin compiles Kotlin itself: `org.jetbrains.kotlin.android` is not applied any more, and the Compose plugin has the version of Kotlin. Newer ones: Android Studio offers them; change them together.

## Build
Android Studio: open the folder `android`, wait for the first download, press Run. Without it, with the Android SDK and Gradle installed:
```
gradle wrapper --gradle-version 9.6.0      once; writes gradlew
./gradlew assembleDebug                    app/build/outputs/apk/debug/app-debug.apk
```

## Onto a phone
1. On the phone: tap the build number seven times under "About phone", then switch on USB debugging in the developer options. Switch it off after the study.
2. By cable: `adb devices` shows the phone, `adb install -r app-debug.apk` installs.
3. Without a cable: hand over the APK; the phone asks whether this source may install. On certified devices in some countries an app of an unregistered developer takes the longer way or a cable: table in `SKILL.md`.
4. For people elsewhere: a testing channel of the store or a distribution service, with an account of the team.

A debug build is slower than a release. Do not judge speed or smoothness from it.

## Open a state directly
```
adb shell am start -n com.example.toollibrary/prototype.app.MainActivity --es screen drill --es net REFUSE
```
The first part is the ID of the app, the second stays as it is. `net` is one of OK, SLOW, FAIL, REFUSE, LOST. Stop the app before (`adb shell am force-stop <ID>`), or it opens as it was.

## Replace the feature
1. `Simulated.kt`: the data class, the invented content, the states of the one object the feature is about.
2. `message` and `short`: the words of every state, from the text list of the design.
3. The screens: one function for each, a name for each in `App`.
4. The colours and type of the team go into `MaterialTheme`, light and dark. Not into single screens.
5. Turn the phone, set the letters to the largest size, switch on TalkBack: walk the main task once each.

## What often goes wrong
| Seen | Cause |
|---|---|
| "Unsupported class file" or a demand for JDK 17 | Gradle runs with another Java |
| The plugin asks for a newer Gradle | The versions were not changed together |
| Content under the status bar | A screen without the padding that `Scaffold` hands in |
| The app begins in the middle of the last session | It was not stopped, or "Start again" was not pressed |
| `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | A build of another computer has another debug key: remove the old app first |
