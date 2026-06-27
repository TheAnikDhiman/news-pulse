from database import SessionLocal
from repository import ArticleRepository
from orm_models import Article as DBArticle


def save_new_articles(articles):

    db = SessionLocal()

    repo = ArticleRepository(db)

    inserted = 0
    skipped = 0

    try:

        for article in articles:

            if repo.exists(article.url):
                skipped += 1
                continue

            db_article = DBArticle(
                title=article.title,
                summary=article.summary,
                content=article.content,
                url=article.url,
                source=article.source,
                published_at=article.published_at,
            )

            repo.save(db_article)

            inserted += 1

    finally:
        db.close()

    print(f"\nInserted : {inserted}")
    print(f"Skipped  : {skipped}")