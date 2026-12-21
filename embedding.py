
import csv
import json
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"

INPUT_FILE = "songs.csv"
OUTPUT_FILE = "embeddings.json"

def generate_embedding(text):
    payload = {
        "model": MODEL,
        "input": text
    }
    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    
    with urllib.request.urlopen(request) as response:
        result = json.loads(response.read())

    return result["embeddings"][0]