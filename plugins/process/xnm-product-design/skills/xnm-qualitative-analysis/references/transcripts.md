# From a recording to a transcript that can be analysed

Read with `xnm-qualitative-analysis` when there are recordings, automatic transcripts or raw notes with names in them. The analysis can only be as good as the words it rests on, and the raw text holds people's names.

## Before opening anything
A raw transcript is personal data. **What an assistant reads is sent to the service it runs on.** So:
1. Ask, in one question: have the participants agreed that an AI service works with their words, and does the organisation allow this one? In a study kit it stands in the sheet Participants, column "AI service allowed".
2. No, or not known: do **not** open the raw file. Give the user the two commands below to run themselves. They work on the user's computer, use no network, and print no name and no sentence.
3. Yes: still work with the clean copy, and open the raw file only for a passage that cannot be solved otherwise.
4. Never upload a recording or transcript to another service, a converter on the web or a search. Transcribing is done with the tool the organisation has allowed and the consent form names.

## Steps
1. **Folders:** `raw/` (never changed), `private/` (key and review list), `clean/` (for the analysis). `private/` is not shared.
2. **Look:** `python scripts/transcript_prep.py look raw/talk.vtt --key private/key.json`. It lists speakers and possible names in the key.
3. **Fill in the key,** a person does this:

   | In the transcript | In the key |
   |---|---|
   | The participant | the code: `P03` |
   | Whoever asks | `INT`, a second one `INT2` |
   | A colleague, a relative, a customer | `[colleague 1]`, `[daughter]`, the same one each time |
   | An employer, a school, a small place | `[employer]`, `[small town]` |
   | A word that is no name | into `ignore` |

   Add nicknames, spelling mistakes of the machine and forms with endings. The description keeps the meaning; a bare "X" loses it.
4. **Make the clean copy:** `python scripts/transcript_prep.py make raw/talk.vtt --key private/key.json --out clean/P03.txt`. Each line has a number, the time, the speaker and the words; long pauses are shown; unclear places become `[unclear]`; mail addresses, links and long numbers are taken out.
5. **Go through the review list** beside the key: who is speaking, where to listen again, which capitalised words may be names, listed names that also occur in small letters. Correct the key, delete the clean copy, make it again.
6. **Read the clean copy once, as a person.** A script does not see that "the only midwife on the island" is one woman. Rare job, exact date, family, illness, a story from the newspaper: make it wider ("[works alone in a small place]") or take it out as `[passage removed]`.
7. **Check the words against the recording** where a finding will rest on them: "can" and "can't", numbers, names of products, irony. Not everything; every passage that is quoted.

`P03, L041` is then the place of a quotation, and `evidence_check.py` finds the words again in `clean/`.

## Rules
- The words stay as they were said, with mistakes. Repairing grammar, joining sentences or leaving out "I think" is a change of evidence. Filling words may go only where nothing hangs on them, and the same way throughout.
- **Nobody is guessed.** An unclear word stays `[unclear]`; a probable one is `[probably: invoice]`. An unknown speaker stays `UNKNOWN` until somebody has listened, and carries no quotation.
- An assistant does not "complete" a transcript with gaps and does not write one from notes. Notes are notes: paraphrases, never quotations.
- What the voice shows and matters is put in brackets by somebody who was there: `[laughs]`, `[long pause]`, `[shows her notebook]`.
- Another language: the original stays; a translation stands beside it, marked with who made it.
- Codes instead of names are not anonymous: as long as the key exists, people can be found. Say "with codes", not "anonymous". Delete key and recordings on the date the participants were told.
- Somebody withdraws: raw, clean, key entry, review list and notes go. From a focus group not the whole file, but what the consent form settled: `focus-groups.md` part 7, in the references of `xnm-user-interviews`.

## Hand over
Which files are ready, how many open points are left in each and of which kind, what was not checked against the recording, whose words may not go to an AI service. No names in this message.

**Sources:** replacing with descriptions in brackets, the same way throughout, several details that together show somebody, a log, a person's check, tools on one's own computer: UK Data Service, "Anonymisation for text data". The script and the steps are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
