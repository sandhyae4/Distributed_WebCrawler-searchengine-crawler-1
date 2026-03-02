import math
import networkx as nx
from storage import inverted_index, documents, link_graph


def compute_tfidf(query_words):
    scores = {}
    total_docs = len(documents)

    for word in query_words:
        if word not in inverted_index:
            continue

        doc_freq = len(inverted_index[word])
        idf = math.log(total_docs / (1 + doc_freq))

        for url, tf in inverted_index[word].items():
            scores[url] = scores.get(url, 0) + (tf * idf)

    return scores


def compute_pagerank():
    if len(link_graph.nodes) == 0:
        return {}
    return nx.pagerank(link_graph, alpha=0.85)