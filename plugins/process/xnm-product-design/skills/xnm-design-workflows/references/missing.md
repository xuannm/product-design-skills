# When something is missing

Read this when a step needs a skill, a document, a value or a tool that is not there, or when nobody can tell whether it is there. The goal is work people can use, and nobody misled about it.

**Contents:** 1. Does the job need it at all · 2. What is known about it · 3. Choose the way on · 4. The capabilities · 5. How far each part got · 6. Tell the user · 7. When it arrives

## 1. Does the job need it at all
Look at the result that was asked for, then at the table of capabilities below.

| Word | Means | Do |
|---|---|---|
| `required` | Without it the result, or the part it stands for, cannot be relied on | Hold back that part, do the rest, and tell the user |
| `conditional` | Required only when the condition holds | Check the condition first. It does not hold: not needed, say nothing. Nobody knows whether it holds: that is the open question |
| `optional` | Makes the work deeper or quicker, not truer | Go on. Say nothing, unless the user would otherwise rely on something that was not done |

What the user ruled out ("no tokens, only the hierarchy") is not needed. It is not missing, and gets no warning.

## 2. What is known about it
| State | When to write it |
|---|---|
| `available` | You loaded the skill, opened the file or ran the tool in this conversation |
| `missing` | The user said so, or you looked where it would have to be and it is not there |
| `inaccessible` | It exists, but it cannot be opened, loaded or run here |
| `incompatible` | It is there, but belongs to another version or format than the rest of the work |
| `unknown` | Nobody said and you cannot look. Write "I cannot see whether", never "is not installed" |
| `not applicable` | The job does not need it |

- A name in a list, an index or this file does not show that a skill is installed. Being able to read a repository does not load its skills.
- A document that is there has not been checked by being there. A tool that exists has not been run.

## 3. Choose the way on
The first line that fits decides.

| Situation | Do |
|---|---|
| Something else gives the same with the same evidence: another installed skill, a result that passes the gate of the step | Use it. Name the exchange only if it changes how far the result can be trusted |
| Something else gives a part of it | Do that part by the column "Without it". The step is `partial`. Reading by eye is not the check by the skill or script |
| A source is missing | Work with "if … then …" where that helps, and mark what was assumed. Never fill the gap |
| Two sources disagree | Keep both with their origin, name what depends on them, and ask the owner. Go on with what does not |
| Nothing reliable | Block this part alone. Name exactly what is missing and what would open it |

Do not take a skill only because it is installed: a visual review does not answer a question about research, and an app checklist does not answer one about law.

Ask before starting only if no part can start. Otherwise begin, and ask with the first result in hand.

## 4. The capabilities
"Go on with" names the steps to take up when it arrives, or to make again.

