# xnm-native-prototype

> Write a prototype as a real Android app (Kotlin, Compose) or iPhone app (Swift, SwiftUI) with simulated data, from an agreed flow, screens or an HTML prototype, and bring it onto a phone. Use when a test needs what only a native app gives: the platform's own controls, gestures, keyboard, screen reader, haptics or sensors. Not for a prototype in the browser (xnm-figma-to-prototype), putting an HTML prototype on phones (xnm-prototype-device-packaging) or code for a release.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/android.md`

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

---

## File: `references/ios.md`

# iPhone and iPad: Swift and SwiftUI

## What the starter holds
| File | Holds |
|---|---|
| `Prototype/Simulated.swift` | The content, the answers, the log, the way back to the beginning |
| `Prototype/PrototypeApp.swift` | The screens, the words of each state, the moderator's page |
| `Prototype.xcodeproj` | The project. A new file in the folder `Prototype` belongs to it by itself |

Needs iOS 17 on the device and Xcode 16 or newer, for a phone always an Xcode that knows its system version.

## Build and start
A Mac is needed. In Xcode: open `Prototype.xcodeproj`, choose a simulator, press Run. Or:
```
xcodebuild -project Prototype.xcodeproj -scheme Prototype -sdk iphonesimulator -destination "generic/platform=iOS Simulator" -derivedDataPath build build
xcrun simctl install booted build/Build/Products/Debug-iphonesimulator/Prototype.app
```
No Mac: a build service with macOS builds it and can start it in a simulator. That gives pictures, and no app for a phone; for this it needs the signature of a developer account.

## Onto a phone
1. Xcode, Settings, Accounts: the person signs in with their own Apple account. Nobody else sees the password.
2. Target `Prototype`, Signing & Capabilities: choose the team. The ID has to be one nobody else uses.
3. On the phone: Settings, Privacy & Security, Developer Mode on; it restarts.
4. Connect the phone, choose it in Xcode, press Run. The first time iOS asks to trust the developer: Settings, General, VPN & Device Management.

| Account | What it allows |
|---|---|
| Without paid membership | Your own devices, up to 3, up to 3 apps on each; the app ends after 7 days and is then built and installed again. Plan the study inside these days or install on the morning |
| With paid membership | TestFlight: up to 100 testers of the team, up to 10,000 others after a review of the first build; a build lives 90 days |

Looked up on 30 December 2026 at developer.apple.com, "Compare memberships" and "TestFlight overview". Look again before you promise a date.

## Open a state directly
Launch arguments, in the scheme under Run, Arguments, or in the simulator:
```
xcrun simctl launch booted com.example.toollibrary -screen drill -net refuse
```
`net` is one of ok, slow, fail, refuse, lost.

## Replace the feature
1. `Simulated.swift`: the struct, the invented content, the states of the one object the feature is about.
2. `message` and `short`: the words of every state, from the text list of the design.
3. The screens: one `View` each, reached by its name in `navigationDestination`.
4. The team's colour as `AccentColor` or `.tint` at the top; type as text styles, so that letters grow with the setting.
5. Turn the phone, set the letters to the largest size, switch on VoiceOver: walk the main task once each.

## What often goes wrong
| Seen | Cause |
|---|---|
| "No account for team", "No profiles" | No team chosen, or the ID is taken: change it |
| "Untrusted Developer" on the phone | Step 4 is missing |
| The app no longer opens after a week | Built without paid membership: build and install again |
| Xcode does not know the phone | The system of the phone is newer than Xcode |

---

## File: `references/platform-look.md`

# The look of an app on its platform

For any app design for iPhone, iPad or Android, drawn or built: where the product may be itself, and where the platform goes first. Looked up on 31 December 2026; both platforms change every year, so look again before a rule decides something.

## 1. Two layers
| Layer | Whose | So |
|---|---|---|
| **Handling:** bars, back, sheets, menus, switches, pickers, keyboard, share, system questions | the platform's | its own parts, its places, its movement. A copy that is nearly right is worse than either |
| **Content:** what people come for, and how it is shown | the product's | here is the room for composition, colour, type, pictures, one part nobody else has |

