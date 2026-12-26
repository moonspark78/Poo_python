import math
import hashlib
import re

DIMENSION = 64
def tokenize(text):
    return re.findall(r"\w+", text.lower())