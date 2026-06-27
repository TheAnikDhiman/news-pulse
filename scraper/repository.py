from sqlalchemy.orm import Session
from orm_models import Article


class ArticleRepository:

    def __init__(self, db: Session):
        self.db = db

    def exists(self, url: str) -> bool:
        return (
            self.db.query(Article)
            .filter(Article.url == url)
            .first()
            is not None
        )

    def save(self, article: Article):
        self.db.add(article)
        self.db.commit()