# xnm-qualitative-analysis

> Turn raw qualitative data (interview notes, transcripts, diary entries, observations, open answers, tickets) into themes and findings that lead back to the evidence. Use after data collection: to find patterns or pain points, to code or group observations, to make a code book, or to find the evidence behind one statement. Not for collecting the data (use xnm-user-interviews or xnm-diary-study), numbers (use xnm-ux-statistics), joining several studies or notes with numbers (use xnm-research-synthesis), judging whether finished conclusions hold (use xnm-research-review) or shaping findings for an audience (use xnm-findings-presentation).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Qualitative Analysis

Any capable reader finds the big themes. This skill is for what gets lost on the way: who may be counted, what somebody took back, the condition only one person mentioned, and words that say less than the headline.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), find each pack, `xnm-<industry>-pack` or a file the user attached, and apply its `references/xnm-qualitative-analysis.md`, or else its `references/domain-brief.md`, on top: the stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should check. Ask once if the industry is unclear and would change the result.

## The answer
- The result first, then what to do first, in the user's language and the form asked for. The template is for a full report; otherwise leave out what is empty or only shows the work.
- Nothing wrong: say so plainly. An optional check does not hold up a yes.
- Always in: the evidence, risks to safety, privacy or money, contradictions, and what could not be judged.

## Inputs
- The data, with a source ID on every item (participant, date, channel). Without IDs, number the items and say so; never make up a person, a date or a segment.
- The question or the decision. None given: work with "what stands in people's way" and say it in half a sentence.
- Whether the data holds personal data that must be removed first.

## Process
Do steps 1 to 4 for yourself. Show them only when somebody asked for a code book, a matrix or a report to work from.

1. **Who and what is this?** For each source: who is speaking, do they belong to the group in question, do they tell their own experience or what they heard, when, which version, and how did they get in (friends of the team, volunteers, people who complained)? Set apart whoever is outside the group. One person in two sources is one person; the same complaint copied into three tickets is one piece of evidence.
2. **Read each source to the end** before grouping. People correct themselves late. Note for each:
   - what they **did** last time against what they say they do or would do;
   - a statement they **take back, soften or contradict**, in words or in their own numbers. The later, concrete one counts, and the change is reported;
   - what the interviewer had **put into their mouth**. An answer to a leading question is marked as led and carries no theme alone;
   - what **weighs most for this person**, by what they say or what it cost them (nights, money, giving up), also if few share it;
   - **conditions**: place, device, network, money, body, language, other people. One mention is enough to break a solution.
3. **Code and group.** Short labels for what is said, then groups that belong together by meaning, not by shared words. Which kind of coding fits, the code book and how it is revised: `references/coding.md`. If a wrong reading would be costly or the result will be disputed, a second person reads part of it alone and the differences are talked through: `references/two-readers.md`. A theme is one idea that several passages share. It is a statement, not a topic and not one of the interview questions turned into a heading: "what people said about delivery" is a drawer, not a theme. Two ideas in one drawer are two themes.
4. **Turn against your own themes.** For each: who says the opposite, who is silent on it, what else would explain it, what does not fit anywhere. Look whether the first or the longest interviews carry most of them, and read the others once more for what does not fit. Recount every "n of N" name by name. Recalculate every number in the material that carries a claim.
5. **Write** the answer. For each theme: the statement, who supports it by ID, one or two quotations, what speaks against it, what it means for the design. Say beside the most frequent theme which one weighs most for those it hits, with their names. Then what one or two people said that matters all the same, then what the material cannot answer.
6. **Check before sending.** Each quotation stands word for word in the source; each person named behind a claim said exactly this and not something near it; nobody from step 1 slipped back into a count; the conditions of step 2 are in the answer where they touch a recommendation. Then back from the sources, person by person: what weighed most for them, what they took back, what their own record contradicts. It is in the answer, in half a line if need be, or left out on purpose because it changes nothing. For files, `python scripts/evidence_check.py answer.md --sources <folder>` finds quotations that stand nowhere and people that do not exist.

## Rules
| Code | Rule |
|---|---|
| QA-01 | Every theme is traceable to rows of data; a theme with one source is labelled as a single observation |
| QA-02 | Counts are given as "n of N sources", never as percentages of a small sample. People are counted, not mentions |
| QA-03 | Quotations are verbatim and attributed to a source ID; none is composed or tidied into a different meaning. A paraphrase has no quotation marks |
| QA-04 | Contradicting evidence is reported with the theme, also when one person contradicts himself, or when what is said does not fit the figures, lists or records of the same person |
| QA-05 | What people said is kept apart from what they were seen doing |
| QA-06 | Nothing is generalised beyond those studied |
| QA-07 | Interpretation is marked as such |
| QA-08 | Frequency is not importance. A need of one person that concerns access, exclusion, privacy, safety, money or harm is reported in the main part |
| QA-09 | A quotation in another language stands in the original, with a translation marked as such |
| QA-10 | An ambiguous sentence is reported with its readings, not with the one that suits |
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
| Theme as a topic | "Notifications" | "People turn notifications off after a week because most are not about their own orders." (5 of 8: P1, P2, P4, P6, P7; P3 said the opposite) |
| Claim spread too wide | "P1, P2 and P3 say it would not help" when only P1 said so | Each person with what this person said; the rest is your inference, and says so |
| Taken back | "P5 wants reminders." | "P5 asks for reminders first and withdraws it after telling how one went to the wrong family." |
| One voice | Left out because it is one | "Only P6 has no signal where she works. The proposed solution fails there." |

