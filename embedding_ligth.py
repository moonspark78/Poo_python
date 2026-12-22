import re
import math
from collections import Counter

def tokenize(text):
    return re.findall(r"\b[a-zA-ZÀ-ÿ]+\b", text.lower())