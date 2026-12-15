from datetime import date, datetime
import io
import requests
import streamlit as st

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

/* Export Buttons: កុំឱ្យកាត់អក្សរជា ... លើអេក្រង់តូច */
.export-btn-row [data-testid="stHorizontalBlock"] {
    flex-wrap: wrap !important;
    gap: 8px !important;
}
.export-btn-row [data-testid="column"] {
    flex: 1 1 auto !important;
    min-width: 96px !important;
}
.export-btn-row .stButton > button,
.export-btn-row .stDownloadButton > button {
    white-space: nowrap !important;
    overflow: visible !important;
    text-overflow: clip !important;
    min-width: max-content !important;
    width: 100% !important;
    padding-left: 12px !important;
    padding-right: 12px !important;
}
.export-btn-row .stButton > button p,
.export-btn-row .stDownloadButton > button p,
.export-btn-row .stButton > button span,
.export-btn-row .stDownloadButton > button span {
    white-space: nowrap !important;
    overflow: visible !important;
    text-overflow: clip !important;
}

/* Printable Report Box */
.print-report-box {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 12px;
    padding: 18px 20px;
    margin: 10px 0 14px 0;
    box-shadow: 0 2px 8px rgba(15, 53, 89, 0.06);
}
.print-report-header h3 {
    margin: 0 0 4px 0;
    color: var(--navy-dark);
    font-size: 18px;
    font-weight: 700;
}
.print-meta {
    font-size: 13px;
    color: var(--text-muted);
    margin-bottom: 12px;
}
.print-summary-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    background: var(--soft-blue-bg);
    border: 1px solid var(--soft-blue-border);
    padding: 10px 14px;
    border-radius: 8px;
    margin-bottom: 12px;
    font-size: 14px;
}
.print-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
}
.print-table th,
.print-table td {
    border: 1px solid #cbd5e1;
    padding: 6px 8px;
    text-align: left;
    vertical-align: top;
}
.print-table th {
    background: #f1f5f9;
    font-weight: 700;
    color: var(--navy-dark);
}
.print-actions {
    margin-top: 12px;
    display: flex;
    justify-content: flex-end;
}
.btn-trigger-print {
    background-color: var(--navy-main);
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
}
.btn-trigger-print:hover {
    background-color: var(--navy-dark);
}

