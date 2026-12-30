# Industry packs

The general skills carry no industry knowledge. What one industry or topic adds lives in a pack: a skill folder of its own beside them. The packs below are part of the plugin and are read only when a request belongs to their field, so nobody has to install or remove one.

```
xnm-product-design/skills/
  <general skill>/SKILL.md                  the method, for any industry
  xnm-<industry>-pack/SKILL.md              the pack: when to load it, list of its files
  xnm-<industry>-pack/references/<general skill>.md
```

The dependency runs one way: a pack knows the general skills by name; a general skill knows only that a pack named `xnm-<industry>-pack` may exist. A pack can also come from another plugin.

## How a pack is chosen

The person names the industry in the request, in any of these ways:

- a flag: `--fintech`, `--health`
- a line in the brief: `Industry: health`
- the product itself ("our banking app")

The general skill then looks for a pack skill named `xnm-<industry>-pack`. If it is available, the skill reads the pack's file named after itself (`references/xnm-mobile-app-audit.md` for `xnm-mobile-app-audit`) and applies it on top of its own steps; where the two differ, the stricter one applies. If the pack has no file for that skill, the skill reads the pack's `references/domain-brief.md` instead. A pack file attached to the conversation counts the same. With no pack, the skill runs as written, says so in its report, and lists what a specialist should still check.

## Industries available

| Industry | Flags and names it answers to | Pack skill |
| --- | --- | --- |
| Fintech | `--fintech`, `--banking`, `Industry: fintech` | `xnm-fintech-pack` |
| E-commerce | `--ecommerce`, `--retail`, `Industry: e-commerce` | `xnm-ecommerce-pack` |
| Health | `--health`, `--healthcare`, `Industry: health` | `xnm-health-pack` |
| Travel and hospitality | `--travel`, `--hospitality`, `Industry: travel` | `xnm-travel-pack` |
| Mobility and delivery | `--mobility`, `--delivery`, `Industry: mobility` | `xnm-mobility-pack` |
| Property | `--property`, `--real-estate`, `Industry: property` | `xnm-property-pack` |
| Smart home | `--smart-home`, `--smarthome`, `Industry: smart home` | `xnm-smart-home-pack` |
| Robotics | `--robotics`, `--robot`, `--drone`, `Industry: robotics` | `xnm-robotics-pack` |
| SaaS / B2B | `--saas`, `--b2b`, `Industry: SaaS` | `xnm-saas-pack` |

## Topic packs

Some knowledge cuts across industries. It plugs in the same way, as a pack skill named `xnm-<topic>-pack`, and combines with an industry pack.

| Topic | Flags and names it answers to | Pack skill |
| --- | --- | --- |
| Data privacy | `--privacy`, `Topic: privacy` | `xnm-privacy-pack` |
| Legal | `--legal`, `--law`, `Topic: legal` | `xnm-legal-pack` |

Example: `Audit this sign-up flow --fintech --privacy --legal` applies three packs to one audit. The legal pack raises risks and questions for counsel; it is not legal advice.

Match the industry to a pack by meaning, not by exact spelling: "banking app" means `xnm-fintech-pack`, "online shop" means `xnm-ecommerce-pack`, "hotel app" means `xnm-travel-pack`. A product can sit in two industries (a pharmacy shop, a B2B payments tool, a resident app that also runs the heating): apply both packs, and where they differ the stricter one applies.

Fields that touch, and which pack leads:

| The request is about | Pack |
| --- | --- |
| A parcel or meal brought by a machine | Order, tracking and handover: `xnm-mobility-pack`. The machine, its state and the people it passes: `xnm-robotics-pack`. Both only when both are on the screens |
| A vacuum or mowing robot in a home | `xnm-robotics-pack`. With `xnm-smart-home-pack` only when it takes part in scenes, rules or shared access of the home |
| A resident app that opens doors or runs devices | `xnm-property-pack` and `xnm-smart-home-pack` |
| A holiday rental | `xnm-travel-pack`. A home rented to live in: `xnm-property-pack` |
| A robot that serves guests in a hotel | `xnm-robotics-pack`; the stay around it: `xnm-travel-pack` |
| A ride to the airport | `xnm-mobility-pack`. A flight, train or package booked as a trip: `xnm-travel-pack` |

