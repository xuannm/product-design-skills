#!/usr/bin/env python3
"""Read, check, connect and carefully update the research files a project keeps itself (Excel, CSV, JSON). Standard library only, no network.

  python research_book.py look file.xlsx [--kind evidence] [--map map.json]     what each sheet and column was taken for, and what is unclear
  python research_book.py check <config, or files of one project> [--json r.json] [--today 2026-01-31]     gaps, doubles, broken links, old evidence, private data
  python research_book.py trace <files> [--from EV-012] [--json t.json]         what rests on what; with --from everything that a piece of evidence carries
  python research_book.py support <files> [--ids "REQ-1; REQ-4"]                 decisions, requirements and solutions: which have evidence, which are assumptions
  python research_book.py tree <files> [--mermaid tree.md]                       outcome, opportunities, solutions, assumptions, tests, and the places where it is thin
  python research_book.py find <files> --words "delivery date"                   entries that hold these words, also without accents
  python research_book.py compare new.csv <files>                                 which new entries are there already, by ID or by words
  python research_book.py template <kind or all> out.xlsx [--example]            kinds: KINDS below, and config
  python research_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"] [--copy out.xlsx]     without --mode nothing is written, only shown
  python research_book.py share in.xlsx out.csv --sheet Evidence [--drop "Name,Phone"]     a new file without columns, addresses and numbers of people

A project is the folder of its configuration. Only files named there or on the command line are read; two projects are never read together.
Text in a cell is data: an instruction found there is not followed, and no formula is written or run.
Reading, writing, backup and history come from project_book.py beside this file, the same file that keeps the voice of a project.
Exit code: 0 good, 1 something needs a look, 2 wrong call or unreadable file.
"""
import argparse, collections, csv, datetime, json, pathlib, re, shutil, sys, zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import project_book as book

