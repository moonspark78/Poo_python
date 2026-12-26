import math
import hashlib
import re

DIMENSION = 64
def tokenize(text):
    return re.findall(r"\w+", text.lower())

def word_embedding(word):
    digest = hashlib.sha512(word.encode()).digest()
    return [(value / 127.5) - 1 for value in digest]

