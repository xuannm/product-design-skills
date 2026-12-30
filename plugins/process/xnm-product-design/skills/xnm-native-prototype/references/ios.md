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
