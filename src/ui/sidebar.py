import streamlit as st
from src.document_processor import get_pdf_text, clean_text, get_text_chunks
from src.ai_services import generate_clinical_report, get_vectorstore, get_conversation_chain


def render_sidebar():
    """Renders the full left-panel sidebar for document management and system controls."""
    with st.sidebar:

        # ── Branding ────────────────────────────────────────────────────────
        st.markdown("""
        <div style="padding: 1.25rem 0 0.5rem; border-bottom: 1px solid #334155; margin-bottom: 1rem;">
            <div style="font-size: 1.5rem; font-weight: 800; color: #f8fafc; letter-spacing: -0.02em;">
                🏥 CliniQ
            </div>
            <div style="font-size: 0.75rem; color: #64748b; margin-top: 0.2rem; letter-spacing: 0.04em;">
                CLINICAL AI ENGINE v1.0
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Upload Section ───────────────────────────────────────────────────
        st.markdown('<p class="sidebar-label">📂 Document Upload</p>', unsafe_allow_html=True)
        pdf_docs = st.file_uploader(
            label="Upload clinical PDFs",
            accept_multiple_files=True,
            type=["pdf"],
            label_visibility="collapsed"
        )

        # ── Document Count Indicator ─────────────────────────────────────────
        if pdf_docs:
            doc_count = len(pdf_docs)
            st.markdown(f"""
            <div style="background: rgba(37,99,235,0.15); border: 1px solid #3b82f6;
                        border-radius: 8px; padding: 0.5rem 0.75rem; margin: 0.5rem 0;
                        font-size: 0.8rem; color: #93c5fd; font-weight: 500;">
                ✅ {doc_count} document{'s' if doc_count > 1 else ''} ready to process
            </div>
            """, unsafe_allow_html=True)

        # ── Action Buttons ───────────────────────────────────────────────────
        st.markdown('<p class="sidebar-label" style="margin-top:1rem;">⚙️ Actions</p>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            process_clicked = st.button(
                "▶  Analyze",
                type="primary",
                use_container_width=True
            )
        with col2:
            if st.session_state.get("clinical_report"):
                st.download_button(
                    label="⬇  Export",
                    data=st.session_state.clinical_report,
                    file_name="clinical_report.md",
                    mime="text/markdown",
                    use_container_width=True
                )

        # ── Process Logic ─────────────────────────────────────────────────────
        if process_clicked:
            if not pdf_docs:
                st.error("Please upload at least one PDF before analyzing.")
            else:
                progress_bar = st.progress(0, text="Starting analysis...")
                try:
                    progress_bar.progress(15, text="📄  Extracting text...")
                    raw_text = get_pdf_text(pdf_docs)

                    progress_bar.progress(35, text="🧹  Cleaning & normalizing...")
                    cleaned_text = clean_text(raw_text)

                    progress_bar.progress(55, text="🤖  Generating clinical report...")
                    st.session_state.clinical_report = generate_clinical_report(cleaned_text)

                    progress_bar.progress(75, text="📦  Building knowledge index...")
                    text_chunks = get_text_chunks(raw_text)
                    vectorstore = get_vectorstore(text_chunks)

                    progress_bar.progress(95, text="🔗  Initializing conversation chain...")
                    st.session_state.conversation = get_conversation_chain(vectorstore)

                    progress_bar.progress(100, text="✅  Done!")
                    st.success("Analysis complete. Clinical report generated.")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
                    progress_bar.empty()

        # ── System Status Panel ──────────────────────────────────────────────
        st.markdown('<hr style="border-color:#334155; margin: 1.25rem 0;">', unsafe_allow_html=True)
        st.markdown('<p class="sidebar-label">📊 System Status</p>', unsafe_allow_html=True)

        report_ready = bool(st.session_state.get("clinical_report"))
        chat_ready = st.session_state.get("conversation") is not None

        status_html = f"""
        <div style="font-size: 0.8rem; color: #94a3b8; display: flex; flex-direction: column; gap: 0.4rem;">
            <div>
                <span style="color: {'#22c55e' if report_ready else '#ef4444'};">
                    {'●' if report_ready else '○'}
                </span>
                &nbsp; Clinical Report: {'<span style="color:#22c55e;">Generated</span>' if report_ready else '<span style="color:#64748b;">Not Generated</span>'}
            </div>
            <div>
                <span style="color: {'#22c55e' if chat_ready else '#ef4444'};">
                    {'●' if chat_ready else '○'}
                </span>
                &nbsp; Chat Engine: {'<span style="color:#22c55e;">Active</span>' if chat_ready else '<span style="color:#64748b;">Inactive</span>'}
            </div>
        </div>
        """
        st.markdown(status_html, unsafe_allow_html=True)

        # ── Footer ────────────────────────────────────────────────────────────
        st.markdown("""
        <div style="margin-top: 2rem; padding-top: 1rem; border-top: 1px solid #1e293b;
                    font-size: 0.7rem; color: #475569; text-align: center;">
            Powered by Groq · LangChain · FAISS<br>
            <span style="color:#334155;">© 2025 CliniQ Engine</span>
        </div>
        """, unsafe_allow_html=True)