Decide first which **one or two parts** the product makes itself: those on which its content depends (the player, the card, the timeline). All else is taken as it comes. A part of our own has all states, large text, the screen reader, dark, turned device, and the gestures people try on it. What is dragged also looks as large as a finger needs; a wide touch area round a thin handle is not seen.

"Would people of this phone find it strange?" is asked for the first layer, "would they know whose app it is, without the logo?" for the second. An app has to pass both.

## 2. Where character goes
| Means | iPhone, iPad | Android |
|---|---|---|
| Colour | in the content, under the bars, which take it up; the accent for the main action and the state, not for every control | in the colour roles of the theme. Decide whether the person's own colours (dynamic colour) may replace the brand's: yes for a tool, seldom where colour carries meaning |
| Type | own face for titles, the system's for long and small text; it has to grow with the setting | own face in the roles of the type scale; sizes that grow |
| Depth | bars and controls float on the system's glass. Content does not get it: grounds and standard materials there | steps of ground by role first; shadow for what floats |
| Corner and shape | follow the edge of the device and of the sheet around it | the scale of shapes in the theme; a special shape for one moment, not for every button |
| Movement | the system's transitions; own movement inside the content | the scheme of the theme; the lively one for few moments |
| Icons | the system's symbols for common actions, in the weight of the text | the same, with its own set; own ones for own things |
| Logo | not on every screen; the start screen is no poster | the same |

## 3. Not one drawing for two
Shared: content, order, words, the own part, colour and type by role. Apart: bars and the way back, sheets and dialogs, date and choice, switches, share, the place of the main action, text styles. Draw both for the hardest screen first; the simple ones follow. One look for both on purpose (a game, a player, a kiosk) is possible: then back, text size, safe areas and screen reader still belong to each platform.

Signs that it was carried over: a menu behind three lines although there is room for tabs; a back arrow drawn in the content; a web button over the whole width at every step; cards with shadows where the platform has a grouped list; things that show only under a mouse; an iPhone switch on Android.

## 4. Look, on a device or its simulator
| Try | Right when |
|---|---|
| The brightest and the busiest content under the bars | labels stay readable, also with the person's own setting for clear or tinted glass (iOS 27) |
| Largest text | nothing is cut; what stood beside goes below |
| Dark, more contrast, less transparency, less motion | the levels are still told apart |
| Back by gesture from every screen, half-way and let go | it follows the finger and nothing is lost |
| One hand, thumb | the main action is in reach |
| Next to three good apps of the platform | it belongs there, and it is not one of them |

In a browser or a design file this is "drawn after the platform", not "seen on it".

## Sources
Apple: Branding (changed 9 September 2026: brand colour moves from controls into the content), Materials (no Liquid Glass in the content layer), Color, https://developer.apple.com/design/human-interface-guidelines/branding; "Communicate your brand identity on iOS", WWDC26, session 251, https://developer.apple.com/videos/play/wwdc2026/251/. The setting for glass in iOS 27: MacStories, review of iOS 27, https://www.macstories.net/stories/ios-and-ipados-27-review/2/. Android: Material Design 3 in Compose (themes, tonal grounds, dynamic colour), https://developer.android.com/develop/ui/compose/designsystems/material3. Two layers is Apple's division; using it for Android, the signs in part 3 and the tests are our own judgement.

---

## File: `scripts/native_start.py`

