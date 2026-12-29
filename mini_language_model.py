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

def generate(model, prompt, max_tokens=20):
    words = tokenize(prompt)
    for _ in range(max_tokens):
        word = predict(model, words)
        if word is None:
            break
        words.append(word)
    return " ".join(words)



model = train(tokens)
random.seed(42)

if __name__ == "__main__":
    print(generate(model, "the language"))
    
    
