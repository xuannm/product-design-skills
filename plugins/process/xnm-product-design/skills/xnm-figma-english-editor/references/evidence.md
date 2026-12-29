# Evidence, risk levels and statuses

## Evidence and decisions
Every error has an ID, version, channel, the wrong phrase, evidence, consequence, severity, fix, owner and recheck step. Critical if it can lead to a dangerous action, Major for wrong meaning, function or mandatory condition, Minor for a presentation error that does not change meaning, Suggestion for a wording choice. Never average scores to pass over an error.
BLOCKED on a Critical/Major error, a conflict of meaning, a serious variable error or a mandatory violation. NOT_CHECKED when a check is missing. PENDING_REVIEW while waiting for a reviewer. CHECKED applies only to a check that has evidence. APPROVED is only ever copied from a human approval with matching scope and version. Track wording, function, visual or audio and release separately. The AI does not approve. After a fix, recheck the related positions.

## Risk of a text
Given by what happens when it is misread, not by its length. Risk 1 is the highest.

| Risk | Kind of text |
|---|---|
| 1 | Warnings, safety, commands with real-world consequences, money, legal, and the kinds an industry pack adds |
| 2 | Settings, dialogs, ordinary messages, voice |
| 3 | Menu labels, proper names, repeated texts |

When unsure, take the higher level. It goes along when texts are handed over for translation.

## Status words
| Column | Values |
|---|---|
| `Context_Status` | `READY`, `HOLD`, `OUT_OF_SCOPE` |
| `Mapping` | `CONFIRMED`, `PROPOSED`, `UNMAPPED` |
| `Check` (each check) | `PASS`, `FAIL`, `NOT_CHECKED`, `N/A` |
| `Status` of a text | `DRAFT`, `CHECKED`, `BLOCKED`, `HOLD`, `PENDING_REVIEW`, `APPROVED` (a person only) |
| `Sync` | `IN_SYNC`, `PENDING_SYNC` |
| `Fit_Evidence` | `REAL`, `DRAFT`, `PSEUDO` |