## What an industry brings

- **One pack skill**, `xnm-<industry>-pack`: a `SKILL.md` that says when to load it and lists its files, and one file per general skill the industry changes.
- **Industry-only skills**: skills that would not exist without the industry.

Use a pack file when the industry changes what a general skill checks. Write an industry-only skill when the work itself has no meaning outside the industry.

## How a pack is built

These are notes for the maintainer, and for a team that writes a pack for its own use. The library is distributed under CC BY-ND 4.0, which decides what you may do with a pack:

| You want to | Allowed? |
|---|---|
| Write a pack for your own team and keep it inside your organisation | Yes. A pack file can also simply be attached to a request; the general skills read it the same way |
| Publish or share outside your organisation a pack built on this library, or a modified copy of a pack | No. That is a modified version, which the licence does not let you distribute |
| Ask for an industry or a check to be added to the library | Yes: open an issue. Packs in this library are added by its author |

1. Create `skills/xnm-<industry>-pack/SKILL.md` in the plugin, modelled on `xnm-fintech-pack`; for knowledge that cuts across industries, `xnm-<topic>-pack`.
2. Add it to the area `packs` in `tools/areas.json`.
3. Write `references/domain-brief.md` first: it makes the pack useful to every general skill from day one. Then, for each general skill the industry changes in detail, copy [industry-pack-template.md](industry-pack-template.md) to `skills/xnm-<industry>-pack/references/<general-skill>.md` and fill it in. `xnm-mobile-app-audit`, `xnm-web-audit` and `xnm-design-benchmark-research` are the usual first three.
4. Run `python tools/sync_skills.py`, `python tools/build_universal.py` and `python tools/check_repo.py`.

Where the field has several surfaces with different rules, or skills of its own that a request could belong to, add `references/xnm.md` to the pack: which surface is meant, which skill owns which request, and up to three everyday tasks. `xnm` reads it.

Nothing in the general skills changes when an industry is added.

## One source for the shared text
The `## Industry` section of every general skill is generated by `python tools/sync_skills.py` from a single template. To change how skills find and apply packs, edit the template there and run the tool; never edit the section in a skill. `tools/check_repo.py` fails if a skill's section differs from the template.

## Rules for a pack

- Additions only. A pack never removes a check from a general skill.
- Codes. Every pack has a tag of its own (`FIN`, `ECOM`, `HLTH`, `TRVL`, `MOB`, `PROP`, `SMH`, `ROBO`, `SAAS`, `PRV`, `LGL`). In a pack file a code is one of two things:
  - **The skill's exact code** (`ACT-01`), only in the file named after that skill and only when the row is the same check in this field's wording or with a stricter level. It replaces the skill's wording and level.
  - **The pack's own check**, which always carries the pack's tag: `FIN-PAY-01`, or `FIN-A11Y-11` when it belongs with one of the skill's groups. It adds to the skill and never replaces a check, whatever its letters and number.

  A pack never adds a bare number to a skill's group, and never reuses a skill's code for a different check. Tagged codes cannot collide when several packs are applied together (`--fintech --privacy --legal`). `tools/check_repo.py` enforces all of this.
- A problem is reported once. Where two packs, or a pack and the skill, describe the same problem, it is reported once with every code and the strictest level.
- Every pack has `references/domain-brief.md`: the people, contexts, sensitive data, research cautions, law and vocabulary of the field. A general skill the pack has no file for reads the brief, so every general skill responds to the pack's flag, including skills added later.
- Every threshold and legal reference names its source. Legal points are risks for legal to confirm, never findings of violation.
- No brand names, client names or internal material.
- Industry rules never go into a general skill's `SKILL.md`.

## A pack in another repository
A pack does not have to live in this repository. The general skills find a pack by name (`xnm-<industry>-pack`) once it is installed beside them.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
