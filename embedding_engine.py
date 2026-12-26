import math
import hashlib
import re

DIMENSION = 64
def tokenize(text):
    return re.findall(r"\w+", text.lower())

def word_embedding(word):
    digest = hashlib.sha512(word.encode()).digest()
    return [(value / 127.5) - 1 for value in digest]

def embed(text):
    tokens = tokenize(text)
    vector = [0.0] * DIMENSION
    for token in tokens:
        for i, value in enumerate(word_embedding(token)):
            vector[i] += value
    norm = math.sqrt(sum(x * x for x in vector))
    return [x / norm for x in vector] if norm else vector

def cosine_similarity(a, b):
    return sum(x * y for x, y in zip(a, b))

def search(query, documents, k=3):
    query_vector = embed(query)
    results = [(doc, cosine_similarity(query_vector, embed(doc)))
               for doc in documents]
    return sorted(results, key=lambda x: x[1], reverse=True)[:k]

if __name__ == "__main__":
    documents = ["Machine learning with Python",
                 "Deep learning and neural networks",
                 "Python software development",
                 "Artificial intelligence and embeddings"]
    for document, score in search("Python machine learning", documents):
        print(f"{score:.4f} | {document}")
        
        