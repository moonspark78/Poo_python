import re

class Tokenizer:
    def __init__(self):
        self.vocab = {}
        self.reverse_vocab = {}

    def train(self, text):
        # Découper le texte en mots et ponctuation
        tokens = re.findall(r"\w+|[^\w\s]", text.lower())

        # Créer un vocabulaire unique
        unique_tokens = sorted(set(tokens))

        # Associer un ID à chaque token
        self.vocab = {
            token: idx
            for idx, token in enumerate(unique_tokens)
        }