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

def train(tokens):
    model = defaultdict(Counter)
    for a, b, c in zip(tokens, tokens[1:], tokens[2:]):
        model[(a, b)][c] += 1
    return model

def predict(model, context):
    candidates = model.get(tuple(context[-2:]))
    if not candidates:
        return None
    return random.choices(list(candidates), weights=list(candidates.values()))[0]