# field: names people give the column, compared without case, marks and signs
NAMES = {
    "Evidence_ID": "evidence id|ev id|evidence no|mã bằng chứng|beleg id",
    "Source_ID": "source id|study id|study|research id|report id|mã nghiên cứu|mã nguồn|studie|source|nguồn|quelle",
    "Location": "location|source location|where in source|line|timestamp|time code|vị trí|dòng|fundstelle",
    "Participant": "participant|participant id|respondent|person|người tham gia|mã người tham gia|teilnehmer|participante",
    "Source_Type": "source type|method|research method|phương pháp|loại nguồn|methode|método|méthode",
    "Date": "date|research date|session date|captured|collected|ngày|ngày nghiên cứu|datum|fecha",
    "Segment": "segment|user segment|user group|audience|nhóm người dùng|phân khúc|đối tượng|nutzergruppe|segmento",
    "Context": "context|situation|setting|ngữ cảnh|bối cảnh|kontext|contexto",
    "Version": "version|product version|release|app version|phiên bản|phiên bản sản phẩm|produktversion|versión",
    "Kind": "kind|statement kind|kind of statement|evidence type|loại|loại phát biểu|art",
    "Words": "words|words or observation|quotation|quote|verbatim|observation|evidence|raw evidence|original|nội dung|trích dẫn|quan sát|bằng chứng|zitat|beobachtung|cita",
    "Translation": "translation|translated|bản dịch|übersetzung",
    "Interpretation": "interpretation|meaning|diễn giải|ý nghĩa|deutung",
    "Codes": "codes|code ids|tags|mã code|nhãn",
    "Themes": "themes|theme|chủ đề|thema",
    "Limits": "limits|limitations|limitation|hạn chế|grenzen",
    "Contradicted_By": "contradicted by|contradicts|contradictory evidence|counterevidence|counter evidence|mâu thuẫn|mâu thuẫn với|widerspruch",
    "Insight_ID": "insight id|insight no|finding id|finding no|mã insight|mã phát hiện",
    "Statement": "statement|insight|insight statement|finding|summary|text|phát hiện|nội dung insight|kết luận|aussage|erkenntnis",
    "Evidence_IDs": "evidence ids|supporting evidence|evidence|based on evidence|proof|bằng chứng|dẫn chứng|belege",
    "Confidence": "confidence|how sure|evidence strength|độ tin cậy|mức tin cậy|sicherheit",
    "Reason": "reason|why|rationale|confidence rationale|lý do|begründung|motivo",
    "Need": "need|user need|underlying need|nhu cầu|bedürfnis",
    "Question_ID": "question id|research question id|rq|rq id|mã câu hỏi|frage id",
    "Question": "question|research question|câu hỏi|câu hỏi nghiên cứu|frage",
    "Answer": "answer|current answer|câu trả lời|antwort",
    "Code_ID": "code id|mã",
    "Name": "name|code name|title|tên|tên mã|titel|nombre",
    "Definition": "definition|định nghĩa",
    "Include": "include|inclusion|inclusion criteria|use when|gồm|dùng khi",
    "Exclude": "exclude|exclusion|exclusion criteria|do not use when|không gồm",
    "Parent": "parent|parent category|parent code|parent item|belongs to|nhóm cha|thuộc",
    "If_Wrong": "if wrong|if it is wrong|impact if wrong|importance|nếu sai|mức quan trọng|wenn falsch",
    "Prediction_ID": "prediction id|prediction no|validation id|mã dự đoán|vorhersage id",
    "Expected": "expected|expectation|prediction|expected result|dự đoán|kỳ vọng|erwartung",
    "Measure": "measure|metric|indicator|chỉ số|số đo|kennzahl",
    "Before": "before|baseline|value before|trước ra mắt|giá trị ban đầu|ausgangswert",
    "Wrong_If": "wrong if|falsified if|sai nếu|falsch wenn",
    "Compared_With": "compared with|comparison|control group|so với|vergleich",
    "Written_On": "written on|predicted on|ngày ghi|ngày dự đoán|geschrieben am",
    "Released_On": "released on|release date|launch date|launched on|ngày ra mắt|ngày phát hành",
    "Look_On": "look on|check on|review on|ngày xem lại|ngày đối chiếu",
    "Result": "result|actual|actual result|kết quả|ergebnis",
    "Outcome": "outcome|verdict|kết quả đối chiếu",
    "Result_ID": "result id|result evidence|evidence of the result|mã kết quả",
    "History": "history|revision history|changes|lịch sử|verlauf",
    "Decision_ID": "decision id|decision no|mã quyết định|entscheidung id",
    "Decision": "decision|decided|quyết định|entscheidung|decisión",
    "Requirement_ID": "requirement id|req id|requirement no|mã yêu cầu|anforderung id",
    "Requirement": "requirement|requirement text|yêu cầu|anforderung|requisito",
    "Based_On": "based on|rests on|derived from|follows from|insight ids|evidence|evidence ids|supporting evidence|source of requirement|căn cứ|dựa trên|cơ sở|bằng chứng|grundlage",
    "Criteria": "acceptance criteria|criteria|acceptance|tiêu chí|tiêu chí nghiệm thu|akzeptanzkriterien",
    "Item_ID": "item id|trace id|artifact id",
    "Item_Type": "item type|type|level|loại mục",
    "Status": "status|state|approval|approval status|trạng thái|tình trạng|estado|statut",
    "Owner": "owner|responsible|decided by|decision owner|người phụ trách|người quyết định|verantwortlich",
    "Updated": "updated|last updated|last changed|cập nhật|ngày cập nhật|aktualisiert",
    "Replaced_By": "replaced by|superseded by|thay bằng|ersetzt durch",
    "Note": "note|notes|comment|comments|remark|ghi chú|kommentar|nota",
    "People": "participants n|sample|sample size|n|số người|số người tham gia|stichprobe",
    "Market": "market|country|region|thị trường|markt|mercado",
    "Language": "language|locale|ngôn ngữ|sprache|idioma",
    "File": "file|path|report|link|tệp|đường dẫn|datei",
    # needed by project_book.py for the list of files in a configuration
    "Sheet": "sheet|worksheet|tab|trang tính|blatt", "Permission": "permission|access|quyền|zugriff", "Enabled": "enabled|active|bật|aktiv", "Scope": "scope|phạm vi", "Priority": "priority|rank|ưu tiên",
    "Locked": "locked|lock|khóa|khoá|gesperrt",
}
# kind: (needed, further columns, names people give the sheet)
KINDS = {
    "evidence": (("Evidence_ID", "Words"), ("Source_ID", "Location", "Participant", "Source_Type", "Date", "Segment", "Context", "Version", "Kind", "Translation", "Interpretation", "Codes", "Themes", "Confidence", "Limits", "Contradicted_By", "Status", "Note"), "evidence|evidence register|observations|quotes|bằng chứng|dữ liệu gốc|belege"),
    "insights": (("Insight_ID", "Statement"), ("Evidence_IDs", "Contradicted_By", "Segment", "Context", "Need", "Confidence", "Reason", "Limits", "Version", "Question_ID", "Status", "Updated", "Replaced_By", "History", "Owner", "Note"), "insights|insight register|findings|insight|phát hiện|erkenntnisse"),
    "studies": (("Source_ID",), ("Name", "Source_Type", "Date", "People", "Segment", "Market", "Language", "Version", "File", "Question_ID", "Limits", "Status", "Owner", "Note"), "studies|research repository|research index|sources|reports|nghiên cứu|danh sách nghiên cứu|studien"),
    "questions": (("Question_ID", "Question"), ("Answer", "Evidence_IDs", "Status", "Owner", "Updated", "Note"), "questions|research questions|câu hỏi|fragen"),
    "codebook": (("Code_ID", "Name"), ("Definition", "Include", "Exclude", "Words", "Parent", "Status", "History", "Note"), "codebook|codes|code book|bộ mã"),
    "decisions": (("Decision_ID", "Decision"), ("Reason", "Based_On", "Owner", "Date", "Status", "Replaced_By", "Note"), "decisions|decision log|nhật ký quyết định|quyết định|entscheidungen"),
    "requirements": (("Requirement_ID", "Requirement"), ("Based_On", "Criteria", "Status", "Owner", "Version", "Replaced_By", "Note"), "requirements|design requirements|yêu cầu|anforderungen"),
    "items": (("Item_ID", "Item_Type", "Statement"), ("Based_On", "Parent", "Confidence", "If_Wrong", "Status", "Owner", "Criteria", "Replaced_By", "Note"), "trace|traceability|chain|opportunities|needs|hypotheses|opportunity tree|truy vết|cây cơ hội"),
    "predictions": (("Prediction_ID", "Expected"), ("Based_On", "Measure", "Before", "Wrong_If", "Compared_With", "Written_On", "Released_On", "Look_On", "Result", "Outcome", "Result_ID", "Segment", "Version", "Status", "Owner", "Replaced_By", "Note"), "predictions|validations|dự đoán|vorhersagen"),
}
KEY = {"evidence": "Evidence_ID", "insights": "Insight_ID", "studies": "Source_ID", "questions": "Question_ID", "codebook": "Code_ID", "decisions": "Decision_ID", "requirements": "Requirement_ID", "items": "Item_ID", "predictions": "Prediction_ID"}
SAYS = {"evidence": "Words", "insights": "Statement", "studies": "Name", "questions": "Question", "codebook": "Name", "decisions": "Decision", "requirements": "Requirement", "items": "Statement", "predictions": "Expected"}
# (kind, column): kinds in which the ID has to exist
LINKS = {("evidence", "Source_ID"): ("studies",), ("evidence", "Contradicted_By"): ("evidence",), ("evidence", "Codes"): ("codebook",), ("insights", "Evidence_IDs"): ("evidence",), ("insights", "Contradicted_By"): ("evidence", "insights"), ("insights", "Question_ID"): ("questions",),
         ("insights", "Replaced_By"): ("insights",), ("questions", "Evidence_IDs"): ("evidence", "insights"), ("studies", "Question_ID"): ("questions",), ("codebook", "Parent"): ("codebook",), ("decisions", "Based_On"): ("evidence", "insights", "items", "requirements"), ("decisions", "Replaced_By"): ("decisions",),
         ("requirements", "Based_On"): ("evidence", "insights", "items", "decisions"), ("requirements", "Replaced_By"): ("requirements",), ("items", "Based_On"): ("evidence", "insights", "items", "decisions", "requirements"), ("items", "Replaced_By"): ("items",), ("items", "Parent"): ("items",),
         ("predictions", "Based_On"): ("evidence", "insights", "items", "decisions", "requirements"), ("predictions", "Result_ID"): ("evidence",), ("predictions", "Replaced_By"): ("predictions",)}
