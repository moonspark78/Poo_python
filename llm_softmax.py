import math
import random

VOCAB = ["bonjour", "je", "suis", "un", "assistant"]
LOGITS = {
    "bonjour": [0.2, 4.5, 0.3, 0.1, 0.2],
    "je": [0.1, 0.2, 5.0, 0.3, 0.1],
    "suis": [0.2, 0.1, 0.3, 4.8, 0.2],
    "un": [0.1, 0.3, 0.2, 0.1, 5.2],
    "assistant": [4.1, 0.2, 0.1, 0.3, 0.2]
}

def softmax(logits, temperature=1.0):
    if temperature <= 0:
        raise ValueError("Temperature must be positive")
    maximum = max(logits)
    exp_values = [math.exp((x - maximum) / temperature) for x in logits]
    total = sum(exp_values)
    return [value / total for value in exp_values]

def predict_next(token, temperature=1.0):
    logits = LOGITS.get(token, [0.0] * len(VOCAB))
    return softmax(logits, temperature)

def sample_token(probabilities):
    return random.choices(VOCAB, weights=probabilities, k=1)[0]


def generate(prompt, steps=5, temperature=0.8):
    tokens = prompt.split()
    for _ in range(steps):
        probabilities = predict_next(tokens[-1], temperature)
        tokens.append(sample_token(probabilities))
    return " ".join(tokens)

if __name__ == "__main__":
    probs = predict_next("bonjour")
    print(dict(zip(VOCAB, probs)))
    print(generate("bonjour"))
    
    