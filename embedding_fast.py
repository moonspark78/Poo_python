import math
import re
from collections import Counter

def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())

def build_vocabulary(documents):
    return sorted(set(
        word for doc in documents for word in tokenize(doc)
    ))
    
def embed(text, vocabulary):
    words = Counter(tokenize(text))
    vector = [words[word] for word in vocabulary]
    norm = math.sqrt(sum(x * x for x in vector))
    return [x / norm for x in vector] if norm else vector

def cosine_similarity(a, b):
    return sum(x * y for x, y in zip(a, b))

documents = [
    "Python machine learning artificial intelligence",
    "Deep learning neural networks and AI",
    "Football basketball and sports",
    "Python programming and software development"
]

vocabulary = build_vocabulary(documents)
embeddings = [embed(doc, vocabulary) for doc in documents]

query = "artificial intelligence and machine learning"
query_embedding = embed(query, vocabulary)

results = [
    (cosine_similarity(query_embedding, vector), doc)
    for doc, vector in zip(documents, embeddings)
]

results.sort(reverse=True)

print("Query:", query)
print("\nMost similar documents:")

for score, document in results:
    print(f"{score:.3f} - {document}")
    
def main():
    documents = [
        "Python machine learning artificial intelligence",
        "Deep learning neural networks and AI",
        "Football basketball and sports",
        "Python programming and software development"
    ]

    vocabulary = build_vocabulary(documents)
    embeddings = [embed(doc, vocabulary) for doc in documents]

    query = "artificial intelligence and machine learning"
    query_embedding = embed(query, vocabulary)

    results = [
        (cosine_similarity(query_embedding, vector), doc)
        for doc, vector in zip(documents, embeddings)
    ]

    results.sort(reverse=True)

    print("Query:", query)
    print("\nMost similar documents:")
 
     for score, document in results:
        print(f"{score:.3f} - {document}")