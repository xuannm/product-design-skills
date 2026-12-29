# Technical configuration of a project

Tell your assistant once what your product is built with and what it can and cannot do. Design work then keeps to it.

| File | For |
| --- | --- |
| [Technical-Project-Config.xlsx](Technical-Project-Config.xlsx) | your project, empty |
| [Technical-Project-Config.example.xlsx](Technical-Project-Config.example.xlsx) | a filled example; the project, its devices and numbers are invented |

On GitHub, open a file and choose **Download raw file**. The same two files are inside the installed plugin.

## Five minutes
1. Fill in one row of `01-Project` and the first rows of `02-Tech-Stack`.
2. Attach the file and say what you need: "Here is our technical configuration. Design the booking page within it."
3. The rest can wait. Or hand over your documents and say: "Read these and fill in our technical configuration."

You need no Excel for it. "A web app, no offline mode, the booking service takes up to 40 seconds" in the chat works too.

## The sheets
| Sheet | Holds |
| --- | --- |
| 00-Guide | how to fill it in, every column explained |
| 01-Project | product, version, one row for each profile (phone, web, a device of your own) |
| 02-Tech-Stack | operating system, framework, rendering, services, with versions |
| 03-Hardware, 04-Display-Input | what the devices have, and what they do not have |
| 05-Capabilities | what can be done: Supported, Conditional, Blocked, Unknown, Requires engineering |
| 06-Constraints | limits, hard or soft, with what follows for the design and what to do instead |
| 07-Performance | targets, and measurements that somebody made |
| 08-API-Services | what a service delivers and what its answer really confirms |
| 09-References, 10-Decisions | sources with version and date; decisions with approval |

- `Unknown` is a good answer. It is treated neither as forbidden nor as allowed.
- *Support status* says whether something can be done; *Verification status* says how that is known.
- Your own sheets, columns, names and languages may stay. Suggested words in the lists are not compulsory.

## What not to put in
Passwords, keys, tokens, names of customers. The file belongs to your project; do not add it to a public repository. The files here hold no macros and no links to other files.

More: [Designing within what the technology can do](../../docs/technical-context.md)

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
