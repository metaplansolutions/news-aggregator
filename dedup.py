from difflib import SequenceMatcher

def is_duplicate(title_a: str, title_b: str, threshold: float = 0.85) -> bool:
    a = title_a.lower().strip()
    b = title_b.lower().strip()
    return SequenceMatcher(None, a, b).ratio() >= threshold

def deduplicate_articles(articles: list[dict], threshold: float = 0.85) -> list[dict]:
    unique = []
    for article in articles:
        if not any(is_duplicate(article["title"], u["title"], threshold) for u in unique):
            unique.append(article)
    return unique
