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
    font-weight: 500 !important;
}

/* ជំនួស ouble_arrow_right / keyboard_double_arrow_right លើប៊ូតុង Sidebar ដោយ ☰ */
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"] {
    position: relative !important;
}

[data-testid="collapsedControl"] [data-testid="stIconMaterial"],
[data-testid="collapsedControl"] span,
[data-testid="stSidebarCollapsedControl"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapsedControl"] span,
[data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapseButton"] span {
    font-size: 0 !important;
    line-height: 0 !important;
    color: transparent !important;
    opacity: 0 !important;
    width: 0 !important;
    max-width: 0 !important;
    overflow: hidden !important;
    display: inline-block !important;
}

[data-testid="collapsedControl"] button::after,
[data-testid="stSidebarCollapsedControl"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #0f3559 !important;
    visibility: visible !important;
    display: inline-block !important;
}

[data-testid="stSidebarCollapseButton"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #ffffff !important;
    visibility: visible !important;
    display: inline-block !important;
}

/* ស្ដារ Icon ភ្នែក (visibility) ក្នុងប្រអប់ពាក្យសម្ងាត់ កុំឲ្យចេញជាអក្សរ visibili */
[data-testid="stTextInput"] [data-testid="stIconMaterial"],
[data-testid="stTextInput"] button [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: normal !important;
    color: #475569 !important;
    opacity: 1 !important;
    width: auto !important;
    max-width: none !important;
    overflow: visible !important;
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
[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #ffffff !important;
    font-family: var(--font-khmer) !important;
    line-height: 1.75 !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
    font-weight: 500 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    color: var(--text-muted);
    line-height: 1.7 !important;
}
.number-box h2 {
    color: var(--navy-light) !important;
    margin: 6px 0 !important;
    font-size: 25px !important;
    font-weight: 600 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    line-height: 1.65 !important;
}
.rec-val {
    font-size: 15px;
    color: var(--text-main);
    line-height: 1.75 !important;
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
.stFormSubmitButton > button {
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
    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1.25, 1])
    with mid:
        with st.container(border=True):
            st.subheader("ចូលប្រើប្រាស់ប្រព័ន្ធ")
            u = st.text_input("ឈ្មោះអ្នកប្រើប្រាស់", placeholder="បញ្ចូលឈ្មោះអ្នកប្រើប្រាស់", key="login_user")
            p = st.text_input("ពាក្យសម្ងាត់", type="password", placeholder="បញ្ចូលពាក្យសម្ងាត់", key="login_pass")
            ok = st.button("ចូលប្រើប្រាស់", type="primary", use_container_width=True, key="login_btn")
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
        formatted_rows.append(
            {
                "Sheet": r.get("sheetName") or ("Outgoing" if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING" else "Incoming"),
                "ប្រភេទលិខិត": to_khmer_doc_type(r.get("docType") or r.get("doc_type")),
                "លេខលិខិត": r.get("docNumber") or r.get("document_no") or "",
                "កាលបរិច្ឆេទ": r.get("docDate") or r.get("date") or "",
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
        keyword = st.text_input("ស្វែងរកតាមលេខលិខិត កម្មវត្ថុ ឬអង្គភាព", placeholder="វាយពាក្យគន្លឹះដើម្បីស្វែងរក...")
        rec_res = api("listRecords", keyword=keyword.strip())
        records = rec_res.get("records") or rec_res.get("data") or []

        outgoing_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING"]
        incoming_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "INCOMING"]

        m1, m2, m3 = st.columns(3)
        m1.metric("លិខិតចេញ (Outgoing)", len(outgoing_rows))
        m2.metric("លិខិតចូល (Incoming)", len(incoming_rows))
        m3.metric("សរុបទាំងអស់", len(records))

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
            for k in ["user", "role", "draft", "editing", "last_confirmed"]:
                st.session_state.pop(k, None)
            st.rerun()
    admin_page() if st.session_state.role == "admin" else staff_page()
ហេតុអ្វីបានជាចុច Enter មិនចូលស្វ័យប្រវត្តិ?
មូលហេតុចម្បងគឺនៅក្នុង login() អ្នកបានប្រើ st.button(...) ធម្មតា មិនមែនប្រើ st.form(...) + st.form_submit_button(...) ទេ៖

Behavior របស់ st.text_input ក្នុង Streamlit: ពេលអ្នកវាយអក្សរក្នុង st.text_input ហើយចុច Enter Streamlit គ្រាន់តែកត់ត្រា/បញ្ជូនតម្លៃ input របស់ field នោះ ហើយ rerun script ប៉ុណ្ណោះ — វា មិនចុច st.button ឲ្យដោយស្វ័យប្រវត្តិទេ។

Behavior របស់ st.form: នៅពេល st.text_input ស្ថិតនៅខាងក្នុង st.form(...) ដែលមាន st.form_submit_button(...) ការចុច Enter ពេលកំពុង focus លើ input field នឹង trigger form submit ឲ្យដោយស្វ័យប្រវត្តិ (ដូចក្នុង tab «ការកំណត់លេខ» របស់អ្នកដែរ)។

បញ្ហាបន្ថែមនៅពេលចុច Enter ក្នុង password input: បើអ្នកវាយឈ្មោះ ឬពាក្យសម្ងាត់រួចចុច Enter ភ្លាម ជួនកាល browser/Streamlit នៅមិនទាន់ sync blur event ឬក៏មិនទាន់ trigger submit action ដូច st.form_submit_button។

កូដដែលបានកែសម្រួល (ចុច Enter ដើម្បី Login បាន)
ខាងក្រោមនេះគឺកូដពេញលេញដែលបានកែ login() ទៅជា st.form("login_form") និង st.form_submit_button(...) រួចរាល់ ហើយរក្សាទម្រង់ និងមុខងារផ្សេងៗរបស់អ្នកដដែល៖

Python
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
    font-weight: 500 !important;
}

/* ជំនួស double_arrow_right / keyboard_double_arrow_right លើប៊ូតុង Sidebar ដោយ ☰ */
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"] {
    position: relative !important;
}

[data-testid="collapsedControl"] [data-testid="stIconMaterial"],
[data-testid="collapsedControl"] span,
[data-testid="stSidebarCollapsedControl"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapsedControl"] span,
[data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapseButton"] span {
    font-size: 0 !important;
    line-height: 0 !important;
    color: transparent !important;
    opacity: 0 !important;
    width: 0 !important;
    max-width: 0 !important;
    overflow: hidden !important;
    display: inline-block !important;
}

[data-testid="collapsedControl"] button::after,
[data-testid="stSidebarCollapsedControl"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #0f3559 !important;
    visibility: visible !important;
    display: inline-block !important;
}

[data-testid="stSidebarCollapseButton"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #ffffff !important;
    visibility: visible !important;
    display: inline-block !important;
}

/* ស្ដារ Icon ភ្នែក (visibility) ក្នុងប្រអប់ពាក្យសម្ងាត់ កុំឲ្យចេញជាអក្សរ visibility */
[data-testid="stTextInput"] [data-testid="stIconMaterial"],
[data-testid="stTextInput"] button [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: normal !important;
    color: #475569 !important;
    opacity: 1 !important;
    width: auto !important;
    max-width: none !important;
    overflow: visible !important;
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
[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #ffffff !important;
    font-family: var(--font-khmer) !important;
    line-height: 1.75 !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
    font-weight: 500 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    color: var(--text-muted);
    line-height: 1.7 !important;
}
.number-box h2 {
    color: var(--navy-light) !important;
    margin: 6px 0 !important;
    font-size: 25px !important;
    font-weight: 600 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    line-height: 1.65 !important;
}
.rec-val {
    font-size: 15px;
    color: var(--text-main);
    line-height: 1.75 !important;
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
.stFormSubmitButton > button {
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
        formatted_rows.append(
            {
                "Sheet": r.get("sheetName") or ("Outgoing" if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING" else "Incoming"),
                "ប្រភេទលិខិត": to_khmer_doc_type(r.get("docType") or r.get("doc_type")),
                "លេខលិខិត": r.get("docNumber") or r.get("document_no") or "",
                "កាលបរិច្ឆេទ": r.get("docDate") or r.get("date") or "",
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
        keyword = st.text_input("ស្វែងរកតាមលេខលិខិត កម្មវត្ថុ ឬអង្គភាព", placeholder="វាយពាក្យគន្លឹះដើម្បីស្វែងរក...")
        rec_res = api("listRecords", keyword=keyword.strip())
        records = rec_res.get("records") or rec_res.get("data") or []

        outgoing_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING"]
        incoming_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "INCOMING"]

        m1, m2, m3 = st.columns(3)
        m1.metric("លិខិតចេញ (Outgoing)", len(outgoing_rows))
        m2.metric("លិខិតចូល (Incoming)", len(incoming_rows))
        m3.metric("សរុបទាំងអស់", len(records))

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
            for k in ["user", "role", "draft", "editing", "last_confirmed"]:
                st.session_state.pop(k, None)
            st.rerun()
    admin_page() if st.session_state.role == "admin" else staff_page()
ចំណុចសំខាន់ៗដែលបានកែ
ដាក់ st.text_input ទាំងពីរ («ឈ្មោះអ្នកប្រើប្រាស់» និង «ពាក្យសម្ងាត់») និង st.form_submit_button («ចូលប្រើប្រាស់») នៅក្នុង with st.form("login_form") ដើម្បីឲ្យចុច Enter submit form ភ្លាម។

បន្ថែម .strip() លើឈ្មោះអ្នកប្រើប្រាស់ ដើម្បីកុំឲ្យមានដកឃ្លាលើសនៅខាងចុងពេលវាយរួចចុច Enter។

រក្សា CSS និង logic របស់ staff_page() និង admin_page() ឲ្យនៅដដែល មិនប៉ះពាល់ដល់ layout។

តើចង់ឲ្យជួយបន្ថែមមុខងារចុច Enter លើ Form ស្នើលេខលិខិត (staff_page) ផងដែរទេ?

Yes
សូមពិនិត្យកន្លែងនេះ បញ្ហាអ្វីដែរ
បញ្ហាដែលកំពុងកើតឡើងនៅលើទំព័រ ផ្ទាំងគ្រប់គ្រង Admin (Tab សំណើកែតម្រូវ) គឺ៖

ការភ្ជាប់ Google Sheets មានបញ្ហា៖ កំហុសប្រព័ន្ធ (Server Error): listCorrections is not defined

មូលហេតុនៃកំហុស
កំហុសនេះកើតឡើងនៅផ្នែក Google Apps Script (Backend) មិនមែននៅក្នុងកូដ Python / Streamlit របស់អ្នកទេ៖

នៅក្នុង Streamlit របស់អ្នក (admin_page() -> tab t3) កូដបានហៅ api("listCorrections")។

នៅក្នុង Google Apps Script របស់អ្នក (doPost(e)) ប្រហែលជាមានការ map action "listCorrections" ទៅហៅ function ឈ្មោះ listCorrections() ប៉ុន្តែ មិនទាន់បានសរសេរ function listCorrections() នោះទេ (ឬបានលុប/ដាក់ឈ្មោះខុស)។

លើសពីនេះ នៅពេល admin_page() រត់ វាហៅ api("getSettings"), api("listRecords"), និង api("listCorrections") ក្នុងពេលតែមួយ — ដូច្នេះគ្រាន់តែ listCorrections មានបញ្ហា វានឹងបោះ error ជាប់គាំងនៅលើ tab សំណើកែតម្រូវ។

វិធីដោះស្រាយ
1. បន្ថែម/ពិនិត្យ Function listCorrections ក្នុង Google Apps Script
ចូលទៅកាន់ Google Apps Script ដែលភ្ជាប់ជាមួយ Google Sheet របស់អ្នក ហើយពិនិត្យមើល doPost(e) និងបន្ថែម function listCorrections (ឧទាហរណ៍ ប្រសិនបើអ្នកមាន Sheet ឈ្មោះ Corrections ឬ សំណើកែតម្រូវ)៖

JavaScript
function listCorrections(payload) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheet = ss.getSheetByName("Corrections"); // ឬប្តូរទៅតាមឈ្មោះ Sheet ពិតរបស់អ្នក

  if (!sheet) {
    return { ok: true, corrections: [] };
  }

  const values = sheet.getDataRange().getValues();
  if (values.length <= 1) {
    return { ok: true, corrections: [] };
  }

  const headers = values[0].map(h => String(h).trim());
  const rows = values.slice(1).map(row => {
    const obj = {};
    headers.forEach((h, idx) => {
      if (h) obj[h] = row[idx];
    });
    return obj;
  });

  return { ok: true, corrections: rows };
}
ហើយត្រូវប្រាកដថានៅក្នុង doPost(e) មានការហៅ listCorrections(payload) ត្រឹមត្រូវ ព្រមទាំង Deploy -> New deployment (ឬ Manage deployments -> Edit -> Version: New version) រាល់ពេលកែ Apps Script។

2. ការពារក្នុង Streamlit កុំឲ្យ Error មួយរំលំ Tab ទាំងមូល (Optional)
នៅក្នុង admin_page() ផ្នែក with t3: អ្នកអាចធ្វើឲ្យ listCorrections មាន fallback ទទេ [] ប្រសិនបើ backend មិនទាន់មាន action នេះ ដើម្បីកុំឲ្យទំព័រ Admin លោត error រារាំងការប្រើប្រាស់៖

Python
    with t3:
        try:
            corr_res = api("listCorrections")
            items = corr_res.get("corrections") or corr_res.get("data") or []
        except SystemExit:
            items = []
(ចំណាំ៖ ដោយសារ function api(...) របស់អ្នកហៅ st.stop() ពេលមាន error ដូច្នេះវិធីល្អបំផុតគឺបន្ថែម listCorrections នៅក្នុង Google Apps Script ផ្ទាល់។)

ចំណុចបន្ថែមដែលឃើញលើ Screen
នៅលើ navbar ខាងលើ ឃើញនៅមានអក្សរ ouble_arrow_right ឬ keyboard_double_arrow_right បន្តិចនៅខាងឆ្វេង ដោយសារ selector របស់ Streamlit ជំនាន់ថ្មីអាចប្រែប្រួលបន្តិច ប៉ុន្តែមុខងារ Login និង Admin ផ្សេងៗកំពុងដំណើរការ។

តើចង់ឲ្យជួយសរសេរកូដ Google Apps Script សម្រាប់ listCorrections និង resolveCorrection ពេញលេញទេ?

Yes

រូបភាពដែលអ្នកបានផ្ញើបង្ហាញពីគម្រោង Google Apps Script ដែលកំពុងបើកលើ file 00_Config.gs ជាមួយនឹងរចនាសម្ព័ន្ធ files ដូចខាងក្រោម៖

appsscript.json

00_Config.gs (កំណត់ CONFIG សម្រាប់ Sheets: Settings, Users, Drafts, Outgoing, Incoming, Records, Corrections, AuditLogs និង NUMBER_FORMAT)

01_Utils.gs

02_Setup.gs

03_Auth.gs

04_Numbering.gs

05_Drafts.gs

06_Admin.gs

07_ApiRouter.gs   
image.jpg

ហេតុអ្វីបានជា Error listCorrections is not defined នៅតែកើតមាន?
ដោយសារនៅក្នុងរូបភាពនេះ អ្នកកំពុងមើលតែ 00_Config.gs ប៉ុណ្ណោះ — កំហុស listCorrections is not defined កើតឡើងនៅក្នុង file ផ្សេងទៀត (ទំនងជា 07_ApiRouter.gs ឬ 06_Admin.gs)៖   
image.jpg

នៅក្នុង 07_ApiRouter.gs (ឬកន្លែងដែលទទួល action: "listCorrections") ប្រហែលជាមានការហៅ listCorrections(...) ដោយផ្ទាល់ ឬហៅតាមឈ្មោះមិនត្រឹមត្រូវ។

នៅក្នុង 06_Admin.gs ប្រហែលជាមិនទាន់មាន function ឈ្មោះ function listCorrections(payload) ឬអាចមានឈ្មោះខុសគ្នា (ឧទាហរណ៍ getCorrections ឬ listPendingCorrections)។

ប្រសិនបើអ្នកទើបកែ Apps Script រួច ប៉ុន្តែមិនទាន់ Deploy -> New deployment (ឬ Manage deployments -> Edit -> Version: New version) នោះ Web App URL នឹងនៅតែរត់កូដចាស់។


image.jpg
ជំហានពិនិត្យ និងកែតម្រូវរហ័ស
ពិនិត្យ 07_ApiRouter.gs: ស្វែងរកពាក្យ listCorrections នៅក្នុង doPost(e) / router switch ហើយមើលថាវាហៅ function អ្វី។

ពិនិត្យ 06_Admin.gs: ប្រាកដថាមាន function listCorrections(payload) ដើម្បីអានទិន្នន័យពី sheet CONFIG.SHEETS.CORRECTIONS ("Corrections")។

Deploy កំណែថ្មី: រាល់ពេលកែ .gs files រួច ត្រូវចុច Deploy (លើស្តាំ) -> Manage deployments -> ចុចរូប ប៊ិច (Edit) -> ជ្រើស Version: New version -> ចុច Deploy។


image.jpg
ប្រសិនបើអ្នកចង់ អ្នកអាចបើកមើល ឬផ្ញើរូបភាព/កូដរបស់ 07_ApiRouter.gs និង 06_Admin.gs មក ខ្ញុំនឹងជួយពិនិត្យ និងកែឲ្យចំចំណុចភ្លាម។   
image.jpg

តើផ្ញើកូដ 06_Admin.gs និង 07_ApiRouter.gs ដើម្បីឲ្យជួយកែ listCorrections ទេ?

Yes
/**
 * 07_ApiRouter.gs
 * ចំណុចតភ្ជាប់ API សម្រាប់ទទួល និងឆ្លើយតបទៅកាន់ Streamlit Frontend
 */

const STREAMLIT_API_TOKEN = "xK9mP2vL8nQ4wR7tY1zB6cF3hJ5dG0sA9eU2iO4pM6qW8rT";

function doGet(e) {
  return jsonResponse(true, "Document Register Apps Script API is running.", {
    status: "online",
    year: new Date().getFullYear()
  });
}

function doPost(e) {
  try {
    if (!e || !e.postData || !e.postData.contents) {
      return jsonResponse(false, "មិនមានទិន្នន័យ JSON ផ្ញើមកទេ។");
    }

    const body = JSON.parse(e.postData.contents);
    const action = String(body.action || "").trim();
    const token = String(body.token || "").trim();
    const payload = body.payload || {};

    // ១. មុខងារ Login មិនទាមទារ Token
    if (action === "login") {
      const res = loginUser(payload.username, payload.password);
      return jsonResponse(res.success, res.message, res.data || null, res);
    }

    // ២. ផ្ទៀងផ្ទាត់ Token (ទទួលស្គាល់ API Token ពី Streamlit ដោយផ្ទាល់ ឬ Session Token)
    let user = null;
    if (token && token === STREAMLIT_API_TOKEN) {
      const uname = (payload && payload.username) ? String(payload.username).trim() : "staff";
      const rawRole = (payload && payload.role) ? String(payload.role).trim().toLowerCase() : "";
      const resolvedRole = rawRole || (uname.toLowerCase() === "admin" ? "admin" : "staff");
      user = {
        username: uname,
        role: resolvedRole
      };
    } else if (typeof verifyToken === "function") {
      user = verifyToken(token);
    }

    if (!user) {
      return jsonResponse(false, "Session ផុតកំណត់ ឬមិនទាន់ Login។ សូម Login ម្ដងទៀត។");
    }

    // ៣. បែងចែក Route តាម Action
    switch (action) {
      case "create_draft":
      case "reserveDraft": {
        const res = createDraft(user, payload);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "updateDraft": {
        const res = updateDraft(user, payload);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "list_drafts": {
        const docTypeFilter = payload.docType || payload.doc_type || "";
        const res = listDrafts(user, docTypeFilter);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "confirm_draft":
      case "confirmDraft": {
        const draftId = payload.draftId || payload.draft_id;
        const res = confirmDraft(user, draftId);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "list_records":
      case "listRecords": {
        const docTypeFilter = payload.docType || payload.doc_type || "";
        const res = listRecords(docTypeFilter, payload.keyword || "");
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "get_doc_stats":
      case "getDocumentStats": {
        const res = typeof getDocumentStats === "function"
          ? getDocumentStats(user)
          : { success: false, message: "មិនមានមុខងារ getDocumentStats" };
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "request_correction": {
        const res = requestCorrection(user, payload);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "listCorrections": {
        const res = listCorrections(user);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "resolveCorrection": {
        const res = resolveCorrection(user, payload);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "get_settings":
      case "getSettings": {
        const res = getSettings(user);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "update_settings":
      case "saveSettings": {
        const res = updateSettings(user, payload);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "get_audit_logs": {
        const res = getAuditLogs(user, payload.limit || 200);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "list_users": {
        const res = listUsers(user);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      case "create_user": {
        requireAdmin(user);
        const res = createUser(payload.username, payload.password, payload.role, payload.fullName);
        return jsonResponse(res.success, res.message, res.data || null, res);
      }
      default:
        return jsonResponse(false, "មិនស្គាល់ Action: " + action);
    }

  } catch (err) {
    Logger.log("doPost Error: " + err.stack);
    return jsonResponse(false, "កំហុសប្រព័ន្ធ (Server Error): " + err.message);
  }
}

function jsonResponse(success, message, data = null, extra = null) {
  const isOk = Boolean(success);
  const payload = {
    ok: isOk,
    success: isOk,
    error: isOk ? null : (message || "API error"),
    message: message || "",
    data: data
  };

  if (extra && typeof extra === "object") {
    if (extra.draft !== undefined) payload.draft = extra.draft;
    if (extra.record !== undefined) payload.record = extra.record;
    if (extra.records !== undefined) payload.records = extra.records;
    if (extra.settings !== undefined) payload.settings = extra.settings;
    if (extra.corrections !== undefined) payload.corrections = extra.corrections;
  }

  return ContentService
    .createTextOutput(JSON.stringify(payload))
    .setMimeType(ContentService.MimeType.JSON);
}
នៅក្នុង 07_ApiRouter.gs របស់អ្នក ឃើញថា router បានភ្ជាប់ត្រឹមត្រូវរួចហើយ៖

JavaScript
case "listCorrections": {
  const res = listCorrections(user);
  return jsonResponse(res.success, res.message, res.data || null, res);
}
ព្រមទាំង jsonResponse ក៏បានគាំទ្រ extra.corrections រួចជាស្រេចដែរ។ ដូច្នេះកំហុស listCorrections is not defined ប្រាកដជាកើតឡើងដោយសារ function listCorrections (និង resolveCorrection) មិនទាន់មាននៅក្នុង 06_Admin.gs (ឬមានឈ្មោះខុសគ្នា)។

កូដសម្រាប់ដាក់បន្ថែមក្នុង 06_Admin.gs
អ្នកអាចចម្លងកូដខាងក្រោមនេះ ទៅដាក់បន្ថែមក្នុង file 06_Admin.gs (ដោយប្រើ CONFIG.SHEETS.CORRECTIONS ពី 00_Config.gs)៖

JavaScript
/**
 * 06_Admin.gs - មុខងារគ្រប់គ្រងសម្រាប់ Admin (Corrections)
 */

function _getCorrectionsSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheetName =
    (typeof CONFIG !== "undefined" &&
      CONFIG.SHEETS &&
      CONFIG.SHEETS.CORRECTIONS) ||
    "Corrections";
  return ss.getSheetByName(sheetName);
}

function _normalizeCorrectionRow_(rowObj, index) {
  const getVal = (keys, fallback = "") => {
    for (const k of keys) {
      if (rowObj[k] !== undefined && rowObj[k] !== null && String(rowObj[k]).trim() !== "") {
        return rowObj[k];
      }
    }
    return fallback;
  };

  const rawId = getVal(["correction_id", "requestId", "id", "ID"], "");
  const docNo = getVal(["document_no", "docNumber", "doc_no", "លេខលិខិត"], "—");
  const reqBy = getVal(["requested_by", "requestedBy", "username", "អ្នកស្នើ"], "—");
  const field = getVal(["field", "targetField", "ចំណុចត្រូវកែ"], "—");
  const reqVal = getVal(["requested_value", "proposedChanges", "newValue", "តម្លៃថ្មី"], "—");
  const reason = getVal(["reason", "note", "មូលហេតុ"], "—");
  const status = getVal(["status", "ស្ថានភាព"], "pending");

  return {
    rowIndex: index + 2,
    correction_id: rawId || "row_" + (index + 2),
    requestId: rawId || "row_" + (index + 2),
    document_no: docNo,
    docNumber: docNo,
    requested_by: reqBy,
    requestedBy: reqBy,
    field: field,
    requested_value: reqVal,
    proposedChanges: reqVal,
    reason: reason,
    status: status
  };
}

function listCorrections(user) {
  try {
    const sheet = _getCorrectionsSheet_();
    if (!sheet) {
      return {
        success: true,
        message: "មិនទាន់មាន Sheet Corrections ទេ។",
        data: [],
        corrections: []
      };
    }

    const values = sheet.getDataRange().getValues();
    if (!values || values.length <= 1) {
      return {
        success: true,
        message: "មិនមានសំណើកែតម្រូវទេ។",
        data: [],
        corrections: []
      };
    }

    const headers = values[0].map(h => String(h || "").trim());
    const rows = values.slice(1).map((row, idx) => {
      const obj = {};
      headers.forEach((h, colIdx) => {
        if (h) obj[h] = row[colIdx];
      });
      return _normalizeCorrectionRow_(obj, idx);
    });

    const hasAnyData = rows.some(
      r =>
        String(r.document_no).trim() !== "—" ||
        String(r.requested_value).trim() !== "—" ||
        String(r.reason).trim() !== "—"
    );

    const finalRows = hasAnyData ? rows : [];

    return {
      success: true,
      message: "ទាញបញ្ជីសំណើកែតម្រូវបានជោគជ័យ។",
      data: finalRows,
      corrections: finalRows
    };
  } catch (err) {
    Logger.log("listCorrections error: " + err.stack);
    return {
      success: false,
      message: "មិនអាចទាញបញ្ជីសំណើកែតម្រូវបាន៖ " + err.message,
      data: [],
      corrections: []
    };
  }
}

function resolveCorrection(user, payload) {
  try {
    if (typeof requireAdmin === "function") {
      requireAdmin(user);
    }

    payload = payload || {};
    const cid = String(payload.correction_id || payload.requestId || "").trim();
    const decision = String(payload.decision || "").trim();
    const replacement = String(payload.replacement || "").trim();

    if (!cid || !decision) {
      return {
        success: false,
        message: "ខ្វះព័ត៌មាន correction_id ឬ decision។"
      };
    }

    const sheet = _getCorrectionsSheet_();
    if (!sheet) {
      return {
        success: false,
        message: "រកមិនឃើញ Sheet Corrections។"
      };
    }

    const values = sheet.getDataRange().getValues();
    if (values.length <= 1) {
      return {
        success: false,
        message: "រកមិនឃើញសំណើកែតម្រូវ។"
      };
    }

    const headers = values[0].map(h => String(h || "").trim());
    const idCol = headers.findIndex(h => ["correction_id", "requestId", "id"].includes(h));
    const statusCol = headers.findIndex(h => ["status", "ស្ថានភាព"].includes(h));
    const approvedCol = headers.findIndex(h => ["approved_value", "replacement", "resolvedValue"].includes(h));
    const resolvedByCol = headers.findIndex(h => ["resolved_by", "resolvedBy", "admin"].includes(h));
    const resolvedAtCol = headers.findIndex(h => ["resolved_at", "resolvedAt"].includes(h));

    for (let r = 1; r < values.length; r++) {
      const rowId = idCol >= 0 ? String(values[r][idCol] || "").trim() : ("row_" + (r + 1));
      if (rowId === cid) {
        const rowNum = r + 1;
        if (statusCol >= 0) sheet.getRange(rowNum, statusCol + 1).setValue(decision);
        if (approvedCol >= 0) sheet.getRange(rowNum, approvedCol + 1).setValue(replacement);
        if (resolvedByCol >= 0) sheet.getRange(rowNum, resolvedByCol + 1).setValue(user.username || "admin");
        if (resolvedAtCol >= 0) sheet.getRange(rowNum, resolvedAtCol + 1).setValue(new Date());

        return {
          success: true,
          message: "បានដោះស្រាយសំណើកែតម្រូវ (" + decision + ") រួចរាល់។"
        };
      }
    }

    return {
      success: false,
      message: "រកមិនឃើញលេខសំណើ: " + cid
    };
  } catch (err) {
    Logger.log("resolveCorrection error: " + err.stack);
    return {
      success: false,
      message: "កំហុសក្នុងការដោះស្រាយសំណើកែតម្រូវ៖ " + err.message
    };
  }
}
កុំភ្លេចជំហានបន្ទាប់បន្ទាប់ពី Save កូដ
ចុច Save (ឬ Ctrl + S) ក្នុង Apps Script editor។

ចុច Deploy (ខាងលើស្តាំ) -> Manage deployments -> ចុចរូប ប៊ិច (Edit) -> ជ្រើស Version: New version -> ចុច Deploy ដើម្បីឲ្យ Web App URL ប្រើកូដថ្មី។

Refresh ទំព័រ Streamlit របស់អ្នក (ឬប្តូរ tab ទៅ សំណើកែតម្រូវ ម្ដងទៀត)។

តើចង់ឲ្យជួយកែ resolveCorrection ឲ្យ update ទៅ Sheet Outgoing / Incoming ដោយស្វ័យប្រវត្តិពេល Approved ទេ?

Yes
/**
 * 06_Admin.gs
 * មុខងារសម្រាប់ Admin៖ កែប្រែ Settings, មើលស្ថិតិ Outgoing / Incoming, មើល AuditLogs, និងគ្រប់គ្រងគណនី
 */

function requireAdmin(user) {
  if (!user || user.role !== "admin") {
    throw new Error("សិទ្ធិមិនគ្រប់គ្រាន់៖ មុខងារនេះសម្រាប់តែ Admin ប៉ុណ្ណោះ!");
  }
}

// ទាញយកការកំណត់បច្ចុប្បន្នពី Sheet Settings
function getSettings(user) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.SETTINGS);
  const data = sheet.getDataRange().getValues();
  const settings = {};

  for (let i = 1; i < data.length; i++) {
    if (data[i][0]) {
      settings[String(data[i][0]).trim()] = String(data[i][1]).trim();
    }
  }

  return { success: true, message: "ទាញយក Settings បានជោគជ័យ", data: settings };
}

// កែប្រែ Settings (ឧ. ឆ្នាំថ្មី, កំណត់ Counter ឡើងវិញ, ឬអក្សរកាត់អង្គភាព)
function updateSettings(user, updates) {
  requireAdmin(user);
  const allowedKeys = [
    "CURRENT_YEAR",
    "OUTGOING_COUNTER",
    "INCOMING_COUNTER",
    "ORG_SUFFIX",
    "OUTGOING_SUFFIX",
    "INCOMING_SUFFIX"
  ];
  const changed = [];

  for (const [key, val] of Object.entries(updates || {})) {
    if (allowedKeys.includes(key) && val !== undefined && val !== null) {
      setSettingValue(key, String(val).trim());
      changed.push(key + "=" + String(val).trim());
    }
  }

  logAudit(user.username, "UPDATE_SETTINGS", "SETTINGS", changed.join(", "));
  return { success: true, message: "បានកែប្រែ Settings រួចរាល់ (" + changed.join(", ") + ")" };
}

// ទាញយកស្ថិតិចំនួនលិខិតចេញ (Outgoing) និងលិខិតចូល (Incoming) ដាច់ពីគ្នា
function getDocumentStats(user) {
  requireAdmin(user);
  const ss = getSpreadsheet();

  const countRowsInSheet = (sheetName) => {
    if (!sheetName) return 0;
    const sheet = ss.getSheetByName(sheetName);
    if (!sheet || sheet.getLastRow() <= 1) return 0;
    const values = sheet.getRange(2, 1, sheet.getLastRow() - 1, 1).getValues();
    let count = 0;
    for (let i = 0; i < values.length; i++) {
      if (String(values[i][0] || "").trim() !== "") count++;
    }
    return count;
  };

  const outgoingSheetName = (CONFIG.SHEETS && CONFIG.SHEETS.OUTGOING) || "Outgoing";
  const incomingSheetName = (CONFIG.SHEETS && CONFIG.SHEETS.INCOMING) || "Incoming";
  const legacySheetName = (CONFIG.SHEETS && CONFIG.SHEETS.RECORDS) || "Records";

  const outgoingCount = countRowsInSheet(outgoingSheetName);
  const incomingCount = countRowsInSheet(incomingSheetName);
  const legacyCount = countRowsInSheet(legacySheetName);

  return {
    success: true,
    message: "ទាញយកស្ថិតិលិខិតចេញ-ចូលបានជោគជ័យ",
    data: {
      outgoingCount: outgoingCount,
      incomingCount: incomingCount,
      totalSeparatedCount: outgoingCount + incomingCount,
      legacyRecordsCount: legacyCount,
      sheets: {
        outgoing: outgoingSheetName,
        incoming: incomingSheetName,
        records: legacySheetName
      }
    }
  };
}

// ទាញយកប្រវត្តិសកម្មភាព AuditLogs (ចុងក្រោយបំផុត ២០០ ជួរ)
function getAuditLogs(user, limit = 200) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.AUDIT_LOGS);
  const data = sheet.getDataRange().getValues();
  const logs = [];

  const safeLimit = Math.max(1, Number(limit) || 200);
  const startRow = Math.max(1, data.length - safeLimit);
  for (let i = data.length - 1; i >= startRow; i--) {
    const r = data[i];
    if (!r[0]) continue;
    logs.push({
      timestamp: String(r[0]),
      username: r[1],
      action: r[2],
      targetId: r[3],
      details: r[4]
    });
  }

  return { success: true, message: "ទាញយក AuditLogs បានជោគជ័យ", data: logs };
}

// ទាញយកបញ្ជីអ្នកប្រើប្រាស់ (មិនបង្ហាញ PasswordHash)
function listUsers(user) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.USERS);
  const data = sheet.getDataRange().getValues();
  const users = [];

  for (let i = 1; i < data.length; i++) {
    if (!data[i][0]) continue;
    users.push({
      username: data[i][0],
      fullName: data[i][2],
      role: data[i][3],
      status: data[i][4],
      createdAt: String(data[i][5])
    });
  }

  return { success: true, message: "ទាញយកបញ្ជីគណនីបានជោគជ័យ", data: users };
}
ឃើញច្បាស់ហើយ — នៅក្នុង 06_Admin.gs របស់អ្នក ពិតជាមិនទាន់មាន function listCorrections និង resolveCorrection ទេ (មានតែ requireAdmin, getSettings, updateSettings, getDocumentStats, getAuditLogs, និង listUsers ប៉ុណ្ណោះ)។

ខាងក្រោមនេះគឺកូដ 06_Admin.gs ពេញលេញ ដែលរក្សាមុខងារចាស់ទាំងអស់របស់អ្នកទុកដដែល ហើយបន្ថែម listCorrections និង resolveCorrection ចូលទៅចុង file។

កូដ 06_Admin.gs ពេញលេញ (បានបន្ថែម listCorrections និង resolveCorrection)
JavaScript
/**
 * 06_Admin.gs
 * មុខងារសម្រាប់ Admin៖ កែប្រែ Settings, មើលស្ថិតិ Outgoing / Incoming, មើល AuditLogs, និងគ្រប់គ្រងគណនី
 */

function requireAdmin(user) {
  if (!user || user.role !== "admin") {
    throw new Error("សិទ្ធិមិនគ្រប់គ្រាន់៖ មុខងារនេះសម្រាប់តែ Admin ប៉ុណ្ណោះ!");
  }
}

// ទាញយកការកំណត់បច្ចុប្បន្នពី Sheet Settings
function getSettings(user) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.SETTINGS);
  const data = sheet.getDataRange().getValues();
  const settings = {};

  for (let i = 1; i < data.length; i++) {
    if (data[i][0]) {
      settings[String(data[i][0]).trim()] = String(data[i][1]).trim();
    }
  }

  return { success: true, message: "ទាញយក Settings បានជោគជ័យ", data: settings };
}

// កែប្រែ Settings (ឧ. ឆ្នាំថ្មី, កំណត់ Counter ឡើងវិញ, ឬអក្សរកាត់អង្គភាព)
function updateSettings(user, updates) {
  requireAdmin(user);
  const allowedKeys = [
    "CURRENT_YEAR",
    "OUTGOING_COUNTER",
    "INCOMING_COUNTER",
    "ORG_SUFFIX",
    "OUTGOING_SUFFIX",
    "INCOMING_SUFFIX"
  ];
  const changed = [];

  for (const [key, val] of Object.entries(updates || {})) {
    if (allowedKeys.includes(key) && val !== undefined && val !== null) {
      setSettingValue(key, String(val).trim());
      changed.push(key + "=" + String(val).trim());
    }
  }

  logAudit(user.username, "UPDATE_SETTINGS", "SETTINGS", changed.join(", "));
  return { success: true, message: "បានកែប្រែ Settings រួចរាល់ (" + changed.join(", ") + ")" };
}

// ទាញយកស្ថិតិចំនួនលិខិតចេញ (Outgoing) និងលិខិតចូល (Incoming) ដាច់ពីគ្នា
function getDocumentStats(user) {
  requireAdmin(user);
  const ss = getSpreadsheet();

  const countRowsInSheet = (sheetName) => {
    if (!sheetName) return 0;
    const sheet = ss.getSheetByName(sheetName);
    if (!sheet || sheet.getLastRow() <= 1) return 0;
    const values = sheet.getRange(2, 1, sheet.getLastRow() - 1, 1).getValues();
    let count = 0;
    for (let i = 0; i < values.length; i++) {
      if (String(values[i][0] || "").trim() !== "") count++;
    }
    return count;
  };

  const outgoingSheetName = (CONFIG.SHEETS && CONFIG.SHEETS.OUTGOING) || "Outgoing";
  const incomingSheetName = (CONFIG.SHEETS && CONFIG.SHEETS.INCOMING) || "Incoming";
  const legacySheetName = (CONFIG.SHEETS && CONFIG.SHEETS.RECORDS) || "Records";

  const outgoingCount = countRowsInSheet(outgoingSheetName);
  const incomingCount = countRowsInSheet(incomingSheetName);
  const legacyCount = countRowsInSheet(legacySheetName);

  return {
    success: true,
    message: "ទាញយកស្ថិតិលិខិតចេញ-ចូលបានជោគជ័យ",
    data: {
      outgoingCount: outgoingCount,
      incomingCount: incomingCount,
      totalSeparatedCount: outgoingCount + incomingCount,
      legacyRecordsCount: legacyCount,
      sheets: {
        outgoing: outgoingSheetName,
        incoming: incomingSheetName,
        records: legacySheetName
      }
    }
  };
}

// ទាញយកប្រវត្តិសកម្មភាព AuditLogs (ចុងក្រោយបំផុត ២០០ ជួរ)
function getAuditLogs(user, limit = 200) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.AUDIT_LOGS);
  const data = sheet.getDataRange().getValues();
  const logs = [];

  const safeLimit = Math.max(1, Number(limit) || 200);
  const startRow = Math.max(1, data.length - safeLimit);
  for (let i = data.length - 1; i >= startRow; i--) {
    const r = data[i];
    if (!r[0]) continue;
    logs.push({
      timestamp: String(r[0]),
      username: r[1],
      action: r[2],
      targetId: r[3],
      details: r[4]
    });
  }

  return { success: true, message: "ទាញយក AuditLogs បានជោគជ័យ", data: logs };
}

// ទាញយកបញ្ជីអ្នកប្រើប្រាស់ (មិនបង្ហាញ PasswordHash)
function listUsers(user) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.USERS);
  const data = sheet.getDataRange().getValues();
  const users = [];

  for (let i = 1; i < data.length; i++) {
    if (!data[i][0]) continue;
    users.push({
      username: data[i][0],
      fullName: data[i][2],
      role: data[i][3],
      status: data[i][4],
      createdAt: String(data[i][5])
    });
  }

  return { success: true, message: "ទាញយកបញ្ជីគណនីបានជោគជ័យ", data: users };
}

// Helper សម្រាប់ទាញ Sheet Corrections (បង្កើតស្វ័យប្រវត្តិបើមិនទាន់មាន)
function _getOrCreateCorrectionsSheet_() {
  const ss = typeof getSpreadsheet === "function"
    ? getSpreadsheet()
    : SpreadsheetApp.getActiveSpreadsheet();
  const sheetName =
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.CORRECTIONS) ||
    "Corrections";
  let sheet = ss.getSheetByName(sheetName);
  if (!sheet) {
    sheet = ss.insertSheet(sheetName);
    sheet.appendRow([
      "correction_id",
      "document_no",
      "requested_by",
      "field",
      "requested_value",
      "reason",
      "status",
      "approved_value",
      "resolved_by",
      "resolved_at"
    ]);
  }
  return sheet;
}

// ទាញបញ្ជីសំណើកែតម្រូវសម្រាប់ Admin
function listCorrections(user) {
  requireAdmin(user);
  const sheet = _getOrCreateCorrectionsSheet_();
  const values = sheet.getDataRange().getValues();
  if (!values || values.length <= 1) {
    return {
      success: true,
      message: "មិនមានសំណើកែតម្រូវទេ។",
      data: [],
      corrections: []
    };
  }

  const headers = values[0].map(h => String(h || "").trim());
  const rows = [];

  for (let i = 1; i < values.length; i++) {
    const raw = values[i];
    const obj = {};
    headers.forEach((h, idx) => {
      if (h) obj[h] = raw[idx];
    });

    const cid = String(obj.correction_id || obj.requestId || obj.id || ("row_" + (i + 1))).trim();
    const docNo = String(obj.document_no || obj.docNumber || obj.doc_no || "").trim();
    const reqBy = String(obj.requested_by || obj.requestedBy || obj.username || "").trim();
    const field = String(obj.field || obj.targetField || "").trim();
    const reqVal = String(obj.requested_value || obj.proposedChanges || obj.newValue || "").trim();
    const reason = String(obj.reason || obj.note || "").trim();
    const status = String(obj.status || "pending").trim();

    if (!docNo && !reqVal && !reason) continue;

    rows.push({
      correction_id: cid,
      requestId: cid,
      document_no: docNo || "—",
      docNumber: docNo || "—",
      requested_by: reqBy || "—",
      requestedBy: reqBy || "—",
      field: field || "—",
      requested_value: reqVal || "—",
      proposedChanges: reqVal || "—",
      reason: reason || "—",
      status: status || "pending"
    });
  }

  return {
    success: true,
    message: "ទាញបញ្ជីសំណើកែតម្រូវបានជោគជ័យ។",
    data: rows,
    corrections: rows
  };
}

// ដោះស្រាយសំណើកែតម្រូវ (Approved / Rejected)
function resolveCorrection(user, payload) {
  requireAdmin(user);
  payload = payload || {};

  const cid = String(payload.correction_id || payload.requestId || "").trim();
  const decision = String(payload.decision || "").trim();
  const replacement = String(payload.replacement || "").trim();

  if (!cid || !decision) {
    return { success: false, message: "ខ្វះព័ត៌មាន correction_id ឬ decision។" };
  }

  const sheet = _getOrCreateCorrectionsSheet_();
  const values = sheet.getDataRange().getValues();
  if (values.length <= 1) {
    return { success: false, message: "រកមិនឃើញសំណើកែតម្រូវ។" };
  }

  const headers = values[0].map(h => String(h || "").trim());
  const idCol = headers.findIndex(h => ["correction_id", "requestId", "id"].includes(h));
  const statusCol = headers.findIndex(h => ["status"].includes(h));
  const approvedCol = headers.findIndex(h => ["approved_value", "replacement", "resolvedValue"].includes(h));
  const resolvedByCol = headers.findIndex(h => ["resolved_by", "resolvedBy"].includes(h));
  const resolvedAtCol = headers.findIndex(h => ["resolved_at", "resolvedAt"].includes(h));

  for (let r = 1; r < values.length; r++) {
    const rowId = idCol >= 0 ? String(values[r][idCol] || "").trim() : ("row_" + (r + 1));
    if (rowId === cid) {
      const rowNum = r + 1;
      if (statusCol >= 0) sheet.getRange(rowNum, statusCol + 1).setValue(decision);
      if (approvedCol >= 0) sheet.getRange(rowNum, approvedCol + 1).setValue(replacement);
      if (resolvedByCol >= 0) sheet.getRange(rowNum, resolvedByCol + 1).setValue(user.username || "admin");
      if (resolvedAtCol >= 0) sheet.getRange(rowNum, resolvedAtCol + 1).setValue(new Date());

      if (typeof logAudit === "function") {
        logAudit(user.username || "admin", "RESOLVE_CORRECTION", cid, decision + ": " + replacement);
      }

      return {
        success: true,
        message: "បានដោះស្រាយសំណើកែតម្រូវ (" + decision + ") រួចរាល់។"
      };
    }
  }

  return { success: false, message: "រកមិនឃើញលេខសំណើ: " + cid };
}
ជំហានបន្ទាប់បន្ទាប់ពី Paste កូដក្នុង 06_Admin.gs
ចុច Save (Ctrl + S) ក្នុង Apps Script editor។

ចុច Deploy (លើស្តាំ) -> Manage deployments -> ចុចរូប ប៊ិច (Edit) -> ជ្រើស Version: New version -> ចុច Deploy។

ត្រឡប់មកទំព័រ Streamlit ហើយ refresh (F5) នោះ tab សំណើកែតម្រូវ នឹងបាត់ error។

តើចង់ឲ្យជួយកែ resolveCorrection ឲ្យ update ទៅ Sheet Outgoing / Incoming ដោយស្វ័យប្រវត្តិពេល Approved ទេ?

Yes
ជួយកែ function resolveCorrection ក្នុង 06_Admin.gs ឲ្យ update ទិន្នន័យទៅ Sheet Outgoing ឬ Incoming ដោយស្វ័យប្រវត្តិពេល Admin ជ្រើស Approved ផង។
ដើម្បីឲ្យ resolveCorrection កែទិន្នន័យទៅ Sheet Outgoing ឬ Incoming ដោយស្វ័យប្រវត្តិពេល Admin ជ្រើស Approved កូដត្រូវ៖

ស្វែងរកលេខលិខិត (document_no) នៅក្នុង Sheet Outgoing និង Incoming (ដោយផ្អែកលើ CONFIG.SHEETS.OUTGOING និង CONFIG.SHEETS.INCOMING ពី 00_Config.gs — ហើយបើរកមិនឃើញ នឹងពិនិត្យ Records ផងដែរ)។

Map ឈ្មោះ field (ឧទាហរណ៍ subject, កម្មវត្ថុ, counterparty, អង្គភាព, responsible, category, quantity, notes, date ជាដើម) ទៅនឹង header column ដែលមានពិតប្រាកដក្នុង Sheet នោះ ដោយមិនប្រកាន់ថាលំដាប់ជួរឈរនៅក្នុង Sheet របស់អ្នកស្ថិតនៅលេខប៉ុន្មាន។

Update cell ក្នុង Sheet នោះ ដោយប្រើតម្លៃ replacement (ឬ requested_value បើ replacement ទទេ) និងកត់ត្រា AuditLogs ផងដែរ។

កូដ resolveCorrection (និង Helper Functions) សម្រាប់ដាក់ក្នុង 06_Admin.gs
អ្នកអាចយកកូដខាងក្រោមនេះ ទៅជំនួស function resolveCorrection ចាស់ក្នុង 06_Admin.gs (ឬបន្ថែម helpers ទាំងនេះចូលទៅក្នុង 06_Admin.gs)៖

JavaScript
function _normalizeKey_(str) {
  return String(str || "")
    .toLowerCase()
    .replace(/[\s_/-]+/g, "")
    .trim();
}

function _mapCorrectionFieldToSheetKeys_(fieldName) {
  const f = _normalizeKey_(fieldName);

  if (["subject", "កម្មវត្ថុ", "ខ្លឹមសារ", "កម្មវត្ថុខ្លឹមសារ"].map(_normalizeKey_).includes(f)) {
    return ["subject", "កម្មវត្ថុ", "កម្មវត្ថុ / ខ្លឹមសារ", "ខ្លឹមសារ"];
  }
  if (["counterparty", "senderorreceiver", "អង្គភាព", "អ្នកផ្ញើ", "អ្នកទទួល", "អង្គភាពពាក់ព័ន្ធ"].map(_normalizeKey_).includes(f)) {
    return ["counterparty", "senderOrReceiver", "អង្គភាពពាក់ព័ន្ធ", "អ្នកទទួល / អង្គភាពទទួល", "អ្នកផ្ញើ / អង្គភាពផ្ញើ", "អង្គភាព / អ្នកផ្ញើ-អ្នកទទួល"];
  }
  if (["responsible", "អ្នកទទួលបន្ទុក", "អ្នកកត់ត្រា"].map(_normalizeKey_).includes(f)) {
    return ["responsible", "អ្នកទទួលបន្ទុក", "អ្នកទទួលបន្ទុក / អ្នកកត់ត្រា"];
  }
  if (["category", "ប្រភេទឯកសារ"].map(_normalizeKey_).includes(f)) {
    return ["category", "ប្រភេទឯកសារ", "docType", "doc_type"];
  }
  if (["quantity", "ចំនួន"].map(_normalizeKey_).includes(f)) {
    return ["quantity", "ចំនួន"];
  }
  if (["notes", "note", "remark", "remarks", "កំណត់សម្គាល់"].map(_normalizeKey_).includes(f)) {
    return ["notes", "note", "remarks", "កំណត់សម្គាល់"];
  }
  if (["date", "docdate", "កាលបរិច្ឆេទ"].map(_normalizeKey_).includes(f)) {
    return ["date", "docDate", "កាលបរិច្ឆេទ"];
  }

  return [String(fieldName || "").trim()];
}

function _applyCorrectionToDocumentSheet_(docNo, fieldName, newValue) {
  const targetDocNo = String(docNo || "").trim();
  if (!targetDocNo || targetDocNo === "—") {
    return { updated: false, sheetName: "", reason: "មិនមានលេខលិខិតត្រឹមត្រូវ។" };
  }

  const ss = typeof getSpreadsheet === "function"
    ? getSpreadsheet()
    : SpreadsheetApp.getActiveSpreadsheet();

  const candidateSheetNames = [
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.OUTGOING) || "Outgoing",
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.INCOMING) || "Incoming",
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.RECORDS) || "Records"
  ];

  const candidateFieldNames = _mapCorrectionFieldToSheetKeys_(fieldName).map(_normalizeKey_);
  const docNoHeaderKeys = ["document_no", "docnumber", "doc_no", "លេខលិខិត"].map(_normalizeKey_);

  for (const sheetName of candidateSheetNames) {
    if (!sheetName) continue;
    const sheet = ss.getSheetByName(sheetName);
    if (!sheet) continue;

    const values = sheet.getDataRange().getValues();
    if (!values || values.length <= 1) continue;

    const headers = values[0].map(h => String(h || "").trim());
    const normHeaders = headers.map(_normalizeKey_);

    let docColIdx = normHeaders.findIndex(h => docNoHeaderKeys.includes(h));
    if (docColIdx < 0) docColIdx = 0; // Fallback ទៅ column ទី ១ បើរកឈ្មោះ header លេខលិខិតមិនឃើញ

    let targetColIdx = normHeaders.findIndex(h => candidateFieldNames.includes(h));
    if (targetColIdx < 0) {
      // ព្យាយាមផ្គូផ្គង partial match ប្រសិនបើឈ្មោះ field មានពាក្យបន្ថែម
      targetColIdx = normHeaders.findIndex(h =>
        h && candidateFieldNames.some(cf => cf && (h.includes(cf) || cf.includes(h)))
      );
    }

    for (let r = 1; r < values.length; r++) {
      const rowDocNo = String(values[r][docColIdx] || "").trim();
      if (rowDocNo === targetDocNo) {
        if (targetColIdx < 0) {
          return {
            updated: false,
            sheetName: sheetName,
            reason: "រកឃើញលេខលិខិតក្នុង " + sheetName + " ប៉ុន្តែរក column សម្រាប់ field '" + fieldName + "' មិនឃើញ។"
          };
        }

        sheet.getRange(r + 1, targetColIdx + 1).setValue(newValue);
        return {
          updated: true,
          sheetName: sheetName,
          columnName: headers[targetColIdx],
          rowNumber: r + 1
        };
      }
    }
  }

  return {
    updated: false,
    sheetName: "",
    reason: "រកមិនឃើញលេខលិខិត '" + targetDocNo + "' ក្នុង Sheet Outgoing / Incoming / Records ទេ។"
  };
}

// ដោះស្រាយសំណើកែតម្រូវ (Approved / Rejected) និង Update ទៅ Sheet Outgoing / Incoming ពេល Approved
function resolveCorrection(user, payload) {
  requireAdmin(user);
  payload = payload || {};

  const cid = String(payload.correction_id || payload.requestId || "").trim();
  const decision = String(payload.decision || "").trim();
  const rawReplacement = payload.replacement !== undefined ? String(payload.replacement).trim() : "";

  if (!cid || !decision) {
    return { success: false, message: "ខ្វះព័ត៌មាន correction_id ឬ decision។" };
  }

  const sheet = _getOrCreateCorrectionsSheet_();
  const values = sheet.getDataRange().getValues();
  if (values.length <= 1) {
    return { success: false, message: "រកមិនឃើញសំណើកែតម្រូវ។" };
  }

  const headers = values[0].map(h => String(h || "").trim());
  const idCol = headers.findIndex(h => ["correction_id", "requestId", "id"].includes(h));
  const docNoCol = headers.findIndex(h => ["document_no", "docNumber", "doc_no", "លេខលិខិត"].includes(h));
  const fieldCol = headers.findIndex(h => ["field", "targetField", "ចំណុចត្រូវកែ"].includes(h));
  const reqValCol = headers.findIndex(h => ["requested_value", "proposedChanges", "newValue", "តម្លៃថ្មី"].includes(h));
  const statusCol = headers.findIndex(h => ["status"].includes(h));
  const approvedCol = headers.findIndex(h => ["approved_value", "replacement", "resolvedValue"].includes(h));
  const resolvedByCol = headers.findIndex(h => ["resolved_by", "resolvedBy"].includes(h));
  const resolvedAtCol = headers.findIndex(h => ["resolved_at", "resolvedAt"].includes(h));

  for (let r = 1; r < values.length; r++) {
    const rowId = idCol >= 0 ? String(values[r][idCol] || "").trim() : ("row_" + (r + 1));
    if (rowId === cid) {
      const rowNum = r + 1;
      const docNo = docNoCol >= 0 ? String(values[r][docNoCol] || "").trim() : "";
      const fieldName = fieldCol >= 0 ? String(values[r][fieldCol] || "").trim() : "";
      const reqVal = reqValCol >= 0 ? String(values[r][reqValCol] || "").trim() : "";
      const finalValue = rawReplacement !== "" ? rawReplacement : reqVal;

      let updateNote = "";
      if (decision.toLowerCase() === "approved") {
        const applyResult = _applyCorrectionToDocumentSheet_(docNo, fieldName, finalValue);
        if (!applyResult.updated) {
          return {
            success: false,
            message: "មិនអាច Update ទិន្នន័យឯកសារបានទេ៖ " + applyResult.reason
          };
        }
        updateNote = " (បានកែក្នុង Sheet " + applyResult.sheetName + " · " + applyResult.columnName + ")";
      }

      if (statusCol >= 0) sheet.getRange(rowNum, statusCol + 1).setValue(decision);
      if (approvedCol >= 0) sheet.getRange(rowNum, approvedCol + 1).setValue(finalValue);
      if (resolvedByCol >= 0) sheet.getRange(rowNum, resolvedByCol + 1).setValue(user.username || "admin");
      if (resolvedAtCol >= 0) sheet.getRange(rowNum, resolvedAtCol + 1).setValue(new Date());

      if (typeof logAudit === "function") {
        logAudit(
          user.username || "admin",
          "RESOLVE_CORRECTION",
          docNo || cid,
          decision + " [" + fieldName + "] -> " + finalValue + updateNote
        );
      }

      return {
        success: true,
        message: "បានដោះស្រាយសំណើកែតម្រូវ (" + decision + ")" + updateNote + " រួចរាល់។"
      };
    }
  }

  return { success: false, message: "រកមិនឃើញលេខសំណើ: " + cid };
}
ចំណុចសំខាន់ៗមុនពេល Deploy
ឈ្មោះ Column ក្នុង Sheet Corrections: កូដនេះរំពឹងថា Sheet Corrections មាន columns ដូចជា correction_id, document_no, field, requested_value, reason, status, approved_value, resolved_by, resolved_at (ហើយក៏គាំទ្រឈ្មោះស្រដៀងគ្នាដូចជា docNumber, proposedChanges ផងដែរ)។

ផ្ទៀងផ្ទាត់ document_no ឲ្យដូចគ្នាបេះបិទ: លេខលិខិតក្នុង Corrections ត្រូវតែដូចនឹងលេខលិខិតនៅក្នុង Sheet Outgoing ឬ Incoming (រួមទាំងលេខខ្មែរ/អារ៉ាប់ និងអក្សរកាត់) ទើបស្វែងរកឃើញជួរត្រឹមត្រូវ។

Deploy កំណែថ្មី: បន្ទាប់ពី Save កូដក្នុង 06_Admin.gs រួច កុំភ្លេច Deploy -> Manage deployments -> Edit -> New version -> Deploy។


image.jpg
តើចង់ឲ្យបន្ថែមមុខងារ Staff ផ្ញើសំណើកែតម្រូវពី Streamlit ដោយផ្ទាល់ផងដែរទេ?

Yes
ឱ្យចេញតែ 14-Dec-2026 បើអាចconvert ទៅខ្មែរ ១៤ ធ្នូ ២០២៦។ ឱ្យតែថ្ងៃខែចេញដូចខ្ញុំចង់បានទាំងអស់
ដើម្បីឲ្យថ្ងៃខែបង្ហាញជា 14-Dec-2026 និងបម្លែងទៅជាទម្រង់ខ្មែរ ១៤ ធ្នូ ២០២៦ (មិនចេញជា Mon Dec 14 2026 00:00:00 GMT+0700 (Indochina Time) ដូចដែលកំពុងបង្ហាញលើទំព័រ) យើងអាចបន្ថែម helper function សម្រាប់ format កាលបរិច្ឆេទទាំងពីរទម្រង់នេះ ហើយហៅប្រើនៅគ្រប់កន្លែងដែលបង្ហាញថ្ងៃខែ (ទាំងក្នុង staff_page និង _render_records_table ក្នុង admin_page)។

កូដ Helper សម្រាប់ Format ថ្ងៃខែ (14-Dec-2026 និង ១៤ ធ្នូ ២០២៦)
ដាក់កូដខាងក្រោមនេះនៅក្នុង file Streamlit របស់អ្នក (ជិត to_khmer_doc_type ឬ normalize_draft)៖

Python
from datetime import datetime

EN_MONTHS_SHORT = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr",
    5: "May", 6: "Jun", 7: "Jul", 8: "Aug",
    9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec",
}

KH_MONTHS = {
    1: "មករា", 2: "កុម្ភៈ", 3: "មីនា", 4: "មេសា",
    5: "ឧសភា", 6: "មិថុនា", 7: "កក្កដា", 8: "សីហា",
    9: "កញ្ញា", 10: "តុលា", 11: "វិច្ឆិកា", 12: "ធ្នូ",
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

    # កាត់ timezone suffix ដូចជា " (Indochina Time)" ឬ "+0700" ប្រសិនបើមានពី JS/Apps Script
    if "(" in s:
        s = s.split("(", 1)[0].strip()

    # ព្យាយាម parse ទម្រង់ទូទៅ (ISO, slash, dash, JS Date string)
    formats = [
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%d-%b-%Y",
        "%Y-%m-%dT%H:%M:%S.%fZ",
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%dT%H:%M:%S.%f%z",
        "%Y-%m-%dT%H:%M:%S%z",
        "%a %b %d %Y %H:%M:%S GMT%z",
        "%a %b %d %Y %H:%M:%S GMT",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue

    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def format_date_en_short(val):
    """បម្លែងទៅជាទម្រង់ 14-Dec-2026"""
    d = _parse_date_safe(val)
    if not d:
        return str(val or "—").strip() or "—"
    return f"{d.day:02d}-{EN_MONTHS_SHORT[d.month]}-{d.year}"


def format_date_khmer(val):
    """បម្លែងទៅជាទម្រង់ ១៤ ធ្នូ ២០២៦"""
    d = _parse_date_safe(val)
    if not d:
        return str(val or "—").strip() or "—"
    day_kh = to_khmer_digits(f"{d.day:02d}")
    month_kh = KH_MONTHS[d.month]
    year_kh = to_khmer_digits(str(d.year))
    return f"{day_kh} {month_kh} {year_kh}"


def format_date_both(val):
    """បង្ហាញទាំងពីរទម្រង់៖ ១៤ ធ្នូ ២០២៦ (14-Dec-2026)"""
    d = _parse_date_safe(val)
    if not d:
        return str(val or "—").strip() or "—"
    return f"{format_date_khmer(d)} ({format_date_en_short(d)})"
របៀបហៅប្រើក្នុងកូដរបស់អ្នក
ក្នុង normalize_draft(raw): កែ d["date"] ឲ្យ format ជា 14-Dec-2026 ឬ ១៤ ធ្នូ ២០២៦ (ឬបង្ហាញទាំងពីរក្នុង UI)៖

Python
raw_date = d.get("date") or d.get("docDate") or ""
d["date_raw"] = raw_date
d["date"] = format_date_both(raw_date)  # ចេញជា៖ ១៤ ធ្នូ ២០២៦ (14-Dec-2026)
(ប្រសិនបើអ្នកចង់បានតែ 14-Dec-2026 នៅកន្លែងណាមួយ គ្រាន់តែហៅ format_date_en_short(...) ហើយបើចង់បានតែ ១៤ ធ្នូ ២០២៦ គ្រាន់តែហៅ format_date_khmer(...))។

ក្នុង _render_records_table(rows) (តារាង Admin):

Python
"កាលបរិច្ឆេទ (ខ្មែរ)": format_date_khmer(r.get("docDate") or r.get("date") or ""),
"កាលបរិច្ឆេទ (EN)": format_date_en_short(r.get("docDate") or r.get("date") or ""),
នៅផ្នែក Google Apps Script (បើចង់ឲ្យរក្សាទុកក្នុង Sheet ជា string 14-Dec-2026 ឬ ១៤ ធ្នូ ២០២៦ ដោយផ្ទាល់): នៅពេល Apps Script appendRow កាលបរិច្ឆេទ អ្នកអាចប្រើ Utilities.formatDate(new Date(), "Asia/Phnom_Penh", "dd-MMM-yyyy") ដើម្បីកុំឲ្យ Google Sheets ស្គាល់ជា Date object វែងៗ។

តើចង់ឲ្យជួយកែកូដ Streamlit ពេញលេញដោយបញ្ចូល date formatting នេះចូលរួចជាស្រេចទេ?

Yes
ខ្លាចខុសជួយកែឱ្យមក នេះកូដ from datetime import date
import requests
import streamlit as st

st.set_page_config(
    page_title="ប្រព័ន្ធកត់ត្រាលិខិតចេញ-ចូល",
    page_icon="📘",
    layout="wide",
)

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
    font-weight: 500 !important;
}

/* ជំនួស double_arrow_right / keyboard_double_arrow_right លើប៊ូតុង Sidebar ដោយ ☰ */
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"] {
    position: relative !important;
}

[data-testid="collapsedControl"] [data-testid="stIconMaterial"],
[data-testid="collapsedControl"] span,
[data-testid="stSidebarCollapsedControl"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapsedControl"] span,
[data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapseButton"] span {
    font-size: 0 !important;
    line-height: 0 !important;
    color: transparent !important;
    opacity: 0 !important;
    width: 0 !important;
    max-width: 0 !important;
    overflow: hidden !important;
    display: inline-block !important;
}

[data-testid="collapsedControl"] button::after,
[data-testid="stSidebarCollapsedControl"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #0f3559 !important;
    visibility: visible !important;
    display: inline-block !important;
}

[data-testid="stSidebarCollapseButton"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #ffffff !important;
    visibility: visible !important;
    display: inline-block !important;
}

/* ស្ដារ Icon ភ្នែក (visibility) ក្នុងប្រអប់ពាក្យសម្ងាត់ កុំឲ្យចេញជាអក្សរ visibility */
[data-testid="stTextInput"] [data-testid="stIconMaterial"],
[data-testid="stTextInput"] button [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: normal !important;
    color: #475569 !important;
    opacity: 1 !important;
    width: auto !important;
    max-width: none !important;
    overflow: visible !important;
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
[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #ffffff !important;
    font-family: var(--font-khmer) !important;
    line-height: 1.75 !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
    font-weight: 500 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    color: var(--text-muted);
    line-height: 1.7 !important;
}
.number-box h2 {
    color: var(--navy-light) !important;
    margin: 6px 0 !important;
    font-size: 25px !important;
    font-weight: 600 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    line-height: 1.65 !important;
}
.rec-val {
    font-size: 15px;
    color: var(--text-main);
    line-height: 1.75 !important;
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
.stFormSubmitButton > button {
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
        formatted_rows.append(
            {
                "Sheet": r.get("sheetName") or ("Outgoing" if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING" else "Incoming"),
                "ប្រភេទលិខិត": to_khmer_doc_type(r.get("docType") or r.get("doc_type")),
                "លេខលិខិត": r.get("docNumber") or r.get("document_no") or "",
                "កាលបរិច្ឆេទ": r.get("docDate") or r.get("date") or "",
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
        keyword = st.text_input("ស្វែងរកតាមលេខលិខិត កម្មវត្ថុ ឬអង្គភាព", placeholder="វាយពាក្យគន្លឹះដើម្បីស្វែងរក...")
        rec_res = api("listRecords", keyword=keyword.strip())
        records = rec_res.get("records") or rec_res.get("data") or []

        outgoing_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING"]
        incoming_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "INCOMING"]

        m1, m2, m3 = st.columns(3)
        m1.metric("លិខិតចេញ (Outgoing)", len(outgoing_rows))
        m2.metric("លិខិតចូល (Incoming)", len(incoming_rows))
        m3.metric("សរុបទាំងអស់", len(records))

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
            for k in ["user", "role", "draft", "editing", "last_confirmed"]:
                st.session_state.pop(k, None)
            st.rerun()
    admin_page() if st.session_state.role == "admin" else staff_page()
បានកែកូដពេញលេញឲ្យរួចរាល់ ដោយបញ្ចូល date formatting សម្រាប់បម្លែងកាលបរិច្ឆេទ (ដូចជា Mon Dec 14 2026 00:00:00 GMT+0700 (Indochina Time) ឬ 2026-12-14) ទៅជា៖

ទម្រង់អង់គ្លេសខ្លី: 14-Dec-2026

ទម្រង់ខ្មែរ: ១៤ ធ្នូ ២០២៦

បង្ហាញរួមគ្នា: ១៤ ធ្នូ ២០២៦ (14-Dec-2026)

កូដ Streamlit ពេញលេញដែលបានកែសម្រួល
Python
from datetime import date, datetime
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
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%d-%b-%Y",
        "%Y-%m-%dT%H:%M:%S.%fZ",
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%dT%H:%M:%S.%f%z",
        "%Y-%m-%dT%H:%M:%S%z",
        "%a %b %d %Y %H:%M:%S GMT%z",
        "%a %b %d %Y %H:%M:%S GMT",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue

    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def format_date_en_short(val):
    d = _parse_date_safe(val)
    if not d:
        return str(val or "—").strip() or "—"
    return f"{d.day:02d}-{EN_MONTHS_SHORT[d.month]}-{d.year}"


def format_date_khmer(val):
    d = _parse_date_safe(val)
    if not d:
        return str(val or "—").strip() or "—"
    day_kh = to_khmer_digits(f"{d.day:02d}")
    month_kh = KH_MONTHS[d.month]
    year_kh = to_khmer_digits(str(d.year))
    return f"{day_kh} {month_kh} {year_kh}"


def format_date_both(val):
    d = _parse_date_safe(val)
    if not d:
        return str(val or "—").strip() or "—"
    return f"{format_date_khmer(d)} ({format_date_en_short(d)})"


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
    font-weight: 500 !important;
}

/* ជំនួស double_arrow_right / keyboard_double_arrow_right លើប៊ូតុង Sidebar ដោយ ☰ */
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"] {
    position: relative !important;
}

[data-testid="collapsedControl"] [data-testid="stIconMaterial"],
[data-testid="collapsedControl"] span,
[data-testid="stSidebarCollapsedControl"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapsedControl"] span,
[data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],
[data-testid="stSidebarCollapseButton"] span {
    font-size: 0 !important;
    line-height: 0 !important;
    color: transparent !important;
    opacity: 0 !important;
    width: 0 !important;
    max-width: 0 !important;
    overflow: hidden !important;
    display: inline-block !important;
}

[data-testid="collapsedControl"] button::after,
[data-testid="stSidebarCollapsedControl"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #0f3559 !important;
    visibility: visible !important;
    display: inline-block !important;
}

[data-testid="stSidebarCollapseButton"] button::after {
    content: "☰" !important;
    font-family: var(--font-khmer), sans-serif !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: 700 !important;
    color: #ffffff !important;
    visibility: visible !important;
    display: inline-block !important;
}

/* ស្ដារ Icon ភ្នែក (visibility) ក្នុងប្រអប់ពាក្យសម្ងាត់ កុំឲ្យចេញជាអក្សរ visibility */
[data-testid="stTextInput"] [data-testid="stIconMaterial"],
[data-testid="stTextInput"] button [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
    font-size: 20px !important;
    line-height: 1 !important;
    font-weight: normal !important;
    color: #475569 !important;
    opacity: 1 !important;
    width: auto !important;
    max-width: none !important;
    overflow: visible !important;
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
[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #ffffff !important;
    font-family: var(--font-khmer) !important;
    line-height: 1.75 !important;
    letter-spacing: 0px !important;
    text-shadow: none !important;
    font-weight: 500 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    color: var(--text-muted);
    line-height: 1.7 !important;
}
.number-box h2 {
    color: var(--navy-light) !important;
    margin: 6px 0 !important;
    font-size: 25px !important;
    font-weight: 600 !important;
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
    font-weight: 600 !important;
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
    font-weight: 600 !important;
    line-height: 1.65 !important;
}
.rec-val {
    font-size: 15px;
    color: var(--text-main);
    line-height: 1.75 !important;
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
.stFormSubmitButton > button {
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
    d["date"] = format_date_both(raw_date)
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
            val = format_date_both(raw_val)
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
                rec.setdefault("date", rec.get("docDate") or d.get("date", ""))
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
                "កាលបរិច្ឆេទ (ខ្មែរ)": format_date_khmer(raw_date),
                "កាលបរិច្ឆេទ (EN)": format_date_en_short(raw_date),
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
        keyword = st.text_input("ស្វែងរកតាមលេខលិខិត កម្មវត្ថុ ឬអង្គភាព", placeholder="វាយពាក្យគន្លឹះដើម្បីស្វែងរក...")
        rec_res = api("listRecords", keyword=keyword.strip())
        records = rec_res.get("records") or rec_res.get("data") or []

        outgoing_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "OUTGOING"]
        incoming_rows = [r for r in records if normalize_doc_code(r.get("docType") or r.get("doc_type")) == "INCOMING"]

        m1, m2, m3 = st.columns(3)
        m1.metric("លិខិតចេញ (Outgoing)", len(outgoing_rows))
        m2.metric("លិខិតចូល (Incoming)", len(incoming_rows))
        m3.metric("សរុបទាំងអស់", len(records))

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
            for k in ["user", "role", "draft", "editing", "last_confirmed"]:
                st.session_state.pop(k, None)
            st.rerun()
    admin_page() if st.session_state.role == "admin" else staff_page()
ចំណាំបន្ថែម
ប្រសិនបើអ្នកចង់ឲ្យបង្ហាញតែ 14-Dec-2026 ឬតែ ១៤ ធ្នូ ២០២៦ នៅក្នុង show_record / normalize_draft អ្នកគ្រាន់តែប្តូរ format_date_both(...) ទៅជា format_date_en_short(...) ឬ format_date_khmer(...) តាមតម្រូវការ។

កុំភ្លេច push file នេះទៅ GitHub វិញ ដើម្បីឲ្យ Streamlit Cloud deploy កំណែថ្មី។

តើចង់ឲ្យបង្ហាញតែទម្រង់ ១៤ ធ្នូ ២០២៦ ឬតែ 14-Dec-2026 នៅកន្លែងណាជាក់លាក់ទេ?

Yes
ចប់បាត់
នៅលើទំព័រ Streamlit របស់អ្នក ឥឡូវនេះបង្ហាញ error ថ្មីមួយទៀតគឺ៖

ការភ្ជាប់ Google Sheets មានបញ្ហា៖ កំហុសប្រព័ន្ធ (Server Error): getSettings is not defined

ហេតុអ្វីបានជាកើតបញ្ហានេះ?
នៅក្នុង 07_ApiRouter.gs របស់អ្នក ពេលមាន action "getSettings" វាហៅ function ឈ្មោះ getSettings(user)។

ប៉ុន្តែនៅក្នុង 06_Admin.gs ដែលអ្នកបានផ្ញើមុននេះ កូដដែលមានគឺ function getSettings(user) ដែលអាចត្រូវបានលុប ឬប្តូរ/បាត់ពេលកែឯកសារ ឬក៏ 06_Admin.gs មិនទាន់បាន Save / Deploy កំណែថ្មី។

ដោយសារ admin_page() ហៅ api("getSettings") មុនគេ ទើបវាបោះ error ភ្លាមៗនៅក្នុង tab ការកំណត់លេខ។

របៀបកែកំហុសនេះឲ្យជាដាច់
បើក file 06_Admin.gs ក្នុង Google Apps Script ហើយពិនិត្យមើលថាមាន function getSettings(user) និង updateSettings(user, updates) ឬអត់។ បើមិនមាន ឬកូដខុស ឲ្យ paste កូដ 06_Admin.gs ពេញលេញខាងក្រោមនេះចូលជំនួសទាំងអស់។

ចុច Save (Ctrl + S) នៅក្នុង Google Apps Script។

Deploy កំណែថ្មី (សំខាន់បំផុត): ចុច Deploy (លើស្តាំ) -> Manage deployments -> ចុចរូប ប៊ិច (Edit) -> ជ្រើស Version: New version -> ចុច Deploy។

ត្រឡប់មកទំព័រ Streamlit ហើយ Refresh (F5)។

កូដ 06_Admin.gs ពេញលេញ (មាន getSettings, updateSettings, listCorrections, resolveCorrection គ្រប់គ្រាន់)
JavaScript
/**
 * 06_Admin.gs
 * មុខងារសម្រាប់ Admin៖ កែប្រែ Settings, មើលស្ថិតិ Outgoing / Incoming, មើល AuditLogs, សំណើកែតម្រូវ, និងគ្រប់គ្រងគណនី
 */

function requireAdmin(user) {
  if (!user || user.role !== "admin") {
    throw new Error("សិទ្ធិមិនគ្រប់គ្រាន់៖ មុខងារនេះសម្រាប់តែ Admin ប៉ុណ្ណោះ!");
  }
}

// ទាញយកការកំណត់បច្ចុប្បន្នពី Sheet Settings
function getSettings(user) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.SETTINGS);
  const data = sheet.getDataRange().getValues();
  const settings = {};

  for (let i = 1; i < data.length; i++) {
    if (data[i][0]) {
      settings[String(data[i][0]).trim()] = String(data[i][1]).trim();
    }
  }

  return {
    success: true,
    message: "ទាញយក Settings បានជោគជ័យ",
    data: settings,
    settings: settings
  };
}

// កែប្រែ Settings (ឧ. ឆ្នាំថ្មី, កំណត់ Counter ឡើងវិញ, ឬអក្សរកាត់អង្គភាព)
function updateSettings(user, updates) {
  requireAdmin(user);
  const allowedKeys = [
    "CURRENT_YEAR",
    "OUTGOING_COUNTER",
    "INCOMING_COUNTER",
    "ORG_SUFFIX",
    "OUTGOING_SUFFIX",
    "INCOMING_SUFFIX"
  ];
  const changed = [];

  for (const [key, val] of Object.entries(updates || {})) {
    if (allowedKeys.includes(key) && val !== undefined && val !== null) {
      setSettingValue(key, String(val).trim());
      changed.push(key + "=" + String(val).trim());
    }
  }

  if (typeof logAudit === "function") {
    logAudit(user.username, "UPDATE_SETTINGS", "SETTINGS", changed.join(", "));
  }
  return { success: true, message: "បានកែប្រែ Settings រួចរាល់ (" + changed.join(", ") + ")" };
}

// ទាញយកស្ថិតិចំនួនលិខិតចេញ (Outgoing) និងលិខិតចូល (Incoming) ដាច់ពីគ្នា
function getDocumentStats(user) {
  requireAdmin(user);
  const ss = getSpreadsheet();

  const countRowsInSheet = (sheetName) => {
    if (!sheetName) return 0;
    const sheet = ss.getSheetByName(sheetName);
    if (!sheet || sheet.getLastRow() <= 1) return 0;
    const values = sheet.getRange(2, 1, sheet.getLastRow() - 1, 1).getValues();
    let count = 0;
    for (let i = 0; i < values.length; i++) {
      if (String(values[i][0] || "").trim() !== "") count++;
    }
    return count;
  };

  const outgoingSheetName = (CONFIG.SHEETS && CONFIG.SHEETS.OUTGOING) || "Outgoing";
  const incomingSheetName = (CONFIG.SHEETS && CONFIG.SHEETS.INCOMING) || "Incoming";
  const legacySheetName = (CONFIG.SHEETS && CONFIG.SHEETS.RECORDS) || "Records";

  const outgoingCount = countRowsInSheet(outgoingSheetName);
  const incomingCount = countRowsInSheet(incomingSheetName);
  const legacyCount = countRowsInSheet(legacySheetName);

  return {
    success: true,
    message: "ទាញយកស្ថិតិលិខិតចេញ-ចូលបានជោគជ័យ",
    data: {
      outgoingCount: outgoingCount,
      incomingCount: incomingCount,
      totalSeparatedCount: outgoingCount + incomingCount,
      legacyRecordsCount: legacyCount,
      sheets: {
        outgoing: outgoingSheetName,
        incoming: incomingSheetName,
        records: legacySheetName
      }
    }
  };
}

// ទាញយកប្រវត្តិសកម្មភាព AuditLogs (ចុងក្រោយបំផុត ២០០ ជួរ)
function getAuditLogs(user, limit = 200) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.AUDIT_LOGS);
  const data = sheet.getDataRange().getValues();
  const logs = [];

  const safeLimit = Math.max(1, Number(limit) || 200);
  const startRow = Math.max(1, data.length - safeLimit);
  for (let i = data.length - 1; i >= startRow; i--) {
    const r = data[i];
    if (!r[0]) continue;
    logs.push({
      timestamp: String(r[0]),
      username: r[1],
      action: r[2],
      targetId: r[3],
      details: r[4]
    });
  }

  return { success: true, message: "ទាញយក AuditLogs បានជោគជ័យ", data: logs };
}

// ទាញយកបញ្ជីអ្នកប្រើប្រាស់ (មិនបង្ហាញ PasswordHash)
function listUsers(user) {
  requireAdmin(user);
  const sheet = getSheet(CONFIG.SHEETS.USERS);
  const data = sheet.getDataRange().getValues();
  const users = [];

  for (let i = 1; i < data.length; i++) {
    if (!data[i][0]) continue;
    users.push({
      username: data[i][0],
      fullName: data[i][2],
      role: data[i][3],
      status: data[i][4],
      createdAt: String(data[i][5])
    });
  }

  return { success: true, message: "ទាញយកបញ្ជីគណនីបានជោគជ័យ", data: users };
}

function _getOrCreateCorrectionsSheet_() {
  const ss = typeof getSpreadsheet === "function"
    ? getSpreadsheet()
    : SpreadsheetApp.getActiveSpreadsheet();
  const sheetName =
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.CORRECTIONS) ||
    "Corrections";
  let sheet = ss.getSheetByName(sheetName);
  if (!sheet) {
    sheet = ss.insertSheet(sheetName);
    sheet.appendRow([
      "correction_id",
      "document_no",
      "requested_by",
      "field",
      "requested_value",
      "reason",
      "status",
      "approved_value",
      "resolved_by",
      "resolved_at"
    ]);
  }
  return sheet;
}

function _normalizeKey_(str) {
  return String(str || "")
    .toLowerCase()
    .replace(/[\s_/-]+/g, "")
    .trim();
}

function _mapCorrectionFieldToSheetKeys_(fieldName) {
  const f = _normalizeKey_(fieldName);

  if (["subject", "កម្មវត្ថុ", "ខ្លឹមសារ", "កម្មវត្ថុខ្លឹមសារ"].map(_normalizeKey_).includes(f)) {
    return ["subject", "កម្មវត្ថុ", "កម្មវត្ថុ / ខ្លឹមសារ", "ខ្លឹមសារ"];
  }
  if (["counterparty", "senderorreceiver", "អង្គភាព", "អ្នកផ្ញើ", "អ្នកទទួល", "អង្គភាពពាក់ព័ន្ធ"].map(_normalizeKey_).includes(f)) {
    return ["counterparty", "senderOrReceiver", "អង្គភាពពាក់ព័ន្ធ", "អ្នកទទួល / អង្គភាពទទួល", "អ្នកផ្ញើ / អង្គភាពផ្ញើ", "អង្គភាព / អ្នកផ្ញើ-អ្នកទទួល"];
  }
  if (["responsible", "អ្នកទទួលបន្ទុក", "អ្នកកត់ត្រា"].map(_normalizeKey_).includes(f)) {
    return ["responsible", "អ្នកទទួលបន្ទុក", "អ្នកទទួលបន្ទុក / អ្នកកត់ត្រា"];
  }
  if (["category", "ប្រភេទឯកសារ"].map(_normalizeKey_).includes(f)) {
    return ["category", "ប្រភេទឯកសារ", "docType", "doc_type"];
  }
  if (["quantity", "ចំនួន"].map(_normalizeKey_).includes(f)) {
    return ["quantity", "ចំនួន"];
  }
  if (["notes", "note", "remark", "remarks", "កំណត់សម្គាល់"].map(_normalizeKey_).includes(f)) {
    return ["notes", "note", "remarks", "កំណត់សម្គាល់"];
  }
  if (["date", "docdate", "កាលបរិច្ឆេទ"].map(_normalizeKey_).includes(f)) {
    return ["date", "docDate", "កាលបរិច្ឆេទ"];
  }

  return [String(fieldName || "").trim()];
}

function _applyCorrectionToDocumentSheet_(docNo, fieldName, newValue) {
  const targetDocNo = String(docNo || "").trim();
  if (!targetDocNo || targetDocNo === "—") {
    return { updated: false, sheetName: "", reason: "មិនមានលេខលិខិតត្រឹមត្រូវ។" };
  }

  const ss = typeof getSpreadsheet === "function"
    ? getSpreadsheet()
    : SpreadsheetApp.getActiveSpreadsheet();

  const candidateSheetNames = [
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.OUTGOING) || "Outgoing",
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.INCOMING) || "Incoming",
    (typeof CONFIG !== "undefined" && CONFIG.SHEETS && CONFIG.SHEETS.RECORDS) || "Records"
  ];

  const candidateFieldNames = _mapCorrectionFieldToSheetKeys_(fieldName).map(_normalizeKey_);
  const docNoHeaderKeys = ["document_no", "docnumber", "doc_no", "លេខលិខិត"].map(_normalizeKey_);

  for (const sheetName of candidateSheetNames) {
    if (!sheetName) continue;
    const sheet = ss.getSheetByName(sheetName);
    if (!sheet) continue;

    const values = sheet.getDataRange().getValues();
    if (!values || values.length <= 1) continue;

    const headers = values[0].map(h => String(h || "").trim());
    const normHeaders = headers.map(_normalizeKey_);

    let docColIdx = normHeaders.findIndex(h => docNoHeaderKeys.includes(h));
    if (docColIdx < 0) docColIdx = 0;

    let targetColIdx = normHeaders.findIndex(h => candidateFieldNames.includes(h));
    if (targetColIdx < 0) {
      targetColIdx = normHeaders.findIndex(h =>
        h && candidateFieldNames.some(cf => cf && (h.includes(cf) || cf.includes(h)))
      );
    }

    for (let r = 1; r < values.length; r++) {
      const rowDocNo = String(values[r][docColIdx] || "").trim();
      if (rowDocNo === targetDocNo) {
        if (targetColIdx < 0) {
          return {
            updated: false,
            sheetName: sheetName,
            reason: "រកឃើញលេខលិខិតក្នុង " + sheetName + " ប៉ុន្តែរក column សម្រាប់ field '" + fieldName + "' មិនឃើញ។"
          };
        }

        sheet.getRange(r + 1, targetColIdx + 1).setValue(newValue);
        return {
          updated: true,
          sheetName: sheetName,
          columnName: headers[targetColIdx],
          rowNumber: r + 1
        };
      }
    }
  }

  return {
    updated: false,
    sheetName: "",
    reason: "រកមិនឃើញលេខលិខិត '" + targetDocNo + "' ក្នុង Sheet Outgoing / Incoming / Records ទេ។"
  };
}

function listCorrections(user) {
  requireAdmin(user);
  const sheet = _getOrCreateCorrectionsSheet_();
  const values = sheet.getDataRange().getValues();
  if (!values || values.length <= 1) {
    return {
      success: true,
      message: "មិនមានសំណើកែតម្រូវទេ។",
      data: [],
      corrections: []
    };
  }

  const headers = values[0].map(h => String(h || "").trim());
  const rows = [];

  for (let i = 1; i < values.length; i++) {
    const raw = values[i];
    const obj = {};
    headers.forEach((h, idx) => {
      if (h) obj[h] = raw[idx];
    });

    const cid = String(obj.correction_id || obj.requestId || obj.id || ("row_" + (i + 1))).trim();
    const docNo = String(obj.document_no || obj.docNumber || obj.doc_no || "").trim();
    const reqBy = String(obj.requested_by || obj.requestedBy || obj.username || "").trim();
    const field = String(obj.field || obj.targetField || "").trim();
    const reqVal = String(obj.requested_value || obj.proposedChanges || obj.newValue || "").trim();
    const reason = String(obj.reason || obj.note || "").trim();
    const status = String(obj.status || "pending").trim();

    if (!docNo && !reqVal && !reason) continue;

    rows.push({
      correction_id: cid,
      requestId: cid,
      document_no: docNo || "—",
      docNumber: docNo || "—",
      requested_by: reqBy || "—",
      requestedBy: reqBy || "—",
      field: field || "—",
      requested_value: reqVal || "—",
      proposedChanges: reqVal || "—",
      reason: reason || "—",
      status: status || "pending"
    });
  }

  return {
    success: true,
    message: "ទាញបញ្ជីសំណើកែតម្រូវបានជោគជ័យ។",
    data: rows,
    corrections: rows
  };
}

function resolveCorrection(user, payload) {
  requireAdmin(user);
  payload = payload || {};

  const cid = String(payload.correction_id || payload.requestId || "").trim();
  const decision = String(payload.decision || "").trim();
  const rawReplacement = payload.replacement !== undefined ? String(payload.replacement).trim() : "";

  if (!cid || !decision) {
    return { success: false, message: "ខ្វះព័ត៌មាន correction_id ឬ decision។" };
  }

  const sheet = _getOrCreateCorrectionsSheet_();
  const values = sheet.getDataRange().getValues();
  if (values.length <= 1) {
    return { success: false, message: "រកមិនឃើញសំណើកែតម្រូវ។" };
  }

  const headers = values[0].map(h => String(h || "").trim());
  const idCol = headers.findIndex(h => ["correction_id", "requestId", "id"].includes(h));
  const docNoCol = headers.findIndex(h => ["document_no", "docNumber", "doc_no", "លេខលិខិត"].includes(h));
  const fieldCol = headers.findIndex(h => ["field", "targetField", "ចំណុចត្រូវកែ"].includes(h));
  const reqValCol = headers.findIndex(h => ["requested_value", "proposedChanges", "newValue", "តម្លៃថ្មី"].includes(h));
  const statusCol = headers.findIndex(h => ["status"].includes(h));
  const approvedCol = headers.findIndex(h => ["approved_value", "replacement", "resolvedValue"].includes(h));
  const resolvedByCol = headers.findIndex(h => ["resolved_by", "resolvedBy"].includes(h));
  const resolvedAtCol = headers.findIndex(h => ["resolved_at", "resolvedAt"].includes(h));

  for (let r = 1; r < values.length; r++) {
    const rowId = idCol >= 0 ? String(values[r][idCol] || "").trim() : ("row_" + (r + 1));
    if (rowId === cid) {
      const rowNum = r + 1;
      const docNo = docNoCol >= 0 ? String(values[r][docNoCol] || "").trim() : "";
      const fieldName = fieldCol >= 0 ? String(values[r][fieldCol] || "").trim() : "";
      const reqVal = reqValCol >= 0 ? String(values[r][reqValCol] || "").trim() : "";
      const finalValue = rawReplacement !== "" ? rawReplacement : reqVal;

      let updateNote = "";
      if (decision.toLowerCase() === "approved") {
        const applyResult = _applyCorrectionToDocumentSheet_(docNo, fieldName, finalValue);
        if (!applyResult.updated) {
          return {
            success: false,
            message: "មិនអាច Update ទិន្នន័យឯកសារបានទេ៖ " + applyResult.reason
          };
        }
        updateNote = " (បានកែក្នុង Sheet " + applyResult.sheetName + " · " + applyResult.columnName + ")";
      }

      if (statusCol >= 0) sheet.getRange(rowNum, statusCol + 1).setValue(decision);
      if (approvedCol >= 0) sheet.getRange(rowNum, approvedCol + 1).setValue(finalValue);
      if (resolvedByCol >= 0) sheet.getRange(rowNum, resolvedByCol + 1).setValue(user.username || "admin");
      if (resolvedAtCol >= 0) sheet.getRange(rowNum, resolvedAtCol + 1).setValue(new Date());

      if (typeof logAudit === "function") {
        logAudit(
          user.username || "admin",
          "RESOLVE_CORRECTION",
          docNo || cid,
          decision + " [" + fieldName + "] -> " + finalValue + updateNote
        );
      }

      return {
        success: true,
        message: "បានដោះស្រាយសំណើកែតម្រូវ (" + decision + ")" + updateNote + " រួចរាល់។"
      };
    }
  }

  return { success: false, message: "រកមិនឃើញលេខសំណើ: " + cid };
}
តើបន្ទាប់ពី Save និង Deploy កូដនេះរួច នៅឃើញ error អ្វីទៀតទេ?

Yes
Skip to the latest Gemini result
