import feedparser
from urllib.parse import quote
from config import SEARCH_QUERIES


def fetch_google_news(query: str, lang="fa"):
    """جستجوی اخبار از Google News RSS"""
    try:
        url = f"https://news.google.com/rss/search?q={quote(query)}&hl={lang}&gl=IR&ceid=IR:{lang}"
        feed = feedparser.parse(url)
        news = []
        for entry in feed.entries[:6]:
            news.append({
                "title": entry.title,
                "url": entry.link,
                "published": entry.get("published", ""),
                "source": entry.get("source", {}).get("title", "نامشخص")
            })
        return news
    except Exception as e:
        print(f"خطا در دریافت اخبار برای '{query}': {e}")
        return []


async def get_all_news():
    """جمع‌آوری اخبار از چند منبع"""
    all_news = []

    # اخبار فارسی
    for query in SEARCH_QUERIES[:6]:
        news = fetch_google_news(query, lang="fa")
        all_news.extend(news)

    # اخبار انگلیسی (بین‌المللی)
    for query in SEARCH_QUERIES[6:]:
        news = fetch_google_news(query, lang="en")
        all_news.extend(news)

    # حذف تکراری بر اساس عنوان
    unique = {}
    for item in all_news:
        key = item["title"].strip().lower()
        if key not in unique:
            unique[key] = item

    return list(unique.values())
