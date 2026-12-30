# Law and standards for business software

Starting points for searching. Every row is a risk for legal and the security owner to confirm, never a finding of violation. Read only the rows for the target market. State of 30 December 2026.

**Contracts drive more than law here.** The customer's security questionnaire, data processing agreement, service levels and accessibility requirements are design constraints. Ask for them first.

"Official" means a page of the regulator or lawmaker was read. "Secondary" means a law firm or the press: confirm it in the text of the law first.

## What touches the interface
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | Data Act, switching between providers; covers SaaS, with partial exceptions such as custom-built services. Changes to it were proposed and not adopted when checked | Leaving is a flow, not a support ticket: notice of at most two months, change-over as a rule within 30 days, at least 30 days to fetch the data, then deletion; export in a structured, machine-readable form; no switching charges from 12 January 2027. SAAS-EXP-01, SAAS-EXP-02, SAAS-BILL-02 | Secondary: https://nordialaw.com/cloud-switching-data-act/ |
| EU | AI Act: people are told they deal with an AI since 2 August 2026; duties for high-risk uses, among them hiring and the assessment of employees, from 2 December 2027 | An AI function that ranks, scores or assigns people needs an early look by legal. Employees and their representatives are informed before use; recognising emotions at work is as a rule forbidden. SAAS-AI-01, SAAS-MON-01 | Secondary: https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/ai-in-the-workplace-outlook-for-2026-102meia (older than the change of dates) · for the dates: https://www.cosmhq.com/resources-posts/eu-ai-act-digital-omnibus-new-timeline-medical-devices |
| EU | Accessibility in public purchasing: EN 301 549. Version 4.1.1 with WCAG 2.2 came out in September 2026; version 3.2.1 was still the one cited in law | Buyers will ask for either. State which version the conformance report uses. SAAS-A11Y-14 | Official: https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en |
| US | ADA Title II, states and municipalities: WCAG 2.1 AA by 26 April 2027 (50,000 inhabitants or more) and 26 April 2028 (smaller) | Customers in the public sector pass the duty on to their suppliers. SAAS-A11Y-14 | Official: https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web |
| Vietnam | Personal Data Protection Law 91/2025/QH15, since 1 January 2026 | Technology that watches employees only within the law and with their knowledge; employee data is deleted when the contract ends, unless agreed or required otherwise. SAAS-MON-01, SAAS-ADM-01 | Text: https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Law-91-2025-QH15-Personal-Data-Protection-665440.aspx |
| India | DPDP Act: most duties from May 2027 | The customer must be able to answer requests for access, correction and erasure in the product. SAAS-EXP-01 | Secondary: https://www.mondaq.com/india/data-protection/1708434/operationalising-indias-data-protection-regime-analysing-the-newly-notified-dpdp-rules-2025 |

## Named only: look up before use
- Privacy: GDPR and UK GDPR (the vendor is usually a processor; the product lets the customer meet access, erasure and export requests), CCPA/CPRA and other US state laws, PIPL and data localisation in China, the data protection laws of the Gulf states; ePrivacy for cookies.
- EU: NIS2, and DORA for suppliers of financial firms: both reach the vendor mostly through the contract (incident notice, audit, exit).
- Accessibility: Section 508 (US federal buyers), the European Accessibility Act where the service is for consumers, ADA. Buyers ask for a conformance report (VPAT / ACR).
- Assurance that buyers ask for: SOC 2, ISO/IEC 27001 and 27701, CSA STAR; HIPAA, PCI DSS, FedRAMP by sector.
- Subscriptions sold online to consumers or very small firms: rules on renewal and cancelling. The rows are in `xnm-ecommerce-pack`.

## Not checked, ask the specialist
Works council rights, retention periods, export control, electronic signatures and invoices, sector rules of the customer, and every market not named here.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