@media print {
    [data-testid="stSidebar"],
    [data-testid="stHeader"],
    [data-testid="stToolbar"],
    .doc-title,
    [data-testid="stTabs"],
    [data-testid="stTextInput"],
    [data-testid="stMetric"],
    [data-testid="stDownloadButton"],
    .no-print {
        display: none !important;
    }
    [data-testid="stAppViewContainer"],
    .main,
    .block-container {
        background: #ffffff !important;
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    .print-report-box {
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
    }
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
    labels = [
        ("លេខលិខិត", "document_no", False),
        ("កាលបរិច្ឆេទ", "date", False),
        ("ប្រភេទលិខិត", "doc_type", False),
        ("ប្រភេទឯកសារ", "category", False),
        ("ចំនួន", "quantity", False),
        ("អ្នកទទួលបន្ទុក", "responsible", False),
        ("អង្គភាព / អ្នកផ្ញើ-អ្នកទទួល", "counterparty", False),
        ("អ្នកបញ្ចូល", "created_by", False),
        ("កម្មវត្ថុ / ខ្លឹមសារ", "subject", True),
    ]
    items_html = []
    for label, key, is_full in labels:
        raw_val = r.get(key, "")
        if key == "doc_type":
            val = doc_badge_html(raw_val)
        elif key in ("date", "docDate"):
            val = format_date_display(raw_val)
        else:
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


def _render_printable_report(records, outgoing_rows, incoming_rows, keyword=""):
    today_disp = format_date_display(date.today())
    filter_note = f"ពាក្យស្វែងរក៖ «{keyword}»" if keyword else "បញ្ជីទាំងអស់ (មិនមាន Filter)"

    table_rows_html = []
    for idx, r in enumerate(records, start=1):
        raw_date = r.get("docDate") or r.get("date") or ""
        doc_no = r.get("docNumber") or r.get("document_no") or "—"
        doc_t = to_khmer_doc_type(r.get("docType") or r.get("doc_type")) or "—"
        d_str = format_date_display(raw_date)
        subj = str(r.get("subject") or "—")
        cp = str(r.get("senderOrReceiver") or r.get("counterparty") or "—")
        by = str(r.get("createdBy") or r.get("created_by") or "—")
        status = str(r.get("status") or "—")

        table_rows_html.append(
            f"""<tr>
                <td>{to_khmer_digits(idx)}</td>
                <td>{doc_t}</td>
                <td>{doc_no}</td>
                <td>{d_str}</td>
                <td>{subj}</td>
                <td>{cp}</td>
                <td>{by}</td>
                <td>{status}</td>
            </tr>"""
        )

    rows_joined = "".join(table_rows_html) if table_rows_html else (
        '<tr><td colspan="8" style="text-align:center;">មិនមានទិន្នន័យសម្រាប់បោះពុម្ព</td></tr>'
    )

    st.markdown(
        f"""
        <div class="print-report-box" id="printable-report">
            <div class="print-report-header">
                <h3>របាយការណ៍បញ្ជីលិខិតចេញ-ចូល</h3>
                <div class="print-meta">
                    កាលបរិច្ឆេទរបាយការណ៍៖ {today_disp} · {filter_note}
                </div>
            </div>
            <div class="print-summary-grid">
                <div><strong>លិខិតចេញ៖</strong> {to_khmer_digits(len(outgoing_rows))}</div>
                <div><strong>លិខិតចូល៖</strong> {to_khmer_digits(len(incoming_rows))}</div>
                <div><strong>សរុបទាំងអស់៖</strong> {to_khmer_digits(len(records))}</div>
            </div>
            <table class="print-table">
                <thead>
                    <tr>
                        <th>ល.រ</th>
                        <th>ប្រភេទ</th>
                        <th>លេខលិខិត</th>
                        <th>កាលបរិច្ឆេទ</th>
                        <th>កម្មវត្ថុ</th>
                        <th>អង្គភាពពាក់ព័ន្ធ</th>
                        <th>អ្នកបញ្ចូល</th>
                        <th>ស្ថានភាព</th>
                    </tr>
                </thead>
                <tbody>
                    {rows_joined}
                </tbody>
            </table>
            <div class="print-actions no-print">
                <button type="button" onclick="window.print()" class="btn-trigger-print">
                    🖨️ បោះពុម្ព / រក្សាទុកជា PDF
                </button>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def login():
    st.markdown('<div class="doc-title">ប្រព័ន្ធកត់ត្រាលិខិតចេញ-ចូល</div>', unsafe_allow_html=True)
    st.caption("DOCUMENT REGISTER SYSTEM")
    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1.25, 1])
    with mid:
        with st.container(border=True):
            st.subheader("ចូលប្រើប្រាស់ប្រព័ន្ធ")
            with st.form("login_form", clear_on_submit=False):
                u = st.text_input(
                    "ឈ្មោះអ្នកប្រើប្រាស់",
                    placeholder="បញ្ចូលឈ្មោះអ្នកប្រើប្រាស់",
                    key="login_user",
                ).strip()
                p = st.text_input(
                    "ពាក្យសម្ងាត់",
                    type="password",
                    placeholder="បញ្ចូលពាក្យសម្ងាត់",
                    key="login_pass",
                )
                ok = st.form_submit_button(
                    "ចូលប្រើប្រាស់",
                    type="primary",
                    use_container_width=True,
                    key="login_btn",
                )
            if ok:
                users = st.secrets.get("users", {})
                user = users.get(u)
                if user and user.get("password") == p:
                    st.session_state.user = u
                    st.session_state.role = str(user.get("role", "staff")).lower()
                    st.rerun()
                else:
                    st.error("ឈ្មោះអ្នកប្រើប្រាស់ ឬពាក្យសម្ងាត់មិនត្រឹមត្រូវ។")


def staff_page():
    st.markdown('<div class="doc-title">ស្នើសុំលេខលិខិត</div>', unsafe_allow_html=True)

    if "draft" not in st.session_state:
        st.session_state.draft = None

    if st.session_state.draft:
        d = normalize_draft(st.session_state.draft)
        st.warning("លេខនេះជាលេខព្រាង មិនទាន់ផ្លូវការទេ។ សូមពិនិត្យ និងបញ្ជាក់ដើម្បីបញ្ចូលទៅ Sheet តាមប្រភេទលិខិត។")
        st.markdown(
            f"""<div class="number-box">
                <div class="num-caption">លេខលិខិតព្រាង · {doc_badge_html(d["doc_type"])}</div>
                <h2>{d["document_no"]}</h2>
                <div class="num-meta">កាលបរិច្ឆេទ៖ {d["date"]}</div>
            </div>""",
            unsafe_allow_html=True,
        )
        st.subheader("សូមពិនិត្យព័ត៌មានទាំងអស់")
        with st.container(border=True):
            show_record(d)

        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
        a, b = st.columns(2)
        with a:
            if st.button("✓ រួចរាល់ — បញ្ជាក់ជាផ្លូវការ", type="primary", use_container_width=True):
                res = api("confirmDraft", draft_id=d["draft_id"], username=st.session_state.user)
                rec = res.get("record") or res.get("data") or {}
                if not isinstance(rec, dict):
                    rec = {}
                rec.setdefault("document_no", rec.get("docNumber") or d.get("document_no", ""))
                rec.setdefault("date", format_date_display(rec.get("docDate") or d.get("date", "")))
                rec.setdefault("doc_type", d.get("doc_type", ""))
                rec.setdefault("category", d.get("category", ""))
                rec.setdefault("quantity", d.get("quantity", ""))
                rec.setdefault("subject", d.get("subject", ""))
                rec.setdefault("counterparty", d.get("counterparty", ""))
                rec.setdefault("responsible", d.get("responsible", ""))
                rec.setdefault("created_by", d.get("created_by", st.session_state.user))
                rec["target_sheet"] = rec.get("targetSheet") or (
                    "Outgoing" if normalize_doc_code(d.get("doc_type")) == "OUTGOING" else "Incoming"
                )
                st.session_state.last_confirmed = rec
                st.session_state.draft = None
                st.rerun()
        with b:
            if st.button("✎ កែប្រែ", use_container_width=True):
                st.session_state.editing = not st.session_state.get("editing", False)
                st.rerun()

        if st.session_state.get("editing"):
            st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
            with st.container(border=True):
                st.markdown("**កែប្រែព័ត៌មានសេចក្តីព្រាង**")
                category_edit = st.text_input("ប្រភេទឯកសារ", d.get("category", ""), key="edit_category")
                quantity_edit = st.text_input("ចំនួន", d.get("quantity", ""), key="edit_quantity")
                subject_edit = st.text_area("កម្មវត្ថុ / ខ្លឹមសារ", d.get("subject", ""), key="edit_subject")
                counterparty_edit = st.text_input("អង្គភាព / អ្នកផ្ញើ-អ្នកទទួល", d.get("counterparty", ""), key="edit_counterparty")
                responsible_edit = st.text_input("អ្នកទទួលបន្ទុក", d.get("responsible", ""), key="edit_responsible")
                if st.button("រក្សាទុកការកែប្រែ និងពិនិត្យម្ដងទៀត", type="primary", key="save_edit_btn"):
                    res = api(
                        "updateDraft",
                        draft_id=d["draft_id"],
                        username=st.session_state.user,
                        category=category_edit,
                        quantity=quantity_edit,
                        subject=subject_edit,
                        counterparty=counterparty_edit,
                        responsible=responsible_edit,
                    )
                    st.session_state.draft = normalize_draft(res.get("draft") or res.get("data") or {})
                    st.session_state.editing = False
                    st.rerun()
        return

    if st.session_state.get("last_confirmed"):
        r = st.session_state.pop("last_confirmed")
        sheet_label = r.get("target_sheet") or ("Outgoing" if normalize_doc_code(r.get("doc_type")) == "OUTGOING" else "Incoming")
        st.success(f"បានចេញលេខផ្លូវការ៖ {r['document_no']} (រក្សាទុកក្នុង Sheet: {sheet_label})")
        with st.container(border=True):
            show_record(r)
        st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        doc_type = st.radio(
            "ប្រភេទលិខិត (បំបែកលេខ និង Sheet ដាច់ពីគ្នា)",
            ["លិខិតចេញ", "លិខិតចូល"],
            horizontal=True,
            key="new_doc_type",
        )
        is_outgoing = doc_type == "លិខិតចេញ"
        cp_label = "អ្នកទទួល / អង្គភាពទទួល" if is_outgoing else "អ្នកផ្ញើ / អង្គភាពផ្ញើ"
        cp_placeholder = "ឧ. ក្រសួង / មន្ទីរ / អង្គភាពទទួល..." if is_outgoing else "ឧ. ក្រសួង / មន្ទីរ / អង្គភាពផ្ញើមក..."

        c1, c2 = st.columns([2, 1])
        with c1:
            category = st.text_input("ប្រភេទឯកសារ", placeholder="ឧ. លិខិតអញ្ជើញ, របាយការណ៍, សំណើ...", key="new_category")
        with c2:
            quantity = st.text_input("ចំនួន", value="", key="new_quantity")

        subject = st.text_area(
            "កម្មវត្ថុ / ខ្លឹមសារលិខិត",
            height=105,
            placeholder="សរសេរកម្មវត្ថុ ឬខ្លឹមសារសង្ខេបនៃលិខិត...",
            key="new_subject",
        )

        c3, c4 = st.columns(2)
        with c3:
            counterparty = st.text_input(cp_label, placeholder=cp_placeholder, key="new_counterparty")
        with c4:
            responsible = st.text_input("អ្នកទទួលបន្ទុក / អ្នកកត់ត្រា", placeholder="ឈ្មោះមន្ត្រីទទួលបន្ទុក", key="new_responsible")

        submit = st.button("ស្នើលេខ", type="primary", use_container_width=True, key="new_submit_btn")

        if submit:
            missing = [
                n
                for n, v in [
                    ("ប្រភេទឯកសារ", category),
                    ("កម្មវត្ថុ", subject),
                    (cp_label, counterparty),
                    ("អ្នកទទួលបន្ទុក", responsible),
                ]
                if not v.strip()
            ]
            if missing:
                st.error("សូមបំពេញ៖ " + " ។ ".join(missing))
            else:
                today_str = date.today().isoformat()
                api_doc_type = "OUTGOING" if is_outgoing else "INCOMING"
                res = api(
                    "reserveDraft",
                    username=st.session_state.user,
                    date=today_str,
                    docDate=today_str,
                    doc_type=api_doc_type,
                    docType=api_doc_type,
                    category=category.strip(),
                    quantity=quantity.strip(),
                    subject=subject.strip(),
                    counterparty=counterparty.strip(),
                    responsible=responsible.strip(),
                )
                raw_draft = res.get("draft") or res.get("data") or {}
                st.session_state.draft = normalize_draft(raw_draft)
                st.rerun()


def _render_records_table(rows):
    if not rows:
        st.info("មិនមានទិន្នន័យលិខិតក្នុងប្រភេទនេះទេ។")
        return

    formatted_rows = []
    for r in rows:
        raw_date = r.get("docDate") or r.get("date") or ""
        formatted_rows.append(
            {
                "Sheet": r.get("sheetName") or ("Outgoing" if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING" else "Incoming"),
                "ប្រភេទលិខិត": to_khmer_doc_type(r.get("docType") or r.get("doc_type")),
                "លេខលិខិត": r.get("docNumber") or r.get("document_no") or "",
                "កាលបរិច្ឆេទ": format_date_display(raw_date),
                "កម្មវត្ថុ": r.get("subject") or "",
                "អង្គភាពពាក់ព័ន្ធ": r.get("senderOrReceiver") or r.get("counterparty") or "",
                "កំណត់សម្គាល់": r.get("notes") or "",
                "អ្នកបញ្ចូល": r.get("createdBy") or r.get("created_by") or "",
                "ស្ថានភាព": r.get("status") or "",
            }
        )
    st.dataframe(formatted_rows, use_container_width=True, hide_index=True)


def admin_page():
    st.markdown('<div class="doc-title">ផ្ទាំងគ្រប់គ្រង Admin</div>', unsafe_allow_html=True)
    t1, t2, t3 = st.tabs(["ការកំណត់លេខ", "បញ្ជីលិខិតផ្លូវការ (ចេញ / ចូល)", "សំណើកែតម្រូវ"])

    with t1:
        s_res = api("getSettings")
        s = s_res.get("settings") or s_res.get("data") or {}
        with st.container(border=True):
            with st.form("settings"):
                prefix = st.text_input(
                    "អក្សរកាត់ / Prefix (ORG_SUFFIX)",
                    s.get("ORG_SUFFIX") or s.get("prefix") or "ក.ខ.គ./វ.ទ",
                )
                year = st.text_input(
                    "ឆ្នាំខ្លី (CURRENT_YEAR)",
                    str(s.get("CURRENT_YEAR") or s.get("year_short") or "២៧"),
                )
                c1, c2 = st.columns(2)
                with c1:
                    out_val = s.get("OUTGOING_COUNTER") or s.get("out_next") or "0"
                    out = st.number_input("លេខរៀងបច្ចុប្បន្ន — លិខិតចេញ (OUTGOING_COUNTER)", min_value=0, value=int(float(out_val)))
                with c2:
                    in_val = s.get("INCOMING_COUNTER") or s.get("in_next") or "0"
                    inc = st.number_input("លេខរៀងបច្ចុប្បន្ន — លិខិតចូល (INCOMING_COUNTER)", min_value=0, value=int(float(in_val)))

                save = st.form_submit_button("រក្សាទុកការកំណត់", type="primary")
            if save:
                api(
                    "saveSettings",
                    username=st.session_state.user,
                    ORG_SUFFIX=prefix.strip(),
                    CURRENT_YEAR=str(year).strip(),
                    OUTGOING_COUNTER=int(out),
                    INCOMING_COUNTER=int(inc),
                    prefix=prefix.strip(),
                    year_short=str(year).strip(),
                    out_next=int(out),
                    in_next=int(inc),
                )
                st.success("បានរក្សាទុកការកំណត់លេខចេញ-ចូលរួចរាល់។")

    with t2:
        keyword = st.text_input(
            "ស្វែងរកតាមលេខលិខិត កម្មវត្ថុ ឬអង្គភាព",
            placeholder="វាយពាក្យគន្លឹះដើម្បីស្វែងរក...",
        )
        rec_res = api("listRecords", keyword=keyword.strip())
        records = rec_res.get("records") or rec_res.get("data") or []

        outgoing_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING"]
        incoming_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "INCOMING"]

        m1, m2, m3 = st.columns(3)
        m1.metric("លិខិតចេញ (Outgoing)", len(outgoing_rows))
        m2.metric("លិខិតចូល (Incoming)", len(incoming_rows))
        m3.metric("សរុបទាំងអស់", len(records))

        st.markdown('<div class="export-btn-row">', unsafe_allow_html=True)
        _, exp_wrap = st.columns([1.1, 1.9])
        with exp_wrap:
            b_pdf, b_word, b_excel = st.columns(3)
            with b_pdf:
                if st.button("📄 PDF", use_container_width=True, key="btn_export_pdf"):
                    st.session_state.show_print_report = not st.session_state.get("show_print_report", False)
                    st.rerun()
            with b_word:
                try:
                    word_data = build_word_bytes(records, len(outgoing_rows), len(incoming_rows), keyword.strip())
                    st.download_button(
                        label="📝 Word",
                        data=word_data,
                        file_name=f"document_report_{date.today().isoformat()}.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True,
                        key="btn_export_word",
                    )
                except ModuleNotFoundError:
                    st.caption("ខ្វះ python-docx")
            with b_excel:
                try:
                    excel_data = build_excel_bytes(records)
                    st.download_button(
                        label="📊 Excel",
                        data=excel_data,
                        file_name=f"document_report_{date.today().isoformat()}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        use_container_width=True,
                        key="btn_export_excel",
                    )
                except ModuleNotFoundError:
                    st.caption("ខ្វះ openpyxl")
        st.markdown("</div>", unsafe_allow_html=True)

        if st.session_state.get("show_print_report"):
            _render_printable_report(
                records=records,
                outgoing_rows=outgoing_rows,
                incoming_rows=incoming_rows,
                keyword=keyword.strip(),
            )

        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
        sub_out, sub_in, sub_all = st.tabs(
            [
                f"📤 លិខិតចេញ ({len(outgoing_rows)})",
                f"📥 លិខិតចូល ({len(incoming_rows)})",
                f"📋 បញ្ជីរួម ({len(records)})",
            ]
        )
        with sub_out:
            _render_records_table(outgoing_rows)
        with sub_in:
            _render_records_table(incoming_rows)
        with sub_all:
            _render_records_table(records)

    with t3:
        corr_res = api("listCorrections")
        items = corr_res.get("corrections") or corr_res.get("data") or []
        pending = [x for x in items if str(x.get("status", "")).lower() == "pending"]
        if not pending:
            st.info("មិនមានសំណើកំពុងរង់ចាំ។")
        for x in pending:
            cid = str(x.get("correction_id") or x.get("requestId") or "")
            with st.expander(f'{x.get("document_no") or x.get("docNumber") or "—"} — {x.get("requested_by") or x.get("requestedBy") or "—"}'):
                st.write("ចំណុចត្រូវកែ៖", x.get("field") or "—")
                st.write("តម្លៃថ្មី៖", x.get("requested_value") or x.get("proposedChanges") or "—")
                st.write("មូលហេតុ៖", x.get("reason") or "—")
                with st.form("corr_" + cid):
                    replacement = st.text_input("តម្លៃដែល Admin អនុម័ត", x.get("requested_value") or x.get("proposedChanges") or "")
                    decision = st.radio("លទ្ធផល", ["Approved", "Rejected"], horizontal=True)
                    if st.form_submit_button("ដោះស្រាយ", type="primary"):
                        api(
                            "resolveCorrection",
                            correction_id=cid,
                            username=st.session_state.user,
                            decision=decision,
                            replacement=replacement,
                        )
                        st.rerun()


if "user" not in st.session_state:
    login()
else:
    with st.sidebar:
        st.markdown("## 📘 ប្រព័ន្ធលិខិត")
        st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)
        st.write("អ្នកប្រើ៖ " + st.session_state.user)
        st.write("តួនាទី៖ " + ("Admin" if st.session_state.role == "admin" else "Staff"))
        st.divider()
        if st.button("ចាកចេញ", use_container_width=True):
            for k in ["user", "role", "draft", "editing", "last_confirmed", "show_print_report"]:
                st.session_state.pop(k, None)
            st.rerun()
    admin_page() if st.session_state.role == "admin" else staff_page()
