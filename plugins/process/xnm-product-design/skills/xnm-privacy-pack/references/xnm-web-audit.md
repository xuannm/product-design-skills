# Web Audit: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Any website or web app that sets cookies or similar technologies, collects personal data through forms and accounts, or embeds third-party content.

## Checks
The app pack's groups MIN, NTC, CNS, RGT, SET, SHR, CHD, AGE, ID, ADM, AI, RET and DP apply to web with the same codes. Web adds:

| Code | Check | Level |
|---|---|---|
| PRV-COOK-01 | No non-essential cookie, pixel or script loads before the choice the law of the market requires; the design shows the page working before consent | C |
| PRV-COOK-02 | The consent banner offers accept and refuse at the same level, in the same style, on the first layer; no colour or size trick favours accept | C |
| PRV-COOK-03 | Choices by purpose are available without a maze; "legitimate interest" toggles are not pre-set on in a hidden layer | M |
| PRV-COOK-04 | The choice can be changed at any time from a persistent link; the banner does not return on every visit after a refusal | M |
| PRV-COOK-05 | The banner does not block reading legal notices or reaching the content with a keyboard and a screen reader | M |
| PRV-GPC-01 | A universal opt-out signal from the browser is recognised and the result is shown to the user where state law requires it | C (US) |
| PRV-FORM-02 | Each form states why data is asked for, marks optional fields, and does not ask for more than the task needs; marketing consent is separate and unticked | M |
| PRV-FORM-03 | Personal data never travels in URLs or page titles, and form values are not sent to analytics or session-replay tools | C |
| PRV-EMB-01 | Embedded maps, videos, fonts and social widgets do not contact third parties before the user chooses, or use a privacy-preserving mode with a click to load | M |
| PRV-ACC-04 | Rights requests can be made without creating an account and without proving more identity than the risk requires | M |
| PRV-SRCH-02 | Site search terms and pages viewed about sensitive topics are not shared with advertisers | C |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
