# Multi-Source News Aggregator

A Python CLI tool that collects articles from RSS feeds, HTML pages, and JSON APIs, deduplicates them with fuzzy matching, stores them in a SQLite database with full-text search, and exports to CSV or JSON.

## Features

- **Pluggable source adapters** — RSS, HTML scraper (BeautifulSoup), and JSON API out of the box; extend `BaseSource` to add more
- **Fuzzy deduplication** — `SequenceMatcher`-based title comparison (configurable threshold) prevents near-duplicate articles from bloating the database
- **Rate limiting with jitter** — each source respects a configurable `rate_limit_seconds` delay to avoid hammering servers
- **SQLite with FTS5** — articles stored in a local SQLite database; the `articles_fts` virtual table enables fast full-text search over title and summary
- **CSV and JSON export** — export your collection with a single command
- **Simple CLI** — `scrape`, `list`, and `export` subcommands; no server required

## Installation

```bash
pip install -r requirements.txt
```

Requirements: `requests`, `beautifulsoup4`, `lxml` (and Python 3.10+).

## Usage

### Scrape all configured sources

```bash
python aggregator.py scrape
```

### List stored articles (most recent first)

```bash
python aggregator.py list --limit 20
```

### Export to CSV

```bash
python aggregator.py export --format csv --output articles.csv --limit 500
```

### Export to JSON

```bash
python aggregator.py export --format json --output articles.json
```

### Use a custom database path

```bash
python aggregator.py --db /tmp/news.db scrape
```

### Seed the database with demo data (no network required)

```bash
python seed_data.py
```

## Configuration

Edit `config.py` to change or add sources:

```python
SOURCES = [
    {"type": "rss",      "name": "Hacker News",  "feed_url": "https://hnrss.org/frontpage"},
    {"type": "rss",      "name": "Python Insider","feed_url": "https://blog.python.org/feeds/posts/default?alt=rss"},
    {"type": "html",     "name": "My Site",       "url": "https://example.com",
                         "article_selector": "article", "title_selector": "h2 a"},
    {"type": "json_api", "name": "My API",        "api_url": "https://api.example.com/posts",
                         "title_field": "headline", "url_field": "link"},
]
```

## Architecture

```
aggregator.py       CLI entry point — orchestrates scrape/export/list
config.py           Source definitions
db.py               SQLite init, insert, query (FTS5 virtual table)
dedup.py            Fuzzy title deduplication (SequenceMatcher)
exporter.py         CSV and JSON export
seed_data.py        Demo data loader (no network required)
sources/
  base.py           BaseSource ABC with rate limiting
  rss.py            RSS/Atom feed adapter (ElementTree)
  html_scraper.py   HTML scraper adapter (BeautifulSoup + lxml)
  json_api.py       JSON REST API adapter
tests/
  test_db.py        3 tests — init, insert/retrieve, URL existence check
  test_sources.py   4 tests — abstract base, RSS parse, HTML parse, JSON parse
  test_dedup.py     4 tests — exact dup, similar titles, different, list dedup
  test_exporter.py  2 tests — CSV round-trip, JSON round-trip
```

## Running Tests

```bash
pytest tests/ -v
```

All 13 tests use mocks and `tmp_path` fixtures — no network or disk side-effects.
