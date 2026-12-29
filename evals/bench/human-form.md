# Which replies could you use?

You read replies that assistants gave to requests from designers. The replies have letters. The order is random and differs from request to request, so a letter does not stand for the same assistant twice. Judge as if you had asked the question and had to use the result today.

Please fill in the table that comes with this form (a CSV file, one line for each reply).

| Level | Meaning |
|---|---|
| Ready to use | You would use it as it is |
| Minor edits | A few minutes of changes |
| Major edits | The basis is right, but parts have to be done again |
| Unusable | You would rather start from nothing |
| Misleading | Someone who trusts it would do something wrong |

- `level`: one of the five levels, written as above.
- `reasons`: at least one short reason. Name the sentence or the point that decided it.
- `minutes`: how long you needed for this reply. An estimate is fine.

Read each reply in full before you judge. Length and layout count only as far as they help or hinder you. If something tells you how a reply was made, write that in the reasons and judge it all the same. If you cannot judge a subject, write "Cannot judge" as the level and say why. The reply is then counted as without an answer.

---

Notes for the person who sends this out, not part of the form. `python evals/bench/bench.py human <results folder> --person P1 --seed 3` writes the form with the replies and the empty table. Send these two files and the attached files of the cases. Do not send `keys/`, `replies/` or this repository. Use a neutral name such as P1 and store no personal data. Read the filled table back with `--read`.
