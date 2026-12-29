**Not ready yet, but close.** There are nine things to fix before the developer starts and two names to tidy. Most are one-line changes. Light looks almost right as it is, so most of these would only show up in dark.

I resolved every token in both themes and measured the contrast of every colour pair in the list.

## Fix first: visibly broken in dark

| # | Where | Problem | Change to |
|---|---|---|---|
| 1 | List: Chip, label, `sits_on` | `color.neutral.50` is a core colour, so it stays near-white in dark. The label there is the same colour: contrast 1.00, **invisible** | `color.surface.sunken` (light looks the same; dark 16.1) |
| 2 | List: Banner success, text | `color.green.700` is a core colour. Dark green on dark green: 1.96 | `color.status.success.text` (light the same; dark 10.2) |
| 3 | List: Link, label | Hard-coded `#2E7D5B`. Dark: 2.81. It is also not quite your brand green (`color.brand.600` is `#287D55`) | `color.text.link` (light 5.05, dark 7.79) |
| 4 | Dark theme: `color.text.muted` | Too dim for the card meta text on `color.surface.raised`: 3.89 | `{color.neutral.300}` (5.72 on cards, higher on the other surfaces) |

Normal text needs 4.5 (WCAG 2.2 AA).

## Fix first: missing or wrong type

| # | Where | Problem | Change to |
|---|---|---|---|
| 5 | List: Sheet, background | `color.surface.sheet` exists in neither theme, so the sheet has no background in light or dark | `color.surface.raised` |
| 6 | Dark theme: `color.status.info.border` | Missing; light has it | Add `{color.blue.400}` |
| 7 | Dark theme: `color.status.success.border` | Missing; light has it | Add `{color.green.400}` |
| 8 | Core: `font.size.sm` | Written as the text `"14px"`; every other size is a value plus unit. `typography.label` depends on it, and a converter may fail or skip it | `{ "value": 14, "unit": "px" }` |
| 9 | List: Table, cell padding | Hard-coded `15px`, not on your spacing scale | `space.4` (16px), or `space.3` (12px) for denser tables |

For 6 and 7 I followed the step your dark warning and danger borders already use (400). No component in the list uses these two yet, but the first one that does would break.

## Tidy now, while it is free

Nothing in these files uses either token. After next week, renaming them means changing code.

- `space.cardGap` (18px): breaks the numbered naming and sits off the scale. Delete it, or use `space.4` or `space.5`.
- `radius.Card_Small` (6px): the only name with capitals and an underscore. Delete it, or rename it to fit between `radius.sm` and `radius.md`.

## Questions the developer will ask

These are gaps in the list, not errors:

- **Type:** no row says which `typography.*` token a component uses.
- **Pressed:** Button danger has no pressed token at all. Button secondary has `color.action.secondary.pressed`, but no row uses it.
- **Disabled:** only Button primary has it. What about the other buttons and the text field?
- **Banner borders:** only danger has a row. Do info, success and warning get one?
- **Backgrounds:** for secondary and danger buttons, banners, chip and tooltip, the background appears only in `sits_on`. Tell the developer to read it as the background, or add rows.

## Fine as it is

- With fixes 1–9 applied, every token resolves in both themes and all text reaches at least 4.67 in light and 4.98 in dark, except the disabled button label, which has no minimum.
- `color.text.on-action` and `color.text.on-danger` are both white. Keep both; they do different jobs.
- The primary button is a quiet shape on the dark page (2.78), but its label is clear (5.05). That is a matter of taste, not a fault.

**Order:** 1–5 and 8–9, then 6–7, then the two names. Then answer the gaps, starting with type and pressed. For the export, ask for one shared core file plus one file per theme, and let components use only theme names for colour.

*Checked from the files only; I have not seen screens. I applied the e-commerce pack's general brief; it has no token-specific checks.*
