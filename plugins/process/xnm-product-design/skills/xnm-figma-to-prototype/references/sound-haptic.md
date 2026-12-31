# Sound and vibration in a prototype and in a design file

**If and only if the design asks for them.** It does when one of these is in the material:
- the brief, the specification or the design names a sound, a tone, a voice, a vibration or a feel at some moment;
- the product that is there already sounds or vibrates at this moment, and the moment stays;
- a rule that applies here asks for it: a law, a standard, a guideline of the platform or the team, an industry pack.

None of them: leave it out in silence. No cue, no layer, no page, no line in the answer, no question whether some are wanted. One of them: every moment it names is covered, in the prototype and in the design file, as below. A moment that is not named gets nothing; "a sound for every tap" is no reading of "the payment has a sound".

## The list of cues
One row for each moment, before anything is built. Values come from the source; a value nobody gave is a proposal and called so.

| Column | Holds |
|---|---|
| Moment | What happened, not which button: "payment accepted" |
| Meaning | What a person understands without looking |
| Sound | Notes or file, length, loudness against the rest; or none |
| Vibration | Pattern on and off in ms, where it is felt; or none |
| Seen as well | The sign on the screen that says the same |
| Rank | Which one is heard when two come at once |
| Off when | Silent mode, do not disturb, a setting; what stays even then, and by which rule |
| From | The source, or "proposed" |

## Rules
| Code | Rule |
|---|---|
| CUE-01 | Nothing is told by sound or vibration alone: the same is seen |
| CUE-02 | One meaning, one cue, everywhere; two meanings never share one |
| CUE-03 | Two at once: the higher rank is heard, the lower one is held back or dropped, as the list says. They never lie over each other |
| CUE-04 | Nothing sounds before a person has touched the page, and everything can be switched off, apart from what a rule keeps on |
| CUE-05 | What a device cannot do is said and shown as a pattern; it is never reported as felt |
| CUE-06 | Loudness, feel and whether people tell two cues apart are found out on the real device with people, not in a browser |

## In the HTML prototype
`STUDY.cues` in `prototype-shell.html`; without it the page shows nothing about sound.
```
cues: {
  paid: { means: 'Paid', when: 'The bank has accepted', also: 'Tick and "Paid"', from: 'Specification 4.2',
          sound: [[660, 90], [0, 40], [990, 140]],     // [pitch in Hz, ms, loudness 0 to 1]; pitch 0 is a pause
          haptic: [30], rank: 1 }                      // ms on, off, on ...
}
```
- `data-cue="paid"` on a screen plays it when the screen opens, on a control when it is pressed; `cue('paid')` in part 5 at any other moment.
- The researcher sees each cue as a pattern beside the prototype, switches sound and vibration off to test without them, and finds every cue in the log with what really came out: `sound`, `sound off`, `haptic shown only`. "About" lists all cues with a button to play them. On the participant's screen nothing of this is seen.
- Tones are made by the browser, so the file stays whole. A recorded sound of the team: decode it from a `data:` address in part 5 and call it at the same moment.
- **Vibration:** Android browsers vibrate; iPhones, iPads and computers do not from a web page. If the question of the test is how it feels, `xnm-native-prototype` or the real hardware.

## In Figma
Layers make no sound, so the design says it beside the screen, never inside it:
- **A mark at the moment:** outside the frame, on the side of the element, joined by a thin line: icon for sound or vibration, the name of the cue, its length. Kept in one group "Cues", so that it can be hidden and never goes to export.
- **A page "Sound and vibration":** the list above, each cue with its pattern drawn to scale (pitch and length as bars, vibration as blocks below on the same time line), and one time line for each flow in which two cues can meet.
- **Names:** `cue/<moment>`; the same name in the prototype, the specification and the sound files.
- In the prototype view of Figma a cue can only be shown. Say so, and give the HTML prototype when it has to be heard.

## Hand over
The list of cues, what was heard and felt on which device, and what was only shown.

**Sources:** Vibration from web pages: W3C Vibration API, and the table of browsers of MDN; look it up when the target browser matters. Sound only after a gesture: autoplay rules of the browsers. "Not by one sense alone" follows WCAG 2.2, 1.3.3 and 1.4.1, carried over to sound and touch by our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
