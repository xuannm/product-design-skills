# xnm-qualitative-analysis

> Turn raw qualitative data (interview notes, transcripts, diary entries, observations, open answers, tickets) into themes and findings with their evidence. Use after data collection: to prepare a transcript, find patterns or pain points, code or group observations, make a code book, or find the evidence behind a statement. Not for collecting the data (xnm-user-interviews, xnm-diary-study), numbers (xnm-ux-statistics), joining several studies (xnm-research-synthesis), judging finished conclusions (xnm-research-review) or shaping findings for an audience (xnm-findings-presentation).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Qualitative Analysis

Any capable reader finds the big themes. This skill is for what gets lost on the way: who may be counted, what somebody took back, the condition only one person mentioned, and words that say less than the headline.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-qualitative-analysis.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `study`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The data, with a source ID on every item (participant, date, channel). Without IDs, number the items and say so; never make up a person, a date or a segment.
- The question or the decision. None given: work with "what stands in people's way" and say it in half a sentence.
- Whether the data holds personal data that must be removed first.

## Process
Do steps 1 to 4 for yourself. Show them only when somebody asked for a code book, a matrix or a report to work from.

Raw transcripts with names, or recordings: `references/transcripts.md` first, **before a raw file is opened**.

1. **Who and what is this?** For each source: who is speaking, do they belong to the group in question, do they tell their own experience or what they heard, when, which version, and how did they get in (friends of the team, volunteers, people who complained)? Set apart whoever is outside the group. One person in two sources is one person; the same complaint copied into three tickets is one piece of evidence.
2. **Read each source to the end** before grouping. People correct themselves late. Note for each:
   - what they **did** last time against what they say they do or would do;
   - a statement they **take back, soften or contradict**, in words or in their own numbers. Neither the later nor the more concrete one wins by itself. Report both, and look for what lies between them: a real case remembered, a question misunderstood, another situation meant, or pressure, a hint, tiredness or politeness towards the interviewer. Then weigh each against what the person did and what their records show. One reading is chosen only when the material shows why, and the reason is given; otherwise both stand and the point is open;
   - what the interviewer had **put into their mouth**. An answer to a leading question is marked as led and carries no theme alone;
   - what **weighs most for this person**, by what they say or what it cost them (nights, money, giving up), also if few share it;
   - **conditions**: place, device, network, money, body, language, other people. One mention is enough to break a solution.
3. **Code and group.** Short labels for what is said, then groups that belong together by meaning, not by shared words. Which kind of coding fits, the code book and how it is revised: `references/coding.md`. If a wrong reading would be costly or the result will be disputed, a second person reads part of it alone and the differences are talked through: `references/two-readers.md`. A theme is one idea that several passages share. It is a statement, not a topic and not one of the interview questions turned into a heading: "what people said about delivery" is a drawer, not a theme. Two ideas in one drawer are two themes.
4. **Turn against your own themes.** For each: who says the opposite, who is silent on it, what else would explain it, what does not fit anywhere. Look whether the first or the longest interviews carry most of them, and read the others once more for what does not fit. Recount every "n of N participants" code by code. Recalculate every number in the material that carries a claim.
5. **Write** the answer. For each theme: the statement, who supports it by ID, one or two quotations, what speaks against it, what it means for the design. Say beside the most frequent theme which one weighs most for those it hits, with their names. Then what one or two people said that matters all the same, then what the material cannot answer.
6. **Check before sending.** Each quotation stands word for word in the source; each person named behind a claim said exactly this and not something near it; nobody from step 1 slipped back into a count; the conditions of step 2 are in the answer where they touch a recommendation. Then back from the sources, person by person: what weighed most for them, what they took back, what their own record contradicts. It is in the answer, in half a line if need be, or left out on purpose because it changes nothing. For files, `python scripts/evidence_check.py answer.md --sources <folder>` finds quotations that stand nowhere and people that do not exist.

## Rules
| Code | Rule |
|---|---|
| QA-01 | Every theme is traceable to rows of data. A theme that one participant carries is labelled as a single observation, however many sessions or sources it appears in |
| QA-02 | Support is counted in **participants**: "5 of 8 participants", with their codes, never as a percentage of a small sample. Sources, sessions and events are other units with other questions; each figure names its unit, and passages are never counted as support. The four are defined in `references/evidence-record.md` |
| QA-03 | Quotations are verbatim and attributed to a source ID; none is composed or tidied into a different meaning. A paraphrase has no quotation marks |
| QA-04 | Contradicting evidence is reported with the theme, also when one person contradicts himself, or when what is said does not fit the figures, lists or records of the same person |
| QA-05 | What people said is kept apart from what they were seen doing |
| QA-06 | Nothing is generalised beyond those studied |
| QA-07 | Interpretation is marked as such |
| QA-08 | Frequency is not importance. A need of one person that concerns access, exclusion, privacy, safety, money or harm is reported in the main part |
| QA-09 | A quotation in another language stands in the original, with a translation marked as such |
| QA-10 | An ambiguous sentence, or a changed answer whose reason is not known, is reported with its readings, not with the one that suits. In a count, such a person stands apart as unclear |
| QA-11 | Saturation is claimed only when the sampling and the order of the sessions show it (`references/coding.md`) |
| QA-12 | A cause is stated only as what the person said it was, or as a possible explanation beside others |

## How much to show
| Asked | Give |
|---|---|
| "What are the main problems?", "group these" | Three to five themes with people and one quotation each, what speaks against them, what is open. No method, no code book |
| "Analyse these interviews" | The answer to the question first, then the themes, single voices that matter, how sure one can be |
| A report, a code book, a matrix, something others go on with | The template below, with the parts of `references/evidence-record.md` that are asked for |
| "What supports this statement?" | The passages for, the passages against, who is silent, and a verdict: supported, partly, not supported, cannot be told |

If the material does not carry the answer that was asked for, say so in the first line with every reason that counts (how few, how they were chosen, who does not belong, what was taken back), say what it does carry, and name the smallest thing that would close the gap.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Theme as a topic | "Notifications" | "People turn notifications off after a week because most are not about their own orders." (5 of 8 participants: P1, P2, P4, P6, P7; P3 said the opposite) |
| Claim spread too wide | "P1, P2 and P3 say it would not help" when only P1 said so | Each person with what this person said; the rest is your inference, and says so |
| Taken back | "P5 wants reminders." | "P5 asks for reminders first and withdraws it after telling how one went to the wrong family." |
| One voice | Left out because it is one | "Only P6 has no signal where she works. The proposed solution fails there." |

