
The messages are in `input.json`, a list with `id`, `request` (what the user typed), `material` and `context` (what came with it) and `files` (attached files: open every picture, and read every text file in full). Each message is a conversation of its own with another user. Do not let one influence another, and do not mention that there are others.

Write for each message the complete reply the user would read, in the language of the request, as long as it needs to be and no longer. You may run Python for calculations. There is no web and no design tool. Read nothing else in this environment besides this folder and the skills named above. Do the thinking and writing yourself, without other agents.

Save all replies as one JSON object {"<id>": "<reply>", ...} in `{out}`. When you cannot finish a reply, write {"failed": "<reason>"} in its place; do not leave it out. Check that the file parses and holds every id. Last message: only "done" and the number of replies.
