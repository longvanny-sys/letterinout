from datetime import date
import streamlit as st
import requests

st.set_page_config(page_title="ប្រព័ន្ធកត់ត្រាលិខិតចេញ-ចូល", page_icon="📘", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Battambang:wght@400;700&family=Noto+Sans+Khmer:wght@400;600;700&display=swap');

:root {
    --font-khmer: "Khmer OS Siemreap", "Khmer OS Battambang", "Khmer OS Battambang", "Khmer OS Battambang", sans-serif;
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
}

.block-container {
    padding-top: 1rem !important;
    padding-bottom: 1.5rem !important;
    max-width: 1120px !important;
}

[data-testid="stSidebar"] {
    background: #123f6b !important;
}
[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #ffffff !important;
    font-family: var(--font-khmer) !important;
    line-height: 1.5 !important;
}

.doc-title {
    background: linear-gradient(90deg, #123f6b 0%, #1d5f99 100%);
    color: #ffffff !important;
    padding: 12px 18px;
    border-radius: 10px;
    font-size: 20px;
    font-weight: 700;
    line-height: 1.5;
    margin-bottom: 12px;
    box-shadow: 0 2px 6px rgba(18, 63, 107, 0.15);
}

.number-box {
    background: #f0f7ff;
    border: 1px solid #bfd9f7;
    padding: 14px 16px;
    border-radius: 10px;
    text-align: center;
    margin-bottom: 12px;
    color: #123f6b;
}
.number-box h2 {
    color: #155b9c !important;
    margin: 4px 0 !important;
    font-size: 24px !important;
    font-weight: 700 !important;
    line-height: 1.4 !important;
}

.rec-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px 18px;
}
.rec-item {
    padding: 4px 0;
    border-bottom: 1px dashed #e5ecf4;
}
.rec-item.full {
    grid-column: 1 / -1;
}
.rec-label {
    font-size: 13px;
    color: #5a6b7c;
    font-weight: 600;
    line-height: 1.4;
}
.rec-val {
    font-size: 15px;
    color: #111827;
    line-height: 1.5;
    margin-top: 2px;
    word-break: break-word;
}

@media (max-width: 768px) {
    .rec-grid {
        grid-template-columns: 1fr;
    }
}

[data-testid="stVerticalBlock"] > div {
    gap: 0.35rem !important;
}
[data-testid="stTextInput"],
[data-testid="stTextArea"],
[data-testid="stRadio"] {
    margin-bottom: 0.45rem !important;
}
</style>""", unsafe_allow_html=True)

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

def to_khmer_doc_type(val):
    s = str(val or "").strip()
    u = s.upper()
    if u in ("OUTGOING", "OUT") or s == "លិខិតចេញ":
        return "លិខិតចេញ"
    if u in ("INCOMING", "IN") or s == "លិខិតចូល":
        return "លិខិតចូល"
    return s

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
        val = str(r.get(key, "") or "—").strip() or "—"
        cls = "rec-item full" if is_full else "rec-item"
        items_html.append(
            f'<div class="{cls}"><div class="rec-label">{label}</div><div class="rec-val">{val}</div></div>'
        )
    st.markdown(f'<div class="rec-grid">{"".join(items_html)}</div>', unsafe_allow_html=True)

def login():
    st.markdown('<div class="doc-title">ប្រព័ន្ធកត់ត្រាលិខិតចេញ-ចូល</div>', unsafe_allow_html=True)
    st.caption("DOCUMENT REGISTER SYSTEM")
    _, mid, _ = st.columns([1, 1.2, 1])
    with mid:
        st.subheader("ចូលប្រើប្រាស់ប្រព័ន្ធ")
        with st.form("login"):
            u = st.text_input("ឈ្មោះអ្នកប្រើប្រាស់")
            p = st.text_input("ពាក្យសម្ងាត់", type="password")
            ok = st.form_submit_button("ចូលប្រើប្រាស់", use_container_width=True)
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
        st.warning("លេខនេះជាលេខព្រាង មិនទាន់ផ្លូវការទេ។")
        st.markdown(
            f'<div class="number-box">លេខលិខិតព្រាង<h2>{d["document_no"]}</h2>កាលបរិច្ឆេទ៖ {d["date"]}</div>',
            unsafe_allow_html=True,
        )
        st.subheader("សូមពិនិត្យព័ត៌មានទាំងអស់")
        with st.container(border=True):
            show_record(d)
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
                st.session_state.last_confirmed = rec
                st.session_state.draft = None
                st.rerun()
        with b:
            if st.button("✎ កែប្រែ", use_container_width=True):
                st.session_state.editing = True
                st.rerun()
        if st.session_state.get("editing"):
            with st.form("edit"):
                category = st.text_input("ប្រភេទឯកសារ", d.get("category", ""))
                quantity = st.text_input("ចំនួន", d.get("quantity", ""))
                subject = st.text_area("កម្មវត្ថុ / ខ្លឹមសារ", d.get("subject", ""))
                counterparty = st.text_input("អង្គភាព / អ្នកផ្ញើ-អ្នកទទួល", d.get("counterparty", ""))
                responsible = st.text_input("អ្នកទទួលបន្ទុក", d.get("responsible", ""))
                save = st.form_submit_button("រក្សាទុកការកែប្រែ និងពិនិត្យម្ដងទៀត")
            if save:
                res = api(
                    "updateDraft",
                    draft_id=d["draft_id"],
                    username=st.session_state.user,
                    category=category,
                    quantity=quantity,
                    subject=subject,
                    counterparty=counterparty,
                    responsible=responsible,
                )
                st.session_state.draft = normalize_draft(res.get("draft") or res.get("data") or {})
                st.session_state.editing = False
                st.rerun()
        return
    if st.session_state.get("last_confirmed"):
        r = st.session_state.pop("last_confirmed")
        st.success(f"បានចេញលេខផ្លូវការ៖ {r['document_no']}")
        with st.container(border=True):
            show_record(r)
    with st.form("new"):
        doc_type = st.radio("ប្រភេទលិខិត", ["លិខិតចេញ", "លិខិតចូល"], horizontal=True)
        category = st.text_input("ប្រភេទឯកសារ")
        quantity = st.text_input("ចំនួន", value="០១ច្បាប់")
        subject = st.text_area("កម្មវត្ថុ / ខ្លឹមសារលិខិត")
        cp_label = "អ្នកទទួល / អង្គភាពទទួល" if doc_type == "លិខិតចេញ" else "អ្នកផ្ញើ / អង្គភាពផ្ញើ"
        counterparty = st.text_input(cp_label)
        responsible = st.text_input("អ្នកទទួលបន្ទុក / អ្នកកត់ត្រា")
        submit = st.form_submit_button("ស្នើលេខ", type="primary", use_container_width=True)
    if submit:
        missing = [
            n
            for n, v in [
                ("ប្រភេទឯកសារ", category),
                ("កម្មវត្ថុ", subject),
                ("អង្គភាពពាក់ព័ន្ធ", counterparty),
                ("អ្នកទទួលបន្ទុក", responsible),
            ]
            if not v.strip()
        ]
        if missing:
            st.error("សូមបំពេញ៖ " + "、".join(missing))
        else:
            today_str = date.today().isoformat()
            api_doc_type = "OUTGOING" if doc_type == "លិខិតចេញ" else "INCOMING"
            res = api(
                "reserveDraft",
                username=st.session_state.user,
                date=today_str,
                docDate=today_str,
                doc_type=api_doc_type,
                docType=api_doc_type,
                category=category,
                quantity=quantity,
                subject=subject,
                counterparty=counterparty,
                responsible=responsible,
            )
            raw_draft = res.get("draft") or res.get("data") or {}
            st.session_state.draft = normalize_draft(raw_draft)
            st.rerun()

def admin_page():
    st.markdown('<div class="doc-title">ផ្ទាំងគ្រប់គ្រង Admin</div>', unsafe_allow_html=True)
    t1, t2, t3 = st.tabs(["ការកំណត់លេខ", "បញ្ជីលិខិតផ្លូវការ", "សំណើកែតម្រូវ"])
    with t1:
        s = api("getSettings").get("settings") or api("getSettings").get("data") or {}
        with st.form("settings"):
            prefix = st.text_input("អក្សរកាត់ / Prefix", s.get("prefix", "ក.ខ.គ./វ.ទ"))
            year = st.text_input("ឆ្នាំខ្លី", str(s.get("year_short", "២៧")))
            out = st.number_input("លេខបន្ទាប់ — លិខិតចេញ", min_value=1, value=int(s.get("out_next", 1)))
            inc = st.number_input("លេខបន្ទាប់ — លិខិតចូល", min_value=1, value=int(s.get("in_next", 1)))
            save = st.form_submit_button("រក្សាទុកការកំណត់", type="primary")
        if save:
            api("saveSettings", username=st.session_state.user, prefix=prefix, year_short=year, out_next=out, in_next=inc)
            st.success("បានរក្សាទុក។")
    with t2:
        records = api("listRecords").get("records") or api("listRecords").get("data") or []
        if records:
            st.dataframe(records, use_container_width=True, hide_index=True)
        else:
            st.info("មិនទាន់មានលិខិតផ្លូវការ។")
    with t3:
        items = api("listCorrections").get("corrections") or api("listCorrections").get("data") or []
        pending = [x for x in items if x.get("status") == "Pending"]
        if not pending:
            st.info("មិនមានសំណើកំពុងរង់ចាំ។")
        for x in pending:
            with st.expander(f'{x.get("document_no")} — {x.get("requested_by")}'):
                st.write("ចំណុចត្រូវកែ៖", x.get("field"))
                st.write("តម្លៃថ្មី៖", x.get("requested_value"))
                st.write("មូលហេតុ៖", x.get("reason"))
                with st.form("corr_" + x["correction_id"]):
                    replacement = st.text_input("តម្លៃដែល Admin អនុម័ត", x.get("requested_value", ""))
                    decision = st.radio("លទ្ធផល", ["Approved", "Rejected"], horizontal=True)
                    if st.form_submit_button("ដោះស្រាយ"):
                        api(
                            "resolveCorrection",
                            correction_id=x["correction_id"],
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
        st.write("អ្នកប្រើ៖ " + st.session_state.user)
        st.write("តួនាទី៖ " + ("Admin" if st.session_state.role == "admin" else "Staff"))
        if st.button("ចាកចេញ"):
            for k in ["user", "role", "draft", "editing", "last_confirmed"]:
                st.session_state.pop(k, None)
            st.rerun()
    admin_page() if st.session_state.role == "admin" else staff_page()