```python
#!/usr/bin/env python3
"""Write a small native prototype with simulated data to begin from: Android (Kotlin, Compose) and iOS (Swift, SwiftUI).

    python native_start.py android|ios|both <new folder> --name "Tool library" --id com.example.toollibrary [--build name]

The projects hold an invented feature (borrow a tool) with a list, a detail, one request, its five answers, a page for the moderator, a log and
a way back to the beginning. Replace the content and the screens; keep the parts in Simulated.kt and Simulated.swift apart from the screens.
The script builds nothing and installs nothing: that needs the Android SDK, or Xcode on a Mac. It writes only into a folder that is new or empty.
Python standard library only."""
import argparse
import datetime
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent / "starter"
ID = re.compile(r"[a-z][a-z0-9]*(\.[a-z][a-z0-9]*){1,}")
KOTLIN = {"as", "break", "class", "continue", "do", "else", "false", "for", "fun", "if", "in", "interface", "is", "null", "object", "package", "return",
          "super", "this", "throw", "true", "try", "typealias", "typeof", "val", "var", "when", "while", "int", "new", "public", "private", "static", "void"}


def faults(name, ident, build):
    out = []
    if not name.strip() or len(name) > 30 or re.search(r"[\"\\$<>&'\n]", name):
        out.append("the name needs 1 to 30 characters, without quotes, backslash, $, <, > and &")
    if not ID.fullmatch(ident) or set(ident.split(".")) & KOTLIN:
        out.append("the ID needs small letters and digits in at least two parts, such as com.example.toollibrary, and no word of the programming language")
    if not re.fullmatch(r"[\w. -]{1,40}", build):
        out.append("the build needs 1 to 40 letters, digits, dots, blanks or hyphens")
    return out


def write(platform, folder, name, ident, build):
    """The files that were written, as paths inside the folder."""
    done = []
    for source in sorted(p for p in (HERE / platform).rglob("*") if p.is_file()):
        target = folder / platform / source.relative_to(HERE / platform)
        text = source.read_text(encoding="utf-8")
        for mark, value in (("__NAME__", name), ("__ID__", ident), ("__BUILD__", build)):
            text = text.replace(mark, value)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        done.append(target.relative_to(folder).as_posix())
    return done


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("platform", choices=("android", "ios", "both"))
    ap.add_argument("folder")
    ap.add_argument("--name", required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--build", default="first " + datetime.date.today().isoformat())
    a = ap.parse_args(argv)
    folder, bad = pathlib.Path(a.folder), faults(a.name, a.id, a.build)
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        bad.append("%s is there already and not empty; nothing was written" % folder)
    for b in bad:
        print("error:", b)
    if bad:
        return 1
    for platform in ("android", "ios") if a.platform == "both" else (a.platform,):
        print("%s: %d files in %s" % (platform, len(write(platform, folder, a.name, a.id, a.build)), folder / platform))
    print("NOT BUILT. Android: open the folder in Android Studio, or `gradle wrapper` once and `./gradlew assembleDebug`. iOS: open Prototype.xcodeproj in Xcode on a Mac.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/starter/android/app/build.gradle.kts`

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.plugin.compose")
}
android {
    namespace = "prototype.app"
    compileSdk {
        version = release(37) { minorApiLevel = 1 }
    }
    defaultConfig {
        applicationId = "__ID__"
        minSdk = 26
        targetSdk = 37
        versionCode = 1
        versionName = "__BUILD__"
    }
    buildFeatures { compose = true }
}
dependencies {
    implementation(platform("androidx.compose:compose-bom:2026.12.00"))
    implementation("androidx.compose.material3:material3")
    implementation("androidx.activity:activity-compose:1.13.1")
}

---

## File: `scripts/starter/android/app/src/main/AndroidManifest.xml`

<?xml version="1.0" encoding="utf-8"?>
<!-- No permission for the network: a prototype with simulated data cannot send anything. -->
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application
        android:allowBackup="false"
        android:label="__NAME__"
        android:supportsRtl="true"
        android:theme="@android:style/Theme.Material.Light.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>

---

## File: `scripts/starter/android/app/src/main/java/prototype/app/MainActivity.kt`

package prototype.app

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.clickable
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.ListItem
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.launch

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        // Open a state directly: adb shell am start -n __ID__/prototype.app.MainActivity --es screen drill --es net REFUSE
        val start = intent.getStringExtra("screen") ?: "list"
        intent.getStringExtra("net")?.let { name -> Net.entries.find { it.name == name }?.let { Simulated.net = it } }
        setContent {
            MaterialTheme(if (isSystemInDarkTheme()) darkColorScheme() else lightColorScheme()) { App(start) }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun App(start: String) {
    var screen by rememberSaveable { mutableStateOf(start) }
    val scope = rememberCoroutineScope()
    val tool = Simulated.tools.find { it.id == screen }
    val go = { to: String -> Simulated.note("screen $to"); screen = to }
    BackHandler(enabled = screen != "list") { go("list") }
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(tool?.name ?: if (screen == "info") "About this prototype" else "__NAME__", Modifier.semantics { heading() }) },
                navigationIcon = { if (screen != "list") TextButton({ go("list") }) { Text("Back") } },
                actions = { if (screen == "list") TextButton({ go("info") }) { Text("Prototype") } },
            )
        },
    ) { inner ->
        val place = Modifier.padding(inner).fillMaxSize()
        when {
            tool != null -> ToolScreen(tool, place) { scope.launch { Simulated.ask(tool) } }
            screen == "info" -> InfoScreen(place)
            else -> ListScreen(place, go)
        }
    }
}

