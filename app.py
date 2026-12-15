from datetime import date, datetime
import io
import requests
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="ប្រព័ន្ធកត់ត្រាលិខិតចេញ-ចូល",
    page_icon="📘",
    layout="wide",
)

EN_MONTHS_SHORT = {
    1: "Jan",
    2: "Feb",
    3: "Mar",
    4: "Apr",
    5: "May",
    6: "Jun",
    7: "Jul",
    8: "Aug",
    9: "Sep",
    10: "Oct",
    11: "Nov",
    12: "Dec",
}

KH_MONTHS = {
    1: "មករា",
    2: "កុម្ភៈ",
    3: "មីនា",
    4: "មេសា",
    5: "ឧសភា",
    6: "មិថុនា",
    7: "កក្កដា",
    8: "សីហា",
    9: "កញ្ញា",
    10: "តុលា",
    11: "វិច្ឆិកា",
    12: "ធ្នូ",
}

KH_DIGITS = str.maketrans("0123456789", "០១២៣៤៥៦៧៨៩")


def to_khmer_digits(text):
    return str(text or "").translate(KH_DIGITS)


def _parse_date_safe(val):
    if val is None:
        return None
    if isinstance(val, datetime):
        return val.date()
    if isinstance(val, date):
        return val

    s = str(val).strip()
    if not s or s == "—":
        return None

    if "(" in s:
        s = s.split("(", 1)[0].strip()

    formats = [
        "%Y-%m-%d",
        "%m/%d/%Y",
        "%d/%m/%Y",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%m-%d-%Y",
        "%d-%b-%Y",
        "%a %b %d %Y %H:%M:%S GMT%z",
        "%a %b %d %Y %H:%M:%S GMT",
        "%a %b %d %Y",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue

    parts = s.split()
    if len(parts) >= 4:
        short_4 = " ".join(parts[:4])
        try:
            return datetime.strptime(short_4, "%a %b %d %Y").date()
        except ValueError:
            pass

    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def format_date_display(val):
    d = _parse_date_safe(val)
    if not d:
        s = str(val or "—").strip() or "—"
        if "(" in s:
            s = s.split("(", 1)[0].strip()
        return s
    return f"{d.day:02d}-{EN_MONTHS_SHORT[d.month]}-{d.year}"


st.markdown(
    """<style>
:root {
    --font-khmer: "Khmer OS Battambang", "Khmer OS Siemreap", sans-serif;
    --navy-dark: #0f3559;
    --navy-main: #123f6b;
    --navy-light: #1e609e;
    --surface-bg: #f4f7fb;
    --soft-blue-bg: #eef5fc;
    --soft-blue-border: #c5dcf5;
    --text-main: #0f172a;
    --text-muted: #475569;
    --border-subtle: #e2e8f0;
}

[data-testid="stAppViewContainer"] {
    background-color: var(--surface-bg);
}

/* កំណត់ Font ខ្មែរសម្រាប់អក្សរ និងធាតុ UI ដោយមិនសង្កត់លើ Icon */
[data-testid="stAppViewContainer"] .main,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] *,
[data-testid="stHeading"],
[data-testid="stHeading"] *,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
input, textarea, select {
    font-family: var(--font-khmer) !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
}

/* រក្សា Font Icon ដើមរបស់ Streamlit ឱ្យដំណើរការធម្មតា */
[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-symbols-outlined {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
    font-weight: normal !important;
    font-style: normal !important;
    letter-spacing: normal !important;
    text-transform: none !important;
}

/* ជំនួសប៊ូតុងបើក Sidebar (ពេល Sidebar បិទ) ទៅជាសញ្ញា ☰ */
[data-testid="stSidebarCollapsedControl"] button > *,
[data-testid="collapsedControl"] button > * {
    display: none !important;
}

[data-testid="stSidebarCollapsedControl"] button,
[data-testid="collapsedControl"] button {
    position: relative !important;
    width: 40px !important;
    height: 40px !important;
    min-width: 40px !important;
    border-radius: 8px !important;
    background-color: #eef5fc !important;
    border: 1px solid #c5dcf5 !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    padding: 0 !important;
    box-shadow: 0 2px 6px rgba(15, 53, 89, 0.08) !important;
}

[data-testid="stSidebarCollapsedControl"] button:hover,
[data-testid="collapsedControl"] button:hover {
    background-color: #dcebfa !important;
    border-color: #9ec5ec !important;
}

[data-testid="stSidebarCollapsedControl"] button::after,
[data-testid="collapsedControl"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    line-height: 1 !important;
    color: #0f3559 !important;
    display: inline-block !important;
}

/* ស្ដារ Icon ភ្នែក (visibility) ក្នុងប្រអប់ពាក្យសម្ងាត់ */
[data-testid="stTextInput"] [data-testid="stIconMaterial"],
[data-testid="stTextInput"] button [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
    font-size: 20px !important;
    line-height: 1 !important;
    color: #475569 !important;
    opacity: 1 !important;
}

.block-container,
[data-testid="stAppViewContainer"] .main .block-container {
    padding-top: 2.6rem !important;
    padding-bottom: 2.25rem !important;
    max-width: 1140px !important;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, var(--navy-dark) 0%, var(--navy-main) 100%) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}
[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem !important;
    padding-left: 1.15rem !important;
    padding-right: 1.15rem !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] *,
[data-testid="stSidebar"] [data-testid="stHeading"],
[data-testid="stSidebar"] [data-testid="stHeading"] * {
    color: #ffffff !important;
    font-family: var(--font-khmer) !important;
    line-height: 1.75 !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
}
[data-testid="stSidebar"] [data-testid="stIconMaterial"] {
    color: #ffffff !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255, 255, 255, 0.16) !important;
    margin: 0.9rem 0 !important;
}

/* Logout button inside sidebar */
[data-testid="stSidebar"] .stButton > button {
    background-color: #ffffff !important;
    color: #0f3559 !important;
    border: 1px solid #cbd5e1 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
    visibility: visible !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background-color: #e0f2fe !important;
    color: #0c2d48 !important;
    border-color: #7dd3fc !important;
}
[data-testid="stSidebar"] .stButton > button p,
[data-testid="stSidebar"] .stButton > button span {
    color: #0f3559 !important;
    font-weight: 600 !important;
}

/* Page Title Banner */
.doc-title {
    background: linear-gradient(95deg, var(--navy-dark) 0%, var(--navy-main) 55%, var(--navy-light) 100%);
    color: #ffffff !important;
    padding: 18px 24px;
    border-radius: 12px;
    font-size: 20px;
    font-weight: 600;
    line-height: 1.8 !important;
    margin-top: 4px;
    margin-bottom: 1.25rem;
    box-shadow: 0 4px 12px rgba(15, 53, 89, 0.16);
}

/* Draft Number Highlight Box */
.number-box {
    background: linear-gradient(180deg, #f4f9ff 0%, var(--soft-blue-bg) 100%);
    border: 1px solid var(--soft-blue-border);
    padding: 18px 20px;
    border-radius: 12px;
    text-align: center;
    margin-top: 0.35rem;
    margin-bottom: 1.1rem;
    color: var(--navy-dark);
    box-shadow: 0 2px 6px rgba(18, 63, 107, 0.06);
}
.number-box .num-caption {
    font-size: 14px;
    font-weight: 600;
    color: var(--text-muted);
    line-height: 1.7 !important;
}
.number-box h2 {
    color: var(--navy-light) !important;
    margin: 6px 0 !important;
    font-size: 25px !important;
    font-weight: 700 !important;
    line-height: 1.65 !important;
}
.number-box .num-meta {
    font-size: 14px;
    color: var(--navy-main);
    line-height: 1.7 !important;
    margin-top: 2px;
}

/* Badges for Outgoing vs Incoming */
.doc-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 12.5px;
    font-weight: 600;
    line-height: 1.55 !important;
}
.badge-out {
    background-color: #dbeafe;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
}
.badge-in {
    background-color: #ccfbf1;
    color: #0f766e;
    border: 1px solid #99f6e4;
}

/* Record Details Grid */
.rec-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px 24px;
    padding: 4px 2px;
}
.rec-item {
    padding: 8px 0 10px 0;
    border-bottom: 1px dashed var(--border-subtle);
}
.rec-item.full {
    grid-column: 1 / -1;
    border-bottom: none;
    padding-bottom: 4px;
}
.rec-label {
    font-size: 13px;
    color: var(--text-muted);
    font-weight: 600;
    line-height: 1.65 !important;
}
.rec-val {
    font-size: 15px;
    color: var(--text-main);
    line-height: 1.75 !important;
    margin-top: 4px;
    word-break: break-word;
}

/* Compact Save (💾) Droplist Button */
.compact-save-popover [data-testid="stPopover"] > button {
    width: 42px !important;
    height: 42px !important;
    min-width: 42px !important;
    padding: 0 !important;
    border-radius: 10px !important;
    background-color: #eef5fc !important;
    border: 1px solid #c5dcf5 !important;
    color: #0f3559 !important;
    font-size: 18px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-shadow: 0 2px 6px rgba(15, 53, 89, 0.08) !important;
}
.compact-save-popover [data-testid="stPopover"] > button:hover {
    background-color: #dcebfa !important;
    border-color: #9ec5ec !important;
}
.compact-save-popover [data-testid="stPopover"] > button [data-testid="stIconMaterial"] {
    display: none !important;
}

@media (max-width: 768px) {
    .rec-grid {
        grid-template-columns: 1fr;
        gap: 10px;
    }
    .doc-title {
        font-size: 18px;
        padding: 15px 18px;
    }
}

/* Spacing refinements across Streamlit blocks & inputs */
[data-testid="stVerticalBlock"] > div {
    gap: 0.55rem !important;
}
[data-testid="stTextInput"],
[data-testid="stTextArea"],
[data-testid="stNumberInput"],
[data-testid="stRadio"] {
    margin-bottom: 0.65rem !important;
}
[data-testid="stWidgetLabel"] p {
    font-size: 14.5px !important;
    font-weight: 600 !important;
    color: var(--text-main) !important;
    line-height: 1.7 !important;
    margin-bottom: 0.25rem !important;
}
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    font-family: var(--font-khmer) !important;
    border-radius: 8px !important;
    padding: 0.52rem 1rem !important;
    font-weight: 600 !important;
    line-height: 1.7 !important;
}
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    gap: 8px;
    margin-bottom: 0.75rem;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    padding: 8px 16px !important;
    border-radius: 8px 8px 0 0 !important;
    font-weight: 600 !important;
}
</style>""",
    unsafe_allow_html=True,
)


def api(action, **payload):
    a = st.secrets.get("app", {})
    if not a.get("apps_script_url") or not a.get("api_token"):
        st.error("សូមកំណត់ Apps Script URL និង API token ក្នុង Streamlit Secrets ជាមុន។")
        st.stop()
    try:
        if "role" not in payload and st.session_state.get("role"):
            payload["role"] = st.session_state.role
        r = requests.post(
            a["apps_script_url"],
            json={"token": a["api_token"], "action": action, "payload": payload},
            timeout=35,
        )
        r.raise_for_status()
        data = r.json()
        ok = data.get("ok") if "ok" in data else data.get("success")
        if not ok:
            raise ValueError(data.get("error") or data.get("message") or "API error")
        return data
    except Exception as e:
        st.error(f"ការភ្ជាប់ Google Sheets មានបញ្ហា៖ {e}")
        st.stop()


def normalize_doc_code(val):
    s = str(val or "").strip()
    u = s.upper()
    if u in ("OUTGOING", "OUT") or s == "លិខិតចេញ":
        return "OUTGOING"
    if u in ("INCOMING", "IN") or s == "លិខិតចូល":
        return "INCOMING"
    return u


def to_khmer_doc_type(val):
    code = normalize_doc_code(val)
    if code == "OUTGOING":
        return "លិខិតចេញ"
    if code == "INCOMING":
        return "លិខិតចូល"
    return str(val or "").strip()


def doc_badge_html(val):
    code = normalize_doc_code(val)
    label = to_khmer_doc_type(val) or "—"
    if code == "OUTGOING":
        return f'<span class="doc-badge badge-out">{label}</span>'
    if code == "INCOMING":
        return f'<span class="doc-badge badge-in">{label}</span>'
    return f'<span class="doc-badge badge-out">{label}</span>'


def normalize_draft(raw):
    if not isinstance(raw, dict):
        return {}
    d = dict(raw)
    d["draft_id"] = d.get("draft_id") or d.get("draftId") or ""
    d["document_no"] = d.get("document_no") or d.get("docNumber") or ""
    raw_date = d.get("date") or d.get("docDate") or ""
    d["date"] = format_date_display(raw_date)
    d["doc_type"] = to_khmer_doc_type(d.get("doc_type") or d.get("docType") or "")
    d["counterparty"] = d.get("counterparty") or d.get("senderOrReceiver") or ""
    d["created_by"] = d.get("created_by") or d.get("requestedBy") or st.session_state.get("user", "")
    return d


def show_record(r):
    # រក្សាទុកតែព័ត៌មានសំខាន់ៗសម្រាប់ពិនិត្យ (ដក លេខលិខិត កាលបរិច្ឆេទ ប្រភេទលិខិត អ្នកបញ្ចូល និងប្រភេទឯកសារ ចេញ)
    labels = [
        ("ចំនួន", "quantity", False),
        ("អង្គភាព / អ្នកផ្ញើ-អ្នកទទួល", "counterparty", False),
        ("អ្នកទទួលបន្ទុក", "responsible", False),
        ("កម្មវត្ថុ / ខ្លឹមសារ", "subject", True),
    ]
    items_html = []
    for label, key, is_full in labels:
        raw_val = r.get(key, "")
        val = str(raw_val or "—").strip() or "—"
        cls = "rec-item full" if is_full else "rec-item"
        items_html.append(
            f'<div class="{cls}"><div class="rec-label">{label}</div><div class="rec-val">{val}</div></div>'
        )
    st.markdown(f'<div class="rec-grid">{"".join(items_html)}</div>', unsafe_allow_html=True)


def build_excel_bytes(records):
    import openpyxl

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "បញ្ជីលិខិតចេញ-ចូល"

    headers = [
        "ល.រ",
        "Sheet",
        "ប្រភេទលិខិត",
        "លេខលិខិត",
        "កាលបរិច្ឆេទ",
        "កម្មវត្ថុ",
        "អង្គភាពពាក់ព័ន្ធ",
        "អ្នកបញ្ចូល",
        "ស្ថានភាព",
    ]
    ws.append(headers)

    for idx, r in enumerate(records, start=1):
        raw_date = r.get("docDate") or r.get("date") or ""
        ws.append([
            idx,
            r.get("sheetName") or ("Outgoing" if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING" else "Incoming"),
            to_khmer_doc_type(r.get("docType") or r.get("doc_type")) or "—",
            r.get("docNumber") or r.get("document_no") or "—",
            format_date_display(raw_date),
            str(r.get("subject") or "—"),
            str(r.get("senderOrReceiver") or r.get("counterparty") or "—"),
            str(r.get("createdBy") or r.get("created_by") or "—"),
            str(r.get("status") or "—"),
        ])

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf.getvalue()


def build_word_bytes(records, outgoing_count, incoming_count, keyword=""):
    from docx import Document

    doc = Document()
    doc.add_heading("របាយការណ៍បញ្ជីលិខិតចេញ-ចូល", level=1)

    summary_text = (
        f"កាលបរិច្ឆេទរបាយការណ៍៖ {format_date_display(date.today())} | "
        f"លិខិតចេញ៖ {to_khmer_digits(outgoing_count)} | "
        f"លិខិតចូល៖ {to_khmer_digits(incoming_count)} | "
        f"សរុបទាំងអស់៖ {to_khmer_digits(len(records))}"
    )
    if keyword:
        summary_text += f" | ពាក្យស្វែងរក៖ {keyword}"
    doc.add_paragraph(summary_text)

    headers = ["ល.រ", "ប្រភេទ", "លេខលិខិត", "កាលបរិច្ឆេទ", "កម្មវត្ថុ", "អង្គភាពពាក់ព័ន្ធ", "ស្ថានភាព"]
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"

    for i, h in enumerate(headers):
        table.rows[0].cells[i].text = h

    for idx, r in enumerate(records, start=1):
        row_cells = table.add_row().cells
        row_cells[0].text = to_khmer_digits(idx)
        row_cells[1].text = to_khmer_doc_type(r.get("docType") or r.get("doc_type")) or "—"
        row_cells[2].text = str(r.get("docNumber") or r.get("document_no") or "—")
        row_cells[3].text = format_date_display(r.get("docDate") or r.get("date") or "")
        row_cells[4].text = str(r.get("subject") or "—")
        row_cells[5].text = str(r.get("senderOrReceiver") or r.get("counterparty") or "—")
        row_cells[6].text = str(r.get("status") or "—")

    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()


def trigger_popup_pdf_report(records, outgoing_count, incoming_count, keyword=""):
    today_disp = format_date_display(date.today())
    filter_note = f"ពាក្យស្វែងរក៖ «{keyword}»" if keyword else "បញ្ជីទាំងអស់"

    rows_html = []
    for idx, r in enumerate(records, start=1):
        raw_date = r.get("docDate") or r.get("date") or ""
        doc_no = str(r.get("docNumber") or r.get("document_no") or "—").replace("<", "&lt;")
        doc_t = str(to_khmer_doc_type(r.get("docType") or r.get("doc_type")) or "—").replace("<", "&lt;")
        d_str = str(format_date_display(raw_date)).replace("<", "&lt;")
        subj = str(r.get("subject") or "—").replace("<", "&lt;")
        cp = str(r.get("senderOrReceiver") or r.get("counterparty") or "—").replace("<", "&lt;")
        by = str(r.get("createdBy") or r.get("created_by") or "—").replace("<", "&lt;")
        status = str(r.get("status") or "—").replace("<", "&lt;")
        rows_html.append(
            f"<tr><td>{to_khmer_digits(idx)}</td><td>{doc_t}</td><td>{doc_no}</td><td>{d_str}</td><td>{subj}</td><td>{cp}</td><td>{by}</td><td>{status}</td></tr>"
        )

    tbody_content = "".join(rows_html) if rows_html else '<tr><td colspan="8" style="text-align:center;">មិនមានទិន្នន័យ</td></tr>'

    html_doc = f"""<!DOCTYPE html>
<html>