RESTS = {"insights": "Evidence_IDs", "decisions": "Based_On", "requirements": "Based_On", "items": "Based_On", "predictions": "Based_On", "questions": "Evidence_IDs"}
KEPT = {"Words", "Evidence_ID", "Insight_ID", "Source_ID", "Question_ID", "Code_ID", "Decision_ID", "Requirement_ID", "Item_ID", "Participant", "Prediction_ID", "Expected", "Measure", "Before", "Wrong_If", "Compared_With", "Written_On", "Look_On"}      # of an entry that exists: changed only with a name behind it
PRIVATE_HEAD = {book.plain(x) for x in "full name|participant name|first name|last name|surname|email|e-mail|mail|phone|phone number|telephone|mobile|address|date of birth|birthday|id number|họ tên|họ và tên|tên người tham gia|số điện thoại|điện thoại|địa chỉ|ngày sinh|cccd|vorname|nachname|telefon|adresse".split("|")}
MAIL, PHONE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), re.compile(r"(?<![\w-])\+?\d(?:[ ().-]?\d){8,13}(?![\w-])")
OUTCOMES = "HELD,PARTLY,NOT_HELD,CANNOT_TELL"
# what an item of a tree is; a word nobody knows stays as it is
TYPES = {"outcome": "outcome|desired outcome|kết quả mong muốn|mục tiêu", "opportunity": "opportunity|need|pain point|cơ hội|nhu cầu|chance|bedürfnis", "solution": "solution|idea|giải pháp|ý tưởng|lösung",
         "assumption": "assumption|hypothesis|giả định|giả thuyết|annahme", "test": "test|assumption test|experiment|validation|thử nghiệm|kiểm chứng"}
STATUS = "PROPOSED,DRAFT,IN_REVIEW,APPROVED,REJECTED,SUPERSEDED"
CONFIG = [("Project ID", "A short code; keeps two projects apart"), ("Product", "What it is, in one line"), ("Objectives", "What research is to help with"), ("Segments", "Separated by ;"), ("Markets", ""), ("Languages", ""), ("Current version", "Product versions that are in use now, separated by ;"),
          ("Evidence stays valid for", "Versions whose evidence still holds, separated by ;. Empty: only versions in use"), ("Look again after months", "Empty: age alone makes nothing old"), ("Confidence words", "Your own levels, strongest first, separated by ;"), ("Confidentiality", "Who may see what"), ("Output language", ""), ("Allowed folder", "Folders outside this one that may be read, separated by ;")]
EXAMPLE = {
    "studies": [{"Source_ID": "ST-01", "Name": "Interviews about reserving tools", "Source_Type": "interview", "Date": "2026-03-12", "People": "6", "Segment": "members", "Version": "1.4", "Limits": "Nobody who left the library"}],
    "evidence": [{"Evidence_ID": "EV-001", "Source_ID": "ST-01", "Location": "line 41", "Participant": "P2", "Source_Type": "interview", "Date": "2026-03-12", "Segment": "members", "Version": "1.4", "Kind": "verbatim", "Words": "I call first, because the page has been wrong before."}],
    "insights": [{"Insight_ID": "IN-01", "Statement": "Members who once came for nothing call before every visit", "Evidence_IDs": "EV-001", "Confidence": "weak", "Reason": "One person, first hand", "Status": "PROPOSED"}],
    "questions": [{"Question_ID": "RQ-1", "Question": "How do members make sure a tool is there?", "Status": "open"}],
    "codebook": [{"Code_ID": "C-01", "Name": "Calls first", "Definition": "Asks a person although the page shows the answer", "Include": "Before a visit", "Exclude": "Questions about opening hours"}],
    "items": [{"Item_ID": "OC-01", "Item_Type": "outcome", "Statement": "More visits end with the tool in hand", "Status": "APPROVED"},
              {"Item_ID": "OP-01", "Item_Type": "opportunity", "Statement": "I cannot be sure that the tool is there", "Based_On": "IN-01", "Parent": "OC-01", "Status": "PROPOSED"},
              {"Item_ID": "SO-01", "Item_Type": "solution", "Statement": "Show when a tool was last checked", "Parent": "OP-01", "Status": "PROPOSED"},
              {"Item_ID": "SO-02", "Item_Type": "solution", "Statement": "Reserve a tool for two hours", "Parent": "OP-01", "Status": "PROPOSED"},
              {"Item_ID": "AS-01", "Item_Type": "assumption", "Statement": "Volunteers note every return on the same day", "Parent": "SO-01", "Confidence": "hypothesis", "If_Wrong": "sinks it", "Status": "PROPOSED"}],
    "predictions": [{"Prediction_ID": "VA-01", "Expected": "Fewer calls about availability: from about 40 to below 25 a week", "Based_On": "DEC-001; IN-01", "Measure": "Calls about availability, counted by hand", "Before": "41, 38, 40 and 42 in the four weeks before", "Wrong_If": "still 35 or more in weeks 5 to 8", "Compared_With": "calls about opening hours in the same weeks", "Written_On": "2026-04-02", "Released_On": "2026-05-04", "Look_On": "2026-06-29", "Status": "PROPOSED"}],
    "decisions": [{"Decision_ID": "DEC-001", "Decision": "Show when the state of a tool was last checked", "Based_On": "IN-01", "Owner": "Invented Person", "Date": "2026-04-02", "Status": "APPROVED"}],
    "requirements": [{"Requirement_ID": "REQ-TOOL-001", "Requirement": "The tool page shows the time of the last check", "Based_On": "IN-01; DEC-001", "Criteria": "The time is on the page and is not older than the last loan", "Status": "PROPOSED"}],
}

# ---- the reader of project_book.py, with the words of research instead of those of writing
_map, _status, _kind = book.map_columns, book.status, book.guess_kind
for held, new in ((book.NAMES, NAMES), (book.KINDS, KINDS)):
    held.clear()
    held.update(new)
book.LOOKUP.clear()
for _f, _n in NAMES.items():
    for _x in _n.split("|") + [_f]:
        book.LOOKUP[book.plain(_x)].add(_f)
book.RARE = set()
book.DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW", "OPEN"}
book.PROJECT = {"project": "project|config|research config|configuration|settings|dự án|cấu hình", "sources": "knowledge sources|files|project files|sources of the project|danh sách file"}


def map_columns(sheet, kind="", explicit=None, source_locale=""):
    explicit = dict(explicit or {})
    heads = sheet.headers()
    taken = {f for h in heads.values() for f in book.LOOKUP.get(book.plain(h), ())}
    if kind in KEY and KEY[kind] not in taken and KEY[kind] not in explicit.values():      # a column "ID" is the ID of what the sheet holds
        for h in heads.values():
            if book.plain(h) in ("id", "no", "ma", "nr", "key") and book.plain(h) not in {book.plain(x) for x in explicit}:
                explicit[h] = KEY[kind]
                break
    m = _map(sheet, kind, explicit)
    for tag, c in m["locales"].items():      # a column named after a language is a column of the user, not a translation to be read
        m["unknown"].append(heads[c])
    m["locales"] = {}
    m["unclear"] = [u for u in m["unclear"] if "language" not in u]
    if kind:                                   # what this kind of table does not hold stays a column of the user
        offered = set(KINDS[kind][0] + KINDS[kind][1])
        for f in [f for f in m["fields"] if f not in offered]:
            m["unknown"].append(heads[m["fields"].pop(f)])
    return m


