#!/usr/bin/env python3
"""Make the files a study needs (Word and Excel) from one description. Standard library only, no network.

  python study_kit.py example                               an invented description, as a pattern for study.json
  python study_kit.py labels                                every fixed text, to be translated and put under "labels" in study.json
  python study_kit.py make study.json <new folder>          writes the kit; an existing folder is refused unless it is empty
  python study_kit.py status <folder>/study-book.xlsx       during the study: who has spoken about what, what is thin, what does not join

What is not known stays visible as [to fill: ...] and is listed at the end. Nothing is made up.
IDs join the files: Q1 research question, I1 interview question, T1 task, S1 question of the screener, P01 participant, SES-01 session, EV-001 piece of evidence.
Names and addresses stand only in contacts.xlsx, in a folder of its own.
What "status" cannot see: whether an answer was good, or whether two people meant the same.
Exit code: 0 done, 1 status found something that does not join, 2 wrong call or unusable input.
"""
import argparse, json, pathlib, re, sys, zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

EXAMPLE = {
    "id": "ST-01", "first_participant": 1, "first_evidence": 1, "title": "How small teams plan their week (invented example)", "date": "2026-03-02", "language": "en",
    "method": "Interviews, 45 minutes, one to one", "why_method": "The question is how people do it today and why; nobody has seen it yet.",
    "cannot_show": "How many teams do it this way.",
    "decision": "Whether the next release helps with planning or with changes during the week", "decided_by": "Product lead, 30 March",
    "topic_for_people": "how you plan work with your team", "minutes": 45, "place": "Video call", "incentive": "",
    "organisation": "Example Ltd", "researcher": "", "contact": "", "complaints": "", "recorded": "sound and screen", "observed_by": "up to two colleagues of the researcher",
    "seen_by": "the research team", "kept_until": "", "quotes_after": "", "kept_where": "", "tools": "", "ai_tool": "", "travels_abroad": "",
    "questions": [{"id": "Q1", "text": "How do team leads decide what is done each week?", "if_yes": "", "if_no": ""}, {"id": "Q2", "text": "Where does the plan break, and what do they do then?"}],
    "groups": [{"id": "A", "name": "Leads of 3 to 15 people", "people": 6, "must": "Planned work for others in the last month", "must_not": "Works in software design"}],
    "screener": [{"id": "S1", "text": "When did you last plan work for other people?", "options": ["This week", "This month", "Longer ago", "Never"], "keep": "This week, This month"}],
    "topics": [{"title": "The last time you planned", "minutes": 15, "ask": [
        {"id": "I1", "text": "Think of the last time you planned the week. Walk me through it.", "probes": ["Who else was there?", "What took longest?"], "for": ["Q1"]},
        {"id": "I2", "text": "Tell me about a week that did not go to plan.", "probes": ["What did you do first?"], "for": ["Q2"]}]}],
    "tasks": [], "sessions": [{"date": "2026-03-09", "time": "10:00"}], "labels": {}}
TASK = {"id": "T1", "title": "", "text": "", "start": "", "done_when": "", "stop_when": "", "for": ["Q1"]}

