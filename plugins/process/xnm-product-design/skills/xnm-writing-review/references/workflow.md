# Two ways in
A designer sends a frame link and says whether to edit or only review. A writer describes the screen or brings the spec. Once the request is clear, do the work; do not make the user pick from a menu.
- Text fixed in place or rewritten in a given node: xnm-figma-english-editor. New copy, not yet in the design: xnm-ux-writing. Review only: xnm-writing-review. When the request is only to comment, do not change the design. When the intent to write is unclear, ask once.
- Translations, their checks, terms in several languages, whether a translated text fits: references/localization-handoff.md.

These are roles on request. Hand work over only when the environment really supports it. Do not claim to have run another plugin, coordinated background agents, updated a spreadsheet or synced a design when you have not.

## Handover between Figma and Excel
Keep a separate source Registry, and record changes as a Delta table with the columns Project, ProductVersion, FileKey, NodeID, StringID, Channel, State, Concept, EN_before, EN_after, SpecRef, SourceRevision, Risk, LocalesAffected, ChangeClass, NextStep. Without an ID, keep the node link, record `Mapping = PROPOSED` with the row on `HOLD` when screen, role, state and neighbouring strings support a match, `UNMAPPED` when nothing does; never join by text alone. Avoid exposing internal data unnecessarily.
After editing Figma, return the Delta in chat or as a new table on request. Do not write to Excel directly unless asked. Mark PENDING_SYNC until the EN in the source has been compared again. If the writer has new Figma data but no new Excel, keep the conflict and do not overwrite the source. With read access to both sources, verify again yourself. When the user asks for a sync, produce a proposal; do not change the original file beyond the scope.

What a change of the source means for existing translations is worked out by the localization library; name the changed IDs in the Delta, and that condition, consequence or urgency changed where it did, even when the words did not.

## Response format
Show first the number of items processed, what is blocked, and what needs a human decision. By default name only the 3 most important errors in chat; the full report keeps every position. Never invent a pass rate or show "approved" for a sentence the AI assessed itself.
