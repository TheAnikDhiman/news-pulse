import feedparser
from dateutil import parser
from extractor import extract_article
from config import RSS_FEEDS
from models import Article


def parse_date(date_string):
    if not date_string:
        return None

    try:
        return parser.parse(date_string)
    except Exception:
        return None


def fetch_articles():

    articles = []

    for source, url in RSS_FEEDS.items():

        feed = feedparser.parse(url)

        for entry in feed.entries:
            content = extract_article(entry.get("link", "").strip())
            article = Article(
                title=entry.get("title", "").strip(),
                summary=entry.get("summary", "").strip(),
                 content=content,
                url=entry.get("link", "").strip(),
                source=source,
                published_at=parse_date(
                    entry.get("published") or entry.get("pubDate")
                ),
            )

            articles.append(article)

    return articles