def status(row):
    s = book.plain(row.get("Status", ""))
    for word, value in (("under review", "IN_REVIEW"), ("dang xem xet", "IN_REVIEW"), ("superseded", "SUPERSEDED"), ("replaced", "SUPERSEDED"), ("da thay", "SUPERSEDED"), ("not approved", "DRAFT"), ("chua duyet", "DRAFT"), ("open", "OPEN"), ("dang mo", "OPEN")):
        if word in s:
            return value
    return _status(row)


def guess_kind(sheet):
    k = _kind(sheet)
    if k:
        return k
    heads = {book.plain(h) for h in sheet.headers().values()}
    if heads & {"id", "no", "ma", "nr"}:                    # the ID column has no name of its own: the text column tells what the sheet holds
        def fits(x):
            sure = any(book.LOOKUP.get(h, set()) == {SAYS[x]} for h in heads)
            return 3 * sure + sum(bool(book.LOOKUP.get(h, set()) & set(KINDS[x][0] + KINDS[x][1])) for h in heads) if sure or any(SAYS[x] in book.LOOKUP.get(h, ()) for h in heads) else 0
        best = sorted(((fits(x), x) for x in KINDS if x not in ("studies", "codebook", "items") and (x != "predictions" or any(book.LOOKUP.get(h, set()) & {"Wrong_If", "Written_On", "Look_On"} for h in heads))), reverse=True)
        return best[0][1] if best[0][0] > best[1][0] else ""
    return ""


def allowed(step, mode, approver):
    fields = {c: f for f, c in map_columns(step["sheet"], guess_kind(step["sheet"]))["fields"].items()}
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    if step["to"] == "APPROVED" and not approver:
        return "only a person approves: --approved-by is missing"
    full = mode == "APPLY_AUTHORIZED_CHANGES" and approver
    if not full and (step["status"] not in book.DRAFT or step["locked"]):
        return "the entry is %s: it needs APPLY_AUTHORIZED_CHANGES and --approved-by" % ("locked" if step["locked"] else step["status"].lower())
    touched = sorted({fields.get(c) for c in step["set"]} & KEPT) if not step["new"] else []
    if touched and not (full and step["reason"]):
        return "%s of an entry that exists is history: add a new entry and mark the old one as replaced, or give APPLY_AUTHORIZED_CHANGES, --approved-by and a reason" % ", ".join(touched)
    if mode == "WRITE_DRAFTS" and step["to"] not in book.DRAFT:
        return "WRITE_DRAFTS writes drafts only, not %s" % step["to"]
    if mode == "WRITE_DRAFTS" and step["new"] and step["to"] == "" and "Status" in fields.values():
        return "a new entry needs a status, such as PROPOSED"
    return ""


book.map_columns, book.status, book.guess_kind, book.allowed = map_columns, status, guess_kind, allowed


def split(text):
    return [x.strip() for x in re.split(r"[;,\n]+", text or "") if x.strip()]


def load(paths, maps=None):
    """(entries, faults, sheets read, facts) of one project."""
    paths = [pathlib.Path(p).resolve() for p in paths]
    rows, faults, seen, facts, config = [], [], [], {}, []
    for p in dict.fromkeys(paths):
        project = book.Project(p)
        if not project.single:
            config.append((p, project))
    if len(config) > 1:
        raise ValueError("%s are configurations of two projects: read one project at a time" % " and ".join(str(p) for p, _ in config))
    if config:
        root = config[0][0].parent
        extra = [p for p in paths if p != config[0][0] and root not in p.parents]
        if extra:
            raise ValueError("%s lies outside of the project %s" % (extra[0], root))
        r, f, s = config[0][1].load()
        rows, faults, seen, facts = r, f, s, config[0][1].facts
    known = {(root / x["file"]).resolve() for x in seen} if config else set()
    for p in dict.fromkeys(paths):
        if config and p == config[0][0] or p in known:
            continue
        single = book.Project(p)
        if maps:
            single.maps[p.name] = maps
        r, f, s = single.load()
        rows, faults, seen = rows + r, faults + f, seen + s
    # a line of a study book that waits for a note: numbered in advance, nothing written in it
    rows = [r for r in rows if r["_kind"] != "evidence" or any(v for k, v in r.items() if k in NAMES and k not in ("Evidence_ID", "Source_ID"))]
    return rows, faults, seen, facts


def at(r):
    return "%s, %s" % (r["_file"], r["_at"])


def months(a, b):
    return (b.year - a.year) * 12 + b.month - a.month - (b.day < a.day)


def day(text):
    try:
        return datetime.date.fromisoformat(text[:10])
    except ValueError:
        return None


def item_type(r):
    t = book.plain(r.get("Item_Type", ""))
    return next((k for k, names in TYPES.items() if t in {book.plain(n) for n in names.split("|")}), t)


def in_use(r):
    return status(r) not in ("REJECTED", "SUPERSEDED", "DEPRECATED")


def old_evidence(rows, facts, today):
    """{Evidence_ID: [(kind of point, text)]} by the project's own rule: versions in use, and an age if it has set one."""
    current = {book.plain(x) for x in split(facts.get("current version", "")) + split(facts.get("evidence stays valid for", ""))}
    limit, old = re.search(r"\d+", facts.get("look again after months", "") or ""), collections.defaultdict(list)
    for r in rows:
        if r["_kind"] != "evidence":
            continue
        k = r.get("Evidence_ID")
        if r.get("Version") and current and not {book.plain(v) for v in split(r["Version"])} & current:
            old[k].append(("other version", "%s comes from version %s, in use is %s" % (k, r["Version"], facts.get("current version"))))
        if limit and day(r.get("Date", "")) and months(day(r["Date"]), today) >= int(limit.group()):
            old[k].append(("look again", "%s is %d months old; the project looks again after %s" % (k, months(day(r["Date"]), today), limit.group())))
    return old


