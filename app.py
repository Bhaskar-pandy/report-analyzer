import streamlit as st
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

from htmlTemplates import css
from src.ui.sidebar import render_sidebar
from src.ui.chat_interface import render_chat_interface

def initialize_session_state():
    """Initializes all necessary session state variables if they don't exist."""
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "clinical_report" not in st.session_state:
        st.session_state.clinical_report = None

def main():
    # Page configuration
    st.set_page_config(page_title="Clinical Analysis Engine", page_icon="🩺")
    st.write(css, unsafe_allow_html=True)

    # Initialize state
    initialize_session_state()

    # Render UI Components
    render_sidebar()
    render_chat_interface()

if __name__ == '__main__':
    main()
