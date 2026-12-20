import math
import random
from collections import defaultdict, Counter

corpus = [
    "artificial intelligence is transforming technology",
    "artificial intelligence uses machine learning",
    "machine learning uses data to make predictions",
    "large language models generate human language",
    "language models predict the next token",
    "deep learning powers modern artificial intelligence"
]

def tokenize(text):
    return text.lower().split()

def build_model(sentences):
    model = defaultdict(Counter)
    for sentence in sentences:
        tokens = tokenize(sentence)
        tokens = ["<START>"] + tokens + ["<END>"]
        for i in range(len(tokens) - 1):
            model[tokens[i]][tokens[i + 1]] += 1
    return model

def softmax(counts, temperature=1.0):
    values = list(counts.values())
    maximum = max(values)
    logits = [(v - maximum) / temperature for v in values]
    exps = [math.exp(x) for x in logits]
    total = sum(exps)
    return [x / total for x in exps]

def predict_next(context, model):
    token = tokenize(context)[-1] if context else "<START>"
    candidates = model.get(token)
    if not candidates:
        return None
    words = list(candidates.keys())
    probabilities = softmax(candidates)
    return random.choices(words, weights=probabilities)[0]


def generate(prompt, model, max_tokens=15):
    result = tokenize(prompt)
    for _ in range(max_tokens):
        next_token = predict_next(" ".join(result), model)
        if next_token is None or next_token == "<END>":
            break
        result.append(next_token)
    return " ".join(result)

model = build_model(corpus)

prompt = "artificial intelligence"
generated = generate(prompt, model)

print("Prompt:", prompt)
print("Generated text:", generated)
print("Vocabulary size:", len(set(
    word for sentence in corpus for word in tokenize(sentence)
)))
