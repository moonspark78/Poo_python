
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


def main():
    embeddings = []

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        songs = csv.DictReader(file)
        
        for song in songs:
            text = (
                f"{song['title']} by {song['artist']}. "
                f"Genre: {song['genre']}. "
                f"Description: {song['description']}"
            )

            vector = generate_embedding(text)
            
            embeddings.append({
                "title": song["title"],
                "artist": song["artist"],
                "embedding": vector
            })

            print(f"Embedded: {song['title']}")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(embeddings, file, ensure_ascii=False)
        
    print(f"Saved {len(embeddings)} embeddings.")
    
if __name__ == "__main__":
    main()