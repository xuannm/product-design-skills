# Tidewell: hand over a shift
Spec, version 2.1, 15 March 2027. Owner: Joao (product). Reviewed by Marek (café manager) and Signe (works council) on 12 March.

## Why
Tidewell runs four cafés with about 60 people. Today a shift is handed over in a chat group. Requests get lost, and twice in February nobody came to open the shop because two people both thought the other one would. The app shows the shifts since autumn. Now people can also hand one over, and at every moment it is clear whose shift it is.

## Scope
Phone app, English. One person gives one whole shift to one colleague. Not in this version: exchanging two shifts, splitting a shift, giving a shift to a person at another café, dark mode, other languages. These are collected in the backlog and were agreed with Marek.

## Rules
**R1 Whose shift it is.** The shift belongs to the first person until the colleague has said yes. There is no moment without an owner.

**R2 Time limit.** A shift can be handed over if it starts in 24 hours or more. Later than that the button is not shown. The card says why and what to do instead.

**R3 Who can be asked.** The list shows colleagues in the same café with the same role who have no shift at that time. People with another role or with a shift at that time are not listed at all.

**R4 Forty hours.** A colleague whose week would go over 40 paid hours is listed but cannot be chosen, and the reason is shown. The works council asked for this, so that nobody wonders why a name is missing. Exactly 40 hours is allowed.

**R5 One request.** Only one colleague is asked at a time. The person can take the request back as long as there is no answer.

**R6 Answer.** The colleague can answer until 12 hours before the shift starts. Without an answer the request ends and the shift stays with the first person, who is told and can ask someone else.

**R7 No reason.** Saying no needs no reason. The person who asked sees only yes or no.

**R8 Manager.** The manager does not approve. He or she is told after a yes. Marek wants it that way.

**R9 Paid hours.** A shift of more than 6 hours has an unpaid break of 30 minutes. The app always shows paid hours. Example: 07:00 to 15:00 is 7.5 h, 09:00 to 14:00 is 5 h.

**R10 Week.** The week runs from Monday to Sunday.

## Screens and states
| Screen | States | Where |
| --- | --- | --- |
| 01 My shifts | normal, loading, no shifts | 01, 06 |
| 02 Choose a colleague | normal, nobody free, offline | 02, 06 |
| 03 Request sent | waiting, no answer in time | 03, 06 |
| 04 Request received (the colleague's phone) | open | 04 |
| 05 Shift taken | done | 05 |

The state sheet 06 shows the content of a state at reduced width, not a full screen. The bars above and below stay as on the normal screen.

If the colleague says no, the first person gets the same view as for "no answer in time" with another first sentence. This sentence is still with the works council and will be added to strings.csv by 24 March. It does not block the start, the view exists.

## Texts
All texts come from strings.csv, max_chars is the limit. Names, dates, times and hours are data. Texts with "push" are phone notifications and are not on a screen.

## Accessibility
WCAG 2.2, level AA. Targets at least 44 px high, text at least 4.5:1. Nothing is shown by colour alone.

## Example used in the screens
Today is Tuesday, 16 March 2027. Aylin, barista, has three shifts this week. She hands over the one on Friday. Ben has 24 paid hours this week, Carla 30, Dana 36. Ben says yes.

## Measures
Share of requests answered before the limit, shifts without a person at opening time (goal: none), hand-overs in the chat group (goal: none after four weeks).

## Handover
Start of development 17 March, test in the harbour café from 12 April. Questions go to Joao.
