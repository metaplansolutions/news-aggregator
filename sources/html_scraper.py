import requests
from bs4 import BeautifulSoup
from sources.base import BaseSource

class HTMLSource(BaseSource):
    def __init__(self, name: str, url: str,
                 article_selector: str, title_selector: str,
                 summary_selector: str = "", **kwargs):
        super().__init__(name, **kwargs)
        self.url = url
        self.article_sel = article_selector
        self.title_sel = title_selector
        self.summary_sel = summary_selector

    def fetch(self) -> list[dict]:
        resp = requests.get(self.url, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "lxml")
        articles = []
        for el in soup.select(self.article_sel):
            title_el = el.select_one(self.title_sel)
            if not title_el:
                continue
            title = title_el.get_text(strip=True)
            link = title_el.get("href", "")
            if link and not link.startswith("http"):
                link = self.url.rstrip("/") + "/" + link.lstrip("/")
            summary = ""
            if self.summary_sel:
                sum_el = el.select_one(self.summary_sel)
                summary = sum_el.get_text(strip=True) if sum_el else ""
            articles.append({
                "title": title, "url": link, "source": self.name,
                "summary": summary, "published": "",
            })
        return articles
