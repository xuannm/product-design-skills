**Fix three things first: what happens when the link drops, what the two "stop" buttons do, and Home starting on one tap.** Each can lead to a lost or damaged drone, or worse if people are nearby.

*XNM Design, `xnm-review-orchestrator`. Based on your description only. There is no robotics pack installed here, so this is a general app and error-case review.*

## Fix first (all critical)

**1. A lost link looks almost like a live one.** The last picture stays, with only small grey "Reconnecting…", so a pilot can steer by an old picture.
- Dim the picture and put a large "Link lost: picture is 8 s old" across it, with the age counting up.
- Change "Connected" at the top and show the sticks as inactive.
- Say what the drone is doing now (hovering, returning or landing), as far as the system knows it. Engineering needs to confirm what it does.

**2. "EMERGENCY STOP" and "Stop" do not say how they differ.** Under stress the pilot has to guess. On many drones an emergency stop cuts the motors and the drone falls. Please confirm what yours does.
- Name each button by its effect, such as "Hold position" and "Cut motors".
- If it cuts the motors, require a short press-and-hold and move it away from the settings icon, where a missed tap is likely in either direction. It must still be quick to reach.
- If it only holds position, keep it to one tap, make it large and easy to reach, and consider merging it with "Stop".

**3. Home starts at once, and looks the same as Stop and Land.** A thumb leaving a stick can send the drone off, possibly into the structure it is inspecting.
- Use press-and-hold for Home, and show the return height and a way to cancel.
- Keep the hold-position button one tap, larger, and apart from Home and Land.
- Protect Land too, since the drone may be over water or people.

## Next

| Level | Problem | What to do |
|---|---|---|
| Major | Your description shows no sign that Home or Land is in progress | Show the mode ("Returning home"), and how to cancel and take back control |
| Major | "34 %" alone does not say whether the drone can still get back | Show time left and the point to return; define the low-battery warning and what the drone does by itself |

## Four drones next year
Do not plan this as the same screen with a switcher. One pilot cannot steer four drones by hand with two sticks. It needs an overview of all four with alerts, one clearly named drone under manual control, and a clear answer to "which drone does stop apply to?".

Check the law before building it. In the US, for example, Part 107 does not let one remote pilot fly more than one drone at a time without a waiver. Ask your legal or aviation specialist what applies where you fly.

## Not judged
- Button sizes, spacing, contrast, and reading the screen in sunlight or with gloves: I would need a screenshot.
- States you did not mention may already exist.

## Questions for your robotics or safety specialist
- What does the drone do on lost link, low battery and lost positioning, for example indoors or next to metal structures?
- What happens if a phone call arrives or the app closes during flight?
- Is there a stop that works without the phone and its link?
- How late is the camera picture, and at what delay should the pilot stop steering by it?
- What happens when a stick is released, and can the pilot turn the drone or aim the camera?

**Next step:** "Here is a screenshot and what the drone does on lost link and emergency stop; draw the link-lost state and the new button layout."
