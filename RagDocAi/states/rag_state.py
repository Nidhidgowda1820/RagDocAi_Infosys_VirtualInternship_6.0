import reflex as rx
from typing import List
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from RagDocAi.backend.rag import get_answer
from RagDocAi.db import get_history, get_or_create_user_id, save_chat, clear_history
import uuid
import os

class ChatState(rx.State):
    user_id: str = ""
    question: str = ""
    history: List[dict] = []
    is_loading: bool = False

    def on_mount(self):
        if not self.user_id:
            self.user_id = get_or_create_user_id()
        self.load_history()


    def handle_submit(self, form_data: dict):
        self.question = form_data.get("chat_input", "")
        self.ask_question()

    def load_history(self):
        db_history = get_history(self.user_id)
        self.history = [
            {"question": h['question'], "answer": h['answer'], "sources": h['sources']}
            for h in db_history
        ]

    def ask_question(self):
        if not self.question.strip():
            return

        self.is_loading = True

        try:
            answer, sources = get_answer(self.user_id, self.question)

            if isinstance(sources, list):
                sources = ", ".join([os.path.basename(s) for s in sources])
            else:
                sources = str(sources)

            new_item = {
                "question": self.question,
                "answer": answer,
                "sources": sources,
            }

            save_chat(self.user_id, self.question, answer, sources)
            self.history = [new_item] + self.history  # prepend new

            self.question = ""
        except Exception as e:
            print(f"Chat error: {e}")
            self.history = [
                {
                    "question": self.question,
                    "answer": "Sorry, error occurred. Try again.",
                    "sources": "",
                }
            ] + self.history
        finally:
            self.is_loading = False

    def clear_history(self):
        clear_history(self.user_id)
        self.history = []

    def set_question(self, value: str):
        self.question = value

    def download_chat(self):

        file_path = "assets/chat_history.pdf"

        doc = SimpleDocTemplate(file_path)
        styles = getSampleStyleSheet()

        elements = []

    # Loop through chat history
        for item in self.history:
            # item is a simple dict for Reflex compatibility
            elements.append(Paragraph(f"<b>Question:</b> {item.get('question', '')}", styles["Normal"]))
            elements.append(Spacer(1, 10))

            elements.append(Paragraph(f"<b>Answer:</b> {item.get('answer', '')}", styles["Normal"]))
            elements.append(Spacer(1, 10))

            elements.append(Paragraph(f"<b>Sources:</b> {item.get('sources', '')}", styles["Normal"]))
            elements.append(Spacer(1, 20))

        doc.build(elements)

        return rx.download("/chat_history.pdf")   # 🔥 IMPORTANT   