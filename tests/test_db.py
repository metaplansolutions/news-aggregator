import sqlite3
from db import init_db, insert_article, get_articles, article_exists

def test_init_creates_tables(tmp_path):
    db_path = str(tmp_path / "test.db")
    conn = init_db(db_path)
    cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = {row[0] for row in cursor.fetchall()}
    assert "articles" in tables
    conn.close()

def test_insert_and_retrieve(tmp_path):
    db_path = str(tmp_path / "test.db")
    conn = init_db(db_path)
    insert_article(conn, {
        "title": "Test Article",
        "url": "https://example.com/test",
        "source": "test_source",
        "summary": "A test article.",
        "published": "2026-03-16",
    })
    articles = get_articles(conn)
    assert len(articles) == 1
    assert articles[0]["title"] == "Test Article"
    conn.close()

def test_article_exists_by_url(tmp_path):
    db_path = str(tmp_path / "test.db")
    conn = init_db(db_path)
    insert_article(conn, {
        "title": "Existing",
        "url": "https://example.com/existing",
        "source": "test",
        "summary": "",
        "published": "2026-03-16",
    })
    assert article_exists(conn, "https://example.com/existing") is True
    assert article_exists(conn, "https://example.com/new") is False
    conn.close()