@Composable
fun ListScreen(modifier: Modifier, open: (String) -> Unit) {
    LazyColumn(modifier) {
        items(Simulated.tools, key = { it.id }) { tool ->
            ListItem(
                headlineContent = { Text(tool.name) },
                supportingContent = { Text(short(Simulated.stands[tool.id]) ?: tool.owner) },
                modifier = Modifier.clickable { open(tool.id) },
            )
            HorizontalDivider()
        }
    }
}

@Composable
fun ToolScreen(tool: Tool, modifier: Modifier, ask: () -> Unit) {
    val stand = Simulated.stands[tool.id] ?: Stand.FREE
    Column(modifier.verticalScroll(rememberScrollState()).padding(16.dp), Arrangement.spacedBy(16.dp)) {
        Text("Lent by ${tool.owner}", style = MaterialTheme.typography.bodyLarge)
        Text(message(stand, tool), Modifier.semantics { liveRegion = LiveRegionMode.Polite }, style = MaterialTheme.typography.bodyLarge)
        when (stand) {
            Stand.FREE -> Wide("Ask to borrow", true, ask)
            Stand.WAITING -> Wide("Waiting for an answer", false, ask)
            Stand.FAILED -> Wide("Ask again", true, ask)
            else -> Unit
        }
    }
}

@Composable
private fun Wide(label: String, enabled: Boolean, act: () -> Unit) =
    Button(act, Modifier.fillMaxWidth().heightIn(min = 48.dp), enabled) { Text(label) }

/** What the moderator needs. It is no part of the product. */
@Composable
fun InfoScreen(modifier: Modifier) {
    val context = LocalContext.current
    Column(modifier.verticalScroll(rememberScrollState()).padding(16.dp), Arrangement.spacedBy(8.dp)) {
        Text("Build __BUILD__. All content and all answers are simulated; nothing leaves this device.")
        Text("The next answer", Modifier.semantics { heading() }, style = MaterialTheme.typography.titleMedium)
        Net.entries.forEach { net ->
            ListItem(
                headlineContent = { Text(net.name.lowercase()) },
                leadingContent = { RadioButton(Simulated.net == net, null) },
                modifier = Modifier.clickable { Simulated.net = net },
            )
        }
        Wide("Start again from the beginning", true) { Simulated.reset() }
        Wide("Give out the log, ${Simulated.log.size} entries", Simulated.log.isNotEmpty()) {
            val send = Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, Simulated.log.joinToString("\n"))
            context.startActivity(Intent.createChooser(send, null))
        }
    }
}

fun short(stand: Stand?): String? = when (stand) {
    Stand.WAITING -> "Asked, no answer yet"
    Stand.CONFIRMED -> "Yours to pick up"
    Stand.REFUSED -> "Not available"
    Stand.FAILED -> "The request was not sent"
    Stand.NO_ANSWER -> "Not known whether it arrived"
    else -> null
}

fun message(stand: Stand, tool: Tool): String = when (stand) {
    Stand.FREE -> "Free today."
    Stand.WAITING -> "Your request is on its way."
    Stand.CONFIRMED -> "Confirmed. Pick it up from ${tool.owner} today."
    Stand.REFUSED -> "Somebody else has it until tomorrow. Nothing was reserved for you."
    Stand.FAILED -> "The request was not sent. You can ask again."
    Stand.NO_ANSWER -> "No answer came, so it is not known whether the request arrived. Ask ${tool.owner} before you ask a second time."
}

---

## File: `scripts/starter/android/app/src/main/java/prototype/app/Simulated.kt`

package prototype.app

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import kotlinx.coroutines.delay
import kotlinx.coroutines.withTimeoutOrNull

/** Everything that a server would do stands in this file. Nothing leaves the device. */
enum class Net { OK, SLOW, FAIL, REFUSE, LOST }

enum class Stand { FREE, WAITING, CONFIRMED, REFUSED, FAILED, NO_ANSWER }

data class Tool(val id: String, val name: String, val owner: String)