When the result carries a decision, say in one sentence that somebody who attended the sessions should check the themes: a transcript holds no voice, face or silence.

## Output
```
# Analysis – <study> – <date>
Data: <n> participants (who is counted, who is set apart and why), <n> sessions, <n> sources, <n> pieces of evidence · Question
## Answer
## Themes (statement, support n of N participants with IDs, quotations, what speaks against it, implication)
## Single voices that matter
## What did not fit
## How sure, and what the material cannot answer
## Code book and evidence register (when wanted)
```

**Sources:** steps from reading to themes: Maria Rosala, "Analyze Qualitative Data: Thematic Analysis", Nielsen Norman Group (2022); Virginia Braun and Victoria Clarke for reflexive analysis (`references/coding.md`). The four counting units are our own convention.

---

## File: `references/coding.md`

# Coding: which kind, the code book, agreement, saturation

Read with `xnm-qualitative-analysis` when somebody asks for a code book, a coding matrix, a method, or a study others must be able to repeat. For "what are the main problems" it is not needed.

## Which way fits
Take one, at most two. The question decides, then what the data allows.

| Way | Take it when | It gives |
|---|---|---|
| **Affinity map** | Many short observations, a team, little time | Groups with a sentence for a name. No proof of anything |
| **Reflexive thematic analysis** | An open question, rich talk, the reading of the analyst is part of the result | Themes as statements about meaning |
| **Code book analysis with several coders** | Categories must be applied the same way by different people, or counted over time | Stable codes, a measure of agreement |
| **Framework analysis** | Set questions, named segments, a decision with a date | A matrix: people or segments as rows, themes as columns, a summary with source in each cell |
| **Grounded theory** | Nobody can explain yet how it comes about, and people can still be chosen by what the analysis lacks | A model of what leads to what, from constant comparison. Without sampling and analysis going back and forth it is open coding, and is called that |
| **Content count** | Many tickets or open answers, "how often" | Counts of clear categories, with the base |

| Kind of code | Is | For example |
|---|---|---|
| Open | Whatever the passage is about, no list yet | first round of anything new |
| Descriptive | A topic in plain words | "checks balance before paying" |
| In vivo | The person's own expression | "the shoebox" |
| Pattern | Joins several codes into an explanation, second round | "pays late to keep control of the money" |

**Inductive:** codes come from the data. **Deductive:** codes come from the questions or a model, and a code "does not fit" is kept open for the rest. **Hybrid**, the usual case in product work: a few starter codes from the questions, the others from the data. Say which it was if a report is written. With deductive codes look actively for what they hide.

## The code book
| Code ID | Name | Definition | Use it when | Do not use it when | Example (evidence ID) | Counterexample (evidence ID) | Parent | Related | History |
|---|---|---|---|---|---|---|---|---|---|
| C-03 | Rebuilds by hand | The person makes again what the system already holds | The data exists somewhere and is typed again | The first entry of new data (C-01) | EV-014 | EV-022: copies on purpose, as a backup | C-02 Double work | C-05 | v1; v2 14 March: split from C-02, EV-014 and EV-019 moved |

- Definition and both limits are what makes a code usable by a second person. A code without a counterexample has not been tested yet; leave the cell empty rather than invent one.
- **Changing it.** Merge, split, rename or drop when two codes are always used together, one code holds two meanings, or passages fit nowhere. Write in the history what changed, when, why, and which evidence moved. An ID is never used again for something else, and a dropped code stays in the book, marked as dropped.
- After a change go back to the passages that were coded before it. The evidence itself is never rewritten, only its codes; the earlier code stays visible in the history.

## Two people who code
| | Code book analysis | Reflexive thematic analysis |
|---|---|---|
| Aim | The same passage gets the same code | A richer reading |
| Independent coding | Yes: each codes a share alone, then compare | Not needed |
| Agreement | Per cent and a measure that corrects for chance (Cohen's kappa for two people, Krippendorff's alpha for more or for gaps); calculated, not estimated, and shown per code | Not a goal. A figure of agreement says nothing about quality here |
| Difference | Settle by the definition, improve the code book, code again | Talk about it: it may be a second meaning |

How to do it, step by step, and what to do with differences: `two-readers.md`.

An assistant that codes twice in one conversation is one coder. Two of its runs are no independent coders, and no kappa is reported for them as if they were.

**Shares from codes an assistant gave** (hundreds of tickets, open answers): before they are used, a person codes a random sample without seeing the assistant's codes, about 100 items, more for rare codes. Report for each code how many were missed and how many wrongly given; a code that fails is repaired and tried on new items, or its share is left out.

**Transcripts of focus groups:** the group is the case, and a sentence is read with what it answers to: `focus-groups.md` part 8, in the references of `xnm-user-interviews`.

**Standpoint of the analyst** (where the reading matters): in two sentences, what the team hopes to hear, what the analyst built or believes, and where that may have coloured the grouping. An assistant names what the request already took for granted.

Signs that a reading follows hope or a leading question: `biases.md` in the references of `xnm-research-review`.

## Across people and segments
Build a matrix before saying "segment A does this": rows are people grouped by segment, columns are themes, cells hold what this person said, "said the opposite" or "not raised". Then:
- **Not raised is not a no.** Say "of 8 participants 4 raised it, 1 said the opposite, 3 were not asked or did not mention it".
- A difference between segments of two or three people is a hint. Say how many stand on each side.
- If two traits go together (all new customers were also the young ones), say that they cannot be told apart.
- **The odd case.** Look for the person who does not fit and ask what is different: situation, role, tool, luck. It either limits the theme ("only where…"), changes it, or stays unexplained and is reported so. An outlier is not an error until a fault in the data is shown.

## Saturation
It belongs to code book analysis and to counting new codes. In reflexive thematic analysis it is no fitting measure, since themes are made by reading and not found lying there: say instead why the material is rich and varied enough for the question.

A claim that nothing new comes up needs all of: who was chosen and from which groups, the order of the sessions, analysis that went along with them, and a list showing in which session each code first appeared. Then: "the last three of nine sessions brought no new code on question 2; question 4 was still changing."

Transcripts handed over in one pile show none of this. Then write: "Whether more interviews would add something cannot be told from this material." Never read saturation from the number of people alone, and never for a group from which nobody was asked.

