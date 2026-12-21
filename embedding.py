
import csv
import json
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"

INPUT_FILE = "songs.csv"
OUTPUT_FILE = "embeddings.json"