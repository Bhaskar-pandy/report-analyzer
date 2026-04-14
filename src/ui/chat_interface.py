import streamlit as st
from src.document_exporter import create_pdf_report


def render_chat_interface():
    """Main entry point: renders the full chat page including header, report, and export options."""

    # ── Header ────────────────────────────────────────────────────────────────
    ready = st.session_state.get("clinical_report") is not None
    badge_class = "status-badge" if ready else "status-badge inactive"
    badge_label = "● Ready" if ready else "○ Awaiting Documents"

    st.markdown(f"""
    <div class="main-header">
        <div class="header-icon">🩺</div>
        <div>
            <h1>Clinical Document Assistant</h1>
            <p>AI-powered medical document analysis &amp; insight generation</p>
        </div>
        <div style="margin-left:auto;">
            <span class="{badge_class}">{badge_label}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Post-Analysis Options ──────────────────────────────────────────────────
    if st.session_state.get("clinical_report"):
        st.markdown("""
        <div style="background: linear-gradient(145deg, #1e293b 0%, #0f172a 100%); padding: 1.5rem; border-radius: 12px; border: 1px solid #334155; margin-bottom: 1.5rem; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);">
            <div style="display: flex; align-items: center; margin-bottom: 1.25rem;">
                <div style="background: rgba(59, 130, 246, 0.1); color: #60a5fa; padding: 0.75rem; border-radius: 10px; margin-right: 1.25rem; font-size: 1.5rem; border: 1px solid rgba(59, 130, 246, 0.2); display: flex; align-items: center; justify-content: center;">
                    📑
                </div>
                <div>
                    <h3 style="margin: 0; color: #f8fafc; font-size: 1.25rem; font-weight: 600;">Analysis Complete</h3>
                    <p style="margin: 0.25rem 0 0 0; color: #94a3b8; font-size: 0.9rem;">Select an option below to view the abstract or export your clinical findings.</p>
                </div>
            </div>
            <div style="padding-top: 0.5rem; display: flex; flex-direction: column; gap: 1rem;">
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        
        with col1:
            btn_label = "Hide Summary" if st.session_state.get("show_summary", False) else "👁️ Summarize Report"
            if st.button(btn_label, use_container_width=True, type="primary"):
                st.session_state.show_summary = not st.session_state.get("show_summary", False)
                st.rerun()

        with col2:
            report_data = st.session_state.clinical_report
            if isinstance(report_data, dict):
                data = create_pdf_report(report_data)
                st.download_button(
                    label="⬇️ Download Analyzed Report (PDF)",
                    data=data,
                    file_name="clinical_report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
            else:
                st.warning("🔄 Please hit 'Analyze' again.")

        st.markdown("</div></div>", unsafe_allow_html=True)

        if st.session_state.get("show_summary", False):
            # We display the short summary instead of the full report here
            summary_content = st.session_state.get("short_summary", "Summary not available. Please re-analyze the document.")
            st.markdown(f"""
            <div style="background-color: #0f172a; padding: 1.5rem; border-radius: 12px; border: 1px solid #10b981; margin-bottom: 2rem; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);">
                <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1e293b; padding-bottom: 0.75rem; margin-bottom: 1rem;">
                    <h4 style="margin: 0; color: #34d399; font-size: 1.1rem; font-weight: 600;">📝 Quick Clinical Abstract</h4>
                </div>
                <div style="color: #e2e8f0; line-height: 1.6; font-size: 0.95rem;">
                    {summary_content}
                </div>
            </div>
            """, unsafe_allow_html=True)

        # ── AI Chat Q&A System ────────────────────────────────────────────────────
        st.markdown('<hr style="border-color: #cbd5e1; margin: 3rem 0 2rem;">', unsafe_allow_html=True)
        st.markdown("""
        <div style="display: flex; align-items: center; gap: 0.75rem; margin-bottom: 2rem;">
            <div style="background: linear-gradient(135deg, #6366f1, #4f46e5); color: white; padding: 0.6rem; border-radius: 10px; font-size: 1.25rem; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 10px rgba(99,102,241,0.3);">
                💬
            </div>
            <div>
                <h3 style="margin:0; font-size: 1.25rem; color: #1e293b; font-weight: 700;">Ask the AI Agent</h3>
                <p style="margin: 0; font-size: 0.85rem; color: #64748b;">Have specific questions about your report? Chat directly with the clinical knowledge base.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Load templates
        from htmlTemplates import bot_template, user_template
        
        # Render Chat History
        chat_container = st.container()
        with chat_container:
            for message in st.session_state.chat_history:
                if message.type == "human":
                    st.markdown(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
                else:
                    st.markdown(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
                    
            if len(st.session_state.chat_history) == 0:
                st.markdown("""
                <div class="empty-state">
                    <div class="empty-icon">💭</div>
                    <p>No messages yet. Ask a question below to start analyzing!</p>
                </div>
                """, unsafe_allow_html=True)

        # Input Box Implementation
        if st.session_state.get("conversation"):
            user_question = st.chat_input("Ask a clinical question (e.g. 'What is the patient's cholesterol level?')...")
            if user_question:
                with st.spinner("Analyzing document..."):
                    result = st.session_state.conversation.invoke(
                        {"input": user_question, "chat_history": st.session_state.chat_history}
                    )
                    
                    from langchain_core.messages import HumanMessage, AIMessage
                    st.session_state.chat_history.append(HumanMessage(content=user_question))
                    st.session_state.chat_history.append(AIMessage(content=result["answer"]))
                    
                    st.rerun()