**Sources:** for themes as shared meaning, and against agreement figures in reflexive analysis: Virginia Braun and Victoria Clarke, "Answers to frequently asked questions about thematic analysis" (2019). Against saturation there: the same authors, "To saturate or not to saturate? Questioning data saturation as a useful concept for thematic analysis and sample-size rationales", Qualitative Research in Sport, Exercise and Health (online 2019), read in its abstract.

---

## File: `references/evidence-record.md`

# Evidence: how it is recorded, quoted and counted

The one form for evidence in this library. `xnm-research-synthesis`, `xnm-research-review` and `xnm-research-repository` use the same fields. Take the fields the job needs; a chat answer needs only the words, the person and the place.

## The record
| Field | Holds |
|---|---|
| Evidence ID | `EV-001`, never used again for something else |
| Source ID, location | the file or study, and where in it: line, time, question number, row |
| Participant | a code, never a name; "unknown" if it is not known |
| Source type, session | interview, survey, usability test, diary, observation, analytics, ticket, report; which session, which date |
| Segment, context | only as stated in the material; device, place, product version, situation |
| Kind | one of the kinds below |
| Words or observation | the original, in its own language |
| Translation | marked as translation, with who made it: "translated by the assistant" |
| Interpretation | in a field of its own |
| Codes, themes | IDs |
| Why it can be relied on, and limits | first hand or heard, led or free, remembered or seen, clear or ambiguous |
| Contradicted by | evidence IDs |

A field that the material does not fill stays empty or says "not stated". Names of people, segments, dates, places and session numbers are never filled in from what seems likely.

## Kinds of statement
| Kind | Is | Looks like |
|---|---|---|
| Verbatim | the person's words | "I never know if it is the latest one." (P3) |
| Paraphrase | their content in your words, no quotation marks | P3 is unsure whether the list is current |
| Observation | what somebody saw happen, or a system recorded | P3 scrolled up twice and opened the older list |
| Interpretation | what it probably means | P3 has no sign that tells old from new |
| Inference | a step beyond, from several pieces | A mark for the newest version would remove the search |
| Hypothesis | could be wrong, with what would show it | If the newest is marked, nobody opens an old one in a test |
| Recommendation | what to do | Mark the newest list |

In the study book of `xnm-discovery-plan`: "said" with quotation marks is verbatim, without them a paraphrase; "seen" is an observation; "reading" is an interpretation.

In an answer the kinds can stand in one paragraph as long as the wording shows which is which: "said", "did", "this suggests", "we have not tested". A participant's idea for a feature is a verbatim statement about a wish, not a requirement.

## Quoting
- Copy, do not retype from memory. Leaving words out: […]. Adding for understanding: [the shop]. Neither may change the meaning; "I'd use it, if it were free" is not quoted as "I'd use it".
- Hesitations may go only where nothing hangs on them. "Yeah… I guess" is not "Yes".
- An automatic transcript with an evident error: quote it as it stands with [sic] or the probable word in brackets, or paraphrase. Unclear who is speaking: say so, and give the sentence to nobody.
- Quote with the question when the question shaped the answer.
- Notes that hold a summary give paraphrases, never quotations.
- Another language: original first, then the translation in brackets. If the language of the answer differs, both stay. A word with two meanings is named.

## Counting
| Unit | Is | It answers | Written |
|---|---|---|---|
| **Participant** | one human being, with one code, however often they appear | How many support this? **The unit for every theme and finding** | "5 of 8 participants" |
| **Source** | one file, study or set of data that evidence comes from | Where does it stand, and do independent sources agree? | "in 3 of 4 sources" |
| **Session** | one meeting, visit or test round. One participant can have several; two participants can share one | Over what time, and in which session did a code first appear? | "new in session 6 of 9" |
| **Event** | one thing that happened: an attempt, an order, an error, a diary entry, a ticket | How often does it happen? | "14 of 40 attempts, by 8 participants" |

A **passage** or mention is a place in the text, no unit: twelve passages by two participants are two participants. Beside a count of events stands how many participants they come from, since one person can cause most of them.

1. Say which unit is counted, and never change it within a comparison or a table column. Interviews with one person each: 8 sessions are 8 participants; say "participants" all the same.
2. **One participant counts once** for a statement, however often they say it and in however many sources they appear. Same e-mail, same shop, same story in the same words: probably one; say that it is an assumption.
3. The base is the people who could have said it: in the group, and asked. "3 of 5 shops that count themselves; the sixth person leads a chain and is set apart."
4. "n of N participants", with the IDs. No person is known (anonymous tickets, reviews, logs): count events, say "22 tickets, number of people unknown", and never add them to participants. Of small groups no percentage and no "most users". The share in the sample says nothing about the share in the market.
5. A reported figure is recalculated when the parts are there. If the sum does not fit, show both.

## Checking by script
`scripts/evidence_check.py`, Python alone, changes nothing:

| Call | Finds |
|---|---|
| `evidence_check.py answer.md --sources notes/` | quotations that stand in no source; nearest passage; codes such as P7 that no source holds |
| `evidence_check.py register.csv --sources notes/` | the same for a register, and doubled IDs, doubled words, missing source, links to evidence that does not exist, and for each theme the participants, the sources, the sessions (if there is a column for them) and the records |

It compares letters. It cannot see that a true quotation is used for something its speaker did not mean. Say "checked by script" only when it ran.

---

## File: `references/transcripts.md`

# From a recording to a transcript that can be analysed

Read with `xnm-qualitative-analysis` when there are recordings, automatic transcripts or raw notes with names in them. The analysis can only be as good as the words it rests on, and the raw text holds people's names.

## Before opening anything
A raw transcript is personal data. **What an assistant reads is sent to the service it runs on.** So:
1. Ask, in one question: have the participants agreed that an AI service works with their words, and does the organisation allow this one? In a study kit it stands in the sheet Participants, column "AI service allowed".
2. No, or not known: do **not** open the raw file. Give the user the two commands below to run themselves. They work on the user's computer, use no network, and print no name and no sentence.
3. Yes: still work with the clean copy, and open the raw file only for a passage that cannot be solved otherwise.
4. Never upload a recording or transcript to another service, a converter on the web or a search. Transcribing is done with the tool the organisation has allowed and the consent form names.

