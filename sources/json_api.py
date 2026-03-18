import requests
from sources.base import BaseSource

class JSONAPISource(BaseSource):
    def __init__(self, name: str, api_url: str,
                 title_field: str = "title", url_field: str = "url",
                 summary_field: str = "summary", **kwargs):
        super().__init__(name, **kwargs)
        self.api_url = api_url
        self.title_field = title_field
        self.url_field = url_field
        self.summary_field = summary_field

    def fetch(self) -> list[dict]:
        resp = requests.get(self.api_url, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        if isinstance(data, dict):
            data = data.get("results", data.get("articles", []))
        articles = []
        for item in data:
            articles.append({
                "title": item.get(self.title_field, ""),
                "url": item.get(self.url_field, ""),
                "source": self.name,
                "summary": item.get(self.summary_field, ""),
                "published": item.get("published", item.get("date", "")),
            })
        return articles
