import sqlite3
import uuid
from datetime import datetime
from typing import List, Dict, Any
from pydantic import BaseModel
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "chats.db")
USER_ID_PATH = os.path.join(BASE_DIR, ".user_id")

class ChatItem(BaseModel):
    question: str
    answer: str
    sources: str
    timestamp: str

def init_db():
    """Initialize SQLite database with chats table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            sources TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def get_or_create_user_id() -> str:
    """Get existing user_id from a local file or create a new one."""
    if os.path.exists(USER_ID_PATH):
        with open(USER_ID_PATH, "r", encoding="utf-8") as f:
            return f.read().strip()

    user_id = str(uuid.uuid4())
    with open(USER_ID_PATH, "w", encoding="utf-8") as f:
        f.write(user_id)
    return user_id

def save_chat(user_id: str, question: str, answer: str, sources: str = ""):
    """Save a chat item to DB."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO chats (user_id, question, answer, sources) VALUES (?, ?, ?, ?)",
        (user_id, question, answer, sources)
    )
    conn.commit()
    conn.close()

def get_history(user_id: str, limit: int = 50) -> List[Dict[str, Any]]:
    """Get chat history for user."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT question, answer, sources, timestamp FROM chats WHERE user_id = ? ORDER BY timestamp DESC LIMIT ?",
        (user_id, limit)
    )
    rows = cursor.fetchall()
    conn.close()
    return [{"question": r[0], "answer": r[1], "sources": r[2], "timestamp": r[3]} for r in rows]

def clear_history(user_id: str):
    """Clear history for user."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM chats WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()

# Init on import
init_db()

