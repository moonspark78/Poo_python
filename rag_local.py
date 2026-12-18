import requests
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Load document
with open("document.txt", "r", encoding="utf-8") as file:
    text = file.read()
    
# 3. Split document into chunks
def split_text(text, chunk_size=500):
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

chunks = split_text(text)

# 5. Retrieve relevant chunks
def retrieve(question, k=3):
    q_vector = model.encode([question])[0]

    scores = chunk_vectors @ q_vector / (
        np.linalg.norm(chunk_vectors, axis=1)
        * np.linalg.norm(q_vector)
    )

    best_indices = np.argsort(scores)[::-1][:k]

    return [chunks[i] for i in best_indices]