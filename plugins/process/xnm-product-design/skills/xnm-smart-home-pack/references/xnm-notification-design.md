# Notification Design: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Classes
| Class | Examples | Channel |
|---|---|---|
| Danger to life | Smoke, carbon monoxide, gas, water, frost | Device itself, loud; message to everybody in the home, breaking through silence where the platform allows it |
| Security of the home | Door open, forced entry, unknown access | Message at once to those concerned |
| Somebody at the door | Bell, parcel | Short, loses its value after a minute |
| Care | Battery, filter, update | Collected, in daytime |
| Interesting | Energy report, tips | In the app; opt in |

## Checks
| Code | Check | Level |
|---|---|---|
| NTFD-02 | Movement and "camera has seen something" do not interrupt by default; what interrupts is chosen by person, place and time | M |
| NTFD-05 | One cause, one message: ten sensors in one draught are one event; the same event does not reach five people who all have to look | M |
| NTFD-07 | The lock screen shows no picture from inside, no absence and no access code | C |
| SMH-NTF-01 | A danger message says place, what first, whether somebody has reacted, and gives the emergency number of the country where the home is | C |
| SMH-NTF-02 | The product counts on messages not arriving: danger does not depend on a push message, and the person is told so | C |
| SMH-NTF-03 | "Seen", "taken care of" and "over" are told to everybody who was alarmed | M |
| SMH-NTF-04 | Messages about other people ("Anna has come home") need the consent of that person, and she sees that they are sent | C |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
