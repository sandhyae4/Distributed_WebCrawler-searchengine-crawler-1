import requests
from bs4 import BeautifulSoup
import hashlib
from storage import visited_urls, content_hashes, documents, link_graph, url_queue, lock

MAX_PAGES = 30
NUM_WORKERS = 5


def normalize_url(url):
    return url.split("#")[0]


def hash_content(content):
    return hashlib.sha256(content.encode()).hexdigest()


def crawl():
    while not url_queue.empty() and len(documents) < MAX_PAGES:
        url = url_queue.get()

        try:
            response = requests.get(url, timeout=3)
            html = response.text
        except:
            url_queue.task_done()
            continue

        content_hash = hash_content(html)

        with lock:
            if content_hash in content_hashes:
                url_queue.task_done()
                continue

            content_hashes.add(content_hash)
            visited_urls.add(url)

        soup = BeautifulSoup(html, "html.parser")
        text = soup.get_text()
        documents[url] = text

        link_graph.add_node(url)

        for link in soup.find_all("a", href=True):
            next_url = normalize_url(link["href"])
            if next_url.startswith("http"):
                link_graph.add_edge(url, next_url)
                if next_url not in visited_urls:
                    url_queue.put(next_url)

        url_queue.task_done()


def start_crawling(seed_urls):
    for url in seed_urls:
        url_queue.put(url)

    import threading
    threads = []

    for _ in range(NUM_WORKERS):
        t = threading.Thread(target=crawl)
        t.start()
        threads.append(t)

    for t in threads:
        t.join()