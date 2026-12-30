# Drones

Read after `robot-core.md`. Flying robots for pictures, inspection, farming, delivery and rescue, with a pilot or largely automatic.

## What is special
It cannot simply stop. The pilot looks up and not at the screen, has cold hands and sun on the display, and energy runs out in minutes. Airspace and weather decide whether the flight is possible at all. One word such as "Home" can mean the starting point, the pilot or a place saved last week.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-DRON-01 | Hover, return, land here and motors off are separate commands, each with its effect; motors off in the air is protected against a slip and says that it will fall | C |
| ROBO-DRON-02 | Before the start: may I fly here now, with this machine, this licence and these people below; is the wind within limits; what does it do when the signal is lost. An old map of the airspace is marked with its date | C |
| ROBO-DRON-03 | The return is drawn: point, height, obstacles, time; it is updated when the pilot walks away, and the battery needed for it is taken off what is shown as available | C |
| ROBO-DRON-04 | Which way the nose points and where the drone is from the pilot can be read in one look, also when it flies towards the pilot | C |
| ROBO-DRON-05 | A low battery comes in steps with a decision at each, and says early what the machine will do by itself | C |
| ROBO-DRON-06 | The most important values stand at the edge of the picture and are spoken or felt, so that the eyes can stay in the air | M |
| ROBO-DRON-07 | Obstacle detection says when and in which directions it does not work: at night, sideways, in sport mode, with thin wires | C |
| ROBO-DRON-08 | Automatic missions show the whole route with heights over the ground, can be paused and joined again at a sensible place | M |
| ROBO-DRON-09 | People below: distance, crowds, private ground and the recording are part of the preparation. The person asked by a neighbour has something to show | M |
| ROBO-DRON-10 | The sticks follow the layout the pilots were trained on, the layout is shown and can be changed, and turning and the camera are part of it | M |
| ROBO-DRON-11 | Several drones for one person: first whether the market allows it (`law-and-standards.md`), then with `ROBO-FLEET` checks, and always one with priority; the airspace conflict comes before the fault | M |
| ROBO-DRON-12 | After a crash or landing elsewhere: last position, sound or light to find it, warning about the battery | M |

## Situations to test
Signal lost behind a building; helicopter nearby; bird; magnetic disturbance; phone rings or overheats; battery colder than expected; start from a boat; pilot turned round; child runs to the landing place. Rules by country: `law-and-standards.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
