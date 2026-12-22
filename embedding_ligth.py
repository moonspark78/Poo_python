import re
import math
from collections import Counter

def tokenize(text):
    return re.findall(r"\b[a-zA-ZÀ-ÿ]+\b", text.lower())

def compute_idf(documents):
    total = len(documents)
    vocabulary = set(word for doc in documents for word in doc)
    return {
        word: math.log((total + 1) / (
            sum(word in doc for doc in documents) + 1
        )) + 1
        for word in vocabulary
    }
    
def embed(text, idf):
    words = tokenize(text)
    counts = Counter(words)
    total = max(len(words), 1)
    return {
        word: (count / total) * idf.get(word, 0)
        for word, count in counts.items()
    }


def cosine_similarity(vector_a, vector_b):
    common = set(vector_a) | set(vector_b)
    dot = sum(vector_a.get(w, 0) * vector_b.get(w, 0)
              for w in common)
    norm_a = math.sqrt(sum(v ** 2 for v in vector_a.values()))
    norm_b = math.sqrt(sum(v ** 2 for v in vector_b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)

documents = [
    "Python is used for machine learning",
    "Artificial intelligence uses neural networks",
    "Python is a programming language",
    "Machine learning analyzes large datasets"
]

tokenized = [tokenize(doc) for doc in documents]
idf = compute_idf(tokenized)
embeddings = [embed(doc, idf) for doc in documents]

query = "Python machine learning"
query_embedding = embed(query, idf)

results = [
    (doc, cosine_similarity(query_embedding, vector))
    for doc, vector in zip(documents, embeddings)
]

results.sort(key=lambda item: item[1], reverse=True)

print("Semantic search results:")
for document, score in results:
    print(f"{score:.4f} | {document}")