object Simulated {
    /** Invented content. Replace it with the content of the feature; never with real people. */
    val tools = listOf(
        Tool("ladder", "Ladder, 3 m", "Mira, house 4"),
        Tool("drill", "Cordless drill", "Jonas, house 11"),
        Tool("cart", "Hand cart for heavy pots and bags of soil", "Garden group"),
    )
    var net by mutableStateOf(Net.OK)
    val stands = mutableStateMapOf<String, Stand>()
    val log = mutableStateListOf<String>()

    fun note(what: String) { log.add("${System.currentTimeMillis()} $what") }

    fun reset() {
        net = Net.OK
        stands.clear()
        log.clear()
    }

    /** A request is confirmed only when the answer says so. The limit for "no answer" is an assumption: ask engineering. */
    suspend fun ask(tool: Tool) {
        if (stands[tool.id] == Stand.WAITING) return
        stands[tool.id] = Stand.WAITING
        note("ask ${tool.id}, net $net")
        val answer = withTimeoutOrNull(6000) {
            delay(if (net == Net.SLOW) 4000 else 600)
            when (net) {
                Net.OK, Net.SLOW -> Stand.CONFIRMED
                Net.REFUSE -> Stand.REFUSED
                Net.FAIL -> Stand.FAILED
                Net.LOST -> { delay(60_000); Stand.CONFIRMED }
            }
        } ?: Stand.NO_ANSWER
        if (stands[tool.id] == Stand.WAITING) stands[tool.id] = answer
        note("answer ${tool.id} $answer")
    }
}

---

## File: `scripts/starter/android/build.gradle.kts`

// The Android plugin compiles Kotlin by itself since version 9. The Compose plugin has to have the version of Kotlin.
buildscript {
    dependencies {
        classpath("org.jetbrains.kotlin:kotlin-gradle-plugin:2.4.21")
    }
}
plugins {
    id("com.android.application") version "9.5.0" apply false
    id("org.jetbrains.kotlin.plugin.compose") version "2.4.21" apply false
}

---

## File: `scripts/starter/android/gradle/wrapper/gradle-wrapper.properties`

distributionBase=GRADLE_USER_HOME
distributionPath=wrapper/dists
distributionUrl=https\://services.gradle.org/distributions/gradle-9.6.0-bin.zip
zipStoreBase=GRADLE_USER_HOME
zipStorePath=wrapper/dists

---

## File: `scripts/starter/android/gradle.properties`

android.useAndroidX=true
org.gradle.jvmargs=-Xmx2g

---

## File: `scripts/starter/android/settings.gradle.kts`

pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "Prototype"
include(":app")

---

## File: `scripts/starter/ios/Prototype/PrototypeApp.swift`

import SwiftUI

@main
struct PrototypeApp: App {
    @State private var simulated = Simulated()
    @State private var path: [String]

    /// Open a state directly, with launch arguments: -screen drill -net refuse
    init() {
        let given = UserDefaults.standard
        _path = State(initialValue: given.string(forKey: "screen").map { [$0] } ?? [])
        let start = Simulated()
        start.net = given.string(forKey: "net").flatMap(Net.init(rawValue:)) ?? .ok
        _simulated = State(initialValue: start)
    }

    var body: some Scene {
        WindowGroup {
            NavigationStack(path: $path) {
                ListScreen()
                    .navigationDestination(for: String.self) { id in
                        if let tool = simulated.tools.first(where: { $0.id == id }) { ToolScreen(tool: tool) } else { InfoScreen() }
                    }
            }
            .environment(simulated)
            .onChange(of: path) { _, now in simulated.note("screen \(now.last ?? "list")") }
        }
    }
}

struct ListScreen: View {
    @Environment(Simulated.self) private var simulated

    var body: some View {
        List(simulated.tools) { tool in
            NavigationLink(value: tool.id) {
                VStack(alignment: .leading) {
                    Text(tool.name)
                    Text(simulated.stands[tool.id]?.short ?? tool.owner).font(.subheadline).foregroundStyle(.secondary)
                }
            }
        }
        .navigationTitle("__NAME__")
        .toolbar { NavigationLink("Prototype", value: "info") }
    }
}

struct ToolScreen: View {
    @Environment(Simulated.self) private var simulated
    let tool: Tool

