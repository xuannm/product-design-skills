# Industrial and collaborative robots

Read after `robot-core.md`. Robot arms and cells, collaborative applications, and the tools with which they are taught, run and repaired.

## What is special
The dangerous hours are set-up, teaching and clearing faults, when a person is inside the area; normal running is behind a fence or slow. "Collaborative" describes an application that was assessed, not a robot that is safe by itself: tool, part and place decide. Do not write "safe robot" or "no fence needed".

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-IND-01 | The mode (automatic, manual at reduced speed, manual at high speed, service) is readable from where the person works, and changing it takes a deliberate act by someone allowed to | C |
| ROBO-IND-02 | In teaching, eyes stay on the robot: large controls without looking, the axis or direction shown before it moves, speed always visible, the enabling device never explained away | C |
| ROBO-IND-03 | Changing coordinate system, tool or load data is shown clearly and checked before the next movement; a wrong one makes a right command dangerous | C |
| ROBO-IND-04 | A program is tested first in simulation or slowly, step by step, with the next movement shown; running at full speed is a separate step | C |
| ROBO-IND-05 | Safety settings look different from process settings, need their own right, show what changed against the approved state, and name who approved it. The interface does not invent a limit | C |
| ROBO-IND-06 | Clearing a fault: what stopped it, may I go in, what is under tension or hot, where is the part, how does it start again. In this order, with pictures | M |
| ROBO-IND-07 | Slowed and stopped by a person nearby is a normal state with its own look, not an alarm; if it happens too often, that is information for the planner | M |
| ROBO-IND-08 | Blocks and flow charts for beginners and code for experts describe the same program; nobody loses work by changing the view | M |
| ROBO-IND-09 | Changes to programs have a history with names, comparison and a way back | M |
| ROBO-IND-10 | Machine lights keep the colours the works already uses; a new meaning is agreed first | m |

## Situations to test
Night shift with a new operator; part slips in the gripper; person reaches in; restart after a break; tool changed but not the data; two pendants; program copied to a cell that is not the same; power cut with a clamped part; language of the operator is not that of the programmer.

An evaluation tool made for this place, with 84 heuristics in its short form and 228 in the long one, is HEUROBOX (2023): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10501719/. Use it for a deep review by a specialist, not for a quick look.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