When the result carries a decision, say in one sentence that somebody who attended the sessions should check the themes: a transcript holds no voice, face or silence.

## Output
```
# Analysis – <study> – <date>
Data: <n> people (who is counted, who is set apart and why), <n> observations · Question
## Answer
## Themes (statement, support n of N with IDs, quotations, what speaks against it, implication)
## Single voices that matter
## What did not fit
## How sure, and what the material cannot answer
## Code book and evidence register (when wanted)
```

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

**Standpoint of the analyst** (where the reading matters): in two sentences, what the team hopes to hear, what the analyst built or believes, and where that may have coloured the grouping. An assistant names what the request already took for granted.

## Across people and segments
Build a matrix before saying "segment A does this": rows are people grouped by segment, columns are themes, cells hold what this person said, "said the opposite" or "not raised". Then:
- **Not raised is not a no.** Say "4 raised it, 1 said the opposite, 3 were not asked or did not mention it".
- A difference between segments of two or three people is a hint. Say how many stand on each side.
- If two traits go together (all new customers were also the young ones), say that they cannot be told apart.
- **The odd case.** Look for the person who does not fit and ask what is different: situation, role, tool, luck. It either limits the theme ("only where…"), changes it, or stays unexplained and is reported so. An outlier is not an error until a fault in the data is shown.

## Saturation
A claim that nothing new comes up needs all of: who was chosen and from which groups, the order of the sessions, analysis that went along with them, and a list showing in which session each code first appeared. Then: "the last three of nine sessions brought no new code on question 2; question 4 was still changing."

Transcripts handed over in one pile show none of this. Then write: "Whether more interviews would add something cannot be told from this material." Never read saturation from the number of people alone, and never for a group from which nobody was asked.

**Sources:** for themes as shared meaning, and against agreement figures in reflexive analysis: Virginia Braun and Victoria Clarke, "Answers to frequently asked questions about thematic analysis" (2019).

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

In an answer the kinds can stand in one paragraph as long as the wording shows which is which: "said", "did", "this suggests", "we have not tested". A participant's idea for a feature is a verbatim statement about a wish, not a requirement.

## Quoting
- Copy, do not retype from memory. Leaving words out: […]. Adding for understanding: [the shop]. Neither may change the meaning; "I'd use it, if it were free" is not quoted as "I'd use it".
- Hesitations may go only where nothing hangs on them. "Yeah… I guess" is not "Yes".
- An automatic transcript with an evident error: quote it as it stands with [sic] or the probable word in brackets, or paraphrase. Unclear who is speaking: say so, and give the sentence to nobody.
- Quote with the question when the question shaped the answer.
- Notes that hold a summary give paraphrases, never quotations.
- Another language: original first, then the translation in brackets. If the language of the answer differs, both stay. A word with two meanings is named.

## Counting
1. Say what is counted: people, sessions, mentions, tickets, events. Never change the unit within a comparison.
2. **One person counts once** for a statement, however often they say it and in however many sources they appear. Same e-mail, same shop, same story in the same words: probably one; say that it is an assumption.
3. The base is the people who could have said it: in the group, and asked. "3 of 5 shops that count themselves; the sixth person leads a chain and is set apart."
4. "n of N", with the IDs. Of small groups no percentage and no "most users". The share in the sample says nothing about the share in the market.
5. A reported figure is recalculated when the parts are there. If the sum does not fit, show both.

## Checking by script
`scripts/evidence_check.py`, Python alone, changes nothing:

| Call | Finds |
|---|---|
| `evidence_check.py answer.md --sources notes/` | quotations that stand in no source; nearest passage; codes such as P7 that no source holds |
| `evidence_check.py register.csv --sources notes/` | the same for a register, and doubled IDs, doubled words, missing source, links to evidence that does not exist, and a count of people and of mentions for each theme |

It compares letters. It cannot see that a true quotation is used for something its speaker did not mean. Say "checked by script" only when it ran.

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
          "themes": ("themes", "theme", "associated themes"), "against": ("contradicted by", "contradicts", "contradictory evidence", "counterevidence")}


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
    ids, words, themes = collections.Counter(get(r, "id") for r in rows), collections.defaultdict(list), collections.defaultdict(lambda: [set(), 0, 0])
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
            if get(r, "who") and flat(get(r, "who")) not in ("unknown", "not stated"):
                themes[t][0].add(get(r, "who"))
            else:
                themes[t][2] += 1
    for (who, _), same in words.items():
        if len(same) > 1:
            say("the same words twice", "%s%s: count once" % (", ".join(same), " (%s)" % who if who else ""))
    counts = {t: {"people": len(p), "records": n, "without a person": u} for t, (p, n, u) in themes.items()}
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
            elif used:
                unread.append("the sources carry no codes such as %s: people were not checked" % sorted(used)[0])
    except (OSError, ValueError, UnicodeDecodeError, json.JSONDecodeError, re.error) as e:
        print("cannot check: %s" % e)
        return 2
    for x in found:
        print("%-38s %s" % (x["kind"], x["text"]))
    for t, c in sorted(counts.items()):
        print("theme %s: %d people, %d records%s" % (t, c["people"], c["records"], ", %d without a person" % c["without a person"] if c["without a person"] else ""))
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
