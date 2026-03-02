from crawler import start_crawling
from indexer import build_inverted_index, tokenize
from ranking import compute_pagerank, compute_tfidf
from search_api import app, initialize_pagerank


import utils.transport
import utils.session
def terminal_search(pagerank_scores):
    while True:
        query = input("\nEnter search query (or type 'exit'): ")

        if query.lower() == "exit":
            break

        words = tokenize(query)
        tfidf_scores = compute_tfidf(words)

        results = []
        for url, score in tfidf_scores.items():
            pr = pagerank_scores.get(url, 0)
            final_score = score + pr
            results.append((url, final_score))

        results.sort(key=lambda x: x[1], reverse=True)

        print("\nTop Results:")
        for url, score in results[:5]:
            print(f"{url} | Score: {score:.4f}")


if __name__ == "__main__":

    seeds = [
        "https://example.com",
        "https://httpbin.org"
    ]

    print("Starting crawler...")
    start_crawling(seeds)

    print("Building inverted index...")
    build_inverted_index()

    print("Computing PageRank...")
    pagerank_scores = compute_pagerank()

    initialize_pagerank(pagerank_scores)

    # 🔥 Terminal Search
    terminal_search(pagerank_scores)

    # 🔥 API Mode
    print("\nStarting Search API at http://127.0.0.1:5000")
    app.run(debug=False)