    var body: some View {
        let stand = simulated.stands[tool.id] ?? .free
        ScrollView {
            VStack(alignment: .leading, spacing: 16) {
                Text("Lent by \(tool.owner)")
                Text(stand.message(tool))
                switch stand {
                case .free: button("Ask to borrow")
                case .waiting: button("Waiting for an answer").disabled(true)
                case .failed: button("Ask again")
                default: EmptyView()
                }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding()
        }
        .navigationTitle(tool.name)
        .navigationBarTitleDisplayMode(.inline)
        .onChange(of: stand) { _, now in AccessibilityNotification.Announcement(now.message(tool)).post() }
    }

    private func button(_ label: String) -> some View {
        Button { Task { await simulated.ask(tool) } } label: { Text(label).frame(maxWidth: .infinity, minHeight: 32) }
            .buttonStyle(.borderedProminent)
    }
}

/// What the moderator needs. It is no part of the product.
struct InfoScreen: View {
    @Environment(Simulated.self) private var simulated

    var body: some View {
        @Bindable var simulated = simulated
        Form {
            Text("Build __BUILD__. All content and all answers are simulated; nothing leaves this device.")
            Picker("The next answer", selection: $simulated.net) {
                ForEach(Net.allCases) { Text($0.rawValue).tag($0) }
            }
            .pickerStyle(.inline)
            Button("Start again from the beginning") { simulated.reset() }
            LabeledContent("Entries in the log", value: "\(simulated.log.count)")
            ShareLink("Give out the log", item: simulated.log.joined(separator: "\n"))
        }
        .navigationTitle("About this prototype")
        .navigationBarTitleDisplayMode(.inline)
    }
}

extension Stand {
    var short: String? {
        switch self {
        case .free: nil
        case .waiting: "Asked, no answer yet"
        case .confirmed: "Yours to pick up"
        case .refused: "Not available"
        case .failed: "The request was not sent"
        case .noAnswer: "Not known whether it arrived"
        }
    }

    func message(_ tool: Tool) -> String {
        switch self {
        case .free: "Free today."
        case .waiting: "Your request is on its way."
        case .confirmed: "Confirmed. Pick it up from \(tool.owner) today."
        case .refused: "Somebody else has it until tomorrow. Nothing was reserved for you."
        case .failed: "The request was not sent. You can ask again."
        case .noAnswer: "No answer came, so it is not known whether the request arrived. Ask \(tool.owner) before you ask a second time."
        }
    }
}

---

## File: `scripts/starter/ios/Prototype/Simulated.swift`

import Foundation
import Observation

/// Everything that a server would do stands in this file. Nothing leaves the device.
enum Net: String, CaseIterable, Identifiable {
    case ok, slow, fail, refuse, lost
    var id: String { rawValue }
}

enum Stand: String { case free, waiting, confirmed, refused, failed, noAnswer }

struct Tool: Identifiable, Hashable {
    let id: String
    let name: String
    let owner: String
}

@MainActor @Observable
final class Simulated {
    /// Invented content. Replace it with the content of the feature; never with real people.
    let tools = [
        Tool(id: "ladder", name: "Ladder, 3 m", owner: "Mira, house 4"),
        Tool(id: "drill", name: "Cordless drill", owner: "Jonas, house 11"),
        Tool(id: "cart", name: "Hand cart for heavy pots and bags of soil", owner: "Garden group"),
    ]
    var net = Net.ok
    var stands: [String: Stand] = [:]
    var log: [String] = []
    private var round = 0

    func note(_ what: String) { log.append("\(Int(Date.now.timeIntervalSince1970 * 1000)) \(what)") }

    func reset() {
        round += 1
        net = .ok
        stands = [:]
        log = []
    }

