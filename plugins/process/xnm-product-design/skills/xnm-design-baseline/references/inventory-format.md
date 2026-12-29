# Baseline inventory format

One JSON file per baseline. It holds what is needed to tell, later, exactly what changed: structure and content, not pixels alone.

```json
{
  "baseline": "Checkout 2.1 dev 2026-03-14",
  "file": "<Figma file key or link>",
  "figma_version": "<id or link of the saved version>",
  "taken": "2026-03-14T10:20:00Z",
  "frames": [
    {
      "id": "12:34",
      "page": "Checkout",
      "section": "Ready",
      "name": "Payment / default",
      "width": 390,
      "height": 844,
      "texts": { "12:40": "Pay now", "12:41": "Card number" },
      "components": ["Button/primary", "Text field", "Text field"],
      "links": ["12:90"],
      "image": "frames/12-34.png",
      "image_hash": "9f2c…"
    }
  ]
}
```

| Field | Meaning | Rule |
|---|---|---|
| `id` | Node ID of the frame | The identity of the frame across baselines |
| `page`, `section` | Where the frame sits | A move is a change of these with the same `id` |
| `name` | Frame name | Use `Screen / state` naming, so that states sort together |
| `width`, `height` | Size in the file's units | |
| `texts` | Every text node inside the frame: node ID → characters | Include hidden text only if it is shown in some state; never real personal data |
| `components` | Main component name of every instance inside the frame, one entry per instance | Order does not matter; counts do |
| `links` | Node IDs of frames this frame's prototype connections lead to | Read by `scripts/screen_flow_check.py` to find screens nobody reaches and dead ends |
| `start`, `end` | Optional marks: `"start": true` on a frame where a user can enter the flow, `"end": true` where the flow is meant to end | Taken from the prototype's starting points in the file, or set with the designer; they make the flow check exact |
| `image` | Path of an exported image of the frame | Same scale for every baseline (1x or 2x), for before and after pictures |
| `image_hash` | A hash of that image | Lets a visual change be noticed when nothing else differs |

Taking it: read the file through the Figma connection or plugin interface, frame by frame; do not type an inventory by hand. Without a connection, the inventory cannot be taken reliably: say so, and fall back to exported images plus a hand-written list marked as incomplete.
