import random
import re
from collections import defaultdict, Counter

def tokenize(text):
    return re.findall(r"\w+|[^\w\s]", text.lower())

class MiniLanguageModel:
    def __init__(self):
        self.transitions = defaultdict(Counter)
        self.vocab = set()
        