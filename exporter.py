import csv
import json

FIELDS = ["title", "url", "source", "summary", "published"]

def export_csv(articles: list[dict], output_path: str) -> None:
    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(articles)

def export_json(articles: list[dict], output_path: str) -> None:
    clean = [{k: a.get(k, "") for k in FIELDS} for a in articles]
    with open(output_path, "w") as f:
        json.dump(clean, f, indent=2)
