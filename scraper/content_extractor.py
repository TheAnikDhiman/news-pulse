import trafilatura
from newspaper import Article as NewsArticle
from sqlalchemy import select

from database import SessionLocal
from orm_models import Article


def extract_text(url: str) -> str:
    """
    Try extracting article text with trafilatura first,
    then newspaper3k as fallback.
    """

    try:
        downloaded = trafilatura.fetch_url(url)

        if downloaded:
            text = trafilatura.extract(downloaded)

            if text:
                return text

    except Exception:
        pass

    try:
        article = NewsArticle(url)

        article.download()
        article.parse()

        return article.text

    except Exception:
        return ""


def extract_missing_content():

    db = SessionLocal()

    try:

        articles = db.execute(
            select(Article).where(Article.content == "")
        ).scalars().all()

        print(f"\nFound {len(articles)} articles without content\n")

        updated = 0

        for article in articles:

            text = extract_text(article.url)

            if text:

                article.content = text

                updated += 1

        db.commit()

        print(f"Updated {updated} articles")

    finally:

        db.close()