L = {
    "to_fill": "to fill", "draft": "Draft. Read it through before you use it.",
    "f_plan": "Research plan", "f_guide": "Guide for the session", "f_messages": "Messages to participants", "f_consent": "Information and consent", "f_cards": "Task cards",
    "f_observer": "For observers",
    "decision": "Decision", "decided_by": "Decided by, and when", "method": "Method", "why_method": "Why this one", "cannot_show": "What it cannot show", "place": "Place", "minutes": "Minutes",
    "questions": "Research questions", "if_yes": "If we see this", "if_no": "If we do not", "people": "People", "group": "Group", "number": "Number", "must": "Must", "must_not": "Must not",
    "screener": "Screener", "screener_note": "The last column is for the team only. Never show it, and never tell people which answer counts.", "options": "Answers", "keep": "Goes on with",
    "sessions": "Sessions", "date": "Date", "time": "Time", "covered_by": "Asked by", "nothing_asks": "nothing yet: a gap", "roles": "Roles", "role_lead": "Leads the session", "role_notes": "Takes notes",
    "role_observes": "Observes", "before": "Before the first session",
    "before_list": ["Pilot with one person from outside the team", "Consent form checked by a lawyer or the data protection officer", "Recording, link and room tried out", "Study book opened by everyone who takes notes",
                    "It is agreed who deletes what, and when"],
    "open": "Opening", "open_list": ["Who I am, and who else is here", "What it is about: {topic}", "There are no right answers. We look at the subject, not at you", "You can leave out a question or stop at any time, without giving a reason",
                                     "May we record {recorded}? Start only after a yes", "Any questions before we begin?"],
    "warm": "Warm-up", "warm_text": "Two easy questions about their day and what they do.", "probes": "To go deeper", "neutral": "Always possible: What happened then? · Can you give me an example? · Could you show me? · Silence.",
    "tasks": "Tasks", "start": "Start", "done_when": "Done when", "stop_when": "Stop when", "close": "Close", "close_list": ["What should I have asked that I did not?", "Is it still all right that we use what you said?",
     "What happens now, and how to reach us", "Thank you"], "serves": "For",
    "m_invite": "Invitation", "m_confirm": "Confirmation", "m_remind": "Reminder, the day before", "m_thanks": "Thank you", "m_no": "Not chosen this time",
    "t_invite": ["Hello [name],", "We would like to learn {topic}. Would you talk with us about it?", "It takes {minutes} minutes. Place: {place}. For your time: {incentive}.",
                 "It is not a sale and not a test of you. Taking part is up to you.", "If you would like to, please answer the few questions here: [link]. We will write to you either way.", "{researcher}, {organisation}, {contact}"],
    "t_confirm": ["Hello [name],", "Thank you for taking part. We meet on [date] at [time, with time zone]. Place: {place}. Link or address: [link].",
                  "The information about your data is attached. Please read it before we meet; you can ask about anything in it.", "We would like to record {recorded}. You can say no to that and still take part.",
                  "Do you need anything so that you can take part well, such as breaks, captions, an interpreter, step-free access or somebody with you? Tell us, and we will arrange what we can.",
                  "If the time no longer suits you, a short answer to this message is enough.", "{researcher}, {contact}"],
    "t_remind": ["Hello [name],", "We meet tomorrow, [date], at [time, with time zone]. Place: {place}. Link or address: [link].", "You need not prepare anything. If something has come up, just tell us.", "{researcher}, {contact}"],
    "t_thanks": ["Hello [name],", "Thank you for your time today. [One sentence on what was helpful, without repeating anything private.]", "For your time: {incentive}. It reaches you by [way] until [date].",
                 "If you change your mind about the use of what you said, write to {contact}.", "{researcher}"],
    "t_no": ["Hello [name],", "Thank you for your answers. This time we have found enough people for this subject. That says nothing about you or your answers.",
             "We delete your answers on [date]. If we may write to you about other studies, please tell us; otherwise we will not.", "{researcher}"],
    "legal": "Not checked by a lawyer yet. Before anybody signs it, have it checked by a lawyer or the data protection officer for the countries where you ask people. Then delete this line.",
    "c_what": "What it is about", "c_what_t": "{organisation} would like to learn {topic}. You will talk with us for about {minutes} minutes. Place: {place}.",
    "c_free": "It is up to you", "c_free_t": "You can leave out any question and stop at any time, without a reason and without any disadvantage. You still receive what was promised for your time: {incentive}.",
    "c_data": "What we collect", "c_data_t": "What you say and show, our notes, and, only if you agree, a recording of {recorded}. Your name and address are kept apart from it; in our notes you have a code.",
    "c_use": "What we use it for", "c_use_t": "To improve what we make. In reports you do not appear by name. We may use your words without your name, if you agree.",
    "c_who": "Who sees it", "c_who_t": "{seen_by}. The session may be watched by: {observed_by}. Services that handle it for us: {tools}.",
    "c_ai": "Help by an AI service", "c_ai_t": "If you agree, notes or a written record of the talk, without your name, are worked on with: {ai_tool}. A person checks the result. If you do not agree, we work without it.",
    "c_ai_no": "No AI service is planned for this study. If that changes, participants are asked first.",
    "c_long": "How long we keep it", "c_long_t": "Until {kept_until}, here: {kept_where}. Then it is deleted. Sent to other countries: {travels_abroad}.",
    "c_rights": "Your rights", "c_rights_t": "You can ask what we have about you, have it corrected or deleted, and take back your agreement at any time: {contact}. Once your words are part of a summary without names, we may no longer be able to find them. Words of yours already quoted in a report or kept with our findings: {quotes_after}. Complaints: {complaints}.",
    "c_yes": "What I agree to", "c_yes_note": "Each line is a choice of its own. Nothing is ticked in advance.",
    "c_boxes": ["I have read or heard the information and could ask questions.", "I take part of my own free will.", "Recording of {recorded}.", "My words may be quoted without my name.", "The session may be watched by: {observed_by}."],
    "c_box_ai": "Notes or a written record without my name may be worked on with: {ai_tool}.", "yes": "Yes", "no": "No", "c_sign": "Name, date, signature (or a yes that is recorded, if somebody does not sign)", "c_code": "Code, filled in by us",
    "c_guard": "If somebody is a minor or cannot decide alone, a parent or guardian has to agree too. That needs a form of its own.",
    "card_note": "One card for each page. Hand over one at a time. The cards do not say when a task is done.", "card_done": "Tell us when you think you are done.",
    "o_do": "Please", "o_do_list": ["Be there before it begins, camera and microphone off, telephone silent", "Do not speak during the session; pass questions to the person who takes notes, for the end",
        "Write down what you see and hear, not what you conclude, one thing for each line, with the time", "Quotation marks only for the exact words", "Use the code of the person, never the name", "Stay for the ten minutes afterwards"],
    "o_not": "Please do not", "o_not_list": ["Help, explain, correct, defend the product or laugh", "Record or photograph anything yourself", "Talk about the person in the corridor, or after the session with others", "Draw a conclusion from one session"],
    "o_sheet": "Your notes", "o_after": "Afterwards, ten minutes", "o_after_list": ["What surprised you?", "What contradicts what we believed?", "What should we ask the next person?"],
    "s_read": "Read me", "s_people": "Participants", "s_notes": "Notes", "s_cover": "Coverage", "s_quest": "Questions", "s_debrief": "After each session", "s_contacts": "Contacts",
    "r_lines": ["One line in Notes for each thing seen or said, with the code of the participant, the session and the ID of the question or task.", "Kind: said (their words), seen (what happened), reading (what you think it means). Keep them apart.",
                "Coverage: 0 not asked, 1 mentioned, 2 told with a real case. Judge it after each session.", "One line in Sessions for each participant and session: somebody who comes twice has two lines, two participants in one session have a line each with the same session ID. The order tells later whether anything new still came up.",
                "Four units, never mixed: participant (one human being), session (one meeting), source (one file or study), event (one thing that happened). Support for a finding is counted in participants.",
                "No names here. Who is behind a code stands only in the contacts file.", "Rehearsals and pilots do not belong in this file.", "The sheets and columns can be renamed only together with the hidden sheet."],
    "code": "Participant", "order": "Order", "status": "Status", "status_list": ["invited", "agreed", "not chosen", "withdrawn"], "sess_list": ["planned", "done", "cancelled", "not come"], "sid": "Session", "consent": "Consent", "consent_rec": "May be recorded", "consent_quote": "May be quoted", "consent_ai": "AI service allowed",
    "needs": "Needs for taking part", "paid": "Thanked", "remark": "Remark", "ev": "Evidence ID", "src": "Source ID", "qid": "Question", "kind": "Kind", "kinds": ["said", "seen", "reading"], "words": "Words or observation", "led": "Led answer",
    "id": "ID", "text": "Text", "ask": "Question", "new": "What was new", "against": "What contradicts what we thought", "missing": "What is still missing", "change": "What to change for the next one", "name": "Name", "address": "E-mail or telephone", "found": "How found", "delete_on": "Delete on",
}
FIELDS = ("topic", "minutes", "place", "incentive", "researcher", "organisation", "contact", "complaints", "recorded", "observed_by", "seen_by", "kept_until", "quotes_after", "kept_where", "tools", "ai_tool", "travels_abroad")
MARK = re.compile(r"(\[[^\]]+\])")