| Capability | Kind | Needed | Provided by | Without it | Never claimed then | Go on with |
|---|---|---|---|---|---|---|
| `requirements-check` | skill | conditional: requirements stand in running text, contradict each other or lack a measure | `xnm-requirements-analysis` | Number the statements, keep the wording, list contradictions seen in reading | checked for conflicts and gaps | WF-01 S2, WF-03 S1, WF-10 S2, WF-12 S6 |
| `system-behaviour` | skill | conditional: the design starts from an API, a sequence or state logic | `xnm-technical-input-to-design`, `xnm-sequence-model`, `xnm-state-machine-model` | A table of capabilities, limits and errors as the documents name them; questions for engineering | the model is complete or free of contradictions | WF-04 S1, S2, S6; WF-10 S2 |
| `research-analysis` | skill | conditional: raw notes, sessions or numbers have to become findings | `xnm-qualitative-analysis`, `xnm-ux-statistics`, `xnm-persona-jtbd`, `xnm-journey-map-service-blueprint`, `xnm-research-synthesis` | Group the notes by task with their source and count the sources | a method of analysis, a significance, a persona | WF-02 S1, S2, S3; WF-06 S4; WF-12 S1; WF-14 S4, S5 |
| `research-check` | skill | conditional: something is decided or required because of research | `xnm-research-review`, `xnm-research-repository` | Read each conclusion against its source once more; compare with existing requirements by hand | an independent review, or that nothing exists twice | WF-12 S2, S3; WF-14 S7 |
| `test-planning` | skill | conditional: people will try the prototype, or experts inspect it task by task | `xnm-usability-test-plan`, `xnm-cognitive-walkthrough-goms`, `xnm-prototype-test-readiness` | Tasks, what to watch and a rehearsal list on one page | the prototype is ready for a test, or was tested | WF-06 S1, S2, S3, S4, S7; WF-12 S7 |
| `ideas-and-presentation` | skill | optional | `xnm-ideation`, `xnm-findings-presentation` | Two or three directions in the answer itself | none | WF-02 S5, S6; WF-12 S5 |
| `interaction-flow` | skill | conditional: the way through several screens, or the states of one, is part of the result | `xnm-interaction-flow-design`, `xnm-states-and-feedback-design` | Main path and states as a numbered table; branches only where the material names them | every state was covered | WF-03 S2, S5; WF-04 S3, S4; WF-07 S3; WF-13 S1 |
| `prototype-making` | skill | conditional: something that can be tried is asked for | `xnm-prototype-plan`, `xnm-figma-to-prototype` | A simple page in code, or numbered screens with their links | it matches the design file, or was planned for a test | WF-03 S3, S4; WF-04 S7; WF-06 S6; WF-11 S3; WF-13 S4, S7 |
| `unusual-cases` | skill | conditional: the result goes to development or into a specification | `xnm-abnormal-case-finder` | Walk through empty, wrong, late, twice and interrupted by hand | the list of cases is complete | WF-03 S5; WF-04 S5; WF-07 S4; WF-08 S3; WF-10 S4 |
| `design-review` | skill | conditional: findings about a design are asked for, or a gate asks for a review | `xnm-review-orchestrator`, `xnm-heuristic-evaluation`, `xnm-accessibility-review` | What can be seen, with the place on the screen and why it matters | an audit against a list of criteria, or a level of accessibility | WF-03 S6; WF-05 S1, S2; WF-06 S2; WF-08 S3; WF-09 S4; WF-13 S5, S6 |
| `browser-measurement` | skill | conditional: something that opens in a browser has to be run or measured | `xnm-browser-check` | Open it in the preview and walk the main task by hand, or read the code | a scenario passed, a size, contrast or keyboard path was measured | WF-03 S6; WF-05 S3; WF-06 S3, S7; WF-08 S3; WF-09 S3, S4; WF-11 S4, S6; WF-13 S5 |
| `visual-direction` | skill | conditional: the look is open, or the thing has to be recognised | `xnm-art-direction`, `xnm-visual-hierarchy-design`, `xnm-typography-system`, `xnm-color-system` | One idea from the subject, five decisions with values, what comes first, in which form, in both windows | a direction that was worked out, or an agreed brand | WF-11 S1, S2, S6; WF-13 S3 |
| `visual-critique` | skill | conditional: the look is to be judged or improved | `xnm-visual-design-review` | What is seen first, second, third in the picture, and the three weakest places | points, an independent review, or an improvement nobody saw | WF-11 S5, S6, S7 |
| `publishing-findings` | skill | optional | `xnm-review-publisher` | A list ready to be pasted | something was sent or posted | WF-05 S5; WF-09 S6 |
| `design-system-inspection` | skill | conditional: the use of components or tokens is part of the question | `xnm-design-system-lint` | Judge consistency within the screens | the design keeps to the design system | WF-08 S2 |
| `build-comparison` | skill | conditional: a build is compared with its design | `xnm-design-build-parity` | Differences by eye, picture beside picture | measured differences, or an acceptance | WF-09 S1, S2 |
| `versions-and-changes` | skill | conditional: several versions exist, or something agreed has changed | `xnm-design-baseline`, `xnm-design-change-log`, `xnm-design-decision-record` | Write down version, date and scope as given; list the differences seen | a frozen baseline, or a complete list of changes | WF-06 S7; WF-07 S1; WF-08 S1; WF-10 S1, S2, S6; WF-14 S2, S5 |
| `specification-writing` | skill | conditional: a specification is asked for | `xnm-spec-writer`, `xnm-use-case-writer` | A table of screens, behaviour and criteria | a complete specification | WF-07 S2, S5 |
| `traceability` | skill | conditional: coverage or impact has to be shown | `xnm-spec-traceability` | A table of requirement and screen, with the empty links | full coverage, or "nothing else is affected" | WF-07 S6; WF-08 S4; WF-09 S3; WF-10 S3 |
| `text-review` | skill | optional | `xnm-writing-review` | Obvious mistakes in the texts on the screens | the texts were reviewed | WF-08 S5; WF-09 S5; WF-13 S2 |
| `text-writing` | skill | conditional: the screens need texts that do not exist | `xnm-ux-writing` | Short plain texts, marked as a draft, with the questions they leave open | the texts are final, or follow the voice of the brand | WF-13 S2 |
| `windows` | skill | conditional: the screens have to work in more than one window | `xnm-responsive-adaptive-design` | The smallest and the largest window by hand | every window works | WF-13 S3 |
| `figma-making` | skill | conditional: the screens are wanted in Figma, or a file of flows exists | `xnm-figma-production` | A plan of the layers, or the screens in code; rules and tests of the flows read by hand | something was made or changed in Figma, or a script checked the flows | WF-13 S4, S7; WF-07 S6; WF-08 S3; WF-10 S2 |
| `measuring-use` | skill | conditional: somebody asks whether a release helped | `xnm-ux-metrics-heart`, `xnm-behavior-analytics-review` | One measure with its value now and one that must not get worse; the numbers as given, with what else happened | the counting was checked, or the release is the cause | WF-14 S1, S3 |
| `translations` | evidence | conditional: more than one language is released | whoever translates; the way there: `localization.md` in the references of the entry skill | The texts prepared for translation, and longer texts tried in the layout | a translation is right, or fits | WF-08 S5; WF-13 S2, S7 |
| `usage-data` | evidence | conditional: something is said about what a release changed | analyst, support: numbers with period and definition, messages with date | Measures and prediction only, or themes without a share of users | the release worked, or changed anything | WF-14 S1, S3, S4 |
| `requirements-document` | evidence | conditional: the result has to meet something agreed | product owner | Three to seven requirements as assumptions, to be confirmed with the first result | a requirement is met or agreed | WF-03 S1; WF-07 S6; WF-05 S1 |
| `user-research` | evidence | conditional: the result says what users do, need or think | researcher, session notes, feedback | Hypotheses, each with what would confirm it | insights, quotations, participants or how common something is | WF-01 S3; WF-02 S1; WF-06 S4 |
| `design-material` | evidence | required | designer: file, export, picture or prototype | Nothing to look at: questions and a list of what to send, no findings. Pictures only: what they show | a review of what was not seen; hidden states, components and behaviour from a picture | WF-05 S1; WF-07 S1; WF-08 S1 |
| `design-system-source` | evidence | conditional: tokens or components are part of the question | design system owner: library, token file, guide | Consistency within the material; plain components in a prototype | the right token or component was used | WF-08 S2; WF-03 S4 |
| `approved-baseline` | evidence | conditional: the question is what changed or went wrong against an agreed version | design lead: version and place of the approval | An independent review of the present version | a comparison with what was approved, or "no regression" | WF-08 S1; WF-09 S1; WF-10 S1 |
| `build-evidence` | evidence | conditional: the question is about the built product | development: link, build or captures with device and state | A checklist for whoever has the build | the build was seen, tested or accepted | WF-09 S1, S2 |
| `acceptance-criteria` | evidence | conditional: somebody has to accept or reject | product owner, specification | Criteria as a proposal, drawn from the visible behaviour | passed or accepted | WF-07 S5; WF-08 S4; WF-09 S3 |
| `test-results` | evidence | conditional: the result rests on what happened in a test | test lead: notes, recordings, counts | The plan and the sheet for notes | what users did, or that the design works | WF-06 S4, S5 |
| `open-design-file` | tool | optional | a connection to the design tool, or exported files | Work from pictures and texts given here | the file was opened; sizes, names, components or links from it | WF-05 S1; WF-07 S1; WF-08 S2 |
| `run-code` | tool | conditional: a script or a count belongs to the result | a runtime for Python or JavaScript | Go through the same questions by hand and say so; give the code unrun | a script ran, a test passed | WF-03 S4; WF-04 S2; WF-06 S3 |
| `see-it-running` | tool | conditional: a prototype or page is delivered | a browser or preview | Give the code or the numbered screens, and what to look at first | it was opened, looks right or works | WF-03 S4, S6; WF-04 S7; WF-06 S3, S6 |

