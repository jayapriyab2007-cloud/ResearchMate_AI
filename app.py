import os
import streamlit as st
from dotenv import load_dotenv
from rag_pipeline import ResearchMateRAG

load_dotenv()

st.set_page_config(
    page_title="ResearchMate AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ---------- App background: dark brown theme ---------- */
.stApp {
    background: radial-gradient(circle at 15% 0%, #3a2418 0%, #2a190f 45%, #1c0f08 100%);
    color: #f2e6d8;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1c110a 0%, #150b05 100%);
    border-right: 1px solid #4a2f1c;
}
[data-testid="stSidebar"] * { color: #f2e6d8 !important; }
[data-testid="stSidebar"] .stButton>button {
    background: #3a2418;
    border: 1px solid #6b4326;
    color: #f2e6d8 !important;
    border-radius: 10px;
    font-weight: 500;
    transition: all .15s ease;
}
[data-testid="stSidebar"] .stButton>button:hover {
    background: #c9822f;
    border-color: #c9822f;
    color: #1c0f08 !important;
    transform: translateY(-1px);
}
[data-testid="stFileUploader"] section {
    background: #241509;
    border: 1.5px dashed #6b4326;
    border-radius: 12px;
}

/* Primary "Process Papers" button — warm amber accent */
[data-testid="stSidebar"] button[kind="primary"] {
    background: linear-gradient(135deg,#d98e3a,#b5651d) !important;
    border: none !important;
    color: #1c0f08 !important;
    font-weight: 700;
    box-shadow: 0 4px 14px rgba(217,142,58,0.35);
}
[data-testid="stSidebar"] button[kind="primary"]:hover {
    filter: brightness(1.08);
    transform: translateY(-1px);
}

/* ---------- Hero header ---------- */
.hero {
    padding: 32px 34px;
    border-radius: 22px;
    background: linear-gradient(135deg, rgba(217,142,58,0.16), rgba(139,69,19,0.22));
    border: 1px solid #5c3a22;
    margin-bottom: 24px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.35);
}
.hero h1 {
    margin: 0;
    font-family: 'Poppins', sans-serif;
    font-size: 40px;
    font-weight: 800;
    background: linear-gradient(90deg, #f2c078, #d98e3a);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero p {
    color: #dcc4ad;
    font-size: 16px;
    margin-top: 8px;
}

/* ---------- Feature cards ---------- */
.card {
    background: linear-gradient(160deg, #2a190f, #221207);
    border: 1px solid #4a2f1c;
    border-radius: 16px;
    padding: 20px;
    margin: 8px 0;
    box-shadow: 0 4px 16px rgba(0,0,0,0.3);
    transition: transform .15s ease, border-color .15s ease;
}
.card:hover {
    transform: translateY(-3px);
    border-color: #d98e3a;
}
.card h3 { color: #f2c078; font-family:'Poppins',sans-serif; margin-top:0; }
.card p { color: #dcc4ad; margin-bottom: 0; }

/* ---------- Source citation cards ---------- */
.source {
    background: #241509;
    border-left: 4px solid #d98e3a;
    padding: 14px 16px;
    border-radius: 10px;
    margin-top: 10px;
    color: #f2e6d8 !important;
}
.source b { color: #f2c078 !important; }
.small { color: #b89a7e; font-size: 13px; }

/* ---------- Chat messages: fix white-on-white text ---------- */
[data-testid="stChatMessage"] {
    background: #241509 !important;
    border: 1px solid #4a2f1c;
    border-radius: 14px;
    padding: 4px 8px;
    margin-bottom: 10px;
}
[data-testid="stChatMessageContent"],
[data-testid="stChatMessageContent"] p,
[data-testid="stChatMessageContent"] li,
[data-testid="stChatMessageContent"] span,
[data-testid="stChatMessage"] p {
    color: #f5ede1 !important;
    font-size: 15.5px;
    line-height: 1.55;
}
[data-testid="stChatInput"] textarea {
    background: #241509 !important;
    color: #f5ede1 !important;
    border: 1px solid #6b4326 !important;
    border-radius: 12px !important;
}
[data-testid="stChatInput"] { border-top: 1px solid #4a2f1c; }

/* ---------- Metrics ---------- */
[data-testid="stMetric"] {
    background: #2a190f;
    border: 1px solid #4a2f1c;
    border-radius: 14px;
    padding: 12px 16px;
}
[data-testid="stMetricLabel"] { color: #dcc4ad !important; }
[data-testid="stMetricValue"] { color: #f2c078 !important; font-family:'Poppins',sans-serif; }

/* ---------- Alerts (info/warning/success/error) ---------- */
[data-testid="stAlert"] {
    background: #2a190f;
    border: 1px solid #6b4326;
    border-radius: 12px;
    color: #f5ede1;
}

/* ---------- Headings in main body ---------- */
h1, h2, h3, h4 { color: #f2c078 !important; font-family: 'Poppins', sans-serif; }

/* ---------- Divider ---------- */
hr { border-color: #4a2f1c !important; }

/* ---------- Footer / fixed bottom chat bar: blend with theme ---------- */
[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"],
.stChatFloatingInputContainer,
div:has(> [data-testid="stChatInput"]) {
    background: linear-gradient(180deg, rgba(28,15,8,0) 0%, #1c0f08 35%, #1c0f08 100%) !important;
}
[data-testid="stChatInput"] {
    background: transparent !important;
    padding-bottom: 6px;
}
[data-testid="stChatInput"] textarea {
    box-shadow: 0 4px 18px rgba(0,0,0,0.4);
    transition: border-color .15s ease, box-shadow .15s ease;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: #d98e3a !important;
    box-shadow: 0 0 0 3px rgba(217,142,58,0.25) !important;
}
[data-testid="stChatInput"] button {
    background: linear-gradient(135deg,#d98e3a,#b5651d) !important;
    border-radius: 10px !important;
    transition: transform .15s ease, filter .15s ease;
}
[data-testid="stChatInput"] button:hover {
    transform: scale(1.08);
    filter: brightness(1.1);
}

/* ---------- Interactive polish ---------- */
.source {
    transition: transform .15s ease, box-shadow .15s ease, border-color .15s ease;
}
.source:hover {
    transform: translateX(4px);
    box-shadow: 0 6px 18px rgba(217,142,58,0.18);
    border-left-color: #f2c078;
}
.hero {
    position: relative;
    overflow: hidden;
}
.hero::after {
    content: "";
    position: absolute;
    top: -40%; right: -10%;
    width: 260px; height: 260px;
    background: radial-gradient(circle, rgba(217,142,58,0.25), transparent 70%);
    pointer-events: none;
}

/* ---------- Custom scrollbar ---------- */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: #1c0f08; }
::-webkit-scrollbar-thumb {
    background: #6b4326;
    border-radius: 8px;
}
::-webkit-scrollbar-thumb:hover { background: #d98e3a; }
</style>
""", unsafe_allow_html=True)

if "rag" not in st.session_state:
    st.session_state.rag = ResearchMateRAG()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "processed" not in st.session_state:
    st.session_state.processed = False

rag = st.session_state.rag

with st.sidebar:
    st.markdown("## 🔬 ResearchMate")
    st.caption("AI Research Assistant")
    st.divider()

    st.markdown("### 📚 Research Papers")
    uploads = st.file_uploader(
        "Upload one or more PDF papers",
        type=["pdf"],
        accept_multiple_files=True,
        help="Upload research papers, reports, theses, or technical PDFs.",
    )

    if uploads:
        st.caption(f"{len(uploads)} paper(s) selected")
        for f in uploads:
            st.write(f"📄 {f.name}")

    if st.button("✨ Process Papers", use_container_width=True, type="primary"):
        if not uploads:
            st.warning("Upload at least one PDF first.")
        else:
            with st.spinner("Analyzing your papers..."):
                try:
                    result = rag.process_uploaded_files(uploads)
                    st.session_state.processed = True
                    st.session_state.messages = []
                    st.success(result)
                except Exception as e:
                    st.error(f"Processing failed: {e}")

    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### ⚡ Quick Actions")
    if st.button("📝 Summarize papers", use_container_width=True):
        st.session_state.quick_prompt = "Give me a concise research summary of the uploaded papers, including the problem, objective, methodology, key findings, limitations, and conclusion."
    if st.button("⚖️ Compare papers", use_container_width=True):
        st.session_state.quick_prompt = "Compare the uploaded papers by problem, objective, methodology, dataset, results, strengths, limitations, and future work. Cite the supporting paper and page for each important point."
    if st.button("💡 Find research gaps", use_container_width=True):
        st.session_state.quick_prompt = "Identify potential research gaps supported by the uploaded papers. For every gap, explain the evidence and cite the relevant paper and page. Do not invent gaps that are unsupported by the documents."

    st.divider()
    st.caption("🔒 Keep API keys in .env. Do not commit them to GitHub.")

st.markdown("""
<div class="hero">
<h1>🔬 ResearchMate AI</h1>
<p>Read your research papers, ask questions, compare studies, and discover insights — with page-level sources.</p>
</div>
""", unsafe_allow_html=True)

if not st.session_state.processed:
    c1, c2, c3 = st.columns(3)
    c1.markdown('<div class="card"><h3>📚 Upload</h3><p>Upload multiple research papers and build a searchable research library.</p></div>', unsafe_allow_html=True)
    c2.markdown('<div class="card"><h3>💬 Chat</h3><p>Ask natural follow-up questions and get answers grounded in your papers.</p></div>', unsafe_allow_html=True)
    c3.markdown('<div class="card"><h3>💡 Discover</h3><p>Summarize, compare papers, and identify evidence-backed research gaps.</p></div>', unsafe_allow_html=True)
    st.info("Upload PDFs from the sidebar and click **Process Papers** to start chatting.")
else:
    st.markdown("### 💬 Research Chat")
    if hasattr(rag, "document_count"):
        a,b,c = st.columns(3)
        a.metric("📄 Papers", rag.document_count)
        b.metric("🧩 Chunks", rag.chunk_count)
        c.metric("💬 Questions", len([m for m in st.session_state.messages if m["role"]=="user"]))

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                st.markdown("**📚 Sources**")
                for s in message["sources"]:
                    st.markdown(
                        f'<div class="source"><b>📄 {s["file"]}</b><br>'
                        f'<span class="small">Page {s["page"]} · {s.get("section","Document")}</span><br>'
                        f'{s["snippet"]}</div>',
                        unsafe_allow_html=True,
                    )

    prompt = st.session_state.pop("quick_prompt", None)
    typed = st.chat_input("Ask ResearchMate about your papers...")
    if typed:
        prompt = typed

    if prompt:
        st.session_state.messages.append({"role":"user","content":prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("ResearchMate is thinking..."):
                try:
                    answer, sources = rag.answer(prompt, st.session_state.messages[:-1])
                    st.markdown(answer)
                    if sources:
                        st.markdown("**📚 Sources**")
                        for s in sources:
                            st.markdown(
                                f'<div class="source"><b>📄 {s["file"]}</b><br>'
                                f'<span class="small">Page {s["page"]} · {s.get("section","Document")}</span><br>'
                                f'{s["snippet"]}</div>',
                                unsafe_allow_html=True,
                            )
                    else:
                        st.warning("No supporting source was found.")
                    st.session_state.messages.append({
                        "role":"assistant", "content":answer, "sources":sources
                    })
                except Exception as e:
                    st.error(f"Could not answer: {e}")
                    st.session_state.messages.pop()