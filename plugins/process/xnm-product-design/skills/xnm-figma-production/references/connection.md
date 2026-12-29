# What a Figma connection can do

Sort the tools you have by what they do. Names differ between connections and change; the table names tools of Figma's own server as they were described in December 2026, to help to recognise them.

| Kind | What it gives | Known names | Watch for |
|---|---|---|---|
| Structure | layers, sizes, places | `get_metadata` | no colours, no styles |
| Design with hints for code | values, components, text | `get_design_context` | a reference, not finished code |
| Pictures | what the frame looks like | `get_screenshot` | proof of the look, not of the structure |
| Variables | names and values used by a layer | `get_variable_defs` | not all variables of the file |
| Libraries | published parts and styles | `search_design_system`, `get_libraries` | only what the account may see |
| Code in the file | reads and writes nearly everything: layers, automatic layout, components, variants, properties, variables with modes, styles, links between frames | `use_figma` | needs a seat that may edit; one page at a time; some calls are not there |
| Import of a page | plain layers from HTML | `html_to_figma` | uses no components, variables or library: not a finished design |
| New file | an empty file, in drafts or a project | `create_new_file` | ask for the team when there are several |
| Way back | a named version, a branch | `save_file_version`, `create_branch` | branches only in some plans; no tool is known here that brings an old version back: a person does it in the history |
| Pictures into the file | images for fills | `upload_assets` | rights to the picture |

**Account.** The seat decides: a view seat reads and may not write, and calls may be limited. Two connected accounts are two lists of tools; use the one that owns the file.

## Not possible, or not known
Say it plainly instead of trying around it:
- Publishing a library, merging a branch, rights and sharing: no tool found means a person does it.
- Bringing back an old version.
- Whether a prototype feels right: links can be written and read; playing them is for a person or a browser.
- What a plugin or a script of another team would do.

A page that is open in a browser is not a connection. Do not write into it by clicking unless the user asked for exactly that.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
