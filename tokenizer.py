import re

class Tokenizer:
    def __init__(self):
        self.vocab = {}
        self.reverse_vocab = {}

    def train(self, text):
        # Découper le texte en mots et ponctuation
        tokens = re.findall(r"\w+|[^\w\s]", text.lower())

        # Créer un vocabulaire unique