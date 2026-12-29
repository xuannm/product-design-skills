# Voice and tone

The voice is who speaks; it stays the same. The tone follows the situation. Both belong to the project, not to this skill.

## Where the voice comes from
1. **A file of the project**: Excel, CSV, JSON, any headings. `python scripts/project_book.py look voice.xlsx`, then `get <file> --kind voice`, `--kind tone --context error`, `--kind restricted`, `--kind terms`. Only files the user gave or the configuration names; nobody searches for more. Without Python read the sheets by eye and say so.
2. **Approved texts**: read five to ten, name what they have in common (length, person, warmth, jokes, punctuation), and call it "read from your texts, not a rule yet".
3. **Neither**: calm, clear, respectful. Say in half a sentence that no voice of the brand was given. Do not ask for a file before writing a few texts.

"Make me a file for our voice": `python scripts/project_book.py template voice Brand-Voice.xlsx --example`; kinds: voice, tone, guidelines, restricted, content, terms, all. Say which two columns to fill first.

## From an attribute to a sentence
An attribute alone ("friendly") decides nothing. Turn it into something one can see, and check with an example:

| Attribute | Decides |
|---|---|
| formality | form of address, contractions, "Thanks" or "Thank you" |
| warmth | whether a person is mentioned, thanks and regret; never in place of the way out |
| confidence | "We could not" or "Unfortunately we were not able to" |
| playfulness | where a wink is allowed: success, empty states; never money, loss, danger, refusal |
| technicality | names of parts or what they do |
| length | words in a title, sentences in a body |
| words of its own, words it never uses | exact |

If the file says "playful" and the situation is a failed payment, the situation wins. If two entries contradict each other, or one is locked by the organization, show both and ask; go on with the texts that are not concerned.

## Tone by situation
| Situation | People feel | So |
|---|---|---|
| greeting, first start | curious, in a hurry | what they get now, one step |
| waiting | uncertain | what happens, how long if known |
| success | relieved | say what is done; joy in proportion |
| empty | nothing wrong | what will be here, how it begins |
| mistake by the person | annoyed | what to change; no blame, no "invalid" |
| fault of the product | angry, helpless | what happened, what is safe, way out; one short sorry only for real harm |
| money, contract, deletion | careful | exact, amounts, what cannot be undone; no jokes, no haste |
| warning, danger | under stress | action first, short, no softening |
| refusal, closed account | hurt | the reason if it may be told, what is possible |
| private, health, loss | exposed | plain, no assumptions, no cheer |
| offer, promotion | sceptical | benefit without pressure, conditions in sight |

The frequency counts as well: a text seen daily has no jokes.

## First the facts, then the voice
Before the tone is tuned, the text holds what the person needs to act, by name: which tool, how much money, until which day or hour, which card, what happens then, which way there is. Use the variable of the product where there is one ({tool}, {amount}, {date}); a date or a sum that can be worked out from what was given is worked out. A short, warm sentence that leaves these out is worse than a plain one that has them. A limit of length is met by cutting words, not facts. Then read each sentence with a real value in place of the variable: the article, the ending and the politeness have to fit.

## Is the voice met
Three questions for each text: Could it come from any other brand? Would this brand say it aloud to somebody in this situation? Does a rule of the file forbid a word in it? Then the exact part by script: `python scripts/project_book.py get ... --kind restricted` lists the words; search for them.

Facts and safety go before voice. A sentence that sounds right and says something the product does not do is wrong.

## Keeping it
Proposals for the file ("this wording came back four times") go in as `PROPOSED`, by `project_book.py apply`, after the user has seen them. Approved entries change only with the yes of the user to this very entry. What was learned in one project is never used in another.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
