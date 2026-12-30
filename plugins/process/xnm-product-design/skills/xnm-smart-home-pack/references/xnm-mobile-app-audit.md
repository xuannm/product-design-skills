# Mobile App Audit: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Apps, panels and voice for devices in the home: light, heating and cooling, blinds, plugs and appliances, locks and doorbells, cameras, alarms and sensors, energy (solar, battery, charging point), and the platforms that join them. Not covered: robots that move through the home (`xnm-robotics-pack`; take both when a robot is part of a scene, a rule or the shared access), medical devices (`xnm-health-pack`), and the building around the flat (`xnm-property-pack`). If the devices belong to a landlord or a building, take both packs.

## Inputs to ask for
- List of device types with the worst thing each can do when it acts wrongly, late, or not at all.
- What works locally, what needs the maker's servers, how a state comes back, and after how long it counts as old.
- Who lives with it: owner, members, guests, children, landlord; how each gets and loses access.
- Which other systems can control the same device (voice, another platform, wall switch).
- Period of security updates, and what still works after it.

## Checks
| Code | Check | Level |
|---|---|---|
| SMH-STA-01 | What is shown is the state reported by the device, not the command sent: sent, confirmed and failed differ, and a value without recent contact carries its age | C |
| SMH-STA-02 | "Locked", "closed", "off" and "armed" appear only after confirmation by a sensor; without it the text says "not confirmed", with a way to check | C |
| SMH-STA-03 | A change made at the switch, by voice, by a rule or by somebody else appears in the app without reloading | M |
| SMH-STA-04 | It says which link is broken: this phone, the home network, the hub, the device or the service, and what still works | M |
| SMH-CTL-01 | Light, heating, lock and alarm can be operated without phone, account or network, by a person who has never seen the app | C |
| SMH-CTL-02 | The most frequent controls are reached in one or two actions and answer at once; when the device needs longer, the control shows that it is on its way | M |
| SMH-CTL-03 | Setting and actual value are told apart ("set to 21, now 18"), with the time expected where it is known | M |
| SMH-CTL-04 | Acting on several devices names them, says which one did not follow, and does not call the whole done | M |
| SMH-SAFE-01 | What can burn, flood, crush or let somebody in (oven, heater, water valve, garage door, lock) needs more than one tap from afar, shows the state on site where it can, and offers "stop" at once | C |
| SMH-SAFE-02 | A smoke, gas or carbon monoxide alarm sounds by itself, without app and network; the app says where, what to do first and whom to call, and does not make silencing the first action | C |
| SMH-SAFE-03 | Nobody can be locked in: from inside every door on the escape route opens by hand, whatever a rule or an app says | C |
| SMH-SAFE-04 | Cooling, freezing and overheating have limits that no scene, rule or saving mode can pass (frost, children, animals, medicine in the fridge) | C |
| SMH-SAFE-05 | A sensor with an empty battery, without contact or past its life says so in time, and never looks like "all is well" | C |
| SMH-AUT-01 | A rule reads as a sentence with when, only if, then and how it ends; events and states are told apart in words ("when it gets dark", "while it is dark") | M |
| SMH-AUT-02 | Before saving, the rule says what it would have done in the last days, or can be tried out; conflicts and loops with other rules are named | M |
| SMH-AUT-03 | For everything that happened by itself: what, when and why ("lights off: nobody moved for 20 minutes"), with "undo" and "not like this again" where one sees it | M |
| SMH-AUT-04 | The hand goes before the rule: after somebody acts by hand the automation waits, and it says until when | C |
| SMH-AUT-05 | A learning system lets one mark an exception, shows what it has learned, and can be put back without losing the device | M |
| SMH-HH-01 | Each person has their own access; nobody has to share a password. The usual roles are few: owner, member, guest for a time | C |
| SMH-HH-02 | There can be more than one owner; the product does not make the installer the only one who can see, change and remove | M |
| SMH-HH-03 | Withdrawing access works at once and everywhere: app, voice, codes, linked services, signed-in devices; what is still open is listed | C |
| SMH-HH-04 | Everybody in the home can see which devices listen, watch or locate, who can access them from afar, and who did what lately | C |
| SMH-HH-05 | There is a way out after a separation or in case of misuse: check who has access without telling them, keep evidence, warn before a step that the other will notice, and name help | C |
| SMH-CAM-01 | Camera and microphone show on the device itself when they record or somebody looks on; there is a hardware or clearly visible way to switch them off | C |
| SMH-CAM-02 | Recording areas can be limited so that street, neighbours, bedroom and bath stay out; sound is a choice of its own; the time of keeping is stated | C |
| SMH-SET-01 | Set-up says before it starts what is needed (network, tools, 10 minutes, second person, electrician), shows progress, and after a failure goes on from the step reached | M |
| SMH-SET-02 | Work on mains power, gas, water or locks: the app says who may do it and does not lead a layman through it | C |
| SMH-LIFE-01 | Moving, selling, giving back: one path removes the home from the account and the person from the device, with proof; a used device does not show the former owner's data, and the former owner cannot reach it | C |
| SMH-LIFE-02 | Until when security updates come, and what works after that, stands in the app and before purchase; the end is announced in time | C |
| SMH-LIFE-03 | An update does not start while the device is needed (heating in frost, lock, alarm), says what changes, and never takes away a function in silence | M |
| SMH-ENE-01 | Energy: use, cost and saving have period, tariff and basis; an estimate is called one; advice names the effect on comfort | M |
| ACT-02 | Every reading and camera picture carries its time; an old picture is never shown as live | C |
| ACT-03 | Opening a door, disarming, giving access or switching off an alarm from afar needs re-authentication, and the household is told | C |
| ACCT-01 | The home stays under control when the owner's phone is lost, the owner is away or has died | C |
| NOTIF-02 | Danger, security of the home, device care and marketing are four classes; the first cannot be lost by muting the others | C |

## Law
The section "Law and standards" of `references/domain-brief.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
