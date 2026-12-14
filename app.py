from datetime import date
import requests
import streamlit as st

st.set_page_config(
    page_title="ប្រព័ន្ធកត់ត្រាលិខិតចេញ-ចូល",
    page_icon="📘",
    layout="wide",
)

st.markdown(
    """<style>
@import url('https://fonts.googleapis.com/css2?family=Battambang:wght@400;700&family=Noto+Sans+Khmer:wght@400;500;600;700&display=swap');

:root {
    --font-khmer: "Khmer OS Battambang", "Khmer OS Siemreap", "Noto Sans Khmer", "Battambang", sans-serif;
    --navy-dark: #0f3559;
    --navy-main: #123f6b;
    --navy-light: #1e609e;
    --accent-teal: #0f766e;
    --surface-bg: #f4f7fb;
    --card-bg: #ffffff;
    --soft-blue-bg: #eef5fc;
    --soft-blue-border: #c5dcf5;
    --text-main: #0f172a;
    --text-muted: #475569;
    --border-subtle: #e2e8f0;
}

[data-testid="stAppViewContainer"] {
    background-color: var(--surface-bg);
}

[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] *,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] *,
[data-testid="stHeading"],
[data-testid="stHeading"] *,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
input, textarea, button, select {
    font-family: var(--font-khmer) !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
}

.block-container {
    padding-top: 1.25rem !important;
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
[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #ffffff !important;
    font-family: var(--font-khmer) !important;
    line-height: 1.65 !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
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
    font-weight: 700 !important;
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
}

/* Page Title Banner */
.doc-title {
    background: linear-gradient(95deg, var(--navy-dark) 0%, var(--navy-main) 55%, var(--navy-light) 100%);
    color: #ffffff !important;
    padding: 15px 22px;
    border-radius: 12px;
    font-size: 21px;
    font-weight: 700;
    line-height: 1.65;
    margin-bottom: 1.15rem;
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
    line-height: 1.6;
}
.number-box h2 {
    color: var(--navy-light) !important;
    margin: 6px 0 !important;
    font-size: 26px !important;
    font-weight: 700 !important;
    line-height: 1.5 !important;
}
.number-box .num-meta {
    font-size: 14px;
    color: var(--navy-main);
    line-height: 1.6;
    margin-top: 2px;
}

/* Badges for Outgoing vs Incoming */
.doc-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 12.5px;
    font-weight: 700;
    line-height: 1.45;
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
    line-height: 1.55;
}
.rec-val {
    font-size: 15px;
    color: var(--text-main);
    line-height: 1.65;
    margin-top: 4px;
    word-break: break-word;
}

@media (max-width: 768px) {
    .rec-grid {
        grid-template-columns: 1fr;
        gap: 10px;
    }
    .doc-title {
        font-size: 18px;
        padding: 13px 16px;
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
    line-height: 1.6 !important;
    margin-bottom: 0.25rem !important;
}
.stButton > button,
.stFormSubmitButton > button {
    border-radius: 8px !important;
    padding: 0.52rem 1rem !important;
    font-weight: 600 !important;
    line-height: 1.6 !important;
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
    d["date"] = d.get("date") or d.get("docDate") or ""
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
        else:
            val = str(raw_val or "—").strip() or "—"
        cls = "rec-item full" if is_full else "rec-item"
        items_html.append(
            f'<div class="{cls}"><div class="rec-label">{label}</div><div class="rec-val">{val}</div></div>'
        )
    st.markdown(f'<div class="rec-grid">{"".join(items_html)}</div>', unsafe_allow_html=True)


def login():
    st.markdown('<div class="doc-title">ប្រព័ន្ធកត់ត្រាលិខិតចេញ-ចូល</div>', unsafe_allow_html=True)
    st.caption("DOCUMENT REGISTER SYSTEM")
    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1.25, 1])
    with mid:
        with st.container(border=True):
            st.subheader("ចូលប្រើប្រាស់ប្រព័ន្ធ")
            with st.form("login"):
                u = st.text_input("ឈ្មោះអ្នកប្រើប្រាស់")
                p = st.text_input("ពាក្យសម្ងាត់", type="password")
                ok = st.form_submit_button("ចូលប្រើប្រាស់", type="primary", use_container_width=True)
            if ok:
                user = st.secrets.get("users", {}).get(u)
                if user and user.get("password") == p:
                    st.session_state.user = u
                    st.session_state.role = user.get("role", "staff").lower()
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
                rec.setdefault("date", d.get("date", ""))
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
        sheet_label = r.get("target_sheet") or ("Outgoing" if normalize_doc_
