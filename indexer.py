import re
from storage import documents, inverted_index


def tokenize(text):
    text = text.lower()
    return re.findall(r'\b[a-z]+\b', text)


def build_inverted_index():
    for url, content in documents.items():
        words = tokenize(content)
        word_count = {}

        for word in words:
            word_count[word] = word_count.get(word, 0) + 1

        for word, count in word_count.items():
            if word not in inverted_index:
                inverted_index[word] = {}
            inverted_index[word][url] = count