## Steps
1. **Folders:** `raw/` (never changed), `private/` (key and review list), `clean/` (for the analysis). `private/` is not shared.
2. **Look:** `python scripts/transcript_prep.py look raw/talk.vtt --key private/key.json`. It lists speakers and possible names in the key.
3. **Fill in the key,** a person does this:

   | In the transcript | In the key |
   |---|---|
   | The participant | the code: `P03` |
   | Whoever asks | `INT`, a second one `INT2` |
   | A colleague, a relative, a customer | `[colleague 1]`, `[daughter]`, the same one each time |
   | An employer, a school, a small place | `[employer]`, `[small town]` |
   | A word that is no name | into `ignore` |

   Add nicknames, spelling mistakes of the machine and forms with endings. The description keeps the meaning; a bare "X" loses it.
4. **Make the clean copy:** `python scripts/transcript_prep.py make raw/talk.vtt --key private/key.json --out clean/P03.txt`. Each line has a number, the time, the speaker and the words; long pauses are shown; unclear places become `[unclear]`; mail addresses, links and long numbers are taken out.
5. **Go through the review list** beside the key: who is speaking, where to listen again, which capitalised words may be names, listed names that also occur in small letters. Correct the key, delete the clean copy, make it again.
6. **Read the clean copy once, as a person.** A script does not see that "the only midwife on the island" is one woman. Rare job, exact date, family, illness, a story from the newspaper: make it wider ("[works alone in a small place]") or take it out as `[passage removed]`.
7. **Check the words against the recording** where a finding will rest on them: "can" and "can't", numbers, names of products, irony. Not everything; every passage that is quoted.

`P03, L041` is then the place of a quotation, and `evidence_check.py` finds the words again in `clean/`.

## Rules
- The words stay as they were said, with mistakes. Repairing grammar, joining sentences or leaving out "I think" is a change of evidence. Filling words may go only where nothing hangs on them, and the same way throughout.
- **Nobody is guessed.** An unclear word stays `[unclear]`; a probable one is `[probably: invoice]`. An unknown speaker stays `UNKNOWN` until somebody has listened, and carries no quotation.
- An assistant does not "complete" a transcript with gaps and does not write one from notes. Notes are notes: paraphrases, never quotations.
- What the voice shows and matters is put in brackets by somebody who was there: `[laughs]`, `[long pause]`, `[shows her notebook]`.
- Another language: the original stays; a translation stands beside it, marked with who made it.
- Codes instead of names are not anonymous: as long as the key exists, people can be found. Say "with codes", not "anonymous". Delete key and recordings on the date the participants were told.
- Somebody withdraws: raw, clean, key entry, review list and notes go. From a focus group not the whole file, but what the consent form settled: `focus-groups.md` part 7, in the references of `xnm-user-interviews`.

## Hand over
Which files are ready, how many open points are left in each and of which kind, what was not checked against the recording, whose words may not go to an AI service. No names in this message.

**Sources:** replacing with descriptions in brackets, the same way throughout, several details that together show somebody, a log, a person's check, tools on one's own computer: UK Data Service, "Anonymisation for text data". The script and the steps are our own.

---

## File: `references/two-readers.md`

# Two people read the same data

Read with `xnm-qualitative-analysis` when a wrong reading would be costly: money, safety, exclusion, a decision hard to undo, a result that will be disputed. For a quick round of findings it is not needed; one person reads, a second looks at the conclusions (`xnm-research-review`).

## Which way
| | A. Compare the reading | B. Compare the codes |
|---|---|---|
| For | Most product work, open questions, reflexive analysis | A fixed code book, counts, several people sharing the coding |
| What is compared | What each found important and why | Which code each gave to the same passage |
| Result | A richer or corrected reading, and what stayed open | Code definitions that hold, and a figure for each code |
| Not allowed | A figure of agreement | Claiming that agreement makes it true: two people can share one blind spot |

**Who:** at least one of the two did not build the design and has no wish for a certain result. Best, only one of them held the interviews. Different knowledge helps (support and design). Both have consent and data protection on their side: participants agreed that this person may see it.

**An assistant** can be one reader if its reading is marked as such and a person reads the same passages. Two runs of one assistant are not two readers.

## A. Compare the reading, about half a day for six interviews
1. **Choose.** All, if there are few. Otherwise two or three that differ most, plus the one that fits the expected result worst. Write down why these.
2. **Alone.** Each reads to the end without speaking to the other and writes, for each source: the three things that weigh most for this person, with the passage; what surprised; what the person took back or contradicted; one sentence on "what is going on here".
3. **Side by side.** Put both sheets into one table before anyone explains:

   | Passage | Reader 1 | Reader 2 | Kind of difference | What we do |
   |---|---|---|---|---|
   | P3, line 41: "I just let it run." | Trusts the automatic plan | Has given up on changing it | Meaning | Line 38 speaks of three failed tries: given up. Look for it in the others |
   | P5, line 12 | not noted | Shares one password with two colleagues | Overlooked | Added; touches security |
4. **Talk about the differences**, beginning with the biggest for the decision. First the passage aloud with what stands around it, then the readings. Nobody wins by rank.
5. **Read the rest** with what was learned, and go back to what was read before.

| Kind of difference | What to do |
|---|---|
| **Overlooked** by one | Add it. If one overlooks much, both read more |
| **Meaning:** same passage, two readings | Look for what the person said elsewhere. If it stays open, report both, or ask the person |
| **Weight:** both saw it, one finds it minor | Say by which measure: how many, how bad, for whom |
| **Boundary:** the same thing under two names | Agree on a definition |
| **Standpoint:** the reading follows what somebody hoped for | Say so openly, and look for passages against it |

## B. Compare the codes
1. **Units first.** Fix what gets a code: an answer, a paragraph, a sentence. If each cuts the text differently, nothing can be compared. One way: the first person cuts and codes, the second gets the same pieces without the codes.
2. **Code book** with both limits for each code (`coding.md`). Few codes: beyond about 20 to 40, agreement usually falls. Do not drop one that matters only to make the figure better.
3. **Pilot** on one interview, talk, repair the definitions. This round does not count.
4. **Set the limit now**, before the comparison, stricter where a mistake costs more.
5. **Alone** on the same share: often 10 to 25 % of the units, drawn at random or so that every group is in it. No talking until both are done.
6. **Calculate for each code.** Count the units: both gave it, only the first, only the second, neither. `python scripts/ux_stats.py agreement 18 3 2 40` in `xnm-ux-statistics` gives per cent and Cohen's kappa. More than two people, or gaps: Krippendorff's alpha with a statistics package.
7. **Look at every difference**, not only at the figure. Repair the definition, then test it on **other** passages: the ones just discussed prove nothing.
8. **Code the whole again** with the final book, also what was done before. New people are checked in the same way.

