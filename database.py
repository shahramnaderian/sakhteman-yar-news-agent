import sqlite3
from datetime import datetime


class NewsDatabase:
    def __init__(self, db_path="posted_news.db"):
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS posted_news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                url TEXT UNIQUE,
                posted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

    def is_posted(self, url: str) -> bool:
        cursor = self.conn.execute("SELECT 1 FROM posted_news WHERE url = ?", (url,))
        return cursor.fetchone() is not None

    def mark_as_posted(self, title: str, url: str):
        try:
            self.conn.execute(
                "INSERT INTO posted_news (title, url) VALUES (?, ?)",
                (title, url)
            )
            self.conn.commit()
        except sqlite3.IntegrityError:
            pass  # قبلاً ثبت شده
