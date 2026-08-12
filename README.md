<div align="center">
  <h1>📧 Agentic Email Assistant</h1>
  <p><strong>An intelligent AI agent for automated email sorting, drafting, and management.</strong></p>
</div>

## 🚀 Overview
The Agentic Email Assistant leverages Large Language Models (LLMs) to revolutionize inbox management. It autonomously categorizes incoming emails, drafts context-aware responses, and prioritizes urgent communications, saving hours of manual work.

## ✨ Features
- **Smart Categorization:** Automatically tags emails as Urgent, Newsletter, Client Query, or Spam.
- **Auto-Drafting:** Generates professional replies based on the context of the received email.
- **Tone Customization:** Adjust the response tone (Professional, Casual, Direct, Empathetic).
- **RAG Integration:** Retrieves context from past conversations to craft accurate replies.

## 🛠️ Tech Stack
- **Interface:** [Streamlit](https://streamlit.io/)
- **LLM Orchestration:** [LangChain](https://python.langchain.com/)
- **AI Models:** GPT-4o / Claude 3.5 Sonnet
- **Email Protocol:** IMAP/SMTP Integration

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Muhammad08-dot/agentic-email-assistant.git
   cd agentic-email-assistant
   ```

2. **Install dependencies:**
   ```bash
   pip install streamlit langchain openai python-dotenv
   ```

3. **Configure Environment:**
   Create a `.env` file and add your API keys:
   ```env
   OPENAI_API_KEY=your_api_key_here
   EMAIL_CREDENTIALS=...
   ```

4. **Run the application:**
   ```bash
   streamlit run streamlit_app.py
   ```

## 📄 License
This project is licensed under the MIT License.
