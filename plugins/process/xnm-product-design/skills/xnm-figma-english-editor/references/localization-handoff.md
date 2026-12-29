# Handing texts over for translation

These skills write and polish source texts. Translating them, checking translations, terms in several languages and translation memory belong to a library of their own, Globalization Skills (plugin `xnm-globalization`). It is optional.

## Is it there?
Look whether the skill `xnm-localization-project` can be loaded. A plugin name in a list, a link or this page is no proof.

| It is | Do |
|---|---|
| There | Prepare the texts as below, then hand over in the same run when the user wants translations: the request, the target languages, the field. Afterwards look at what came back |
| Not there | Prepare the texts and give the user the request file. Say once: "Translation and its checks are not part of what is installed. The plugin `xnm-globalization` adds them; this file is ready for it." Do not translate in its place under the name of a check, and do not install anything without a yes |

A user who only wants a quick rough translation of a few harmless words gets it, marked as a draft that nobody checked.

## Ready for translation
1. Each text has an ID, a role (button, state, title, label, message, warning, voice) and the place where it stands.
2. It is a whole sentence or a whole label; nothing is glued together from pieces. Variables have names and are explained.
3. Words with two readings carry a note: "'Charge' is a noun here, a fee."
4. The limit in characters is given only where the design or the spec states one.
5. Names that stay as they are, and terms already agreed on, are listed.
6. A text that waits for a decision stays behind. It is not sent with a guess.
7. The source language and the target languages are named by the user or the project. None is assumed.

With Python: `python scripts/localization_request.py build copy.csv --id <project> --source <language> --targets <languages>`. It takes the tables Copy and WritingReview. The form is `references/contracts/localization-request.schema.json`. Without Python, give the same columns as a table and say that the form was not checked.

## When something comes back
`python scripts/localization_request.py received request.json result.json` says for each language whether every text is there, whether the variables stayed, and what is open. It does not judge the wording. `AI_CHECKED` is no approval. For texts about money, health, law or a vehicle, the rules of the field are still to be judged by whoever owns them, after the translation too.

An error found in the source during translation comes back here: correct it with these skills, then send this text again.
