import random
import re
from collections import defaultdict, Counter

def tokenize(text):
    return re.findall(r"\w+|[^\w\s]", text.lower())

class MiniLanguageModel:
    def __init__(self):
        self.transitions = defaultdict(Counter)
        self.vocab = set()
        
    def train(self, text):
        tokens = ["<bos>"] + tokenize(text) + ["<eos>"]
        self.vocab.update(tokens[1:])
        for current, following in zip(tokens, tokens[1:]):
            self.transitions[current][following] += 1
            
    def predict(self, token):
        counts = self.transitions[token]
        if not counts:
            return "<eos>"
        words, weights = zip(*counts.items())
        return random.choices(words, weights=weights, k=1)[0]

    def generate(self, prompt="", max_tokens=15):
        words = tokenize(prompt)
        for _ in range(max_tokens):
            token = self.predict(words[-1] if words else "<bos>")
            if token == "<eos>":
                break
            words.append(token)
        return " ".join(words)
    
model = MiniLanguageModel()
for sentence in ["AI learns patterns from data", "AI learns language", "language models predict tokens"]:
    model.train(sentence)
    
print(model.generate("AI"))

