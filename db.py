import sqlite3
from typing import Optional

def init_db(db_path: str = "articles.db") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            url TEXT UNIQUE NOT NULL,
            source TEXT NOT NULL,
            summary TEXT,
            published TEXT,
            scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS articles_fts
        USING fts5(title, summary, content=articles, content_rowid=id)
    """)
    conn.commit()
    return conn

def insert_article(conn: sqlite3.Connection, article: dict) -> Optional[int]:
    try:
        cursor = conn.execute(
            "INSERT INTO articles (title, url, source, summary, published) VALUES (?, ?, ?, ?, ?)",
            (article["title"], article["url"], article["source"],
             article.get("summary", ""), article.get("published", "")),
        )
        conn.execute(
            "INSERT INTO articles_fts (rowid, title, summary) VALUES (?, ?, ?)",
            (cursor.lastrowid, article["title"], article.get("summary", "")),
        )
        conn.commit()
        return cursor.lastrowid
    except sqlite3.IntegrityError:
        return None

def get_articles(conn: sqlite3.Connection, limit: int = 100) -> list[dict]:
    rows = conn.execute(
        "SELECT * FROM articles ORDER BY scraped_at DESC LIMIT ?", (limit,)
    ).fetchall()
    return [dict(r) for r in rows]

def article_exists(conn: sqlite3.Connection, url: str) -> bool:
    row = conn.execute("SELECT 1 FROM articles WHERE url = ?", (url,)).fetchone()
    return row is not None
