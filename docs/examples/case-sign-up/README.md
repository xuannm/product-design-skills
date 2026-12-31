# Case study: a sign-up screen

A phone screen for creating an account, from the first design to a version that is ready to show to people. The product, "Skerry", where people rent small boats by the hour, is invented, and so are the answers of its team. The review is the stored answer of the assistant to one sentence: "Review this screen and tell me what to fix first."

![Before: a sign-up form with four faint fields, a red field without words, a ticked box and two pale buttons. After: the page of Skerry, a boat rental, with two labelled fields, the error “Add 3 more characters. 5 of 8 so far.”, an empty box and one strong button. Done: “Your account is ready”, with email, offers off, and “Find a boat”.](../../pictures/case-sign-up.svg)

## 1. The first design
Four fields without labels, a box that is already ticked, and two buttons that look the same: [the picture alone](../first-review/screen.png).

## 2. What the AI found
In the order of repair. The numbers stand in the picture; the whole answer is in the [first review](../first-review/output.md).

| # | Problem | Evidence |
| --- | --- | --- |
| 1 | The box for offers **and** for sharing data with partners is already ticked. Two choices, and nobody made them | seen in the picture |
| 2 | The password field is red and does not say why | seen in the picture |
| 3 | "Submit" looks switched off | white on pale blue 1.8:1, needed 4.5:1 |
| 4 | "Reset" looks the same and stands right beside it: one wrong tap can wipe the form | 12 px between them |
| 5 | The names of the fields are only hints inside them, and faint | about 1.7:1 |
| 6 | Phone number and date of birth are asked for without a reason | seen in the picture |

## 3. The decisions
The review ended with questions, not with a finished design. These are the choices, with what was turned down.

| # | Decided | Turned down, and why |
| --- | --- | --- |
| 1 | One box, not ticked, for offers only. No sharing with partners | Two boxes: the team could name no partner, so the question has no use |
| 2 | The rule stands above the field before anybody types; the error says how many characters to add and how many are there | A red border with an icon alone: still no way to repair it |
| 3 | A strong button that is always active and says what it does: "Create account" | Switching it off until all is right: people do not learn what is missing |
| 4 | No "Reset" | Making it smaller: nobody could name a use for it |
| 5 | Labels above the fields; a button to show the password | Labels that move out of the field: harder to read, and no gain with two fields |
| 6 | Only email and password. The phone number is asked at the first booking, with the reason | Keeping them as optional: two more things to read and skip |

The first design ended with the button. Two decisions go beyond the six problems:

- **The page says whose it is and what the account is for.** A name, a picture of the water and one line: "To book a boat and find your trips again." It takes the place of "Join 2 million happy users today!", which nobody could prove.
- **The end is designed too:** what was kept, that offers are off, and one button to go on, "Find a boat".

## 4. The design after the changes
[after.html](after.html) works in the browser: save it, open it, send the form empty or with a short password. Nothing is sent anywhere.

| | Before | After |
| --- | --- | --- |
| Fields to fill in | 4 | 2 |
| Boxes ticked for the user | 1 | 0 |
| Contrast of the main button | 1.8:1 | 5.2:1 |
| What the password error says | nothing | "Add 3 more characters. 5 of 8 so far." |
| What comes after the button | not designed | what was kept, and the next step |

**Checked again in a real browser:** four sizes, larger text, longer texts, and the states empty, wrong and done. The first run found a fault of the new design: on a very narrow screen the rule for the password pushed the page 9 pixels too wide. That was repaired, and the next run found no fault. A clean run means that nothing it can measure is wrong, not that the design is good.

## 5. What a person still has to confirm

| Question | Who |
| --- | --- |
| Are phone number or date of birth needed after all, for an age limit or a code by text message? | Product owner |
| Is the text beside the box, and agreeing to the terms with the button, enough in each country? | Legal |
| Is 8 characters the real rule for passwords? | Security, developers |
| What happens when the address already has an account, or the server does not answer? Not designed here | Product owner, developers |
| Can people who use a screen reader sign up with it? | People who use one |
| Do more people finish? **Nobody has measured it** | A test with users, then the numbers of the live product |

## How it was made
| | |
| --- | --- |
| Review | `xnm-product-design`, 27 December 2026, [stored as it came](../first-review/README.md) |
| New design and second check | 31 December 2026, by the same assistant. It judged its own work: no designer and no user has seen it |
| Skills | `xnm-form-design`, `xnm-browser-check` |

The check can be repeated from the top folder of the repository:
```
python plugins/process/xnm-product-design/skills/xnm-browser-check/scripts/page_check.py docs/examples/case-sign-up/after.html --config docs/examples/case-sign-up/check.json
```

Results vary between runs and models.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
