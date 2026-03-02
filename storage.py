from queue import Queue
import threading
import networkx as nx

visited_urls = set()
content_hashes = set()
documents = {}
inverted_index = {}
link_graph = nx.DiGraph()
url_queue = Queue()

lock = threading.Lock()