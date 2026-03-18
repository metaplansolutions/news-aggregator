from unittest.mock import patch, MagicMock
from sources.base import BaseSource
from sources.rss import RSSSource
from sources.html_scraper import HTMLSource
from sources.json_api import JSONAPISource

def test_base_source_is_abstract():
    import pytest
    with pytest.raises(TypeError):
        BaseSource("test")

def test_rss_source_parses_feed():
    sample_xml = """<?xml version="1.0"?>
    <rss version="2.0"><channel><title>Test</title>
    <item><title>Article 1</title><link>https://example.com/1</link>
    <description>Summary 1</description><pubDate>Mon, 16 Mar 2026 00:00:00 GMT</pubDate></item>
    </channel></rss>"""
    with patch("sources.rss.requests.get") as mock_get:
        mock_get.return_value = MagicMock(status_code=200, text=sample_xml, content=sample_xml.encode())
        source = RSSSource("Test Feed", "https://example.com/feed")
        articles = source.fetch()
        assert len(articles) == 1
        assert articles[0]["title"] == "Article 1"
        assert articles[0]["source"] == "Test Feed"

def test_html_source_extracts_articles():
    sample_html = """<html><body>
    <article><h2><a href="/story/1">Story One</a></h2><p>Summary here</p></article>
    </body></html>"""
    with patch("sources.html_scraper.requests.get") as mock_get:
        mock_get.return_value = MagicMock(status_code=200, text=sample_html)
        source = HTMLSource("Test Site", "https://example.com",
                           article_selector="article",
                           title_selector="h2 a",
                           summary_selector="p")
        articles = source.fetch()
        assert len(articles) == 1
        assert articles[0]["title"] == "Story One"

def test_json_api_source_parses_response():
    sample_json = [{"headline": "Breaking News", "url": "https://api.example.com/1", "abstract": "Big news."}]
    with patch("sources.json_api.requests.get") as mock_get:
        mock_get.return_value = MagicMock(status_code=200, json=lambda: sample_json)
        source = JSONAPISource("Test API", "https://api.example.com/articles",
                               title_field="headline", url_field="url", summary_field="abstract")
        articles = source.fetch()
        assert len(articles) == 1
        assert articles[0]["title"] == "Breaking News"
