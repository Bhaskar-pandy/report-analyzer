import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from htmlTemplates import bot_template, user_template


def handle_userinput(user_question):
    """Invokes the RAG conversation chain and updates chat history."""
    if st.session_state.conversation:
        with st.spinner(""):
            response = st.session_state.conversation.invoke({
                "input": user_question,
                "chat_history": st.session_state.chat_history
            })
        st.session_state.chat_history.extend([
            HumanMessage(content=user_question),
            AIMessage(content=response["answer"])
        ])
    else:
        st.warning("⚠️  Please upload and process a document first.")


def display_chat_history():
    """Renders all messages in the chat history using styled HTML templates."""
    if not st.session_state.chat_history:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-icon">💬</div>
            <p><strong>No conversation yet.</strong><br>Upload a clinical document and ask a question to get started.</p>
        </div>
        """, unsafe_allow_html=True)
        return

    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    for i, message in enumerate(st.session_state.chat_history):
        if i % 2 == 0:
            st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
        else:
            st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


def render_chat_interface():
    """Main entry point: renders the full chat page including header, report, and chat flow."""

    # ── Header ────────────────────────────────────────────────────────────────
    ready = st.session_state.conversation is not None
    badge_class = "status-badge" if ready else "status-badge inactive"
    badge_label = "● Ready" if ready else "○ Awaiting Documents"

    st.markdown(f"""
    <div class="main-header">
        <div class="header-icon">🩺</div>
        <div>
            <h1>Clinical Document Assistant</h1>
            <p>AI-powered medical document analysis &amp; Q&A</p>
        </div>
        <div style="margin-left:auto;">
            <span class="{badge_class}">{badge_label}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Clinical Report Expander ───────────────────────────────────────────────
    if st.session_state.clinical_report:
        with st.expander("📑  Clinical Summary Report  —  Click to expand", expanded=False):
            st.code(st.session_state.clinical_report, language=None)

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ── Chat Input ─────────────────────────────────────────────────────────────
    st.markdown("#### Ask the Clinical Agent")
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        user_question = st.text_input(
            label="",
            placeholder="e.g. What is the patient's HbA1c level and its clinical significance?",
            key="user_input",
            label_visibility="collapsed"
        )
    with col_btn:
        send = st.button("Send ➜", use_container_width=True, type="primary")

    if (user_question and send) or (user_question and st.session_state.get("_last_q") != user_question):
        st.session_state["_last_q"] = user_question
        handle_userinput(user_question)

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ── Chat History ───────────────────────────────────────────────────────────
    st.markdown("#### Conversation History")
    display_chat_history()
