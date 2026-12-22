import re
import math
from collections import Counter

def tokenize(text):
    return re.findall(r"\b[a-zA-ZÀ-ÿ]+\b", text.lower())

def compute_idf(documents):
    total = len(documents)
    vocabulary = set(word for doc in documents for word in doc)