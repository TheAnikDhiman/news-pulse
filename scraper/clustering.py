from sqlalchemy import select
from sklearn.feature_extraction.text import TfidfVectorizer
from bs4 import BeautifulSoup
from database import SessionLocal
from orm_models import Article
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import DBSCAN

def cluster_articles(matrix):

    clustering = DBSCAN(
        eps=0.9,
        min_samples=2,
        metric="cosine"
    )
    labels = clustering.fit_predict(matrix)

    return labels

def load_articles():

    db = SessionLocal()

    try:

        articles = db.execute(
            select(Article)
        ).scalars().all()

        return articles

    finally:
        db.close()

def create_corpus(articles):

    corpus = []

    for article in articles:

        summary = BeautifulSoup(
            article.summary or "",
            "html.parser"
        ).get_text(" ", strip=True)

        text = f"{article.title} {summary}"

        corpus.append(text)

    return corpus

def create_vectors(corpus):

    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=2000
    )

    matrix = vectorizer.fit_transform(corpus)

    return matrix

if __name__ == "__main__":

    articles = load_articles()

    corpus = create_corpus(articles)

    matrix = create_vectors(corpus)

    labels = cluster_articles(matrix)

    print("Articles :", len(articles))
    print("Corpus   :", len(corpus))
    print("Matrix   :", matrix.shape)

    print("\nCluster Labels:")
    print(labels)