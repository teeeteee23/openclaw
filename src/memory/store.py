"""
MemoryStore — SQLite-backed per-user conversation memory.
Each user_id gets their own conversation history, persisted across restarts.
"""

import sqlite3
import json
from datetime import datetime
from typing import List, Dict
from pathlib import Path


class MemoryStore:
    def __init__(self, db_path: str = "memory.db"):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._init_db()
        print(f"[OpenClaw Memory] Loaded from {db_path}")

    def _init_db(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                platform TEXT DEFAULT 'unknown',
                timestamp TEXT NOT NULL
            )
        """)
        self.conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_user_id ON messages(user_id)
        """)
        self.conn.commit()

    def save(self, user_id: str, role: str, content: str, platform: str = "unknown"):
        self.conn.execute(
            "INSERT INTO messages (user_id, role, content, platform, timestamp) VALUES (?, ?, ?, ?, ?)",
            (user_id, role, content, platform, datetime.utcnow().isoformat()),
        )
        self.conn.commit()

    def get_history(self, user_id: str, limit: int = 20) -> List[Dict]:
        cursor = self.conn.execute(
            "SELECT role, content FROM messages WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (user_id, limit),
        )
        rows = cursor.fetchall()
        rows.reverse()
        return [{"role": row[0], "content": row[1]} for row in rows]

    def clear_user(self, user_id: str):
        self.conn.execute("DELETE FROM messages WHERE user_id = ?", (user_id,))
        self.conn.commit()

    def stats(self) -> Dict:
        cursor = self.conn.execute(
            "SELECT COUNT(DISTINCT user_id), COUNT(*) FROM messages"
        )
        users, messages = cursor.fetchone()
        return {"total_users": users, "total_messages": messages}
