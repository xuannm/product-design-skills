# Copy guide for interface text

Rules, templates and review codes for interface text: button labels, titles, warnings, push notifications, errors, empty states, assistant lines, onboarding, release notes. `xnm-ux-writing` uses it to write, `xnm-writing-review` uses it to review. An industry pack may give stricter versions of these principles, templates and codes; the codes stay the same.

## Principles
1. **Scannable**: the main point is in the first 3 words; a message read at a glance is one line. Respect the character limit of the position where the project sets one.
2. **Action first, reason after**: "Stop the machine. Door open" rather than "The system has detected that the door is open, please…".
3. **Error = cause + remedy**: no bare error codes, no blaming the user, no long apologies.
4. **Translate technical terms** into the user's words, explained on first use. Keep legal and safety terms exactly as the standard or the official documentation has them.
5. **No over-promising**: "Request sent" ≠ "Done"; say it is done only when the system confirms. An estimate is always called an estimate.
6. **Feature names must not overstate** what the product does; where the user stays responsible, the description says so.
7. **Cross-channel consistency**: the same feature has the same name in the app, on the web, on the device and in the documentation. Maintain a glossary.
8. **Write for translation**: simple sentences, no idioms, no strings built by concatenation, named placeholders (`{item_name}`), room for +30–40% in longer languages.
9. **Tone**: follow the voice of the project if there is one (voice.md); by default calm, clear, respectful; no humour in warnings, money or loss.
10. **Locale conventions**: one consistent form of address per language, no unfamiliar abbreviations, complete punctuation, and one agreed spelling where a language allows variants.

## Templates by type
| Type | Formula | Example |
|---|---|---|
| Critical warning | Action. Cause | "Stop the machine. Door open" |
| Warning | Cause · recommended action | "Storage almost full. Free up space to keep recording" |
| Delayed action state | Verb + object + state | "Sending payment…" → "Payment sent · 14:32" |
| Error | What failed + why + how to fix | "Upload failed. The file is larger than 20 MB. Choose a smaller file" |
| Unavailable feature | Feature + when available + alternative | "Available after you verify your email. Resend the email" |
| Empty state | Nothing yet + how to get some | "No saved places. Tap ☆ on a place to save it" |
| Button | A specific verb, with its object where the verb alone leaves open what happens; as short as that allows, mostly 1 to 3 words | "Send payment" instead of "OK" |
| Risk confirmation | Ask about the exact action, with explicit buttons | "Delete this account?" → [Delete] [Cancel] |
| Release note | What is new for you, how long it takes, conditions | No internal defect codes |

## Review codes
| Code | Check | Level |
|---|---|---|
| CP-01 | A message exceeds one line or the character limit of its position | M |
| CP-02 | A warning with no action, or with the action last | C (critical warning) / M |
| CP-03 | An error that does not say how to fix, or shows a bare error code | M |
| CP-04 | A technical term untranslated / inconsistent with the glossary | m |
| CP-05 | Promises an unconfirmed result ("Done" when only the request was sent) | C |
| CP-06 | A vague button (OK, Yes, Continue) for a risky action | M |
| CP-07 | A feature name that overstates what the product does | C |
| CP-08 | Concatenated strings / unnamed placeholders / untranslatable text | M |
| CP-09 | Tone off-brand, or a joke in a warning | m |
| CP-10 | Inconsistent capitalisation, punctuation, units | m |
| CP-11 | Texts that follow each other do not fit: the next one answers another action than the button named, two places state different things about the same case, or a cost, a wait or a point of no return is told only after the commitment | C (money, data, safety, rights, no way back) / M |

## Glossary
Keep a glossary as you write or review (term → standard wording → note) and return it with the result. It goes along when texts are handed over for translation.
