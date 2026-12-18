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

# 6. Generate answer with local LLM
def ask_llm(question):
    context = "\n".join(retrieve(question))

    prompt = f"""
    Answer using only the following context.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]

# 7. Interactive question-answering
if __name__ == "__main__":
    while True:
        question = input("\nAsk a question (or 'exit'): ")
        
        if question.lower() == "exit":
            break
        
        answer = ask_llm(question)
        print("\nAI:", answer)