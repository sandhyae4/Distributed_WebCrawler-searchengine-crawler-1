from flask import Flask, request, jsonify
from ranking import compute_tfidf
from indexer import tokenize

app = Flask(__name__)
pagerank_scores = {}


def initialize_pagerank(scores):
    global pagerank_scores
    pagerank_scores = scores


@app.route("/")
def home():
    return "Search Engine Running! Use /search?q=yourword"


@app.route("/search")
def search():
    query = request.args.get("q", "")
    words = tokenize(query)

    tfidf_scores = compute_tfidf(words)
    results = []

    for url, score in tfidf_scores.items():
        pr = pagerank_scores.get(url, 0)
        final_score = score + pr
        results.append((url, final_score))

    results.sort(key=lambda x: x[1], reverse=True)
    return jsonify(results[:5])