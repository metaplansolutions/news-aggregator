import requests
from xml.etree import ElementTree
from sources.base import BaseSource

class RSSSource(BaseSource):
    def __init__(self, name: str, feed_url: str, **kwargs):
        super().__init__(name, **kwargs)
        self.feed_url = feed_url

    def fetch(self) -> list[dict]:
        resp = requests.get(self.feed_url, timeout=15)
        resp.raise_for_status()
        root = ElementTree.fromstring(resp.content)
        articles = []
        for item in root.iter("item"):
            articles.append({
                "title": (item.findtext("title") or "").strip(),
                "url": (item.findtext("link") or "").strip(),
                "source": self.name,
                "summary": (item.findtext("description") or "").strip(),
                "published": (item.findtext("pubDate") or "").strip(),
            })
        return articles
