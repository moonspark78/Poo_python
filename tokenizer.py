import re

class Tokenizer:
    def __init__(self):
        self.vocab = {}
        self.reverse_vocab = {}

    def train(self, text):
        # Découper le texte en mots et ponctuation