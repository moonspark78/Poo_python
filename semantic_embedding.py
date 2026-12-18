import math
import re
from collections import Counter

# 1. Dataset
documents = [
    "Python is a programming language",
    "Machine learning uses algorithms to learn",
    "Deep learning uses neural networks",
    "LLMs generate text using language models",
    "Embeddings represent text as numerical vectors",
    "Artificial intelligence can analyze data",
]

# 2. Tokenization
def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


# 3. Build vocabulary
vocabulary = sorted(set(
    word for doc in documents for word in tokenize(doc)
))


# 4. Generate simple embeddings (Bag of Words)
def embed(text):
    words = tokenize(text)
    counts = Counter(words)
    return [counts[word] for word in vocabulary]

# 5. Cosine similarity
def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0
    return dot / (norm_a * norm_b)

# 6. Generate document embeddings
document_vectors = [embed(doc) for doc in documents]


# 7. Semantic search
def search(query, top_k=3):
    query_vector = embed(query)
    scores = []

    for i, vector in enumerate(document_vectors):
        score = cosine_similarity(query_vector, vector)
        scores.append((score, documents[i]))

    return sorted(scores, reverse=True)[:top_k]

# 8. Test
query = "How do neural networks work?"

print(f"\nQuery: {query}\n")
for score, document in search(query):
    print(f"Score: {score:.3f} | {document}")