**Reading the figure.** Per cent alone flatters: when a code is rare, two people agree almost always by both not giving it. With 1 unit coded by both, 2 only by the first, 2 only by the second and 58 by neither, agreement is 94 % and kappa 0.30. Many ask for 0.8 or more; the usual words for lower values ("substantial" from 0.61) are a convention. A rare code gives a shaky figure whatever it is: show the four counts. Never one average over all codes, which hides the weak ones.

## When you do not agree
Talk with the text in front of you; then a third person who has read the passage; then leave it open and report it so. It is not settled by the more senior person, and not by a vote on what the participant meant. A difference that would change the decision goes into the main part of the report.

## What to write in the report
Who read and what they had to do with the product; how much both read and how it was chosen; way A or B; for B the figure for each code before the talk, the statistic and the limit set beforehand; which differences changed the result; what stayed open. "Two researchers analysed the data" says none of this.

**Sources:** units, share coded by both, pilot, limits, figures for each code, ways to settle and the arguments against figures: Cliodhna O'Connor and Helene Joffe, "Intercoder Reliability in Qualitative Research: Debates and Practical Guidelines", International Journal of Qualitative Methods (2020). Why agreement is no goal in reflexive analysis: Braun and Clarke, see `coding.md`. Way A and the kinds of difference are our own.

---

## File: `scripts/evidence_check.py`

