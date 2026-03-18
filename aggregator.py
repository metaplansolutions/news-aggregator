"""Multi-Source News Aggregator - CLI entry point."""
import argparse
import sys
from config import SOURCES
from db import init_db, insert_article, get_articles
from dedup import deduplicate_articles
from exporter import export_csv, export_json
from sources.rss import RSSSource
from sources.html_scraper import HTMLSource
from sources.json_api import JSONAPISource

SOURCE_TYPES = {"rss": RSSSource, "html": HTMLSource, "json_api": JSONAPISource}

def build_sources(configs: list[dict]) -> list:
    sources = []
    for cfg in configs:
        cfg = dict(cfg)  # shallow copy to avoid mutating SOURCES
        src_type = cfg.pop("type")
        cls = SOURCE_TYPES[src_type]
        sources.append(cls(**cfg))
    return sources

def cmd_scrape(args):
    conn = init_db(args.db)
    sources = build_sources(SOURCES)
    all_articles = []
    for source in sources:
        try:
            articles = source.fetch()
            print(f"  [{source.name}] fetched {len(articles)} articles")
            all_articles.extend(articles)
        except Exception as e:
            print(f"  [{source.name}] ERROR: {e}", file=sys.stderr)
    unique = deduplicate_articles(all_articles)
    inserted = 0
    for article in unique:
        if insert_article(conn, article):
            inserted += 1
    print(f"Inserted {inserted} new articles ({len(all_articles)} fetched, {len(unique)} unique)")
    conn.close()

def cmd_export(args):
    conn = init_db(args.db)
    articles = get_articles(conn, limit=args.limit)
    if args.format == "csv":
        export_csv(articles, args.output)
    else:
        export_json(articles, args.output)
    print(f"Exported {len(articles)} articles to {args.output}")
    conn.close()

def cmd_list(args):
    conn = init_db(args.db)
    articles = get_articles(conn, limit=args.limit)
    for a in articles:
        print(f"  [{a['source']}] {a['title']}")
        print(f"    {a['url']}")
    print(f"\n{len(articles)} articles")
    conn.close()

def main():
    parser = argparse.ArgumentParser(description="Multi-Source News Aggregator")
    parser.add_argument("--db", default="articles.db", help="Database path")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("scrape", help="Scrape all configured sources")
    exp = sub.add_parser("export", help="Export articles")
    exp.add_argument("--format", choices=["csv", "json"], default="csv")
    exp.add_argument("--output", default="articles_export.csv")
    exp.add_argument("--limit", type=int, default=1000)
    ls = sub.add_parser("list", help="List stored articles")
    ls.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    {"scrape": cmd_scrape, "export": cmd_export, "list": cmd_list}[args.command](args)

if __name__ == "__main__":
    main()
