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
        self.reverse_vocab = {
            idx: token
            for token, idx in self.vocab.items()
        }

    def encode(self, text):
        tokens = re.findall(r"\w+|[^\w\s]", text.lower())
        return [self.vocab[token] for token in tokens]

    def decode(self, ids):
        return " ".join(
            self.reverse_vocab[token_id]
            for token_id in ids
        )
if __name__ == "__main__":
    tokenizer = Tokenizer()

    text = "Bonjour, je suis un AI Engineer."

    tokenizer.train(text)
    
    # Texte vers tokens
    ids = tokenizer.encode(text)

    # Tokens vers texte
    decoded = tokenizer.decode(ids)
    
    
    
    print("Vocabulaire :", tokenizer.vocab)
    print("Token IDs :", ids)
    print("Texte décodé :", decoded)