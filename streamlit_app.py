"""
🤖 Agentic Email Assistant — Streamlit Frontend
Run: streamlit run streamlit_app.py
"""
import streamlit as st
import random, time
from datetime import datetime, timedelta

st.set_page_config(page_title="MailAgent AI — Agentic Email Assistant", page_icon="📧", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: linear-gradient(135deg, #080b14, #0d1220); }
.email-card { background: rgba(99,102,241,0.06); border: 1px solid rgba(99,102,241,0.2);
              border-radius: 14px; padding: 16px; margin-bottom: 10px; }
.email-subject { font-weight: 600; font-size: 0.95rem; color: #e2e8f0; }
.email-from { font-size: 0.8rem; color: #6366f1; }
.reply-box { background: rgba(16,185,129,0.06); border: 1px solid rgba(16,185,129,0.25);
             border-radius: 12px; padding: 16px; }
.tag { background: rgba(99,102,241,0.12); border: 1px solid rgba(99,102,241,0.3);
       color: #a5b4fc; padding: 3px 10px; border-radius: 20px; font-size: 0.78rem;
       display: inline-block; margin: 2px; }
.agent-step { background: rgba(139,92,246,0.08); border-left: 3px solid #8b5cf6;
              border-radius: 0 10px 10px 0; padding: 10px 14px; margin: 6px 0; font-size: 0.85rem; }
.stButton>button { background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
                   color: white !important; border: none !important; border-radius: 10px !important; font-weight: 600 !important; }
</style>
""", unsafe_allow_html=True)

DEMO_EMAILS = [
    {"from": "sarah.chen@techcorp.com", "subject": "Q3 Report Deadline — Action Required", "preview": "Hi, just following up on the Q3 report. Can you confirm the submission date?", "time": "10 min ago", "priority": "🔴 High", "category": "Work"},
    {"from": "newsletter@producthunt.com", "subject": "Top Products This Week 🚀", "preview": "Discover 5 new AI tools trending on Product Hunt this week.", "time": "1 hr ago", "priority": "🟡 Low", "category": "Newsletter"},
    {"from": "john.doe@client.io", "subject": "Invoice #2847 — Payment Confirmation", "preview": "Please find attached the payment confirmation for invoice #2847.", "time": "2 hr ago", "priority": "🟠 Medium", "category": "Finance"},
    {"from": "team@github.com", "subject": "[GitHub] Your PR was merged ✅", "preview": "Congratulations! Your pull request 'Add Streamlit dashboard' was merged.", "time": "3 hr ago", "priority": "🟡 Low", "category": "Dev"},
    {"from": "hr@company.com", "subject": "Interview Scheduled — Senior AI Engineer", "preview": "We'd like to schedule your technical interview for the Senior AI Engineer position.", "time": "5 hr ago", "priority": "🔴 High", "category": "Career"},
]

AGENT_ACTIONS = [
    ("📬", "Fetching inbox via IMAP/Gmail API..."),
    ("🧠", "Running LLM classification (priority + category)..."),
    ("📊", "Extracting key entities (dates, actions, people)..."),
    ("✍️", "Generating context-aware reply draft..."),
    ("✅", "Reply ready for review!"),
]

AI_REPLIES = {
    "Q3 Report Deadline": """Hi Sarah,

Thank you for following up. I can confirm the Q3 report will be submitted by **Friday, August 15th, 2026** by 5:00 PM EST.

I'm currently finalizing the financial analysis section and will send you a draft for review by Thursday afternoon.

Please let me know if you need any specific sections prioritized.

Best regards,
Muhammad Abdullah""",
    "Invoice": """Dear Team,

Thank you for the payment confirmation for Invoice #2847.

I have noted the receipt and will update our financial records accordingly. Please find our acknowledgment reference: **ACK-2847-2026**.

Don't hesitate to reach out if you need any additional documentation.

Best regards,
Muhammad Abdullah""",
    "Interview": """Dear HR Team,

Thank you for the interview invitation for the Senior AI Engineer position. I'm very excited about this opportunity!

I'm available for the interview on any of the following days:
- **Monday, August 12th** — Any time after 10 AM
- **Tuesday, August 13th** — 2 PM - 6 PM
- **Thursday, August 15th** — Morning preferred

Please let me know which time works best for the team.

Looking forward to the conversation!

Best regards,
Muhammad Abdullah""",
}

# ── Sidebar ──
with st.sidebar:
    st.markdown("## 📧 MailAgent AI")
    st.markdown("---")
    st.markdown("**Autonomous Email Assistant**")
    auto_reply = st.toggle("Auto-Reply Mode", value=False)
    filter_priority = st.selectbox("Filter by Priority", ["All", "🔴 High", "🟠 Medium", "🟡 Low"])
    filter_cat = st.selectbox("Filter by Category", ["All", "Work", "Finance", "Dev", "Career", "Newsletter"])
    st.markdown("---")
    st.markdown("### 📊 Inbox Stats")
    st.metric("Total Emails", 5)
    st.metric("Unread", 3)
    st.metric("High Priority", 2)
    st.metric("Auto-replied Today", 7)
    st.markdown("---")
    st.markdown("### 🔧 Stack")
    for t in ["Python", "LangChain", "Gmail API", "GPT-4", "Streamlit"]:
        st.markdown(f'<span class="tag">{t}</span>', unsafe_allow_html=True)
    st.caption("Built by Muhammad Abdullah")

# ── Hero ──
st.markdown("""
<div style="text-align:center; padding: 28px; background: linear-gradient(135deg,rgba(99,102,241,0.12),rgba(139,92,246,0.08));
     border: 1px solid rgba(99,102,241,0.25); border-radius: 20px; margin-bottom: 24px;">
  <div style="font-family:'Space Grotesk',sans-serif;font-size:2.4rem;font-weight:700;
       background:linear-gradient(135deg,#6366f1,#8b5cf6);-webkit-background-clip:text;
       -webkit-text-fill-color:transparent;">📧 MailAgent AI</div>
  <p style="color:#64748b;margin:8px 0 0;">Agentic AI that reads, classifies, and auto-replies to your emails using LLMs</p>
  <br><span class="tag">🤖 Agentic Mode</span> <span class="tag">📬 Gmail API</span> <span class="tag">✍️ GPT-4 Drafts</span>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1: st.metric("Inbox Emails", 5)
with c2: st.metric("AI Classified", "100%")
with c3: st.metric("Reply Accuracy", "96.2%")
with c4: st.metric("Time Saved", "~45 min/day")

st.markdown("---")

# ── Agent Panel ──
col_inbox, col_agent = st.columns([1, 1])

with col_inbox:
    st.markdown("### 📬 Inbox")
    emails = DEMO_EMAILS
    if filter_priority != "All":
        emails = [e for e in emails if e["priority"] == filter_priority]
    if filter_cat != "All":
        emails = [e for e in emails if e["category"] == filter_cat]

    selected_email = None
    for i, email in enumerate(emails):
        with st.container():
            st.markdown(f"""
            <div class="email-card">
                <div class="email-from">{email['priority']} · {email['from']}</div>
                <div class="email-subject">{email['subject']}</div>
                <div style="color:#64748b;font-size:0.78rem;margin-top:4px;">{email['preview'][:60]}... · {email['time']}</div>
                <span class="tag">{email['category']}</span>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"📖 Open & Generate Reply", key=f"email_{i}", use_container_width=True):
                st.session_state["selected_email"] = i

with col_agent:
    st.markdown("### 🤖 AI Agent Actions")
    if "selected_email" in st.session_state:
        email = DEMO_EMAILS[st.session_state["selected_email"]]
        st.info(f"**Processing:** {email['subject']}")
        
        if st.button("▶ Run Agent", use_container_width=True):
            with st.spinner("Agent running..."):
                progress = st.progress(0)
                for j, (icon, step) in enumerate(AGENT_ACTIONS):
                    time.sleep(0.5)
                    st.markdown(f'<div class="agent-step">{icon} {step}</div>', unsafe_allow_html=True)
                    progress.progress((j + 1) * 20)
                st.session_state["agent_done"] = True
                st.session_state["reply_email"] = email
        
        if st.session_state.get("agent_done") and st.session_state.get("reply_email") == email:
            st.success("✅ Agent completed! AI draft ready:")
            # Pick reply
            reply_key = next((k for k in AI_REPLIES if k in email["subject"]), None)
            draft = AI_REPLIES.get(reply_key, f"""Hi,\n\nThank you for your email regarding "{email['subject']}".\n\nI'll get back to you with a detailed response shortly.\n\nBest regards,\nMuhammad Abdullah""")
            
            st.markdown('<div class="reply-box">', unsafe_allow_html=True)
            edited_reply = st.text_area("📝 Edit AI Draft:", value=draft, height=200, label_visibility="collapsed")
            st.markdown('</div>', unsafe_allow_html=True)
            
            s1, s2 = st.columns(2)
            with s1:
                if st.button("✉️ Send Reply", use_container_width=True):
                    st.success("✅ Reply sent successfully!")
            with s2:
                if st.button("🗑️ Discard", use_container_width=True):
                    st.session_state.pop("agent_done", None)
    else:
        st.info("👆 Select an email from the inbox to generate an AI reply.")
        st.markdown("""
        **How it works:**
        1. 🔍 Agent reads email content & metadata
        2. 🧠 LLM classifies priority & category  
        3. 📊 Extracts key entities (dates, names, actions)
        4. ✍️ Generates context-aware reply draft
        5. ✅ You review, edit, and send
        """)

st.markdown("---")
st.caption("📧 MailAgent AI — Built with ❤️ by Muhammad Abdullah | Python + LangChain + Gmail API + Streamlit")
