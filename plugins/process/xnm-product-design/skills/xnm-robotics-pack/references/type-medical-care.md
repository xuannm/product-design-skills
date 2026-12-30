# Surgical, rehabilitation and care robots

Read after `robot-core.md`. Robotic surgery, exoskeletons and therapy devices, lifting and care robots, hospital logistics close to patients.

## Two packs
Apply `xnm-health-pack` as well: units, patient identity, health data, medical device rules, tests with safety-critical tasks and accessibility stand there and are not repeated. This file holds only what the body of the robot adds. Transport robots in the corridors: `type-logistics.md` for the staff, `type-public.md` for patients and visitors. First question: is it a medical device, and is this screen part of it?

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-MED-01 | The person treated or lifted can stop it alone, in the position they are in, with the strength and speech they have; where they cannot, it is decided who can and how | C |
| ROBO-MED-02 | Surgery: which instrument and which arm a hand or pedal moves now, and whether the movement is scaled, is visible in the picture the surgeon looks at | C |
| ROBO-MED-03 | Surgery: the team at the table sees the same state as the console, and the change to operation by hand has a practised, visible sequence | C |
| ROBO-MED-04 | A warning tells the clinical person what it means for the patient now. It uses the levels of the device's own alarm concept | C |
| ROBO-MED-05 | Worn robots: before standing up, walking or stairs it says what comes next and waits for agreement; it shows whether the person or the device does the work | C |
| ROBO-MED-06 | Therapy: progress compares the person with themselves, tells help by the device from own strength, and leaves the change of the plan to the therapist | M |
| ROBO-MED-07 | Care: touching, lifting and washing are announced, asked for and can be refused. Refusing brings a person, not a repetition | C |
| ROBO-MED-08 | Relatives and staff who look through the robot are visible to the person cared for | M |
| ROBO-MED-09 | It is planned what staff do with the time and what they still do themselves; the robot is not presented as company in place of people | M |

## Situations to test
Pain or spasm during the movement; confused person; two patients in a room; loss of power with the patient in the air; staff called away in mid-task; disinfecting the screen; gloves with fluid; alarm of the robot among ten others.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