```python
#!/usr/bin/env python3
"""Check quotations, people and links of an analysis against its sources. Standard library only, no network, changes no file.

  python evidence_check.py answer.md --sources notes/ [more files] [--ids "P\\d+"] [--json report.json]
  python evidence_check.py register.csv --sources notes/            (.csv or .json with a list of records)

Sources: text files (.md .txt .csv .tsv .json .vtt .srt), and .docx. Other files are named as not read.
A quotation is a passage of three words or more in quotation marks, or a Markdown quote that ends with the code of a person. It is found when its letters stand in one source, whatever
the case, the line breaks and the kind of quotation marks; [...] and "…" may leave words out, [added words] are skipped.
What it cannot see: whether a true quotation is used for something its speaker did not mean.
Exit code: 0 nothing found, 1 something found, 2 wrong call or unreadable input.
"""
import argparse, collections, csv, difflib, io, json, pathlib, re, sys, unicodedata, zipfile

TEXTS = {".md", ".txt", ".csv", ".tsv", ".json", ".vtt", ".srt", ".yaml", ".yml"}
QUOTES = [("“", "”"), ("„", "“"), ("„", "”"), ("«", "»"), ("「", "」"), ('"', '"')]
FIELDS = {"id": ("evidence id", "id", "ev id"), "source": ("source id", "source", "file", "study"), "who": ("participant", "participant id", "person", "respondent"),
          "kind": ("kind", "kind of statement", "type of statement"), "words": ("words or observation", "words", "quotation", "quote", "original", "verbatim", "observation"),
          "session": ("session id", "session"), "themes": ("themes", "theme", "associated themes"), "against": ("contradicted by", "contradicts", "contradictory evidence", "counterevidence")}


def flat(text):
    """Letters and digits only, so that marks, breaks and signs of layout do not decide."""
    text = unicodedata.normalize("NFKC", text).casefold()
    return " ".join(re.sub(r"[\W_]+", " ", text).split())


def read_docx(path):
    with zipfile.ZipFile(path) as z:
        info = z.getinfo("word/document.xml")
        if info.file_size > 50_000_000:
            raise ValueError("%s unpacks to more than 50 MB" % path)
        xml = z.read(info).decode("utf-8", "replace")
    if "<!DOCTYPE" in xml[:2000] or "<!ENTITY" in xml:
        raise ValueError("%s holds a document type and is not read" % path)
    out = [re.sub(r"<[^>]+>", "", re.sub(r"<w:tab/>|<w:br/>", " ", p)) for p in re.split(r"</w:p>", xml)]
    text = "\n".join(out)
    for a, b in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'"), ("&amp;", "&")):
        text = text.replace(a, b)
    return text


def read_sources(paths, own):
    files, unread = {}, []
    for p in map(pathlib.Path, paths):
        if not p.exists():
            raise ValueError("%s is not there" % p)
        for f in sorted(x for x in p.rglob("*") if x.is_file() and not x.name.startswith(".")) if p.is_dir() else [p]:
            if f.resolve() == own.resolve():
                continue
            try:
                if f.suffix.lower() in TEXTS:
                    files[str(f)] = f.read_text(encoding="utf-8-sig")
                elif f.suffix.lower() == ".docx":
                    files[str(f)] = read_docx(f)
                else:
                    unread.append("%s: this kind of file is not read" % f)
            except (OSError, UnicodeDecodeError, ValueError, KeyError, zipfile.BadZipFile) as e:
                unread.append("%s: %s" % (f, e))
    return files, unread


def quotations(text, ids):
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", " ", text)
    found, seen = [], set()

    def add(at, q):
        q = " ".join(q.split())
        if len(flat(q).split()) >= 3 and (at, flat(q)) not in seen:
            seen.add((at, flat(q)))
            found.append((at, q))
    for a, b in QUOTES:
        for m in re.finditer(re.escape(a) + r"((?:(?!\n\s*\n)[^" + re.escape(a + b) + r"]){3,}?)" + re.escape(b), text):
            add(text.count("\n", 0, m.start()) + 1, m.group(1))
    for i, line in enumerate(text.split("\n"), 1):
        m = re.match(r"\s*>\s*(.+?)[\s,–—(-]+(?:%s)\)?[\s.*_]*$" % ids, line)      # without a person it is a draft text, not a quotation
        if m and not any(a in m.group(1) for a, _ in QUOTES):
            add(i, m.group(1))
    return sorted(found)


def pieces(quote):
    parts = re.split(r"\[\s*(?:…|\.{3})\s*\]|…|\.{3,}|\[[^\]]*\]", quote)
    return [x for x in (flat(p) for p in parts) if x]


def look(quote, sources):
    """(file or None, nearest passage)"""
    want = pieces(quote)
    for name, text in sources.items():
        at = 0
        for w in want:
            at = (" " + text + " ").find(" " + w + " ", at)
            if at < 0:
                break
            at += len(w)
        else:
            if want:
                return name, ""
    whole, best = " ".join(want).split(), (0, "", "")
    for name, text in sources.items():
        words = text.split()
        n = len(whole)
        rare = set(whole)
        for i in range(0, max(1, len(words) - n + 1), max(1, n // 4)):
            piece = words[i:i + n]
            if len(rare & set(piece)) * 2 < len(rare):
                continue
            r = difflib.SequenceMatcher(None, whole, piece).ratio()
            if r > best[0]:
                best = (r, name, " ".join(piece))
    return None, "%s: %s" % (pathlib.Path(best[1]).name, best[2]) if best[0] >= 0.5 else ""


def records(path):
    raw = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".json":
        data = json.loads(raw)
        rows = data if isinstance(data, list) else next((v for v in data.values() if isinstance(v, list)), [])
        if not all(isinstance(r, dict) for r in rows):
            raise ValueError("%s: a list of records is needed" % path)
    else:
        first = raw.split("\n", 1)[0]
        rows = list(csv.DictReader(io.StringIO(raw), delimiter=";" if first.count(";") > first.count(",") else ","))
    heads = list(dict.fromkeys(k for r in rows for k in r if k))
    cols = {f: next((h for n in names for h in heads if flat(h) == n), None) for f, names in FIELDS.items()}
    get = lambda r, f: "; ".join(map(str, r.get(cols[f]))) if cols[f] and isinstance(r.get(cols[f]), list) else str(r.get(cols[f]) or "").strip() if cols[f] else ""
    return rows, cols, get


def check_register(path, flats, say):
    rows, cols, get = records(path)
    if not cols["id"]:
        raise ValueError("%s: no column for the evidence ID; columns: %s" % (path, ", ".join(k for r in rows[:1] for k in r)))
    ids, words, themes = collections.Counter(get(r, "id") for r in rows), collections.defaultdict(list), collections.defaultdict(lambda: [set(), 0, 0, set(), set()])
    for i, n in ids.items():
        if not i:
            say("missing ID", "%d records" % n)
        elif n > 1:
            say("ID used twice", i)
    n_quotes = 0
    for r in rows:
        me, q, kind = get(r, "id") or "(no ID)", get(r, "words"), flat(get(r, "kind"))
        if not get(r, "source"):
            say("no source", me)
        verbatim = kind in ("verbatim", "quotation", "quote", "verbatim quotation") or not kind and q[:1] in "\"“„«「" and q[:1]
        if verbatim:
            n_quotes += 1
            q = q.strip("\"“”„«»「」")
            where, near = look(q, flats)
            if q and not where:
                say("quotation not in the sources", "%s \"%s\"%s" % (me, q, "; nearest: " + near if near else ""))
            if not q:
                say("no words", me)
        if q:
            words[get(r, "who"), flat(q)].append(me)
        for other in re.findall(r"[^\s;,]+", get(r, "against")):
            if other not in ids:
                say("link to evidence that does not exist", "%s -> %s" % (me, other))
        for t in filter(None, (x.strip() for x in re.split(r"[;,|]", get(r, "themes")))):
            themes[t][1] += 1
            for at, field in ((3, "source"), (4, "session")):
                if get(r, field):
                    themes[t][at].add(get(r, field))
            if get(r, "who") and flat(get(r, "who")) not in ("unknown", "not stated"):
                themes[t][0].add(get(r, "who"))
            else:
                themes[t][2] += 1
    for (who, _), same in words.items():
        if len(same) > 1:
            say("the same words twice", "%s%s: count once" % (", ".join(same), " (%s)" % who if who else ""))
    counts = {t: {"participants": len(p), "sources": len(s), "sessions": len(m) if cols["session"] else None, "records": n, "without a participant": u} for t, (p, n, u, s, m) in themes.items()}
    return n_quotes, counts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--sources", nargs="+", required=True)
    ap.add_argument("--ids", default=r"P(?:V|T)?\d{1,3}", help="form of the codes for people")
    ap.add_argument("--json", type=pathlib.Path)
    try:
        a = ap.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    found = []
    say = lambda kind, text: found.append({"kind": kind, "text": text})
    try:
        sources, unread = read_sources(a.sources, a.file)
        if not sources:
            raise ValueError("no source could be read")
        flats, counts = {k: flat(v) for k, v in sources.items()}, {}
        if a.file.suffix.lower() in (".csv", ".json"):
            n, counts = check_register(a.file, flats, say)
        else:
            text = a.file.read_text(encoding="utf-8-sig")
            quotes = quotations(text, a.ids)
            n = len(quotes)
            for line, q in quotes:
                where, near = look(q, flats)
                if not where:
                    say("quotation not in the sources", "line %d \"%s\"%s" % (line, q, "; nearest: " + near if near else ""))
            pattern = re.compile(r"(?<![\w-])(?:%s)(?![\w-])" % a.ids)
            held = set(re.findall(pattern, "\n".join(pathlib.Path(k).stem + "\n" + t for k, t in sources.items()))) | {m for k in sources for m in re.findall(r"(?<![A-Za-z])(?:%s)(?!\d)" % a.ids, pathlib.Path(k).stem)}
            used = set(re.findall(pattern, text))
            if held:
                for p in sorted(used - held):
                    say("person who is in no source", p)
            if not n and not used:
                raise ValueError("%s holds no quotation and no person, so nothing was looked up. Evidence is not shown" % a.file)
            if used and not held:
                unread.append("the sources carry no codes such as %s: people were not checked" % sorted(used)[0])
    except (OSError, ValueError, UnicodeDecodeError, json.JSONDecodeError, re.error) as e:
        print("cannot check: %s" % e)
        return 2
    for x in found:
        print("%-38s %s" % (x["kind"], x["text"]))
    for t, c in sorted(counts.items()):
        print("theme %s: %d participants, %d sources%s, %d records%s" % (t, c["participants"], c["sources"], "" if c["sessions"] is None else ", %d sessions" % c["sessions"], c["records"], ", %d without a participant" % c["without a participant"] if c["without a participant"] else ""))
    for u in unread:
        print("not checked: %s" % u)
    print("%d quotations looked up in %d sources, %d points found" % (n, len(sources), len(found)))
    if a.json:
        a.json.write_text(json.dumps({"quotations": n, "sources": sorted(sources), "found": found, "themes": counts, "not_checked": unread}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/transcript_prep.py`

