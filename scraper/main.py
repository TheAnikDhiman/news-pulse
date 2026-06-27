from collections import Counter
from rss import fetch_articles
from ingest import save_new_articles
from content_extractor import extract_missing_content


def main():

    articles = fetch_articles()
    save_new_articles(articles)
    extract_missing_content()
    print(f"\nFetched {len(articles)} articles\n")

    counts = Counter(article.source for article in articles)

    print("Articles per source")
    print("-" * 30)

    for source, count in counts.items():
        print(f"{source:<12} {count}")

    print("\nSample Articles\n")

    for article in articles[:5]:

        print("=" * 80)
        print("Title:", article.title)
        print("Source:", article.source)
        print("Published:", article.published_at)
        print("Content Length:", len(article.content))
        print("URL:", article.url)


if __name__ == "__main__":
    main()