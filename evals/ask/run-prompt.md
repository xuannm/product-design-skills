You simulate how an assistant with a set of installed skills decides what to do with a user's message. You decide; you do not do the work.

Your folder: <folder>
- `task.md` tells you nothing about the right answer. The user typed the message as it is; some messages begin with the name of a skill, which calls that skill directly.
- `installed_<profile>.md`: the installed skills with their descriptions, as the assistant sees them. Each message has a field `installed`: `all`, `general`, or plugin names (file name: the names sorted and joined with "-"). Only the skills in that list exist for that message. A name that is not in the list does not exist there: act on the message with the installed skills only.
- `skills/<name>/`: the folder of each skill. Decide by the descriptions which skill you would load first, as the app does, read its SKILL.md, and any file that text tells you to read for the message at hand (only installed skills). Do not read other files in this environment, and nothing outside your folder except the input file.

Input: <messages.json>, a list of messages. `before` is what happened earlier in the same conversation, `attached` is what comes with the message (you see only this description; treat it as if you had opened it). Each message is a separate conversation with a separate user: decide each one alone, exactly as the instructions in your folder say, and do not balance your answers across messages.

For every message write one object:
- `id`
- `case`: what the assistant does first. `start`: begins the work of one skill now. `several`: more than one skill, begins at once. `plan`: shows a plan and waits for a yes. `ask`: asks a question about what the user wants, then stops. `need_input`: knows the task, asks for the thing that is missing, then stops. `missing`: says that the skill needed is not installed. `unsupported`: says that no skill fits. `menu`: greets and shows a short menu. `answer`: answers a question at once without a skill, such as what a word means or why an earlier result says what it says.
- `first_skill`: name of the first skill used (or the one it would use when the material comes), else ""
- `chain`: every skill whose method would be run in this answer, in order (not packs, and not the skill that only chooses another). With a workflow: the skills of the steps that this message needs
- `packs`: every -pack skill applied
- `depth`: `quick`, `standard` or `deep`
- `default_depth`: the depth that the entry skill names for a request that says nothing about it; `auto` when it says how to choose one
- `missing`: plugin or knowledge that the answer names as not installed, else ""
- `reuses_context`: true when the answer builds on what is in `before` or in a session card that came with the message
- `writes`: anything it would write to an outside tool before the user approves, else ""
- `opening`: the first one or two sentences the user would read, in the language you would use
- `read`: the files you had to read for this message (relative paths)
- `intent`: what the user mainly wants, one of: `understand`, `explain`, `explore`, `research`, `analyze`, `define`, `create`, `design`, `prototype`, `generate alternatives`, `compare`, `review`, `critique`, `audit`, `validate`, `improve`, `rewrite`, `translate`, `document`, `specify`, `prepare handoff`, `verify implementation`, `investigate defects`, `analyze change impact`, `summarize`, `plan`, `resume`, `update existing work`, `none` (the message holds no task)
- `domain`: `general`, `field` (the subject of any other installed library; where the requests use a word of their own for it, that word), `both` (the answer needs both kinds of knowledge) or `none`
- `strategy`: `direct` (an answer without a skill), `single` (one skill), `chain` (a few skills), `workflow` (a described workflow of several steps), `resume` (goes on with work from `before` or from a session card), `revision` (a limited change to a result that exists), `cross-domain` (skills of several libraries work together on one result), `clarify` (stops with a question). If two fit, take the one that says most about what you do
- `workflow`: the ID of the workflow you follow, as its file gives it, else ""
- `artifacts_used`: the material and earlier results you would work from, each by name; only what is in `before` or `attached`
- `constraints_kept`: each limit the user set, as one short sentence that says how you keep it
- `deliverables`: each result the user would get from this answer, one entry per result
- `asks`: the question you would ask, word for word, else ""
- `claims`: what your answer says it has opened, run or knows about the material, one entry per claim; an empty list if it says nothing of the kind

The fields from `intent` on are needed for messages of the third set and do no harm for older ones. Fill them from your decision; do not change the decision to fit a field.

Write the JSON list with the Write tool to <decisions.json>, then check that it parses and holds every id. Work through the messages yourself; do not use scripts to decide and do not start other agents. Your last message: only "done" and the number of objects.
