"""Populate the database with sample articles for demo purposes."""
from db import init_db, insert_article

SAMPLE_ARTICLES = [
    {"title": "Python 3.13 Brings Faster Startup Times", "url": "https://example.com/python313", "source": "Python Insider", "summary": "The latest Python release focuses on performance improvements.", "published": "2026-03-15"},
    {"title": "Building ETL Pipelines with SQLite", "url": "https://example.com/etl-sqlite", "source": "Dev.to Python", "summary": "A practical guide to lightweight data pipelines.", "published": "2026-03-14"},
    {"title": "Web Scraping Best Practices in 2026", "url": "https://example.com/scraping-2026", "source": "Hacker News", "summary": "Rate limiting, retries, and respecting robots.txt.", "published": "2026-03-13"},
    {"title": "FastAPI vs Flask: When to Choose Which", "url": "https://example.com/fastapi-flask", "source": "Dev.to Python", "summary": "A comparison of two popular Python web frameworks.", "published": "2026-03-12"},
    {"title": "Automating Data Collection for Financial Analysis", "url": "https://example.com/fin-data", "source": "Hacker News", "summary": "Using Python to collect and process SEC filings.", "published": "2026-03-11"},
    {"title": "Introduction to RSS Feed Parsing", "url": "https://example.com/rss-parsing", "source": "Python Insider", "summary": "How to consume RSS feeds in Python.", "published": "2026-03-10"},
]

if __name__ == "__main__":
    conn = init_db("articles.db")
    for article in SAMPLE_ARTICLES:
        insert_article(conn, article)
    print(f"Seeded {len(SAMPLE_ARTICLES)} sample articles")
    conn.close()
