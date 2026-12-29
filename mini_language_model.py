from collections import Counter, defaultdict
import random

CORPUS = (
    "the language model learns from text. "
    "the language model predicts the next word. "
    "the language model generates text from patterns."
)

def tokenize(text):
    return text.lower().split()

tokens = tokenize(CORPUS)