class Bad(ValueError):
    pass


# --- Word -----------------------------------------------------------------------------------------------------------------------
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def clean(text):
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]", "", str(text))


class Doc:
    def __init__(self, title, note, lang):
        self.body, self.lang, self.title = [], lang, title
        self.p(title, "Title")
        if note:
            self.p(note, "Note")

    def run(self, text, bold=False):
        out = []
        for part in MARK.split(clean(text)):
            if part:
                props = ("<w:b/>" if bold else "") + ('<w:highlight w:val="yellow"/>' if MARK.fullmatch(part) else "")
                out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ("<w:rPr>%s</w:rPr>" % props if props else "", escape(part).replace("\n", '</w:t><w:br/><w:t xml:space="preserve">')))
        return "".join(out)

    def p(self, text, style=None, bold=False, page=False):
        props = ('<w:pStyle w:val="%s"/>' % style if style else "") + ("<w:pageBreakBefore/>" if page else "")
        self.body.append("<w:p>%s%s</w:p>" % ("<w:pPr>%s</w:pPr>" % props if props else "", self.run(text, bold)))

    def h(self, text, page=False):
        self.p(text, "Heading1", page=page)

    def items(self, lines, box=False):
        for t in lines:
            self.p(("☐ " if box else "• ") + t, "Item")

    def table(self, head, rows, widths):
        total = 9600
        widths = [int(total * w / sum(widths)) for w in widths]

        def line(cells, header=False):
            tc = "".join('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/>%s</w:tcPr><w:p>%s</w:p></w:tc>' % (w, '<w:shd w:val="clear" w:color="auto" w:fill="E7ECF2"/>' if header else "", self.run(c, header)) for c, w in zip(cells, widths))
            return "<w:tr><w:trPr><w:cantSplit/>%s</w:trPr>%s</w:tr>" % ("<w:tblHeader/>" if header else "", tc)
        edge = "".join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="9AA5B1"/>' % s for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
        self.body.append('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:tblBorders>%s</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="100" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/>'
                         '<w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>%s</w:tblGrid>%s%s</w:tbl><w:p/>'
                         % (total, edge, "".join('<w:gridCol w:w="%d"/>' % w for w in widths), line(head, True), "".join(line(r) for r in rows)))

    def save(self, path):
        def style(name, title, size, extra="", bold=False, after=120):
            return ('<w:style w:type="paragraph" w:styleId="%s"><w:name w:val="%s"/><w:basedOn w:val="Normal"/><w:pPr>%s<w:spacing w:before="%d" w:after="%d"/>%s</w:pPr><w:rPr>%s<w:sz w:val="%d"/></w:rPr></w:style>'
                    % (name, title, "<w:keepNext/>" if bold else "", 240 if name == "Heading1" else 0, after, extra, "<w:b/>" if bold else "", size))
        styles = ('<w:styles xmlns:w="%s"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="22"/><w:lang w:val="%s"/></w:rPr></w:rPrDefault></w:docDefaults>'
                  '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:pPr><w:spacing w:after="100" w:line="264" w:lineRule="auto"/></w:pPr></w:style>%s</w:styles>'
                  % (W, escape(self.lang, {'"': "&quot;"}), style("Title", "Title", 36, bold=True) + style("Heading1", "heading 1", 26, "<w:outlineLvl w:val=\"0\"/>", True) + style("Item", "Item", 22, '<w:ind w:left="340" w:hanging="260"/>', after=60)
                     + style("Note", "Note", 20) + style("Card", "Card", 36, after=360)))
        doc = ('<w:document xmlns:w="%s"><w:body>%s<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="567" w:footer="567" w:gutter="0"/></w:sectPr></w:body></w:document>' % (W, "".join(self.body)))
        head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        write(path, {
            "[Content_Types].xml": head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>',
            "_rels/.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>',
            "word/_rels/document.xml.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>',
            "word/document.xml": head + doc, "word/styles.xml": head + styles})


