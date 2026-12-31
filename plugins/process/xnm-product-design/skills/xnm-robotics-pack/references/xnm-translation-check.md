# Translation Check: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `ROBO-` is the pack's own check and adds to the skill.

## Ask for
- The channel of each text: app, console, screen or sticker on the machine, voice, message to people nearby. The same key can stand on several.
- What each stop, pause and return really does to this machine, from the safety engineer, and the approved safety texts of each market.
- Which languages staff and passers-by read at the place of use. That is not always the language of the account.

## Checks
| Code | Addition | Level |
|---|---|---|
| L10N-05 | Speed, distance, load, temperature and time follow the market; a limit or set value is converted by the software and rounded to the safe side, never in the translation | C |
| ROBO-L10N-01 | Pause, cancel, protective stop, emergency stop, return, land and motors off stay different words in every language. Two of them under one word is a fault, also where the language has one everyday word for both | C |
| ROBO-L10N-02 | "Emergency stop" in translation stands only for the real device. A stop in an app does not become one because the language prefers the stronger word | C |
| ROBO-L10N-03 | How far a command got keeps its strength: sent, accepted, moving, stopped, off, without power. "Stop sent" does not become "stopped" | C |
| ROBO-L10N-04 | Texts about going near, reaching in, blades, loads, heat and starting again keep condition, negation and order of the steps. They are checked by a native reader who knows the machine, against the approved text of the market; no shorter version is proposed for them without that person | C |
| ROBO-L10N-05 | It stays clear who acts, the robot, the person beside it or the remote operator, also in languages that leave out the subject | C |
| ROBO-L10N-06 | Left, right, forward and back keep their point of view (the robot's, the person's, the picture's). In right-to-left languages the text and the layout turn; a map, a camera picture, a joystick and the direction of travel do not | C |
| ROBO-L10N-07 | App, console, machine, sticker, voice and manual use the same word for the same state and command in each language | M |
| ROBO-L10N-08 | Spoken commands are the words people really say in that language, and the words for stop, go and names of places do not sound alike. Tried aloud with speakers, in the noise of the place | C for stop, M otherwise |
| ROBO-L10N-09 | Spoken sentences are timed in each language: a longer one still ends before the robot moves, turns or reaches the person | M |
| ROBO-L10N-10 | Texts on the machine for passers-by are in the languages of the place and work with a symbol; a translated sticker fits at a size that is read from where people stand | M |
| ROBO-L10N-11 | "Autonomous", "assisted", "supervised" and "safe" promise no more than the source | C |

Basis: judgement, built on `robot-core.md`; the difference between a stop and the emergency stop device also on `law-and-standards.md`. Whether instructions and warnings must be in a language of the country is a question for legal in each market.

## Report
Stop, restart and approach texts first, side by side in all languages with what the machine does. A complete table of strings says nothing about whether the right word stands on the right control: say which texts were seen in place, which were heard, and which no native reader has checked. What the skill cannot judge from the table (meaning, sound, timing) stands as not checked, with who can do it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
