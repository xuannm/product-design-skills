# Changing a system that others use

Read for "what does this change touch", "how do we move from old to new", "may I rename, delete, publish this".

## Before
| Field | |
|---|---|
| Now → then | value, name, property, look, **behaviour** |
| Why | need, fault, wish |
| Who uses it | counted where one can look; **"not known"** where not: other files, apps, mails, partners |
| Breaks | whom, how one notices |
| Way over, way back | |
| Who decides | owner, by name or role |

**What reaches what.** Follow the references upwards from the thing that changes: raw value → roles → parts → screens. Ask at which level the change is meant: a raw value moves everything on it, a role only its purpose. "Changing the main colour" is often meant for the role. `token_tool.py diff old new --pages …` finds what hangs on it in the files given; say which products were not among them. For parts, and for tokens in Figma, `system_map.py impact` counts places, parts around it and screens (`analysis.md`).

| Change | Is |
|---|---|
| a new token, part, property with a default as before | addition |
| corrected value, same purpose | small; look at contrast and layout |
| name, property, value of a property taken away or renamed | **breaks** |
| other default, other behaviour, other height | **breaks**, also when the name stays and the picture is alike. A repair of what contradicted the written contract: `living-system.md`, part 1 |

A change of behaviour that looks the same is the most dangerous: no tool shows it and people stumble over it.

## The way over
1. New beside old. The old name leads to the new thing where that is possible; marked deprecated, with what to take instead and until when.
2. First a team that wants it and where a fault costs little; what is heavy (payment, sign-in) not first and not last-minute.
3. For each team: what a script can do (names), what a hand must (behaviour), how long about, only if they said so.
4. Checked: pictures before and after, keyboard, the main task, the longest text, each theme.
5. Counted: places that used the old one at the start, still using it now.
6. Old one off, in a version that says so, when those who could not be seen have been asked **and** every use that is left has moved or has a written decision: stays on the last supported version, until when, who keeps it.

**Way back:** the former version stays available; who decides to go back, by what sign.

## What is not done without the owner's yes
Publishing or replacing a shared library, deleting or renaming what is published, changing values in a file others draw from, detaching to get a change through. "Looks good" from a user of the library is no approval by its owner. What is made ready: the change as a proposal beside the original, list of who has to act, text for the release (`xnm-design-release-notes`). Never say published, merged or deleted unless it was done here and read back.

"No hits" means: not used where we looked. Such things are candidates; mark, wait, ask, then remove.

Exceptions, and who may grant them: `rights-and-exceptions.md`. Versions, large replacements, moves that got stuck: `living-system.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
