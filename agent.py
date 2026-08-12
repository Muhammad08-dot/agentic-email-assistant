import openai
import imaplib
import email

class EmailAgent:
    def __init__(self):
        self.mail = imaplib.IMAP4_SSL("imap.gmail.com")
        print("Agentic Email Assistant initialized.")

    def draft_reply(self, email_body):
        return f"Drafting autonomous reply to: {email_body[:50]}..."

if __name__ == "__main__":
    agent = EmailAgent()
    print(agent.draft_reply("Hello, I need an urgent meeting tomorrow at 10 AM."))
