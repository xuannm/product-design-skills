# Check of index.html

> An example. The page is the [settings example](../prototypes/settings/README.md) with four faults put in on purpose: a pale colour, a fixed height, no sign of the focus in the menu, no room above the fixed bar. The tool found the first three. The fourth had no effect at these sizes, and it reports effects, not code. Text below the line is as written by `page_check.py`, pictures shortened.

---

**Changes recommended before the next step.** 4 faults: 0 critical, 4 major, 0 minor. 0 to look at, 0 could not be measured.

Looked at: desktop, light; desktop, light, alerts-off; desktop, light, wrong-address; desktop, light, not-saved; desktop, light, question; mobile, light; mobile, light, alerts-off; mobile, light, wrong-address; mobile, light, not-saved; mobile, light, question. Set: standard, 26 of 28 checks. Page b81768dd1b3c, chromium 159.0.8154.112, 2026-12-27.

## Faults

| # | Level | What | Where | Seen | Expected | How to fix |
| --- | --- | --- | --- | --- | --- | --- |
| F-08ee1a | major | Text is cut off, BRC-03 | "When somebody joins or leaves your boat.", `#crew-text` and 1 more; mobile, light, alerts-off | "When somebody joins or leaves your boat." is cut by 21 pixels in height | all of the text can be read | Let the box grow with its text, or allow a second line. |
| F-1ced18 | major | Text is cut off, BRC-03 | "We send the code to your email address.", `#two-text` and 1 more; mobile, light, question | "We send the code to your email address." is cut by 21 pixels in height | all of the text can be read | Let the box grow with its text, or allow a second line. |
| F-b49d01 | major | Text does not stand out enough from its background, BRC-11 | "We send booking confirmations here.", `#email-hint`; 4 situations | #9aa39e on #f6f5f1: 2.37:1 ("We send booking confirmations here.", 15 pixels) | at least 4.5:1 | Change one of the two colours. If they are approved brand colours, ask their owner first. |
| F-615d1a | major | The focus cannot be seen, BRC-13 | "Profile", `body > div > nav > ul > li:nth-of-type(1) > button` and 2 more; 8 situations | no pixel in and around it changes when it gets the focus | a visible change | Give :focus-visible an outline that contrasts with the background. |

## Pictures

![The changed notice about alerts, with marks](marked-mobile.jpg)

The run wrote 18 pictures. This is one of them.

## What was checked

208 pass, 14 fail, 20 not applicable, 10 unverified. Counted for each check in each situation.
Not verified: A finding of axe-core (BRC-20).

## Left for people

- Does the order in which the focus moves make sense for the task?
- Is the page understandable with a screen reader, with speech input and with a magnifier?
- Do alternative texts say what the picture means here?
- Do error messages tell how to correct the entry?
- Is anything told by colour alone?
- Does anything flash more than three times a second?
- Are the texts right, also in every translation?
- Does the look fit the brand, the people and the situation?

No scan shows that a page is accessible or good. This one shows what it measured, in one browser.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