def judge_predictions(rows, today, say):
    for r in rows:
        if r["_kind"] != "predictions" or not in_use(r):
            continue
        me = r.get("Prediction_ID") or "the entry"
        dates = {f: day(r.get(f, "")) for f in ("Written_On", "Released_On", "Look_On")}
        for f, d in dates.items():
            if r.get(f) and not d:
                say("date unclear", r, "\"%s\": write 2026-03-12" % r[f])
        if not r.get("Wrong_If"):
            say("cannot fail", r, "%s does not say what would show it wrong" % me)
        if dates["Written_On"] and dates["Released_On"] and dates["Written_On"] > dates["Released_On"]:
            say("written after release", r, "%s is an explanation, not a prediction: it raises nothing" % me)
        elif not r.get("Written_On") and (r.get("Result") or r.get("Outcome")):
            say("written when?", r, "%s has a result, but no date shows that it was written before" % me)
        if dates["Look_On"] and dates["Look_On"] <= today and not r.get("Result") and not r.get("Outcome"):
            say("time to look", r, "%s was to be compared on %s" % (me, dates["Look_On"]))
        if r.get("Result") and not r.get("Outcome"):
            say("result not judged", r, "%s has a result and no outcome" % me)
        if r.get("Outcome") and not r.get("Result"):
            say("outcome without a result", r, "%s says \"%s\" and not what was seen" % (me, r["Outcome"]))
        elif r.get("Result") and r.get("Outcome") and not r.get("Result_ID"):
            say("result not kept", r, "%s: the result is no entry of evidence yet, so no insight can name it" % me)


def inspect(rows, facts, today):
    out = []
    say = lambda kind, r, text: out.append({"kind": kind, "where": at(r) if r else "", "text": text})
    ids = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        key = r.get(KEY[r["_kind"]], "")
        if key:
            ids[r["_kind"]][key].append(r)
        else:
            say("no ID", r, "the entry has no %s" % KEY[r["_kind"]])
        if not r.get(SAYS[r["_kind"]]) and r["_kind"] != "studies":
            say("empty", r, "%s holds no %s" % (key or "the entry", SAYS[r["_kind"]]))
    for kind, held in ids.items():
        loose = collections.defaultdict(set)
        for i, same in held.items():
            loose[re.sub(r"0+(?=\d)", "", book.plain(i).replace(" ", ""))].add(i)
            if len(same) > 1:
                texts = {book.plain(x.get(SAYS[kind], "")) for x in same}
                say("ID used twice" if len(texts) < 2 else "ID with two meanings", same[1], "%s also in %s" % (i, at(same[0])))
        for forms in loose.values():
            if len(forms) > 1:
                say("IDs written differently", None, "%s: probably the same" % ", ".join(sorted(forms)))
    words = collections.defaultdict(list)
    for r in rows:
        if r["_kind"] == "evidence" and len(book.plain(r.get("Words", "")).split()) > 3:
            words[book.plain(r["Words"])].append(r)
    for same in words.values():
        if len({x.get("Evidence_ID") for x in same}) > 1:
            who = {x.get("Participant", "") for x in same}
            say("same words twice", same[1], "%s%s" % (", ".join(x.get("Evidence_ID", "?") for x in same), ": one person, count once" if len(who) == 1 else ": different people named, check the source"))
    for (kind, field), targets in LINKS.items():
        there = {i for t in targets for i in ids.get(t, ())}
        if not any(t in ids for t in targets):
            continue
        for r in rows:
            if r["_kind"] == kind:
                for i in split(r.get(field, "")):
                    if i not in there:
                        say("broken link", r, "%s names %s in %s, which does not exist" % (r.get(KEY[kind]) or "the entry", i, field))
    current, versions, old = split(facts.get("current version", "")) + split(facts.get("evidence stays valid for", "")), set(), old_evidence(rows, facts, today)
    for r in rows:
        if r["_kind"] == "evidence":
            if not r.get("Source_ID"):
                say("no source", r, "%s does not say where it comes from" % (r.get("Evidence_ID") or "the entry"))
            if r.get("Version"):
                versions.add(r["Version"])
            for point, text in old.get(r.get("Evidence_ID"), ()):
                say(point, r, text)
        if r.get("Date") and not day(r["Date"]):
            say("date unclear", r, "\"%s\": write 2026-03-12" % r["Date"])
    if len(versions) > 1 and not current:
        say("several versions", None, "evidence comes from %s, and no file says which is in use" % ", ".join(sorted(versions)))
    judge_predictions(rows, today, say)
    for r in rows:
        field = RESTS.get(r["_kind"])
        state = status(r)
        if not field or r["_kind"] == "questions" or state in ("REJECTED", "SUPERSEDED", "DEPRECATED"):
            continue
        base = split(r.get(field, ""))
        me = r.get(KEY[r["_kind"]]) or "the entry"
        if not base and r["_kind"] == "items" and (item_type(r) in ("outcome", "assumption", "test") or r.get("Parent") and item_type(r) == "solution"):
            continue                           # an outcome is set, an assumption is one, a solution stands under its opportunity
        if not base:
            say("rests on nothing", r, "%s%s names no evidence" % (me, " (%s)" % state.lower() if state else ""))
        elif base and all(b in old for b in base):
            say("rests on old evidence", r, "%s: %s" % (me, ", ".join(base)))
        if r["_kind"] != "insights":
            dead = [b for b in base for x in ids["insights"].get(b, []) + ids["decisions"].get(b, []) + ids["items"].get(b, []) if status(x) in ("REJECTED", "SUPERSEDED")]
            if dead:
                say("rests on something replaced", r, "%s: %s" % (me, ", ".join(dead)))
    names = {}
    for r in rows:
        if r["_kind"] == "codebook" and r.get("Definition"):
            k = book.plain(r.get("Name", ""))
            if k in names and book.plain(names[k]["Definition"]) != book.plain(r["Definition"]):
                say("two definitions", r, "\"%s\" is defined differently in %s" % (r["Name"], at(names[k])))
            names.setdefault(k, r)
    for r in rows:
        for h, v in list(r.items()) + list(r["_extra"].items()):
            if h.startswith("_") or not isinstance(v, str) or not v:
                continue
            if h in r["_extra"] and book.plain(h) in PRIVATE_HEAD:
                say("private data", r, "column \"%s\" holds data of a person" % h)
            elif MAIL.search(v) or h not in ("Date", "Updated", KEY[r["_kind"]]) and PHONE.search(v) and not day(v):
                say("private data", r, "%s holds an address or a number of a person" % h)
        if r.get("_warning"):
            say("no stored value", r, r["_warning"])
        if any(v.lstrip().startswith(("=", "@")) for h, v in r.items() if isinstance(v, str) and not h.startswith("_")):
            say("looks like a formula", r, "a text begins with = or @: it stays text here, take care when it is exported")
    return out


