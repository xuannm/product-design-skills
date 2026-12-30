# Use Case Writer: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

- The robot is part of the system when the use case is about people and the product. In a use case about a fleet control the robot can be an actor. Say which.
- Name actors by role: operator, remote helper, technician, person nearby. The person nearby has use cases too: "gets past", "stops it", "calls somebody".
- Preconditions hold the state of the area, not only of the software: area clear, energy enough for the return, position known.
- Extensions in every use case with motion: person in the way · connection lost · robot refuses · cannot reach the goal · stopped by somebody else · energy too low.
- The minimal guarantee says where the machine, the load and the tool are after a failure, and who knows of it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
