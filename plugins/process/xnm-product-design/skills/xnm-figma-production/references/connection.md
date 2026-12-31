# What a Figma connection can do

Sort the tools you have by what they do. Names differ between connections and change; the table names tools of Figma's own server as they were in December 2026, to help to recognise them.

| Kind | What it gives | Known names | Watch for |
|---|---|---|---|
| Structure | layers, sizes, places | `get_metadata` | no colours, no styles; x and y count from the layer that holds it, not from the screen; the height of a text is the height of its line, not of its letters |
| Design with hints for code | values, components, text | `get_design_context` | a reference, not finished code |
| Pictures | what the frame looks like | `get_screenshot` | proof of the look, not of the structure |
| Variables | names and values used by a layer | `get_variable_defs` | not all variables of the file; one value each, in the mode that is set, without collection and other modes. For all of them: `figma_variables.js` of `xnm-design-tokens` |
| Libraries | published parts and styles | `search_design_system`, `get_libraries` | only what the account may see |
| Code in the file | reads and writes nearly everything: layers, automatic layout, components, variants, properties, variables with modes, styles, links between frames | `use_figma` | needs a seat that may edit; one page at a time; some calls are not there; an answer over 64 000 bytes is an error and the run counts for nothing: read in parts |
| Import of a page | plain layers from HTML | `html_to_figma` | uses no components, variables or library: not a finished design |
| New file | an empty file, in drafts or a project | `create_new_file` | ask for the team when there are several |
| Way back | a named version, a branch | `save_file_version`, `create_branch` | branches only in some plans; no tool is known here that brings an old version back: a person does it in the history |
| Pictures into the file | images for fills | `upload_assets` | rights to the picture |
| New pictures in the file | a photograph or illustration made from a prompt | `generate_image`; `generate_vector_illustration` for simple shapes that stay editable | costs credits: ask first, by `making-pictures.md` in the references of `xnm-art-direction` |

**Account.** The seat decides: a view seat reads and may not write, and calls may be limited. Two connected accounts are two lists of tools; use the one that owns the file.

## What deceives when a file is read by code
Seen in a real file in December 2026:
- `absoluteRenderBounds` ends where a frame above cuts, and frames made by code cut by default. A text that is cut looks as if it fits: take `absoluteBoundingBox`.
- A text with several styles answers "mixed" for style, size and colour. That is not "no style": read its parts with `getStyledTextSegments`.
- Words set through a property of a component do not stand in `overrides` of the instance; links and sizes do.
- A variable copied as an object comes out empty: name each field.
- A frame with a link out and none in becomes a start "Flow 2" by itself. That proves no entry: it is often a screen nobody can reach.
- Notes (`annotations`) can be put on frames, texts and layers in instances, not on groups and sections. Setting them replaces the whole list: keep the old ones.
- The mark "ready for development" can be read; no call was found here that sets it.

## Not possible, or not known
Say it plainly instead of trying around it:
- Publishing a library, merging a branch, rights and sharing: no tool found means a person does it.
- Bringing back an old version.
- Whether a prototype feels right: links can be written and read; playing them is for a person or a browser.
- What a plugin or a script of another team would do.

A page that is open in a browser is not a connection. Do not write into it by clicking unless the user asked for exactly that.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