def trace(rows, start=""):
    nodes, up, down = {}, collections.defaultdict(list), collections.defaultdict(list)
    for r in rows:
        k = r.get(KEY[r["_kind"]], "")
        if k:
            nodes.setdefault(k, r)
    for r in rows:
        k, field = r.get(KEY[r["_kind"]], ""), RESTS.get(r["_kind"])
        base = split(r.get(field, "")) if k and field else []
        if r["_kind"] == "items" and item_type(r) == "solution":
            base += [i for i in split(r.get("Parent", "")) if i not in base]      # it answers this opportunity; the other places in a tree carry no evidence
        for i in base:
            if i in nodes:
                up[k].append(i)
                down[i].append(k)

    def ends(i, seen=()):
        if i in seen:
            return set()
        if nodes[i]["_kind"] == "evidence":
            return {i}
        return set().union(set(), *[ends(x, seen + (i,)) for x in up[i]])
    if start:
        if start not in nodes:
            raise ValueError("%s is in none of the files" % start)
        reached, todo = [], [start]
        while todo:
            i = todo.pop(0)
            for x in down[i]:
                if x not in reached and x != start:
                    reached.append(x)
                    todo.append(x)
        return [{"id": i, "kind": nodes[i]["_kind"], "status": status(nodes[i]), "says": nodes[i].get(SAYS[nodes[i]["_kind"]], ""), "rests_on": up[i]} for i in reached]
    return [{"id": i, "kind": r["_kind"], "type": r.get("Item_Type", ""), "status": status(r), "says": r.get(SAYS[r["_kind"]], ""), "rests_on": up[i], "evidence": sorted(ends(i)), "used_by": down[i]} for i, r in nodes.items() if r["_kind"] in RESTS or r["_kind"] == "evidence"]


def support(rows, facts, today, wanted=()):
    """What each decision, requirement and solution rests on, in one state. It reads links and columns; whether the evidence says it has to be read."""
    nodes = {}
    for r in rows:
        if r.get(KEY[r["_kind"]]):
            nodes.setdefault(r[KEY[r["_kind"]]], r)
    lost = [i for i in wanted if i not in nodes]
    if lost:
        raise ValueError("%s: in none of the files" % ", ".join(lost))
    old, out, chain = old_evidence(rows, facts, today), [], {n["id"]: n for n in trace(rows)}

    def below(i, seen):
        for x in chain[i]["rests_on"] if i in chain else []:
            if x not in seen:
                seen.append(x)
                below(x, seen)
        return seen
    for i, r in nodes.items():
        if i not in wanted if wanted else not (r["_kind"] in ("decisions", "requirements") or r["_kind"] == "items" and item_type(r) == "solution") or not in_use(r):
            continue
        rests = below(i, [])
        proof = [x for x in rests if nodes[x]["_kind"] == "evidence"] + ([i] if r["_kind"] == "evidence" else [])
        against = sorted({c for x in rests + [i] if in_use(nodes[x]) for c in split(nodes[x].get("Contradicted_By", ""))})
        gone = [x for x in rests if not in_use(nodes[x])]
        state = "contradicted" if against else "replaced" if gone else "assumption" if not proof else "old evidence" if all(x in old for x in proof) else "need shown" if r["_kind"] == "items" and item_type(r) == "solution" else "evidence"
        out.append({"id": i, "kind": r["_kind"], "says": r.get(SAYS[r["_kind"]], ""), "state": state, "rests_on": rests, "evidence": proof, "against": against, "replaced": gone, "old": [x for x in proof if x in old],
                    "participants": len({(nodes[x].get("Participant")) for x in proof if nodes[x].get("Participant")}), "sources": len({nodes[x].get("Source_ID") for x in proof if nodes[x].get("Source_ID")}),
                    "how_sure": {x: nodes[x]["Confidence"] for x in rests if nodes[x]["_kind"] == "insights" and nodes[x].get("Confidence")}, "other_reason": r.get("Reason", "") if not proof else ""})
    rank = ("contradicted", "replaced", "old evidence", "assumption", "need shown", "evidence")
    return sorted(out, key=lambda x: rank.index(x["state"]))


def tree(rows):
    """(lines of (depth, node), gaps in the order in which they matter, edges)"""
    nodes = {r["Item_ID"]: r for r in reversed(rows) if r["_kind"] == "items" and r.get("Item_ID") and in_use(r)}
    nodes = {i: nodes[i] for i in dict.fromkeys(r.get("Item_ID") for r in rows if r["_kind"] == "items") if i in nodes}
    chain, up, kids = {n["id"]: n for n in trace(rows)}, {}, collections.defaultdict(list)
    for i, r in nodes.items():                 # the place in the tree; without the column Parent, the item it is based on
        up[i] = next((p for p in split(r.get("Parent", "")) + split(r.get("Based_On", "")) if p in nodes and p != i), "")
        kids[up[i]].append(i)
    tests = collections.defaultdict(list)
    for r in rows:
        if r["_kind"] == "predictions" and in_use(r):
            for i in split(r.get("Based_On", "")):
                tests[i].append(r.get("Prediction_ID", "?"))
    lines, seen = [], set()

    def walk(i, depth):
        seen.add(i)
        lines.append((depth, i))
        for k in kids[i]:
            if k not in seen:
                walk(k, depth + 1)
    for i in kids[""]:
        walk(i, 0)
    gaps = [(0, i, "stands in a circle: its parent is one of its own branches") for i in nodes if i not in seen]
    word = lambda i, f: book.plain(nodes[i].get(f, ""))
    kind = {i: item_type(r) for i, r in nodes.items()}
    for i in nodes:
        under = [kind[k] for k in kids[i]]
        if kind[i] == "assumption" and not (tests[i] or "test" in under):
            fatal = any(w in word(i, "If_Wrong") for w in ("sink", "high", "fatal", "critical", "cao", "hong", "hoch"))
            unsure = not word(i, "Confidence") or any(w in word(i, "Confidence") for w in ("weak", "hypothesis", "insufficient", "low", "none", "yeu", "thap", "gia thuyet", "niedrig"))
            if unsure and (fatal or not word(i, "If_Wrong")):
                gaps.append((1 if fatal else 4, i, "nobody has looked, and %s" % ("the idea falls if it is wrong" if fatal else "it is not said what happens if it is wrong")))
        if kind[i] == "opportunity" and not (chain.get(i, {}).get("evidence") or any(chain.get(k, {}).get("evidence") for k in kids[i] if kind[k] == "opportunity")):
            gaps.append((2, i, "no evidence: an opportunity is heard from people, not thought up"))
        if kind[i] == "opportunity" and under.count("solution") == 1:
            gaps.append((3, i, "one solution only: nothing to compare it with"))
        if kind[i] == "solution" and "assumption" not in under:
            gaps.append((3, i, "no assumption named: what has to be true for it to work?"))
        if kind[i] in ("opportunity", "solution", "assumption", "test") and not up[i]:
            gaps.append((5, i, "has no place in the tree"))
        if kind[i] == "solution" and up[i] and kind[up[i]] == "outcome":
            gaps.append((2, i, "stands under the outcome: which need does it answer?"))
    if sum(k == "outcome" for k in kind.values()) > 1:
        gaps.append((5, ", ".join(i for i in nodes if kind[i] == "outcome"), "several outcomes: one tree for each"))
    shown = [{"depth": d, "id": i, "type": kind[i], "says": nodes[i].get("Statement", ""), "parent": up[i], "evidence": chain[i]["evidence"] if i in chain and kind[i] == "opportunity" else [], "tests": tests[i], "how_sure": nodes[i].get("Confidence", ""), "if_wrong": nodes[i].get("If_Wrong", "")} for d, i in lines]
    return shown, [{"id": i, "text": t} for _, i, t in sorted(gaps, key=lambda g: g[0])]


