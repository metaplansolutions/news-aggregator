import json
import csv
from exporter import export_csv, export_json

SAMPLE_ARTICLES = [
    {"title": "Article 1", "url": "https://a.com/1", "source": "A", "summary": "Sum1", "published": "2026-03-16"},
    {"title": "Article 2", "url": "https://b.com/2", "source": "B", "summary": "Sum2", "published": "2026-03-15"},
]

def test_export_csv(tmp_path):
    out_path = str(tmp_path / "out.csv")
    export_csv(SAMPLE_ARTICLES, out_path)
    with open(out_path) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    assert len(rows) == 2
    assert rows[0]["title"] == "Article 1"

def test_export_json(tmp_path):
    out_path = str(tmp_path / "out.json")
    export_json(SAMPLE_ARTICLES, out_path)
    with open(out_path) as f:
        data = json.load(f)
    assert len(data) == 2
    assert data[1]["source"] == "B"
