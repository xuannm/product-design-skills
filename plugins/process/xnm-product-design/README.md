# xnm-product-design

The whole library in one plugin: 114 skills for product design, from the first question to the handover, in any industry.

Say what you need in your own words and add your material. One name to remember: `xnm`, in Claude Code `/xnm-product-design:xnm`. Alone it shows a short menu.

```
/plugin marketplace add xuannm/product-design-skills
/plugin install xnm-product-design@product-design-skills
```

Other assistants and updates: [getting started](https://github.com/xuannm/product-design-skills#getting-started).

| Step | For example |
| --- | --- |
| Research, strategy, analysis | plan and evaluate interviews and tests, decide what comes first, model processes and rules |
| Design, interaction, interface | flows, forms, states, look, letters, colour, prototypes, work in Figma |
| Design systems, texts, specification | tokens and components, voice and wording, use cases, unusual cases, handover |
| Review | screens, whole apps and sites, accessibility, a running page in a browser, build against design |
| Packs | fintech, e-commerce, health, SaaS, travel, mobility, property, smart home, robotics, privacy, legal: added only when the request belongs there |

All skills with their descriptions: [catalogue](https://github.com/xuannm/product-design-skills/blob/main/SKILLS.md).

## Try it
- "Review this screen and tell me what to fix first." Attach a picture or a Figma link.
- "Here are my notes from six interviews. What did we learn, and how sure are we?"
- "Which cases did I forget in this sign-in flow?"
- "Turn this one-page brief into a prototype I can click through."

## What you need
A Figma connection for skills that read or write design files, web search for research, Python for skills with scripts. A skill says what it could not do without them. Texts in several languages are done with a library of its own, which is optional: [localization](https://github.com/xuannm/product-design-skills/blob/main/docs/localization.md).

## What it runs, reads and sends
- **No server, account, hook or connector of its own.** The plugin is instructions, Python scripts, two scripts that read a page or a Figma file, and Excel templates. It sends nothing to its author and has no telemetry.
- **Scripts** run on your computer, or where your assistant runs code, when a skill needs them. They read the files you name and write results into your project. Nothing is installed without your yes.
- **Browser check** opens your local page in Chromium through Playwright, if you have it. Every address outside your computer is refused unless you allow it.
- **Connected tools**, such as Figma, web search or a ticket tool, are the ones you have connected yourself. A skill writes to a design file or a tracker only after you approve what will be written.
- **Personal data:** interview notes and similar files can contain it. The skills work on the files you give them and ask for codes in place of names. Files stay in your project until you delete them.
- **Health, finance and law:** the packs point out risks for a specialist to check. They give no medical, financial or legal advice and do not certify compliance.

[Privacy policy](https://github.com/xuannm/product-design-skills/blob/main/PRIVACY.md) · [Terms](https://github.com/xuannm/product-design-skills/blob/main/TERMS.md)

## Help
If a skill does not start, name it: `/xnm-product-design:xnm`. If a script does not run, the answer says what is missing, usually Python or a package. For anything else, [open an issue](https://github.com/xuannm/product-design-skills/issues), without confidential material.

## License
CC BY-ND 4.0, see `LICENSE`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
