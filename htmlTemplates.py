css = '''
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&display=swap');

/* ─── Global Reset ─────────────────────────────────── */
* { box-sizing: border-box; }

body, .stApp {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background-color: #f0f4f8;
}

/* ─── Sidebar ─────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%) !important;
    border-right: 1px solid #334155;
}
[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}
[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(135deg, #2563eb, #1d4ed8) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    letter-spacing: 0.03em !important;
    transition: opacity 0.2s ease !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    opacity: 0.88 !important;
}
[data-testid="stSidebar"] .stDownloadButton > button {
    background: transparent !important;
    color: #93c5fd !important;
    border: 1px solid #3b82f6 !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
    transition: background 0.2s ease !important;
}
[data-testid="stSidebar"] .stDownloadButton > button:hover {
    background: rgba(59,130,246,0.15) !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.05) !important;
    border: 1px dashed #475569 !important;
    border-radius: 10px !important;
    padding: 0.5rem !important;
}
[data-testid="stSidebar"] hr {
    border-color: #334155 !important;
}

/* ─── Main Page Header ────────────────────────────── */
.main-header {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%);
    border-radius: 14px;
    padding: 1.75rem 2rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1.25rem;
    box-shadow: 0 4px 20px rgba(15,23,42,0.25);
}
.main-header .header-icon {
    font-size: 2.5rem;
    line-height: 1;
}
.main-header h1 {
    color: #f8fafc !important;
    font-size: 1.6rem !important;
    font-weight: 700 !important;
    margin: 0 !important;
    letter-spacing: -0.01em;
}
.main-header p {
    color: #94a3b8 !important;
    font-size: 0.875rem !important;
    margin: 0.2rem 0 0 !important;
}

/* ─── Status Badge ────────────────────────────────── */
.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: rgba(34,197,94,0.12);
    border: 1px solid rgba(34,197,94,0.4);
    color: #22c55e;
    font-size: 0.75rem;
    font-weight: 600;
    padding: 0.25rem 0.75rem;
    border-radius: 999px;
    letter-spacing: 0.04em;
}
.status-badge.inactive {
    background: rgba(100,116,139,0.12);
    border-color: rgba(100,116,139,0.4);
    color: #94a3b8;
}

/* ─── Chat Container ──────────────────────────────── */
.chat-container {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    padding: 0.5rem 0;
}

/* ─── Chat Messages ───────────────────────────────── */
.chat-message {
    display: flex;
    align-items: flex-start;
    gap: 0.85rem;
    padding: 1rem 1.25rem;
    border-radius: 12px;
    max-width: 88%;
    animation: slideIn 0.3s ease;
    font-size: 0.925rem;
    line-height: 1.65;
}

@keyframes slideIn {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}

.chat-message.user {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left: 4px solid #2563eb;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    align-self: flex-start;
    margin-left: 0;
}

.chat-message.bot {
    background: linear-gradient(135deg, #eef2ff 0%, #f0f9ff 100%);
    border: 1px solid #c7d2fe;
    border-left: 4px solid #6366f1;
    box-shadow: 0 2px 8px rgba(99,102,241,0.08);
    align-self: flex-start;
}

/* ─── Avatars ─────────────────────────────────────── */
.chat-message .avatar {
    flex-shrink: 0;
    width: 42px;
    height: 42px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
}
.chat-message.user .avatar {
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
    box-shadow: 0 2px 8px rgba(37,99,235,0.3);
}
.chat-message.bot .avatar {
    background: linear-gradient(135deg, #6366f1, #4f46e5);
    box-shadow: 0 2px 8px rgba(99,102,241,0.3);
}
.chat-message .avatar svg {
    width: 22px;
    height: 22px;
}

/* ─── Message Content ─────────────────────────────── */
.chat-message .message {
    flex: 1;
    color: #1e293b;
}
.chat-message.bot .message {
    color: #1e293b;
}
.chat-message .msg-label {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
    opacity: 0.6;
}

/* ─── Input Box ───────────────────────────────────── */
.stTextInput > div > div > input {
    border: 1.5px solid #e2e8f0 !important;
    border-radius: 10px !important;
    background: #ffffff !important;
    color: #1e293b !important;
    padding: 0.85rem 1rem !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input:focus {
    border-color: #2563eb !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.12) !important;
    outline: none !important;
}
.stTextInput > label {
    font-weight: 600 !important;
    color: #475569 !important;
    font-size: 0.85rem !important;
}

/* ─── Report Expander ─────────────────────────────── */
.streamlit-expanderHeader {
    background: linear-gradient(135deg, #eff6ff, #f0f9ff) !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    color: #1e40af !important;
}

/* ─── Empty State ─────────────────────────────────── */
.empty-state {
    text-align: center;
    padding: 3rem 2rem;
    color: #94a3b8;
}
.empty-state .empty-icon {
    font-size: 3.5rem;
    margin-bottom: 1rem;
    opacity: 0.6;
}
.empty-state p {
    font-size: 0.9rem;
    margin: 0;
}

/* ─── Sidebar Section Labels ──────────────────────── */
.sidebar-label {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #64748b;
    margin-bottom: 0.5rem;
    margin-top: 1rem;
}

/* ─── Divider ─────────────────────────────────────── */
.section-divider {
    border: none;
    border-top: 1px solid #e2e8f0;
    margin: 1.25rem 0;
}

</style>
'''

bot_template = '''
<div class="chat-message bot">
    <div class="avatar">
        <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M12 2C10.3431 2 9 3.34315 9 5V6H15V5C15 3.34315 13.6569 2 12 2Z" fill="white" opacity="0.9"/>
            <rect x="6" y="6" width="12" height="11" rx="2" fill="white" opacity="0.9"/>
            <circle cx="9.5" cy="11" r="1" fill="#6366f1"/>
            <circle cx="14.5" cy="11" r="1" fill="#6366f1"/>
            <path d="M9.5 14.5C9.5 14.5 10.5 15.5 12 15.5C13.5 15.5 14.5 14.5 14.5 14.5" stroke="#6366f1" stroke-width="1.2" stroke-linecap="round"/>
            <rect x="11" y="17" width="2" height="3" rx="1" fill="white" opacity="0.6"/>
            <path d="M3.5 9.5C3.5 9.5 5 9 5 11C5 13 3.5 12.5 3.5 12.5" stroke="white" stroke-width="1.2" stroke-linecap="round" opacity="0.7"/>
            <path d="M20.5 9.5C20.5 9.5 19 9 19 11C19 13 20.5 12.5 20.5 12.5" stroke="white" stroke-width="1.2" stroke-linecap="round" opacity="0.7"/>
        </svg>
    </div>
    <div class="message">
        <div class="msg-label">AI Clinical Agent</div>
        {{MSG}}
    </div>
</div>
'''

user_template = '''
<div class="chat-message user">
    <div class="avatar">
        <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="12" cy="8" r="3.5" fill="white" opacity="0.95"/>
            <path d="M5 20C5 17.2386 8.13401 15 12 15C15.866 15 19 17.2386 19 20" stroke="white" stroke-width="1.8" stroke-linecap="round" opacity="0.95"/>
        </svg>
    </div>
    <div class="message">
        <div class="msg-label">You</div>
        {{MSG}}
    </div>
</div>
'''
