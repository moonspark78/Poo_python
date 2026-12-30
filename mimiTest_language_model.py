import random
import re
from collections import defaultdict, Counter

def tokenize(text):
    return re.findall(r"\w+|[^\w\s]", text.lower())

