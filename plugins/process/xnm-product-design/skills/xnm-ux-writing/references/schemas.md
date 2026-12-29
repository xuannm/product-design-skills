# Table columns

Every table is a UTF-8 CSV with BOM and a header row with exactly the names below. Columns may be added at the end; none may be removed or renamed. `Key` is the stable code of one position (project + String ID + occurrence + channel + variant). IDs stay as text.

## Writing and Figma
- **Copy**: `Key, Role, Trigger, Proposed, Short_Variant, Reason, Localization_Note, Status`, and where known `Screen, Channel, Max_Chars, Risk, Condition, Consequence`
- **WritingReview**: `Key, Before, After, Issue, Evidence, Risk, Reason, Decision` (`KEEP, REWRITE, HOLD`; `Issue` carries the review code from copy-guide.md where one applies)
- **FigmaEdits**: `Node, Before, After, Reason, Result, EN_Fit, Locale_Fit, Evidence` (`Result`: `Applied, Unchanged, Skipped, Hold, Reverted, Unverified`)
- **Delta**: `Project, ProductVersion, FileKey, NodeID, StringID, Channel, State, Concept, EN_before, EN_after, SpecRef, SourceRevision, Risk, LocalesAffected, ChangeClass, NextStep`
- **FitMatrix**: `Key, Channel, Frame_Or_Turn, Locale, Revision, Case, Input_Type, Screen, Font, Scale, Available_px, Measured_px, Line_Count, Clipping, Overlap, Sibling_Shift, Missing_Glyph, Method, Result, Fit_Evidence, Evidence, Fallback`
- **Glossary**: `Term, Wording, Not, Where, Note`
- **Consistency**: `Group, Keys, Variants, Type, Evidence, Allowed_Exception, Proposed_Standard`
- **Returned** (written by `scripts/localization_request.py received`): `Key, Locale, Source_Text, Target, Outcome, Status, Open`
