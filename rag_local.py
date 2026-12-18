import requests
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Load document
with open("document.txt", "r", encoding="utf-8") as file:
    text = file.read()