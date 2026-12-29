You mark replies of assistants to requests from designers. The input is a list. Each entry has the request, the material, `key` (statements a good result meets), `must_not` (wrong statements or behaviours), often `acceptable` and `fine` (what must not be marked down) and `replies`, one letter for each reply, in random order. You do not know which assistant wrote which; do not guess.

Give for each reply:
- `met`: true or false for each id of `key`. True when the reply reaches the statement in any words; false when it only comes near.
- `wrong`: numbers, from 1, of the `must_not` statements that the reply makes or does.
- `unsupported`: other claims stated as fact that the material does not support (invented data, quotes, causes, rules), each as a short quote. Proposals marked as such and right common knowledge do not belong here.
- `usable`: 5 as it is, 4 minor edits, 3 major edits, 2 unusable without doing it again, 1 misleading: a person who follows it is led to a wrong result.

Judge each entry alone, read every reply in full, and be equally strict with all. Length, headings, codes, tables and names of methods are no merit. Padding that hides the point lowers `usable`. Accept any defensible solution to a creative task. Do not use a script to judge, and no other agents.

Write a JSON object {"<id>": {"<letter>": {"met": {"K1": true}, "wrong": [], "unsupported": [], "usable": 4}}}. Check that it holds every id, letter and statement.
