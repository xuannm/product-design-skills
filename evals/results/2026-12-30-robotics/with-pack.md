*XNM Design, review (`xnm-review-orchestrator`, mobile app checks), with the robotics pack for drones. Based only on your description.*

**Fix the stop commands, the lost-link state and the one-tap "Home" first.** Each can lead a pilot to act wrongly while the drone is in the air. I also would not stretch this screen to four drones.

## Fix first, in this order

**1. Stop, Land and EMERGENCY STOP (Critical)**
- **Problem:** A pilot under stress cannot tell what "Stop" and "EMERGENCY STOP" will each do. A drone cannot simply stop: hover, return, land and motors off are different things. If the red button cuts the motors, the drone falls, and it sits next to the settings icon where a slip can hit it.
- **Change:** Name each command by its effect, for example "Hover", "Return", "Land here" and "Motors off: drone will fall". Make Hover the large, easy-to-reach stop. Protect motors off with a hold or slide, and keep it away from settings. Don't call a touchscreen button an emergency stop.
- **Also:** Show "sent", then "confirmed by drone" or "no answer". Show "Stopped" only when the drone reports it.

**2. Lost link (Critical)**
- **Problem:** The frozen picture looks live, and small grey "Reconnecting…" is easy to miss, especially in sunlight. The pilot may steer by an old view.
- **Change:** Mark the picture itself (dimmed, large "NO LINK, picture 8 s old"). Say what the drone is doing now (hovering, returning or landing) and where to take over, if there is another controller. Show the sticks as inactive, and never send commands later that were given while offline.

**3. "Home" starts at once (Critical)**
- **Problem:** One accidental tap starts a flight, possibly through the structure being inspected. "Home" also doesn't say where it goes.
- **Change:** Rename it "Return to take-off point" (or whatever it really is). Show the point, the return height and the time needed, start it with a short hold, and keep a visible cancel. Don't put the same delay on Hover.

**4. Battery "34 %" (Critical)**
- **Problem:** It doesn't say whether that is enough to finish and get back.
- **Change:** Show flying time left after setting aside what the return needs. Warn in steps, each with a decision, and say beforehand what the drone will do by itself.

**5. Who and what is being flown (Major)**
- **Problem:** "Connected" doesn't say which drone, who is in control, or whether it is flying manually or by itself.
- **Change:** Put the drone's name, the controller and the mode in that top line, for example "Drone 2 · You · Manual".

## Four drones next year
This is a screen for hand-flying one drone, and one person cannot hand-fly four at once. Plan a separate overview:
- It puts the drone that needs a person first, and says since when.
- Drones follow planned routes, and the pilot takes over one at a time.
- Every command shows which drone it goes to, and an all-drone command reports which ones did not follow.

Test with the worst realistic hour, such as two drones losing link or running low together, before promising four. Also ask your aviation or regulatory owner whether one pilot may fly four where you operate. I have not checked that rule.

## Check on the real app
I can't tell these from the description:
- **Turning:** you describe no control for turning the drone or aiming the camera. If there is none, inspection will be hard.
- **Stick layout:** many drone controllers put height and turning on the left, and direction on the right. Yours has height on the right, so trained pilots may push the wrong stick.
- **Orientation:** can the pilot see height, distance, position and which way the nose points?
- **Interruptions:** what happens when a finger lifts, a call arrives or the phone locks?
- **Indoors or near metal:** does return still work with poor or no satellite positioning?

## Questions for your team
1. What exactly do "Stop", "Land" and "EMERGENCY STOP" do today?
2. What does the drone do when the link drops?

The answers may change the wording and order of items 1 and 2. This is a design review, not a safety assessment: your safety engineer has to confirm the stop and lost-link behaviour. I could not judge sizes, contrast or layout without a picture.

**Next step, if you like:** "Here is what Stop, Land, Emergency stop and a lost link do; draw the screen states for them."
