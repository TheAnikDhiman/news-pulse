import trafilatura
from newspaper import Article as NewsArticle


def extract_article(url: str) -> str:
    """
    Extract the full article text.

    Primary:
        trafilatura

    Fallback:
        newspaper3k
    """

    try:

        downloaded = trafilatura.fetch_url(url)

        if downloaded:

            text = trafilatura.extract(downloaded)

            if text and len(text) > 200:
                return text

    except Exception:
        pass

    try:

        article = NewsArticle(url)

        article.download()

        article.parse()

        if article.text:
            return article.text

    except Exception:
        pass

    return ""