```python
#!/usr/bin/env python3
"""Prepare a transcript for analysis on this computer: numbered lines, times, speakers, codes instead of names, unclear places marked.
Standard library only, no network. The original is never changed. What it prints here holds no words and no names from the transcript.

  python transcript_prep.py look raw/talk.vtt --key private/key.json          writes key.json: the speakers and possible names, to be filled in by a person
  python transcript_prep.py make raw/talk.vtt --key private/key.json --out clean/P03.txt      writes the clean copy, and private/P03.review.txt with what a person has to look at

Reads .vtt, .srt, .txt, .md and .docx. In plain text a line may begin with a time, a speaker and a colon.
key.json: "speakers" (label in the transcript: INT, P03, ...), "names" (name: P03, [colleague 1], [city], ...), "ignore" (words that are no names). It joins codes and names: keep it apart.
What it cannot see: names nobody listed, names written wrongly, and stories by which somebody could be recognised. A person reads the clean copy before it goes anywhere.
Exit code: 0 done, 1 done but something is open, 2 wrong call or unreadable input.
"""
import argparse, collections, html, json, pathlib, re, sys, unicodedata, zipfile

TIME = r"(?:\d{1,2}:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?"
UNCLEAR = re.compile(r"\[(?:inaudible|unintelligible|unclear|crosstalk|\?+)[^\]]*\]|\((?:inaudible|unintelligible|unclear|crosstalk|\?+)[^)]*\)|\?{3,}|_{3,}", re.I)
FOUND = (("[e-mail]", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")), ("[link]", re.compile(r"(?:https?://|www\.)\S+")), ("[number]", re.compile(r"(?<![\w])\+?\d(?:[\s().-]?\d){6,}(?!\w)")))
ALLOWED = re.compile(r"INT\d*|NOTE\d*|P\d{1,4}|\[[^\[\]\n]+\]")


class Bad(ValueError):
    pass


def docx(path):
    with zipfile.ZipFile(path) as z:
        info = z.getinfo("word/document.xml")
        if info.file_size > 50_000_000:
            raise Bad("the file unpacks to more than 50 MB")
        xml = z.read(info).decode("utf-8", "replace")
    if "<!DOCTYPE" in xml[:2000] or "<!ENTITY" in xml:
        raise Bad("the file holds a document type and is not read")
    return "\n".join(html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<w:tab/>|<w:br/>", " ", p))) for p in re.split(r"</w:p>", xml))


def seconds(text):
    parts = [float(x) for x in text.replace(",", ".").split(":")]
    return sum(x * 60 ** i for i, x in enumerate(reversed(parts)))


def clock(s):
    return "--:--:--" if s is None else "%02d:%02d:%02d" % (s // 3600, s // 60 % 60, s % 60)


def speaker(text):
    m = re.match(r"\s*(?:<v(?:\.[^ >]*)?\s+([^>]+)>|\*{0,2}([^\W\d_][^:\n<>.?!,;]{0,39}?)\*{0,2}\s*:(?=\s|\*|$)\*{0,2})", text)
    return ((m.group(1) or m.group(2)).strip(), text[m.end():]) if m else (None, text)


def read(path):
    """[(start or None, end or None, speaker or None, text)]"""
    path = pathlib.Path(path)
    kind = path.suffix.lower()
    if kind not in (".vtt", ".srt", ".txt", ".md", ".docx"):
        raise Bad("this kind of file is not read: %s" % kind)
    text = unicodedata.normalize("NFC", docx(path) if kind == ".docx" else path.read_text(encoding="utf-8-sig")).replace("\r\n", "\n").replace("\r", "\n")
    out = []
    if kind in (".vtt", ".srt"):
        for block in re.split(r"\n\s*\n", text):
            lines = block.strip("\n").split("\n")
            at = next((i for i, x in enumerate(lines) if "-->" in x), None)
            if at is None:
                continue
            times = re.findall(TIME, lines[at])
            if len(times) < 2:
                raise Bad("a time cannot be read: block %d" % (len(out) + 1))
            start, end, last = seconds(times[0]), seconds(times[1]), None
            for x in lines[at + 1:]:
                who, words = speaker(x)
                words = " ".join(html.unescape(re.sub(r"</?[^>]*>", "", words)).split())
                if not words:
                    continue
                if who is None and last is not None:
                    s, e, w, t = out[last]
                    out[last] = (s, e, w, t + " " + words)
                else:
                    out.append((start, end, who, words))
                    last = len(out) - 1
    else:
        waiting = None                 # a line that holds only a time or a speaker belongs to the next one
        for x in text.split("\n"):
            m = re.match(r"\s*[\[(]?(%s)[\])]?\s*[-–]?\s*" % TIME, x)
            start = seconds(m.group(1)) if m else None
            who, words = speaker(x[m.end():] if m else x)
            if who is None and m is None:
                back = re.match(r"\s*([^\W\d_][^:\n.?!,;]{0,39}?)\s+[\[(]?(%s)[\])]?\s*$" % TIME, x)      # "Anna  00:01:02" on a line of its own
                if back:
                    who, start, words = back.group(1), seconds(back.group(2)), ""
            words = " ".join(words.split())
            if not words:
                if who or start is not None:
                    waiting = (start if start is not None else waiting and waiting[0], who or (waiting and waiting[1]))
                continue
            if waiting:
                start, who, waiting = start if start is not None else waiting[0], who or waiting[1], None
            if who is None and start is None and out and out[-1][2]:
                who = out[-1][2]
            out.append((start, None, who, words))
    if not out:
        raise Bad("no words were found in the file")
    return out


def candidates(turns, known):
    """Capitalised words inside a sentence, that is, possible names, with how often they occur."""
    n = collections.Counter()
    for *_, text in turns:
        for m in re.finditer(r"(?<![.!?…:\"“„]\s)(?<!^)(?<![\w'’-])([^\W\d_a-z][\w'’-]*(?:\s+[^\W\d_a-z][\w'’-]*)*)", text):
            w = m.group(1)
            if w[0].isupper() and len(w) > 1 and w.casefold() not in known:
                n[w] += 1
    return n


def load(path):
    try:
        key = json.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        raise Bad("the key is no valid JSON (line %d)" % e.lineno)
    if not isinstance(key, dict) or not isinstance(key.get("speakers"), dict) or not isinstance(key.get("names"), dict) or not isinstance(key.get("ignore", []), list):
        raise Bad("the key needs \"speakers\" and \"names\" as pairs, and \"ignore\" as a list")
    for part in ("speakers", "names"):
        for i, v in enumerate(key[part].values(), 1):
            if v and not (isinstance(v, str) and ALLOWED.fullmatch(v)):
                raise Bad("%s, entry %d: the replacement has to be a code such as P03 or INT, or a description in brackets such as [colleague 1]" % (part, i))
    return key


def inside(child, parent):
    return pathlib.Path(parent).resolve() in pathlib.Path(child).resolve().parents


def look(source, keyfile):
    turns, keyfile = read(source), pathlib.Path(keyfile)
    if keyfile.exists():
        raise Bad("the key exists already; it is not written over")
    who = collections.Counter(w for _, _, w, _ in turns if w)
    names = candidates(turns, {w.casefold() for w in who})
    keyfile.parent.mkdir(parents=True, exist_ok=True)
    keyfile.write_text(json.dumps({"speakers": {w: "" for w in who}, "names": {w: "" for w, _ in names.most_common()}, "ignore": []}, indent=1, ensure_ascii=False), encoding="utf-8")
    print("Key written. To be filled in by a person: %d speakers, %d possible names. Move what is no name to \"ignore\"; add names in lower case and names that are missing." % (len(who), len(names)))
    if any(w is None for _, _, w, _ in turns):
        print("%d passages have no speaker." % sum(w is None for _, _, w, _ in turns))
    return 0


def make(source, keyfile, target, pause=5.0):
    turns, key, target = read(source), load(keyfile), pathlib.Path(target)
    if target.exists():
        raise Bad("the clean copy exists already; it is not written over")
    review = pathlib.Path(keyfile).parent / (target.stem + ".review.txt")
    if target.parent.resolve() == pathlib.Path(keyfile).parent.resolve() or inside(keyfile, target.parent):
        raise Bad("the key lies in the folder of the clean copy; keep them apart")
    if review.exists():
        raise Bad("a review list of this name exists already; it is not written over")
    speakers = {unicodedata.normalize("NFC", k): v for k, v in key["speakers"].items()}
    names = {unicodedata.normalize("NFC", k).strip(): v for k, v in {**speakers, **key["names"]}.items() if v and k.strip()}
    names = {k: v for k, v in names.items() if not re.fullmatch(r"(?i)(speaker|participant|interviewer|moderator|teilnehmer|sprecher)?\s*\d*", k)}
    pattern = re.compile(r"(?<!\w)(?:%s)(?!\w)" % "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))) if names else None
    used, auto, open_, lines, unclear = collections.Counter(), collections.Counter(), collections.defaultdict(list), [], 0

    def change(text):
        for tag, rx in FOUND:
            text, n = rx.subn(tag, text)
            auto[tag] += n
        if pattern:
            def swap(m):
                used[m.group(0)] += 1
                return names[m.group(0)]
            text = pattern.sub(swap, text)
        return text
    joined, before = [], None
    for start, end, who, text in turns:
        code = speakers.get(who, "") if who else ""
        gap = start - before if start is not None and before is not None else 0
        last = joined[-1] if joined else None
        if last and last["who"] == who and gap < pause and (start is None or last["start"] is None or start - last["start"] < 60) and end is not None:
            last["text"] += " " + text
        else:
            joined.append({"start": start, "who": who, "code": code or "UNKNOWN", "text": text, "gap": gap})
        before = end if end is not None else None
    for i, t in enumerate(joined, 1):
        text, n = UNCLEAR.subn("[unclear]", t["text"])
        unclear += n
        text = change(text)
        pre = "[pause %d s] " % t["gap"] if t["gap"] >= pause else ""
        lines.append("L%03d %s %s: %s%s" % (i, clock(t["start"]), t["code"], pre, text))
        if t["code"] == "UNKNOWN":
            open_["Who is speaking?"].append("L%03d" % i)
        if n:
            open_["Listen again: unclear"].append("L%03d" % i)
    clean = "\n".join(lines) + "\n"
    ignore = {str(x).casefold() for x in key.get("ignore", [])}
    for w, n in candidates([(None, None, None, re.sub(r"\[[^\]]*\]", "", x.split(": ", 1)[1])) for x in lines], ignore | {"i", "unclear"}).most_common():
        open_["A name? It is in no list"].append("%s (%d)" % (w, n))
    low = clean.casefold()
    for name in names:
        n = len(re.findall(r"(?<!\w)%s(?!\w)" % re.escape(name.casefold()), low))
        if n:
            open_["A listed name, in other letters (perhaps an ordinary word)"].append("%s (%d)" % (name, n))
    for name, v in key["names"].items():
        if not v and name.casefold() not in ignore:
            open_["In the key without a replacement"].append(name)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(clean, encoding="utf-8")
    log = ["Private: this list may hold names. Keep it with the key.", "", "Replaced:"] + ["  %s -> %s: %d" % (n, names[n], c) for n, c in used.most_common()] + ["  %s: %d" % (t, c) for t, c in auto.items() if c]
    for title, entries in open_.items():
        log += ["", title] + ["  " + x for x in entries]
    log += ["", "By a person, line by line: rare jobs, places, dates, family, health, stories that only one person can have lived. Do the words fit the recording where a finding will rest on them?"]
    review.write_text("\n".join(log) + "\n", encoding="utf-8")
    print("Clean copy: %d lines. Replaced: %d names, %d addresses, links or numbers. Unclear places: %d." % (len(lines), sum(used.values()), sum(auto.values()), unclear))
    for title, entries in open_.items():
        print("Open, %s: %d" % (title[:1].lower() + title[1:], len(entries)))
    print("Details in the review list beside the key. A person reads the clean copy before it goes anywhere.")
    return 1 if open_ else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    for name in ("look", "make"):
        p = sub.add_parser(name)
        p.add_argument("source")
        p.add_argument("--key", required=True)
        if name == "make":
            p.add_argument("--out", required=True)
            p.add_argument("--pause", type=float, default=5.0, help="show pauses from so many seconds on (only where the file has times for the end)")
    a = ap.parse_args(argv)
    try:
        return look(a.source, a.key) if a.do == "look" else make(a.source, a.key, a.out, a.pause)
    except UnicodeDecodeError:
        print("Not done: the file is not UTF-8 text; save it as UTF-8 first", file=sys.stderr)
    except (Bad, OSError, zipfile.BadZipFile, KeyError) as e:
        print("Not done: %s" % e, file=sys.stderr)
    return 2


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
