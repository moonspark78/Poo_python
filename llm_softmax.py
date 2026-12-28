import math
import random

VOCAB = ["bonjour", "je", "suis", "un", "assistant"]
LOGITS = {
    "bonjour": [0.2, 4.5, 0.3, 0.1, 0.2],
    "je": [0.1, 0.2, 5.0, 0.3, 0.1],
    "suis": [0.2, 0.1, 0.3, 4.8, 0.2],
    "un": [0.1, 0.3, 0.2, 0.1, 5.2],
    "assistant": [4.1, 0.2, 0.1, 0.3, 0.2]
}