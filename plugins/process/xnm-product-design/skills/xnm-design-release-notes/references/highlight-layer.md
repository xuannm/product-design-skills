# Highlight layer for design changes

The marks show where a baseline differs from the previous one. They are a layer over the design, not part of it.

## Structure
- One group per page of the file, named `Changes · <baseline name>`, placed at the top of the layer list and locked.
- Inside it, one group per change, named with the change ID and a short title: `CHG-014 Save card option`.
- A mark is positioned by the absolute position of the node it marks. It is never placed inside a design frame: a mark inside a frame would shift automatic layouts, appear in exports and reach developers as if it were design.
- Hiding the top group returns the page to the clean design. Deleting it removes every mark.

## The marks
| Type | Outline | Tag | Used for |
|---|---|---|---|
| Added | Solid, green `#059669`, 2 px, 4 px outside the node | `+ CHG-014 Added` | A new frame or element |
| Changed | Solid, amber `#B45309`, 2 px | `~ CHG-015 Changed` | Layout, content, behaviour, visual |
| Removed | Dashed, red `#B91C1C`, 2 px, on the place where the element was; in the notes, on the before picture | `− CHG-016 Removed` | Something taken out |
| Flow | Solid, amber, on the arrow or the control that now leads elsewhere | `~ CHG-017 Flow` | Changed navigation |

- The tag is a small filled label in the mark's colour with white text, 11 to 12 px, attached to the top left corner of the outline, outside the node; move it to another corner when it would cover content.
- The sign and the word (`+ Added`, `~ Changed`, `− Removed`) carry the meaning for readers who do not tell the colours apart, and in greyscale print.
- A whole new frame gets one outline around the frame, not one per element. A removed frame is not on the page any more: it appears only in the notes, with its last picture.
- When several changes touch the same element, use one outline and list the IDs in the tag.
- Outlines are drawn 4 px outside the node, so that they do not hide a border that is itself the change.

## A legend
Place a small legend frame beside the first frame of each page, inside the same top group: the three marks, the baseline names compared, and the sentence "Marks are a layer over the design. Hide the group `Changes · …` to see the clean design."

## Housekeeping
- Marks of the previous baseline are hidden or deleted when a new baseline is marked; two generations of marks are never visible together.
- Before exporting design frames for development, hide the layer; before exporting the notes, show it.
- The layer is written to the file only after the user approves, and the report lists every group that was added.