def write(path, parts):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in parts.items():
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, text)


# --- Excel ----------------------------------------------------------------------------------------------------------------------
S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def col(i):
    out = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        out = chr(65 + r) + out
    return out


def workbook(path, sheets):
    """sheets: (title, head, rows, widths, {column: allowed values}, hidden). Text only: a line that begins with = stays text."""
    head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    parts, names, rels, types = {}, [], [], []
    for n, (title, top, rows, widths, lists, hidden) in enumerate(sheets, 1):
        data = []
        for r, line in enumerate(([top] if top else []) + rows, 1):
            cells = "".join('<c r="%s%d" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (col(c), r, 1 if top and r == 1 else 2, escape(clean(v))) for c, v in enumerate(line) if str(v) != "")
            data.append('<row r="%d">%s</row>' % (r, cells))
        checks = "".join('<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="%s2:%s1000"><formula1>"%s"</formula1></dataValidation>' % (col(c), col(c), escape(",".join(str(v).replace(",", " ").replace('"', "") for v in values)))
                         for c, values in lists.items() if len(",".join(map(str, values))) < 250)
        parts["xl/worksheets/sheet%d.xml" % n] = (head + '<worksheet xmlns="%s"><sheetViews><sheetView workbookViewId="0">%s</sheetView></sheetViews><cols>%s</cols><sheetData>%s</sheetData>%s<pageSetup orientation="landscape" fitToHeight="0"/></worksheet>' % (
            S, '<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>' if top else "", "".join('<col min="%d" max="%d" width="%d" style="2" customWidth="1"/>' % (i, i, w) for i, w in enumerate(widths, 1)), "".join(data),
            '<dataValidations count="%d">%s</dataValidations>' % (checks.count("<dataValidation "), checks) if checks else ""))
        names.append('<sheet name="%s" sheetId="%d"%s r:id="rId%d"/>' % (escape(sheet_name(title), {'"': "&quot;"}), n, ' state="hidden"' if hidden else "", n))
        rels.append('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (n, n))
        types.append('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % n)
    rel = "http://schemas.openxmlformats.org/package/2006/relationships"
    parts["[Content_Types].xml"] = head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>' \
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>%s</Types>' % "".join(types)
    parts["_rels/.rels"] = head + '<Relationships xmlns="%s"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>' % rel
    parts["xl/workbook.xml"] = head + '<workbook xmlns="%s" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>%s</sheets></workbook>' % (S, "".join(names))
    parts["xl/_rels/workbook.xml.rels"] = head + '<Relationships xmlns="%s">%s<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>' % (rel, "".join(rels), len(sheets) + 1)
    parts["xl/styles.xml"] = head + '<styleSheet xmlns="%s"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>' \
        '<fill><patternFill patternType="solid"><fgColor rgb="FFE7ECF2"/></patternFill></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3"><xf/><xf fontId="1" fillId="2" applyFont="1" applyFill="1" applyAlignment="1">' \
        '<alignment vertical="top" wrapText="1"/></xf><xf numFmtId="49" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs></styleSheet>' % S
    write(path, parts)


def sheet_name(text):
    return re.sub(r"[\[\]:*?/\\]", " ", clean(text)).strip("' ")[:31]


def read_book(path):
    """{sheet title: rows of text}, also after Excel, LibreOffice or Google Sheets saved the file."""
    def xml(z, name):
        info = z.getinfo(name)
        if info.file_size > 50_000_000:
            raise Bad("%s unpacks to more than 50 MB" % path)
        text = z.read(info)
        if b"<!DOCTYPE" in text[:2000] or b"<!ENTITY" in text:
            raise Bad("%s holds a document type and is not read" % path)
        return ET.fromstring(text)
    n = "{%s}" % S
    with zipfile.ZipFile(path) as z:
        shared = ["".join(t.text or "" for t in si.iter(n + "t")) for si in xml(z, "xl/sharedStrings.xml")] if "xl/sharedStrings.xml" in z.namelist() else []
        goes = {r.get("Id"): r.get("Target") for r in xml(z, "xl/_rels/workbook.xml.rels")}
        out = {}
        for s in xml(z, "xl/workbook.xml").iter(n + "sheet"):
            target = goes[s.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")]
            rows = []
            for row in xml(z, target.lstrip("/") if target.startswith("/") else "xl/" + target).iter(n + "row"):
                line = {}
                for i, c in enumerate(row.iter(n + "c")):
                    letters = re.match(r"[A-Z]+", c.get("r") or "")
                    at = 0
                    for ch in letters.group(0) if letters else "":
                        at = at * 26 + ord(ch) - 64
                    v = c.find(n + "v")
                    value = "".join(t.text or "" for t in c.iter(n + "t")) if c.get("t") == "inlineStr" else "" if v is None or v.text is None else shared[int(v.text)] if c.get("t") == "s" else v.text
                    line[at - 1 if letters else i] = re.sub(r"^(-?\d+)\.0$", r"\1", value.strip())
                rows.append([line.get(i, "") for i in range(max(line, default=-1) + 1)])
            out[s.get("name")] = rows
    return out


# --- the description ------------------------------------------------------------------------------------------------------------
def load(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        raise Bad("%s is no valid JSON: %s" % (path, e))
    if not isinstance(d, dict):
        raise Bad("study.json holds one object; see: study_kit.py example")
    unknown = sorted(set(d) - set(EXAMPLE))
    if unknown:
        raise Bad("unknown field: %s. Known: %s" % (", ".join(unknown), ", ".join(EXAMPLE)))
    for key, value in EXAMPLE.items():
        if isinstance(value, (list, dict)) and not isinstance(d.setdefault(key, type(value)()), type(value)):
            raise Bad("%s has to be a %s" % (key, "list" if isinstance(value, list) else "set of names and texts"))
    asks = []
    for t in d["topics"]:
        if not isinstance(t, dict) or not isinstance(t.get("ask", []), list):
            raise Bad("each of the topics needs a title and a list \"ask\"")
        asks += t.get("ask", [])
    seen = set()
    for what, entries, form in (("questions", d["questions"], r"Q\d+"), ("interview questions", asks, r"I\d+"), ("tasks", d["tasks"], r"T\d+"), ("screener", d["screener"], r"S\d+"), ("groups", d["groups"], r"[A-Z]\w{0,5}")):
        for e in entries:
            if not isinstance(e, dict) or not re.fullmatch(form, str(e.get("id", ""))):
                raise Bad("%s: an entry has no ID of the form %s" % (what, form.replace(r"\d+", "1").replace(r"[A-Z]\w{0,5}", "A")))
            if (what == "groups", e["id"]) in seen:
                raise Bad("%s stands twice; an ID belongs to one thing" % e["id"])
            seen.add((what == "groups", e["id"]))
    known = {q["id"] for q in d["questions"]}
    if not known:
        raise Bad("no research question: a kit without one has nothing to join")
    for e in asks + d["tasks"]:
        if not isinstance(e.get("for", []), list) or set(e.get("for", [])) - known:
            raise Bad("%s is for %s, which is no list of research questions of this study" % (e["id"], e.get("for")))
    labels = d["labels"]
    for k, v in labels.items():
        if k not in L or type(v) is not type(L[k]) or (isinstance(v, list) and len(v) != len(L[k])):
            raise Bad("label %r: %s" % (k, "there is none of this name" if k not in L else "needs the same form as the original, with as many lines"))
        if sorted(re.findall(r"\{\w+\}", str(v))) != sorted(re.findall(r"\{\w+\}", str(L[k]))):
            raise Bad("label %r: the parts in braces have to stay as they are" % k)
    return d, asks


class Kit:
    def __init__(self, d, asks):
        self.d, self.asks, self.open = d, asks, {}
        self.t = {**L, **d["labels"]}
        self.values = {f: self.get(d, {"topic": "topic_for_people"}.get(f, f), None) for f in FIELDS}

    def get(self, entry, key, where):
        value = entry.get(key)
        if isinstance(value, list):
            value = ", ".join(map(str, value))
        if value in (None, ""):
            return "[%s: %s]" % (self.t["to_fill"], self.t.get(key, key.replace("_", " ")) if where is None else "%s, %s" % (where, self.t.get(key, key.replace("_", " "))))
        return str(value)

    def say(self, text):
        text = re.sub(r"\{(\w+)\}", lambda m: self.values[m.group(1)], text)
        return text[:1].upper() + text[1:]

    def lines(self, key):
        return [self.say(x) for x in self.t[key]]

    def doc(self, key, note=None):
        # what participants see carries no title of the study: it often gives away what is being looked for
        name = "" if key in ("f_consent", "f_cards") else self.d.get("title") or self.d.get("id", "")
        return Doc("%s: %s" % (self.t[key], name) if name else self.t[key], self.t["draft"] if note is None else note, str(self.d.get("language") or "en"))


def make(d, asks, folder):
    k, t = Kit(d, asks), {**L, **d["labels"]}
    folder = pathlib.Path(folder)
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        raise Bad("%s is not empty; name a new folder, so that nothing is written over" % folder)
    apart = folder / "contacts-keep-apart"
    apart.mkdir(parents=True, exist_ok=True)
    g = k.get
    # plan
    w = k.doc("f_plan")
    w.table([t["decision"], t["decided_by"]], [[g(d, "decision", None), g(d, "decided_by", None)]], [3, 2])
    w.h(t["questions"])
    serve = {q["id"]: [e["id"] for e in asks + d["tasks"] if q["id"] in e.get("for", [])] for q in d["questions"]}
    w.table([t["id"], t["questions"], t["covered_by"], t["if_yes"], t["if_no"]], [[q["id"], g(q, "text", q["id"]), ", ".join(serve[q["id"]]) or "[%s]" % t["nothing_asks"], g(q, "if_yes", q["id"]), g(q, "if_no", q["id"])] for q in d["questions"]], [1, 5, 2, 3, 3])
    w.h(t["method"])
    for key in ("method", "why_method", "cannot_show", "place", "minutes"):
        w.p("%s: %s" % (t[key], g(d, key, None)))
    w.h(t["people"])
    w.table([t["group"], t["name"], t["number"], t["must"], t["must_not"]], [[e["id"], g(e, "name", e["id"]), g(e, "people", e["id"]), g(e, "must", e["id"]), g(e, "must_not", e["id"])] for e in d["groups"]] or [["[%s]" % t["to_fill"]] * 5], [3, 7, 3, 7, 7])
    if d["screener"]:
        w.h(t["screener"])
        w.p(t["screener_note"], "Note")
        w.table([t["id"], t["text"], t["options"], t["keep"]], [[e["id"], g(e, "text", e["id"]), " / ".join(map(str, e.get("options", []))), g(e, "keep", e["id"])] for e in d["screener"]], [1, 5, 4, 3])
    w.h(t["sessions"])
    w.table([t["order"], t["date"], t["time"], t["group"]], [[str(i), g(e, "date", str(i)), g(e, "time", str(i)), str(e.get("group", ""))] for i, e in enumerate(d["sessions"], 1)] or [["1"] + ["[%s]" % t["to_fill"]] * 3], [1, 3, 3, 2])
    w.h(t["roles"])
    w.p("%s: %s" % (t["role_lead"], k.values["researcher"]))
    w.p("%s: [%s]" % (t["role_notes"], t["to_fill"]))
    w.p("%s: %s" % (t["role_observes"], k.values["observed_by"]))
    w.h(t["before"])
    w.items(t["before_list"], True)
    w.save(folder / "1-plan.docx")
    # guide
    w = k.doc("f_guide")
    w.h(t["open"])
    w.items(k.lines("open_list"), True)
    w.h(t["warm"])
    w.p(t["warm_text"])
    for topic in d["topics"]:
        w.h("%s (%s)" % (g(topic, "title", t["s_quest"]), "%s %s" % (topic.get("minutes") or "[%s]" % t["to_fill"], t["minutes"].lower())))
        for e in topic.get("ask", []):
            w.p("%s  %s" % (e["id"], g(e, "text", e["id"])), bold=True)
            w.p("%s: %s" % (t["serves"], ", ".join(e.get("for", [])) or "[%s]" % t["to_fill"]), "Note")
            if e.get("probes"):
                w.p(t["probes"] + ":", "Note")
                w.items(e["probes"])
    if d["topics"]:
        w.p(t["neutral"], "Note")
    if d["tasks"]:
        w.h(t["tasks"])
        w.table([t["id"], t["text"], t["start"], t["done_when"], t["stop_when"], t["serves"]], [[e["id"]] + [g(e, x, e["id"]) for x in ("text", "start", "done_when", "stop_when")] + [", ".join(e.get("for", []))] for e in d["tasks"]], [2, 9, 4, 5, 5, 2])
    w.h(t["close"])
    w.items(k.lines("close_list"), True)
    w.save(folder / "2-guide.docx")
    # messages
    w = k.doc("f_messages")
    for i, m in enumerate(("invite", "confirm", "remind", "thanks", "no")):
        w.h(t["m_" + m], page=i > 0)
        for line in k.lines("t_" + m):
            w.p(line)
    w.save(folder / "3-messages.docx")
    # consent
    w = k.doc("f_consent", "")
    w.p("[%s]" % t["legal"], bold=True)
    ai = bool(d.get("ai_tool"))
    for part in ("what", "free", "data", "use", "who", "ai", "long", "rights"):
        w.h(t["c_" + part])
        w.p(k.say(t["c_ai_no"] if part == "ai" and not ai else t["c_%s_t" % part]))
    w.h(t["c_yes"], page=True)
    w.p(t["c_yes_note"], "Note")
    boxes = k.lines("c_boxes") + ([k.say(t["c_box_ai"])] if ai else [])
    w.table(["", t["yes"], t["no"]], [[b, "☐", "☐"] for b in boxes], [10, 1, 1])
    w.p(t["c_sign"] + ":\n\n______________________________________________")
    w.p(t["c_code"] + ": ____________")
    w.p("[%s]" % t["c_guard"], "Note")
    w.save(folder / "4-consent.docx")
    # cards
    if d["tasks"]:
        w = k.doc("f_cards", t["card_note"])
        for e in d["tasks"]:
            w.p(e["id"], "Note", page=True)
            w.p(g(e, "text", e["id"]), "Card")
            w.p(t["card_done"])
        w.save(folder / "5-task-cards.docx")
    # observers
    w = k.doc("f_observer", "")
    w.h(t["o_do"])
    w.items(t["o_do_list"])
    w.h(t["o_not"])
    w.items(t["o_not_list"])
    w.h(t["o_sheet"])
    w.table([t["time"], t["qid"], t["words"], t["kind"] + ": " + " / ".join(t["kinds"])], [["\n", "", "", ""]] * 8, [2, 3, 10, 4])
    w.h(t["o_after"])
    w.items(t["o_after_list"])
    w.save(folder / "6-observers.docx")
    # the study book
    places = [(e["id"] if d["groups"] else "") for e in d["groups"] for _ in range(int(e["people"]) if str(e.get("people", "")).isdigit() else 0)]
    planned = [str(e.get("group", "")) for e in d["sessions"]]
    count = min(max(len(places), len(d["sessions"]), 1), 200)
    first = {x: int(d.get(x) or 1) if str(d.get(x) or 1).isdigit() else 1 for x in ("first_participant", "first_evidence")}      # a later study of the same project counts on
    codes = ["P%02d" % i for i in range(first["first_participant"], first["first_participant"] + count)]
    ask = [("Q", q["id"], g(q, "text", q["id"]), "") for q in d["questions"]] + [("I", e["id"], g(e, "text", e["id"]), ", ".join(e.get("for", []))) for e in asks] + [("T", e["id"], g(e, "text", e["id"]), ", ".join(e.get("for", []))) for e in d["tasks"]]
    yn = [t["yes"], t["no"]]
    group_of = [(planned[i] if i < len(planned) and planned[i] else places[i] if i < len(places) and not any(planned) else "") for i in range(count)]
    people = [[c, group_of[i]] + [""] * 7 for i, c in enumerate(codes)]
    dates = d["sessions"] + [{}] * count
    sessions = [["SES-%02d" % (i + 1), c, str(i + 1), str(dates[i].get("date", "")), str(dates[i].get("time", "")), "", ""] for i, c in enumerate(codes)]
    heads = {"s_people": ["code", "group", "status", "consent", "consent_rec", "consent_quote", "consent_ai", "needs", "remark"], "sessions": ["sid", "code", "order", "date", "time", "status", "remark"],
             "s_notes": ["ev", "code", "sid", "time", "qid", "kind", "words", "led", "remark", "src"], "s_cover": ["code"] + ["=" + q["id"] for q in d["questions"]], "s_quest": ["id", "ask", "serves"],
             "s_debrief": ["code", "new", "against", "missing", "change"]}
    top = {s: [x[1:] if x.startswith("=") else t[x] for x in cols] for s, cols in heads.items()}
    for s, row in top.items():
        if len(set(row)) != len(row):
            raise Bad("two columns of the sheet %r have the same name after translation: %s" % (t[s], ", ".join(row)))
    titles = [sheet_name(t[s]) for s in ("s_read", *heads)]
    if len({x.casefold() for x in titles}) != len(titles) or not all(titles):
        raise Bad("two sheets have the same name after translation, or one has none")
    hidden = [["sheet", s, sheet_name(t[s])] for s in heads] + [["column", s + "." + x, h] for s, cols in heads.items() for x, h in zip(cols, top[s])] + [["word", "status.done", t["sess_list"][1]], ["word", "status.withdrawn", t["status_list"][3]], ["word", "yes", t["yes"]], ["word", "no", t["no"]], ["word", "kind.reading", t["kinds"][2]]]
    workbook(folder / "study-book.xlsx", [
        (t["s_read"], None, [["%s %s" % (d.get("id", ""), d.get("title", ""))]] + [[x] for x in t["r_lines"]], [110], {}, False),
        (t["s_people"], top["s_people"], people, [12, 8, 13, 11, 12, 12, 12, 26, 30], {2: t["status_list"], 3: yn, 4: yn, 5: yn, 6: yn}, False),
        (t["sessions"], top["sessions"], sessions, [10, 12, 8, 12, 9, 13, 40], {1: codes, 5: t["sess_list"]}, False),
        (t["s_notes"], top["s_notes"], [["EV-%03d" % i] + [""] * 8 + [str(d.get("id", ""))] for i in range(first["first_evidence"], first["first_evidence"] + 200)], [11, 12, 10, 10, 10, 11, 70, 10, 30, 11], {1: codes, 2: [x[0] for x in sessions], 4: [x[1] for x in ask], 5: t["kinds"], 7: yn}, False),
        (t["s_cover"], top["s_cover"], [[c] + [""] * len(d["questions"]) for c in codes], [8] + [10] * len(d["questions"]), {i: ["0", "1", "2"] for i in range(1, len(d["questions"]) + 1)}, False),
        (t["s_quest"], top["s_quest"], [[x[1], x[2], x[3]] for x in ask], [8, 90, 14], {}, False),
        (t["s_debrief"], top["s_debrief"], [[c, "", "", "", ""] for c in codes], [8, 40, 40, 40, 40], {}, False),
        ("_map", None, hidden, [10, 26, 30], {}, True)])
    workbook(apart / "contacts.xlsx", [(t["s_contacts"], [t["code"], t["name"], t["address"], t["found"], t["paid"], t["delete_on"]], [[c, "", "", "", "", ""] for c in codes], [8, 28, 34, 24, 12, 14], {4: yn}, False)])
    return sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())


def gaps(folder, word):
    """The [to fill] places in the Word files, by file. [name], [date] and the like are filled in when a message goes out."""
    out = {}
    for f in sorted(pathlib.Path(folder).glob("*.docx")):
        with zipfile.ZipFile(f) as z:
            words = re.findall(r'<w:highlight w:val="yellow"/></w:rPr><w:t xml:space="preserve">(.*?)</w:t>', z.read("word/document.xml").decode("utf-8"), re.S)
        out[f.name] = sorted({w for w in words if w.startswith("[" + escape(word))})
    return out


# --- during the study -----------------------------------------------------------------------------------------------------------
def status(path):
    book = read_book(path)
    if "_map" not in book:
        raise Bad("%s has no hidden sheet _map, so it is not a study book of this script" % path)
    names = {(r[0], r[1]): r[2] for r in book["_map"] if len(r) > 2}
    word = lambda x: names.get(("word", x), x).casefold()

    def rows(sheet):
        title = names.get(("sheet", sheet))
        if title not in book:
            raise Bad("the sheet %r is missing or was renamed" % title)
        head, *lines = book[title] or [[]]
        cols = {k[1].split(".", 1)[1]: v for k, v in names.items() if k[0] == "column" and k[1].startswith(sheet + ".")}
        lost = [v for v in cols.values() if v not in head]
        if lost:
            raise Bad("the sheet %r has no column %s" % (title, ", ".join(lost)))
        return [{k: (r[head.index(v)] if head.index(v) < len(r) else "") for k, v in cols.items()} for r in lines if any(r)]
    people = {p["code"]: p for p in rows("s_people") if p["code"]}
    notes = [n for n in rows("s_notes") if n["words"]]
    serves = {q["id"]: ([q["id"]] if q["id"].startswith("Q") else re.findall(r"Q\d+", q["serves"])) for q in rows("s_quest") if q["id"]}
    asked = [q for q in serves if q.startswith("Q")]
    cover = {c["code"]: c for c in rows("s_cover")}
    out = {"wrong": [], "groups": {}, "questions": {}}
    sessions = [s for s in rows("sessions") if s["sid"] and s["code"]]
    held = [s for s in sessions if s["status"].casefold() == word("status.done")]
    done = [c for c in people if any(s["code"] == c for s in held)]
    who_in = {}
    for s in sessions:
        who_in.setdefault(s["sid"], set()).add(s["code"])
        if s["code"] not in people:
            out["wrong"].append("%s: participant %r is not in the list" % (s["sid"], s["code"]))
    out["sessions"] = {"done": len({s["sid"] for s in held}), "planned": len(who_in)}
    ids = [n["ev"] for n in notes]
    for x in sorted({i for i in ids if i and ids.count(i) > 1}):
        out["wrong"].append("%s stands %d times in the notes" % (x, ids.count(x)))
    for n in notes:
        at = n["ev"] or "a note without ID"
        if n["code"] not in people:
            out["wrong"].append("%s: participant %r is not in the list" % (at, n["code"]))
        if n["sid"] and n["code"] not in who_in.get(n["sid"], set()):
            out["wrong"].append("%s: %s was not in session %s" % (at, n["code"], n["sid"]))
        if n["qid"] and n["qid"] not in serves:
            out["wrong"].append("%s: question %r does not exist" % (at, n["qid"]))
        if not n["qid"]:
            out.setdefault("without_question", []).append(at)
    for c in sorted({n["code"] for n in notes} & set(people)):
        p = people[c]
        if p["consent"].casefold() != word("yes"):
            out["wrong"].append("%s has notes, but consent is not marked as given" % c)
        if p["status"].casefold() == word("status.withdrawn"):
            out["wrong"].append("%s has withdrawn, but notes are still there: delete them" % c)
        if p["consent_ai"].casefold() == word("no"):
            out.setdefault("no_ai", []).append(c)
    usable = [c for c in done if people[c]["status"].casefold() != word("status.withdrawn")]
    for q in asked:
        level = {c: cover.get(c, {}).get("=" + q, "") for c in usable}
        spoke = {n["code"] for n in notes if q in serves.get(n["qid"], []) and n["code"] in usable and n["kind"].casefold() != word("kind.reading")}
        out["questions"][q] = {"told with a case": sorted(c for c, v in level.items() if v == "2"), "mentioned": sorted(c for c, v in level.items() if v == "1"), "not asked": sorted(c for c, v in level.items() if v == "0"),
                               "not judged": sorted(c for c, v in level.items() if v not in ("0", "1", "2")), "has notes": sorted(spoke)}
        for c in sorted(c for c, v in level.items() if v == "2" and c not in spoke):
            out["wrong"].append("%s, %s: marked as told with a case, but no note on it" % (c, q))
    groups = {}
    for c in people:
        groups.setdefault(people[c]["group"] or "no group", []).append(c)
    out["participants"] = {"done": len(usable), "planned": len(people)}
    out["groups"] = {k: {"planned": len(v), "done": len([c for c in v if c in usable])} for k, v in sorted(groups.items())}
    return out


def show(r):
    lines = ["sessions: %(done)d of %(planned)d done" % r["sessions"], "participants: %(done)d of %(planned)d, those who withdrew left out" % r["participants"]]
    lines += ["group %s: %d of %d participants" % (g, v["done"], v["planned"]) for g, v in r["groups"].items()]
    lines.append("for each question, in participants:")
    for q, v in r["questions"].items():
        lines.append("%s: %s" % (q, "; ".join("%s %d%s" % (k, len(c), " (%s)" % ", ".join(c) if c else "") for k, c in v.items())))
    if r.get("without_question"):
        lines.append("notes without a question, perhaps something nobody asked about: %s" % ", ".join(r["without_question"]))
    if r.get("no_ai"):
        lines.append("do not give the notes of these participants to an AI service: %s" % ", ".join(r["no_ai"]))
    lines += ["DOES NOT JOIN: " + x for x in r["wrong"]]
    lines.append("Counted, not understood: whether a question is answered is for people to say.")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    sub.add_parser("example")
    sub.add_parser("labels")
    p = sub.add_parser("make")
    p.add_argument("study")
    p.add_argument("folder")
    p = sub.add_parser("status")
    p.add_argument("book")
    p.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.do == "example":
            print(json.dumps({**EXAMPLE, "tasks": [TASK]}, indent=1, ensure_ascii=False))
        elif a.do == "labels":
            print(json.dumps(L, indent=1, ensure_ascii=False))
        elif a.do == "make":
            d, asks = load(a.study)
            files = make(d, asks, a.folder)
            print("Written to %s:\n  %s" % (a.folder, "\n  ".join(files)))
            for name, words in gaps(a.folder, d["labels"].get("to_fill", L["to_fill"])).items():
                if words:
                    print("Still open in %s: %s" % (name, " ".join(words)))
            print("The consent form has not been checked by a lawyer; its first line says so until somebody has.")
        else:
            r = status(a.book)
            print(json.dumps(r, indent=1, ensure_ascii=False) if a.json else show(r))
            return 1 if r["wrong"] else 0
    except (Bad, OSError, UnicodeDecodeError, zipfile.BadZipFile, KeyError, IndexError, ET.ParseError) as e:
        print("Not done: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