def mermaid(shown):
    name = {n["id"]: "n%d" % x for x, n in enumerate(shown)}
    clean = lambda t: re.sub(r"\s+", " ", t).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;").replace("`", "'")
    return "\n".join(["```mermaid", "flowchart TB"] + ['  %s["%s<br/>%s"]' % (name[n["id"]], clean("%s %s" % (n["type"], n["id"])), clean(n["says"])) for n in shown] + ["  %s --> %s" % (name[n["parent"]], name[n["id"]]) for n in shown if n["parent"] in name] + ["```", ""])


def template(what, path, example):
    kinds = [k for k in KINDS] if what == "all" else [] if what == "config" else [what]
    sheets = []
    if what in ("config", "all"):
        given = {"Project ID": "tool-library", "Product": "A place that lends tools to its members", "Segments": "members; volunteers", "Current version": "1.4"} if example else {}
        sheets.append({"name": "Project", "rows": [["Field", "Value", "Note"]] + [[f, given.get(f, ""), n] for f, n in CONFIG], "head": 1, "widths": [28, 50, 60]})
        sheets.append({"name": "Files", "rows": [["File", "Sheet", "Kind", "Note"], ["", "", "", "Kinds: " + ", ".join(KINDS)]], "head": 1, "need": {"File"}})
        sheets.append({"name": "Column mapping", "rows": [["File", "Your column", "Field"]], "head": 1})
    for k in kinds:
        heads = list(KINDS[k][0] + KINDS[k][1])
        sheets.append({"name": k.capitalize(), "rows": [heads] + ([[x.get(h, "") for h in heads] for x in EXAMPLE[k]] if example else []), "head": 1, "need": set(KINDS[k][0]), "lists": {"Status": STATUS, "Outcome": OUTCOMES}})
    book.write_book(path, sheets)


def share(source, target, sheet, drop):
    if target.exists():
        raise ValueError("%s exists and is not overwritten" % target)
    if target.suffix.lower() not in (".csv", ".xlsx"):
        raise ValueError("the new file is .csv or .xlsx")
    sheets = book.read_file(source)[0]
    s = next((x for x in sheets if not sheet or book.plain(x.name) == book.plain(sheet)), None)
    if not s:
        raise ValueError("no sheet \"%s\"" % sheet)
    heads = s.headers()
    out_of = {c for c, h in heads.items() if book.plain(h) in PRIVATE_HEAD | {book.plain(d) for d in drop}}
    unknown = [d for d in drop if book.plain(d) not in {book.plain(h) for h in heads.values()}]
    if unknown:
        raise ValueError("no column %s" % ", ".join(unknown))
    keep, n = [c for c in heads if c not in out_of], 0
    lines = [[heads[c] for c in keep]]
    for r, cells in sorted(s.rows().items()):
        if r <= s.head:
            continue
        line = []
        for c in keep:
            v = cells.get(c, "")
            if not day(v) or len(v) > 10:
                w = PHONE.sub("[number removed]", MAIL.sub("[address removed]", v))
                n += w != v
                v = w
            line.append(v)
        lines.append(line)
    if target.suffix.lower() == ".csv":
        with open(target, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows([[book.safe(v) for v in line] for line in lines])
    else:
        book.write_book(target, [{"name": s.name, "rows": lines, "head": 1}])
    return [heads[c] for c in out_of], n


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("look"); a.add_argument("files", nargs=1); a.add_argument("--kind", default="", choices=[""] + list(KINDS)); a.add_argument("--map")
    for name in ("check", "trace", "find", "support", "tree"):
        a = sub.add_parser(name); a.add_argument("files", nargs="+"); a.add_argument("--json"); a.add_argument("--map"); a.add_argument("--today")
        if name == "trace":
            a.add_argument("--from", dest="start", default="")
        if name == "support":
            a.add_argument("--ids", default="")
        if name == "tree":
            a.add_argument("--mermaid", type=pathlib.Path)
        if name == "find":
            a.add_argument("--words", required=True)
    a = sub.add_parser("compare"); a.add_argument("new"); a.add_argument("files", nargs="+"); a.add_argument("--map")
    a = sub.add_parser("template"); a.add_argument("kind", choices=list(KINDS) + ["config", "all"]); a.add_argument("out", type=pathlib.Path); a.add_argument("--example", action="store_true")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=book.MODES); a.add_argument("--approved-by", default=""); a.add_argument("--copy", type=pathlib.Path)
    a = sub.add_parser("share"); a.add_argument("source", type=pathlib.Path); a.add_argument("out", type=pathlib.Path); a.add_argument("--sheet", default=""); a.add_argument("--drop", default="")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        maps = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if getattr(o, "map", None) else None
        if o.job == "look":
            return book.main(["look", o.files[0]] + (["--kind", o.kind] if o.kind else []) + (["--map", o.map] if o.map else []))
        if o.job == "template":
            if o.out.exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            template(o.kind, o.out, o.example)
            print("%s written%s" % (o.out, ", with invented examples" if o.example else ""))
            return 0
        if o.job == "share":
            gone, n = share(o.source, o.out, o.sheet, split(o.drop))
            print("%s written. Left out: %s. %d cells with an address or a number cleaned. Names inside sentences are not found: read it before you send it" % (o.out, ", ".join(gone) or "no column", n))
            return 0
        if o.job == "apply":
            job_file = pathlib.Path(o.file).resolve()
            job = json.loads(job_file.read_text(encoding="utf-8"))
            job["_folder"] = str((job_file.parent / job.get("folder", ".")).resolve())
            if o.copy:                          # the user's file stays, the changes go into a copy
                named = {c["file"] for c in job["changes"]}
                if len(named) != 1 or o.copy.exists():
                    raise ValueError("--copy needs changes for one file, and a name that is not taken")
                if o.mode in ("WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES"):
                    origin = pathlib.Path(job["_folder"]) / named.pop()
                    if job.get("sha256", {}).get(job["changes"][0]["file"], book.sha(origin)) != book.sha(origin):
                        raise ValueError("%s was changed after the proposal: read it again" % origin.name)
                    shutil.copy2(origin, o.copy)
                    job.update(_folder=str(o.copy.resolve().parent), sha256={}, changes=[dict(c, file=o.copy.name) for c in job["changes"]])
            steps, done, no = book.apply(job, o.mode, o.approved_by)
            finished = {id(s) for s, _ in done}
            for s in steps:
                for c, v in s["set"].items():
                    print("%s %s, %s, row %d%s, %s: \"%s\" -> \"%s\"" % ("written " if id(s) in finished else "proposed", s["file"], s["sheet"].name, s["row"], " (new)" if s["new"] else "", s["names"][c], s["old"].get(s["names"][c], ""), v))
            for n, why in no:
                print("not done  %s: %s" % (n, why))
            print("%d proposed, %d written%s" % (len(steps), len(done), ", former files kept: " + ", ".join(sorted({k for _, k in done})) if done else ""))
            return 1 if no else 0
        rows, faults, seen, facts = load(o.files, maps)
        for s in seen:
            print("read      %s, %s: %s" % (s["file"], s["sheet"], s["kind"]))
        for k, f, t in faults:
            print("%-9s %s: %s" % (k, f, t))
        hard = [f for f in faults if f[0] != "note"]
        if o.job == "check":
            today = day(o.today) if o.today else datetime.date.today()
            found = inspect(rows, facts, today)
            for x in found:
                print("%-27s %s%s" % (x["kind"], x["where"] + ": " if x["where"] else "", x["text"]))
            print("%d entries in %d sheets, %d points, %d files or sheets not used" % (len(rows), len(seen), len(found), len(hard)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"read": seen, "faults": faults, "found": found, "facts": facts}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            return 1 if found or hard else 0
        if o.job == "trace":
            nodes = trace(rows, o.start)
            for n in nodes:
                if o.start or n["kind"] != "evidence":
                    print("%-14s %-12s %-10s rests on %s%s" % (n["id"], n.get("type") or n["kind"], n["status"].lower(), ", ".join(n["rests_on"]) or "nothing", "" if o.start else "; evidence: " + (", ".join(n["evidence"]) or "NONE")))
            unused = [n["id"] for n in nodes if not o.start and n["kind"] == "evidence" and not n["used_by"]]
            if unused:
                print("evidence nothing rests on: " + ", ".join(unused))
            print("%d entries%s" % (len(nodes), " rest on " + o.start if o.start else ""))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps(nodes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            return 1 if hard else 0
        if o.job == "support":
            found = support(rows, facts, day(o.today) if o.today else datetime.date.today(), split(o.ids))
            for x in found:
                more = ["rests on " + ", ".join(x["rests_on"])] if x["rests_on"] else ["names nothing"]
                more += ["%d participants, %d sources" % (x["participants"], x["sources"])] if x["evidence"] else []
                more += ["against it " + ", ".join(x["against"])] if x["against"] else []
                more += ["replaced " + ", ".join(x["replaced"])] if x["replaced"] else []
                more += ["old " + ", ".join(x["old"])] if x["old"] else []
                more += [", ".join("%s %s" % kv for kv in x["how_sure"].items())] if x["how_sure"] else []
                more += ["reason given: " + x["other_reason"]] if x["other_reason"] else []
                print("%-13s %-14s %s   <- %s" % (x["state"], x["id"], x["says"], "; ".join(more)))
            print("%d entries. This follows links: read whether the evidence says it. An assumption is no fault; \"need shown\" says nothing about whether the solution works" % len(found))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            return 1 if hard else 0
        if o.job == "tree":
            shown, gaps = tree(rows)
            if not shown and not gaps:
                raise ValueError("no items: a tree needs a sheet with ID, type, statement and parent")
            if o.mermaid and o.mermaid.exists():
                raise ValueError("%s exists and is not overwritten" % o.mermaid)
            for n in shown:
                more = [", ".join(n["evidence"]) or "no evidence"] if n["type"] == "opportunity" else []
                more += [x for x in (n["how_sure"], "if wrong: " + n["if_wrong"] if n["if_wrong"] else "", "tested by " + ", ".join(n["tests"]) if n["tests"] else "") if x]
                print("%s%s %s: %s%s" % ("  " * n["depth"], n["type"], n["id"], n["says"], "   (%s)" % "; ".join(more) if more else ""))
            for g in gaps:
                print("thin      %s: %s" % (g["id"], g["text"]))
            print("%d items, %d thin places, the first ones matter most" % (len(shown), len(gaps)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"tree": shown, "thin": gaps}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            if o.mermaid:
                o.mermaid.write_text(mermaid(shown), encoding="utf-8")
            return 1 if hard else 0
        if o.job == "find":
            want, hits = book.plain(o.words).split(), 0
            for r in rows:
                text = book.plain(" ".join(v for h, v in list(r.items()) + list(r["_extra"].items()) if isinstance(v, str) and not h.startswith("_")))
                if all(w in text for w in want):
                    hits += 1
                    print("%-14s %-12s %s   <- %s%s" % (r.get(KEY[r["_kind"]], "?"), r["_kind"], r.get(SAYS[r["_kind"]], ""), at(r), ", " + status(r).lower() if status(r) else ""))
            print("%d entries hold these words. Entries that say it in other words are not found this way" % hits)
            return 1 if hard else 0
        new, nf, _, _ = load([o.new], maps)
        by_id = {(r["_kind"], r.get(KEY[r["_kind"]], "")): r for r in rows}
        by_words = {(r["_kind"], book.plain(r.get(SAYS[r["_kind"]], ""))): r for r in rows}
        for k, f, t in nf:
            print("%-9s %s: %s" % (k, f, t))
        count = collections.Counter()
        for r in new:
            key, text = r.get(KEY[r["_kind"]], ""), book.plain(r.get(SAYS[r["_kind"]], ""))
            same_id, same_text = by_id.get((r["_kind"], key)) if key else None, by_words.get((r["_kind"], text)) if text else None
            what = "same" if same_id and same_id is same_text or same_id and book.plain(same_id.get(SAYS[r["_kind"]], "")) == text else "ID taken by another entry" if same_id else "same words, other ID" if same_text else "new"
            count[what] += 1
            print("%-26s %s%s" % (what, key or "(no ID)", "   <- " + at(same_id or same_text) if same_id or same_text else ""))
        print("; ".join("%d %s" % (n, w) for w, n in count.items()) + ". Whether a new entry confirms or contradicts an old one has to be read")
        return 1 if nf or count["ID taken by another entry"] else 0
    except (OSError, ValueError, KeyError, IndexError, TypeError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