A general answer without a skill is allowed for low risk, such as a first list of ideas. It is never called a check, an audit or a test.

## 5. How far each part got
| Word | Means |
|---|---|
| `complete` | Everything asked for is there, and rests on what it needs |
| `complete with limits` | It can be used for its purpose; one named thing was not covered |
| `partial` | A named part is not there |
| `blocked` | It cannot go on before something named arrives |
| `awaiting input` | One answer or file from a named person opens it |
| `not checked` | It exists, but nobody checked it with the evidence it needs |
| `not applicable` | This job has no such part |

- Different parts may stand differently: the flow complete, the states partial, the build not checked. Show such a list only when parts differ and the reader has to act on it, in the user's words. A simple answer needs none.
- `complete` says how far the work got. It is no approval, no confirmation by engineering, no safety or legal judgement and no release; those come from people.
- On the session card `complete` and `complete with limits` are `done`, `awaiting input` is `blocked`, and `not checked` is `partial`, each with its reason.

## 6. Tell the user
Once, near the top or at the part it concerns, in one to three sentences without words such as dependency or provider:

1. what is done and can be used,
2. what was missing, by its everyday name, and which part is therefore made by hand, open or left out,
3. why that matters, if it is not plain,
4. what would close it.

**English:** "The flow and its main states are ready to review. The design system file was not in the folder, so I could judge the colours only against each other, not against your tokens. Send the token file and I will check those four places."
**Vietnamese:** "Luồng chính và các trạng thái đã xong để bạn xem. Mình chưa mở được file thiết kế nên chỉ nhận xét theo ảnh; phần ẩn và thành phần chưa kiểm tra được. Bạn gửi thêm link có quyền xem thì mình làm tiếp phần đó."

- "I checked this by hand" is not enough. It hides that something was missing.
- Say it again only when it has changed.
- Say nothing about things that were there, were not needed or change nothing. A warning on every answer is read by nobody.

## 7. When it arrives
1. Take the new file, answer or skill as the solution of a gap, not as a new job.
2. Look at it first: version, scope, and whether it really closes the gap.
3. Take up the steps under "Go on with" and everything that rests on them (`references/session.md`, "After a change"). The rest stays as it is, with its decisions and reviews.
4. Compare with what was assumed meanwhile. Name each conclusion that changes, and each that was confirmed.
5. Take the limit back only for what was checked again, and say what is now settled and what is still open.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
