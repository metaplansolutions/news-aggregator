from dedup import is_duplicate, deduplicate_articles

def test_exact_duplicate():
    assert is_duplicate("Breaking: Market Crashes", "Breaking: Market Crashes") is True

def test_similar_titles():
    assert is_duplicate("Breaking: Market Crashes Today", "Breaking: Market Crashes") is True

def test_different_titles():
    assert is_duplicate("Weather Report", "Stock Market Update") is False

def test_deduplicate_list():
    articles = [
        {"title": "Python 3.12 Released", "url": "https://a.com/1"},
        {"title": "Python 3.12 Released!", "url": "https://b.com/1"},
        {"title": "New JavaScript Framework", "url": "https://c.com/1"},
    ]
    result = deduplicate_articles(articles)
    assert len(result) == 2