    /// A request is confirmed only when the answer says so. The limit for "no answer" is an assumption: ask engineering.
    func ask(_ tool: Tool) async {
        guard stands[tool.id] != .waiting else { return }
        let mine = round, now = net
        stands[tool.id] = .waiting
        note("ask \(tool.id), net \(now.rawValue)")
        let wait: Double = switch now { case .slow: 4; case .lost: 6; default: 0.6 }
        try? await Task.sleep(for: .seconds(wait))
        guard mine == round else { return }
        let answer: Stand = switch now {
        case .ok, .slow: .confirmed
        case .refuse: .refused
        case .fail: .failed
        case .lost: .noAnswer
        }
        stands[tool.id] = answer
        note("answer \(tool.id) \(answer.rawValue)")
    }
}

---

## File: `scripts/starter/ios/Prototype.xcodeproj/project.pbxproj`

// !$*UTF8*$!
{
	archiveVersion = 1;
	classes = {
	};
	objectVersion = 77;
	objects = {
		A10000000000000000000001 /* Prototype.app */ = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = Prototype.app; sourceTree = BUILT_PRODUCTS_DIR; };
		A10000000000000000000002 /* Prototype */ = {isa = PBXFileSystemSynchronizedRootGroup; path = Prototype; sourceTree = "<group>"; };
		A10000000000000000000003 = {isa = PBXGroup; children = (A10000000000000000000002, A10000000000000000000004); sourceTree = "<group>"; };
		A10000000000000000000004 /* Products */ = {isa = PBXGroup; children = (A10000000000000000000001); name = Products; sourceTree = "<group>"; };
		A10000000000000000000005 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		A10000000000000000000006 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		A10000000000000000000007 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		A10000000000000000000008 /* Prototype */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = A1000000000000000000000A;
			buildPhases = (A10000000000000000000005, A10000000000000000000006, A10000000000000000000007);
			buildRules = (
			);
			dependencies = (
			);
			fileSystemSynchronizedGroups = (A10000000000000000000002);
			name = Prototype;
			productName = Prototype;
			productReference = A10000000000000000000001;
			productType = "com.apple.product-type.application";
		};
		A10000000000000000000009 /* Project object */ = {
			isa = PBXProject;
			attributes = {
				BuildIndependentTargetsInParallel = 1;
			};
			buildConfigurationList = A1000000000000000000000B;
			developmentRegion = en;
			hasScannedForEncodings = 0;
			knownRegions = (en, Base);
			mainGroup = A10000000000000000000003;
			minimizedProjectReferenceProxies = 1;
			preferredProjectObjectVersion = 77;
			productRefGroup = A10000000000000000000004;
			projectDirPath = "";
			projectRoot = "";
			targets = (A10000000000000000000008);
		};
		A1000000000000000000000A /* target */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				A1000000000000000000000C,
				A1000000000000000000000D,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		A1000000000000000000000B /* project */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				A1000000000000000000000E,
				A1000000000000000000000F,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		A1000000000000000000000C /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				INFOPLIST_KEY_UISupportedInterfaceOrientations = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight";
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_KEY_CFBundleDisplayName = "__NAME__";
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				MARKETING_VERSION = 1.0;
				PRODUCT_BUNDLE_IDENTIFIER = "__ID__";
				PRODUCT_NAME = "$(TARGET_NAME)";
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Debug;
		};
		A1000000000000000000000D /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				INFOPLIST_KEY_UISupportedInterfaceOrientations = "UIInterfaceOrientationPortrait UIInterfaceOrientationPortraitUpsideDown UIInterfaceOrientationLandscapeLeft UIInterfaceOrientationLandscapeRight";
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_KEY_CFBundleDisplayName = "__NAME__";
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				MARKETING_VERSION = 1.0;
				PRODUCT_BUNDLE_IDENTIFIER = "__ID__";
				PRODUCT_NAME = "$(TARGET_NAME)";
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Release;
		};
		A1000000000000000000000E /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				CLANG_ENABLE_MODULES = YES;
				DEBUG_INFORMATION_FORMAT = dwarf;
				ENABLE_TESTABILITY = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = YES;
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				ONLY_ACTIVE_ARCH = YES;
				SDKROOT = iphoneos;
				SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG;
				SWIFT_OPTIMIZATION_LEVEL = "-Onone";
				SWIFT_VERSION = 6.0;
			};
			name = Debug;
		};
		A1000000000000000000000F /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				CLANG_ENABLE_MODULES = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = YES;
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				SDKROOT = iphoneos;
				SWIFT_COMPILATION_MODE = wholemodule;
				SWIFT_VERSION = 6.0;
				VALIDATE_PRODUCT = YES;
			};
			name = Release;
		};
	};
	rootObject = A10000000000000000000009 /* Project object */;
}

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
